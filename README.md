# Robotics

A hands-on learning lab for robotics. The goal is to understand the components and methods through experiments, not just build working robots.

## Mental model

![Robotics: Architecture → Sensing and Actuating; Development → Techniques and Infra](mental-model.svg)

## Projects

| Project | Sensing | Actuating | Techniques | Infra |
| --- | --- | --- | --- | --- |
| [Rotary inverted pendulum](projects/inverted-pendulum/) | Arm and pendulum angle/velocity | Learned policy, motor | RL (SAC) | MuJoCo, SB3, Arduino |
| [Cart-pole](projects/cart-pole/) | Simulated position, angle and velocity | PD controller, learned policy, cart motor | Classical control, RL (PPO) | MuJoCo, SB3, Gymnasium |
| [Biped stand-up](projects/biped-standup/) | Simulated joint and body state | Learned policy, four joint servos | Scripted demonstrations, behavior cloning, RL (PPO) | MuJoCo, SB3, Gymnasium, CPU |
| [Box touch](projects/box-touch/) — in progress | Simulated joint/body state | Neural policy + IK, Panda arm | Virtual teleoperation, behavior cloning | MuJoCo, robosuite, imitation, SB3, PyTorch |
| [Ball interception](projects/ball-interception/) — planned | Ground truth, virtual RGB/depth, OpenCV | Rail-mounted paddle, controller/policy | RL; comparison with imitation learning and distillation | MuJoCo, SB3; GPU comparison planned |

The four buckets organize knowledge; project folders organize code. Existing implementations remain in their original repositories and are linked from the relevant project pages. In particular, the [existing MuJoCo repository](https://github.com/adityasudhakar/mujoco) retains its code and history.

## Five-day learning plan

**Strategy:** Keep the architecture constant when experimenting with development. Keep development constant when experimenting with architecture. Within each experiment, change one variable at a time where possible.

Start with development techniques and infrastructure, using existing simulations where possible. For human demonstrations, use robosuite's prebuilt Panda arm rather than building an arm simulation. Then explore architecture using the ball-interception project.

| Day | Focus | Experiment | Project |
| --- | --- | --- | --- |
| 1 | Development — Techniques | Collect human demonstrations via virtual teleoperation; behavior-clone a policy and test autonomous cube touch. | [Box touch](projects/box-touch/) |
| 2 | Development — Techniques | Distill a trained teacher policy into a smaller student; compare model size, inference latency and task success. | Reuse Day 1 environment and/or existing policy |
| 3 | Development — Infra | Compare CPU and GPU-parallel simulation/training (MuJoCo/SB3 versus MJX/JAX, where available); measure throughput and training time. | Reuse the same task |
| 4 | Architecture — Sensing | Inspect virtual RGB/depth frames, use OpenCV to estimate XYZ/velocity, compare against simulator ground truth, and introduce noise. | Ball interception |
| 5 | Architecture — Actuating | Compare a mathematical controller, a learned policy and an LLM calling movement tools, where suitable. | Ball interception |

### Working methodology

1. Understand the component, its inputs and outputs.
2. Predict the result before running the experiment.
3. Implement the smallest test needed.
4. Inspect raw data and intermediate outputs, not just the final result.
5. Change a parameter and measure its effect.
6. Record observations, results and learnings in the project README; review before proceeding.

Understanding is the primary deliverable. A working robot is a byproduct.

## Project README format

- **Objective**
- **Architecture:** Sensing and Actuating
- **Development:** Techniques and Infra
- **Experiments:** what was changed and why
- **Results:** measured outcomes, including failures
- **Learnings:** what we now understand

