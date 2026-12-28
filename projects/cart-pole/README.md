# Cart-pole

**Objective:** Understand local balancing through both classical feedback control and a learned policy.

**Existing implementation:** [MuJoCo cart-pole project](https://github.com/adityasudhakar/mujoco/tree/master/cart-pole).

## Architecture

| Bucket | Components |
| --- | --- |
| Sensing | Simulator ground truth: cart position and velocity, pole angle and angular velocity |
| Actuating | PD controller or learned neural policy; one actuator applies force to the cart on a rail |

## Development

| Bucket | Components |
| --- | --- |
| Techniques | Hand-tuned PD control, reinforcement learning (PPO), reward design, frame-skip experiments |
| Infra | MuJoCo, Stable Baselines3, Gymnasium, Python |

## Experiments and results

- Implemented a PD controller to balance the pole near upright.
- Compared a custom environment against Gymnasium's InvertedPendulum.
- The first 50,000-step RL run failed with a 500 Hz control rate.
- With frame skip 20 (25 Hz control, 500 Hz physics), a simple survival reward and 500,000 steps, the policy achieved full evaluation episodes and recovered from perturbations in the viewer.

## Learnings

- Physics frequency and policy inference frequency are different.
- A simple reward can outperform unnecessarily complicated shaping on a simple task.
- Balancing near upright is not the same as learning swing-up.
- A mathematical controller provides a useful baseline for RL.

See the [original experiment notes](https://github.com/adityasudhakar/mujoco/blob/master/cart-pole/README.md) for commands and detailed results.
