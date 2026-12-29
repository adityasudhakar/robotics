# Box touch — human teleoperation → behavior cloning

**Objective:** Watch a neural-network policy autonomously reach down and touch a cube using a simulated Franka Panda arm.

**Status:** Human teleoperation worked. Behavior-cloning code is ready for local testing; autonomous success has not yet been measured.

| Branch | Components |
| --- | --- |
| Sensing | MuJoCo state (positions and velocities, including the cube); no camera in the learned policy |
| Actuating | Neural policy predicts the desired gripper pose and gripper command; existing whole-body IK translates these into joint motion |
| Techniques | Human virtual teleoperation, behavior cloning (no RL) |
| Infra | MuJoCo 3.3.7, robosuite 1.5.2, imitation, Stable Baselines3, PyTorch, CPU |

## Run locally

From the existing Conda environment:

```bash
conda activate robotics-teleop
python -m pip install imitation "mujoco==3.3.7" "robosuite==1.5.2"
python -m pip check
```

Use the raw recording created by robosuite's collector. It writes into `/tmp/<run>/ep_<episode>/` every 100 control steps (roughly five seconds). The stock Lift success condition is lifting, not touching, so the final HDF5 may not contain our demonstration. Hold the gripper against the cube for at least six seconds before stopping collection, so there is a recorded contact.

```bash
# From the robotics repository root:
python projects/box-touch/imitate_touch.py --inspect
mjpython projects/box-touch/imitate_touch.py
```

Both commands select the newest raw episode by default. Use `--episode /tmp/<run>/ep_<episode>` to choose the exact recording if necessary; only process your own recordings because the original NumPy format contains pickled action dictionaries.

## Experiment

1. Inspect actual observation-action shapes, first and last commands, and recorded gripper-cube contact.
2. Behavior-clone a policy from the teacher's approach through first contact. Input is simulation qpos/qvel (excluding time); output is an absolute gripper XYZ, axis-angle orientation and gripper action.
3. Run a closed-loop rollout from the same initial state, making a fresh neural-network prediction from live simulated state at each step. The recorded actions are not replayed.
4. Score actual gripper/cube collision contact. Compare training XYZ error and rollout result.

The trained policy and normalization data are saved locally in `runs/`; these and the raw demonstrations are not committed.

## Results and learnings

- Human successfully touched the red cube using the virtual blue target with the mouse.
- MuJoCo 3.17.0 caused an initialization error with robosuite 1.5.2; pinning MuJoCo 3.3.7 resolved the error on the Mac.
- No autonomous results yet. One demonstration is a reproduction experiment, not evidence of generalization. If it fails, examine the recorded data and add varied demonstrations.

Reference: [robosuite collector](https://github.com/ARISE-Initiative/robosuite/blob/v1.5.2/robosuite/scripts/collect_human_demonstrations.py), [imitation BC](https://imitation.readthedocs.io/en/stable/algorithms/bc.html).
