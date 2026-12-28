# Biped stand-up

**Objective:** Teach a simulated LEGO-inspired biped to rise from a face-down position and stand on both feet.

**Existing implementation:** [MuJoCo LEGO biped project](https://github.com/adityasudhakar/mujoco/tree/master/lego-biped).

## Architecture

| Bucket | Components |
| --- | --- |
| Sensing | Simulated joint and body position/velocity and contact state; no physical camera |
| Actuating | Neural policy controlling four powered joints: two hips and two knees, using simulated servos |

## Development

| Bucket | Components |
| --- | --- |
| Techniques | Scripted demonstration, behavior cloning (warm start), reinforcement learning (PPO), seed sweep and reward design |
| Infra | MuJoCo, Stable Baselines3, Gymnasium, Python, CPU |

## Experiments and results

The overnight experiment used 93 seeds, each with 300,000 training steps. Its reward encouraged torso height, minimal planted-foot sway and planted feet.

Eleven of the 93 policies passed all 20 final evaluation trials, holding a two-foot stand for two seconds. The best passing policy averaged 0.028 m/s planted-foot sway.

The [original project notes](https://github.com/adityasudhakar/mujoco/blob/master/lego-biped/README.md) include the reward formula and an animated comparison of results.

## Learnings

- RL can discover motions beyond a manually scripted movement.
- Scripted demonstrations and behavior cloning can bootstrap RL training.
- Different random seeds can yield substantially different results; explicit acceptance tests matter.
- Separate the observations supplied to the policy from the ground truth used to calculate the reward.
