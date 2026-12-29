#!/usr/bin/env python3
"""First human-demonstration experiment: BC -> Panda reaches a cube.

Run locally in the same Conda environment that collected the demonstration.
No reward training, trajectory playback, or camera processing.
"""
import argparse
import time
from pathlib import Path

import numpy as np


def latest_episode():
    episodes = sorted(
        (p for p in Path("/tmp").glob("*/ep_*") if p.is_dir()),
        key=lambda p: p.stat().st_mtime, reverse=True,
    )
    if not episodes:
        raise SystemExit("No raw robosuite episode in /tmp. Collect a new demo first.")
    return episodes[0]


def load_episode(path):
    chunks = sorted(path.glob("state_*.npz"), key=lambda p: p.stat().st_mtime)
    if not chunks:
        raise SystemExit(f"No saved state chunks in {path}. Leave the demo running at least 6 seconds after touching, then stop it.")
    states, actions = [], []
    for chunk in chunks:
        # action_infos uses NumPy object arrays. Only load recordings you made yourself.
        with np.load(chunk, allow_pickle=True) as d:
            states.extend(d["states"])
            actions.extend(info["actions"] for info in d["action_infos"])
            if str(d["env"]) != "Lift":
                raise SystemExit("Expected a Lift episode.")
    states, actions = np.asarray(states), np.asarray(actions)
    if states.ndim != 2 or actions.ndim != 2 or actions.shape[1] != 7:
        raise SystemExit(f"Unexpected recording shapes: {states.shape}, {actions.shape}")
    if len(states) != len(actions) + 1 or not len(actions):
        raise SystemExit(f"Expected N+1 states and N actions; got {len(states)}, {len(actions)}.")
    if not np.isfinite(states).all() or not np.isfinite(actions).all():
        raise SystemExit("Recording includes non-finite values.")
    if np.any(np.diff(states[:, 0]) <= 0):
        raise SystemExit("Recorded simulation times are not strictly increasing.")
    return states, actions


def make_env(episode, render):
    import json
    import robosuite as suite
    cfg = suite.load_composite_controller_config(controller="WHOLE_BODY_IK", robot="Panda")
    env = suite.make(
        env_name="Lift", robots="Panda", controller_configs=cfg,
        has_renderer=render, has_offscreen_renderer=False,
        renderer="mjviewer", render_camera="frontview",
        use_camera_obs=False, ignore_done=True, control_freq=20,
        reward_shaping=False,
    )
    meta = episode / "ep_meta.json"
    if meta.exists():
        env.set_ep_meta(json.loads(meta.read_text()))
    env.reset_from_xml_string(env.edit_model_xml((episode / "model.xml").read_text()))
    env.sim.reset()
    return env


def restore(env, state):
    if len(state) != 1 + env.sim.model.nq + env.sim.model.nv:
        raise ValueError("Recorded state and model have different dimensions.")
    env.sim.set_state_from_flattened(state)
    env.sim.forward()


def touch(env):
    return bool(env.check_contact(env.robots[0].gripper["right"], env.cube))


