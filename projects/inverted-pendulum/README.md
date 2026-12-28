# Rotary inverted pendulum

**Objective:** Balance a pendulum on a motor-driven rotary arm, and take a learned controller from simulation to a physical rig.

**Existing implementation:** [adityasudhakar/rotary-inverted-pendulum](https://github.com/adityasudhakar/rotary-inverted-pendulum) (based on [ferrolho's upstream project](https://github.com/ferrolho/rotary-inverted-pendulum)).

## Architecture

| Bucket | Components |
| --- | --- |
| Sensing | Arm and pendulum angle and angular velocity; simulated state during development and sensor measurements on the physical rig |
| Actuating | Neural control policy, motor driver and rotary-arm motor; pendulum joint is passive |

## Development

| Bucket | Components |
| --- | --- |
| Techniques | Reinforcement learning; upstream pipeline uses SAC, system identification, domain randomization, real-rig fine-tuning and distillation |
| Infra | MuJoCo, Stable Baselines3, Python, Arduino Nano in the reference implementation |

## Experiments and results

The learning project progressed from the simulated control problem to a working physical inverted pendulum. The linked repository documents the upstream end-to-end pipeline; its listed fine-tuning and distillation capabilities are not separate hands-on experiments confirmed here.

## Learnings

- A policy maps observations to motor actions.
- Encoders and the simulator can deliver comparable state variables, but hardware adds noise, delays and calibration requirements.
- System identification and domain randomization help bridge simulation and real hardware.

See the linked project for implementation and build details.
