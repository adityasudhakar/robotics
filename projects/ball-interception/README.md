# Ball interception

**Status:** Planned; no implementation or training results yet.

**Objective:** Move a paddle along a rail to intercept and return a rolling ball. Use this environment to explore sensing and control, with potential later comparisons of learning methods and training infrastructure.

## Architecture

| Bucket | Planned components |
| --- | --- |
| Sensing | MuJoCo ground-truth XYZ/velocity as a baseline; virtual RGB/depth camera, OpenCV ball detection and coordinate conversion |
| Actuating | Rail-mounted paddle, mathematical controller and learned policy; optional higher-level reasoning via control tools |

## Development

| Bucket | Planned components |
| --- | --- |
| Techniques | RL (initially SB3), then imitation learning from controller demonstrations, followed by policy distillation |
| Infra | MuJoCo, OpenCV, Stable Baselines3, Python; later compare CPU and GPU training (e.g. MJX/JAX) |

## Potential experiments

The [five-day learning plan](../../README.md#five-day-learning-plan) starts with development experiments on existing projects; this project is the focus for Days 4–5. The experiments below are possible project-specific directions, not a five-day schedule.

1. **Sensing:** Inspect ground-truth XYZ and velocity, raw RGB/depth frames, OpenCV detections and reconstructed world coordinates. Compare estimation error under noise or occlusion.
2. **Actuating:** Compare a mathematical controller and an RL policy on the same interception task.
3. **Techniques — imitation learning:** Train on demonstrations and compare against RL.
4. **Techniques — distillation:** Train a smaller student policy and compare its size, latency and success.
5. **Infra:** Compare CPU training with GPU-parallel simulation/training where available.

Complete each small experiment before proceeding: predict, implement, inspect intermediate outputs, vary one thing, record learnings, and review.

## Results

Not yet measured. Evaluate interception and return success (impact followed by reverse ball velocity), estimation error, training time and inference latency as appropriate.

## Learnings

To be recorded after the experiments. Do not treat planned components as implemented.
