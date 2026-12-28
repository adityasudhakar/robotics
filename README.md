# Robotics

A hands-on learning lab for robotics. The goal is to understand the components and methods through experiments, not just build working robots.

## Mental model

```mermaid
flowchart TD
    R[Robotics] --> A[Architecture]
    R --> D[Development]
    A --> S[Sensing]
    A --> C[Actuating]
    D --> T[Techniques]
    D --> I[Infra]
```

## Projects

| Project | Sensing | Actuating | Techniques | Infra |
| --- | --- | --- | --- | --- |
| [Rotary inverted pendulum](projects/inverted-pendulum/) | Arm and pendulum angle/velocity | Learned policy, motor | RL (SAC) | MuJoCo, SB3, Arduino |
| [Cart-pole](projects/cart-pole/) | Simulated position, angle and velocity | PD controller, learned policy, cart motor | Classical control, RL (PPO) | MuJoCo, SB3, Gymnasium |
| [Biped stand-up](projects/biped-standup/) | Simulated joint and body state | Learned policy, four joint servos | Scripted demonstrations, behavior cloning, RL (PPO) | MuJoCo, SB3, Gymnasium, CPU |
| [Ball interception](projects/ball-interception/) — planned | Ground truth, virtual RGB/depth, OpenCV | Rail-mounted paddle, controller/policy | RL; comparison with imitation learning and distillation | MuJoCo, SB3; GPU comparison planned |

The four buckets organize knowledge; project folders organize code. Existing implementations remain in their original repositories and are linked from the relevant project pages. In particular, the [existing MuJoCo repository](https://github.com/adityasudhakar/mujoco) retains its code and history.

## Project README format

- **Objective**
- **Architecture:** Sensing and Actuating
- **Development:** Techniques and Infra
- **Experiments:** what was changed and why
- **Results:** measured outcomes, including failures
- **Learnings:** what we now understand

For new experiments: understand the inputs and outputs, predict the result, implement a small test, inspect intermediate data, vary one thing at a time, and record what was learned before proceeding.