def first_touch(env, states):
    for i, state in enumerate(states):
        restore(env, state)
        if touch(env):
            return i
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--episode", type=Path, help="Raw /tmp/.../ep_... directory; default newest")
    p.add_argument("--inspect", action="store_true", help="Inspect teacher data and contact without training.")
    p.add_argument("--epochs", type=int, default=300)
    p.add_argument("--out", type=Path, default=Path(__file__).with_name("runs"))
    args = p.parse_args()
    episode = args.episode or latest_episode()
    states, actions = load_episode(episode)
    print(f"Episode: {episode}")
    print(f"Raw states: {states.shape}; actions: {actions.shape}")
    print(f"Duration: {states[-1, 0] - states[0, 0]:.2f} simulated seconds")
    print("First target [XYZ, axis-angle XYZ, gripper]:", np.round(actions[0], 4))
    print("Last target: ", np.round(actions[-1], 4))

    env = make_env(episode, render=False)
    try:
        hit = first_touch(env, states)
    finally:
        env.close()
    print("Teacher gripper/cube contact:", "not recorded" if hit is None else f"state {hit}, t={states[hit,0]:.2f}s")
    if args.inspect:
        return
    if hit is None or hit == 0:
        raise SystemExit("No recorded reaching-to-contact transition. Collect a fresh touch and hold it for at least 6 seconds before Ctrl+C, or choose a different episode.")

    # Keep the approach through first touch; remove excess idle frames before motion.
    # State i was observed BEFORE action i; the extra last state has no matching action.
    end = hit
    moving = np.flatnonzero(np.linalg.norm(np.diff(actions[:end, :6], axis=0), axis=1) > 0.0005)
    start = max(0, int(moving[0]) - 10) if len(moving) else 0
    obs = states[start:end, 1:]  # qpos and qvel, NOT time
    act = actions[start:end]
    if len(obs) < 2:
        raise SystemExit("Too few samples to train. Collect a slower demonstration.")

    # Normalize features and actions so units (metres, radians, velocity) are comparable.
    obs_mean = obs.mean(axis=0)
    obs_std = np.maximum(obs.std(axis=0), 0.05)
    a_min, a_max = act.min(axis=0), act.max(axis=0)
    a_mid = (a_max + a_min) / 2
    a_scale = (a_max - a_min) / 2
    constant = a_scale < 1e-6
    a_scale[constant] = 1.0

    def normalize(o):
        return np.clip((o - obs_mean) / obs_std, -10, 10).astype(np.float32)

    X = normalize(obs)
    Y = np.clip((act - a_mid) / a_scale, -1, 1).astype(np.float32)
    print(f"Training pairs: {len(X)}, input {X.shape[1]} -> output {Y.shape[1]}")
    print("First normalized input:", np.round(X[0], 3))
    print("First normalized action:", np.round(Y[0], 3))

    import gymnasium as gym
    import torch
    from imitation.algorithms import bc
    from imitation.data.types import TransitionsMinimal

    torch.manual_seed(0)
    torch.set_num_threads(2)
    dataset = TransitionsMinimal(obs=X, acts=Y, infos=np.array([{} for _ in X], dtype=object))
    trainer = bc.BC(
        observation_space=gym.spaces.Box(-10, 10, shape=(X.shape[1],), dtype=np.float32),
        action_space=gym.spaces.Box(-1, 1, shape=(Y.shape[1],), dtype=np.float32),
        demonstrations=dataset, rng=np.random.default_rng(0), batch_size=min(64, len(X)),
        ent_weight=0.0, l2_weight=0.0, device="cpu",
    )
    trainer.train(n_epochs=args.epochs, progress_bar=False)
    policy = trainer.policy

    def predict(observation):
        y, _ = policy.predict(normalize(observation), deterministic=True)
        a = a_mid + a_scale * np.clip(y, -1, 1)
        a[constant] = a_mid[constant]
        return a

    pred = np.array([predict(o) for o in obs])
    print("Training XYZ MAE (metres):", np.round(np.mean(np.abs(pred[:, :3] - act[:, :3]), axis=0), 4))
    run = args.out / time.strftime("%Y%m%d-%H%M%S")
    run.mkdir(parents=True, exist_ok=False)
    policy.save(run / "policy.pt")
    np.savez(run / "normalization.npz", obs_mean=obs_mean, obs_std=obs_std,
             a_mid=a_mid, a_scale=a_scale, constant=constant, initial_state=states[0])
    (run / "source_episode.txt").write_text(str(episode) + "\n")
    print("Saved network:", run)

    print("Starting autonomous NN rollout; the mouse and recorded actions are NOT used.")
    env = make_env(episode, render=True)
    try:
        restore(env, states[0])
        env.render()
        time.sleep(1)
        result = False
        for step in range(max(100, hit + 100)):
            t = time.monotonic()
            live_state = env.sim.get_state().flatten()
            action = predict(live_state[1:])
            env.step(action)
            env.render()
            if touch(env):
                print(f"SUCCESS: gripper touched cube at step {step+1}")
                result = True
                break
            time.sleep(max(0, 0.05 - (time.monotonic() - t)))
        if not result:
            print("NO CONTACT: the learned policy did not touch the cube.")
        print("The viewer will remain open for 4 seconds.")
        time.sleep(4)
    finally:
        env.close()


if __name__ == "__main__":
    main()
