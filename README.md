# Awesome Robot World Models and Actions

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robowma/).

A curated guide to robot world-model-action (WMA) and world-action model (WAM) research, with related predictive models, latent planning and learned simulation components.

**6 curated projects and resources.** Initial source review: **2026-12-17**.

Categories distinguish models that jointly produce actions and predicted futures, models used by a planner, and video/representation components. A video generator alone is not a robot controller. WMA and WAM are publisher terminology; entry descriptions state the actual action interface. General reactive language-conditioned policies are covered in RoboVLA.

**Contributions welcome:** [Suggest a resource or correction](CONTRIBUTING.md), open an issue, or submit a pull request. Small fixes are useful contributions.

## Contents

- [Joint world and action models](#joint-world-and-action-models)
- [Latent dynamics and planning](#latent-dynamics-and-planning)
- [World generation and simulation components](#world-generation-and-simulation-components)
- [Resources with noncommercial terms](#resources-with-noncommercial-terms)
- [Choosing a resource](#choosing-a-resource)
- [Related directories](#related-directories)
- [Review and licensing](#review-and-licensing)

## Joint world and action models

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DreamZero](https://github.com/dreamzero0/dreamzero) | World-action model jointly predicting robot actions and future video from observations and instructions. | Training/post-training code and DROID/AgiBot checkpoint links; inspect checkpoint and downloaded asset terms and the documented robot bindings. [Apache-2.0 code](https://github.com/dreamzero0/dreamzero/blob/main/LICENSE). |

## Latent dynamics and planning

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DreamerV3](https://github.com/danijar/dreamerv3) | World-model reinforcement learning that learns a policy using imagined latent trajectories. | Training implementation; an environment-specific agent must be trained. It is not a pretrained language-conditioned robot policy. [MIT code](https://github.com/danijar/dreamerv3/blob/main/LICENSE). |
| [TD-MPC2](https://github.com/nicklashansen/tdmpc2) | Latent-dynamics learning with model-predictive control for continuous actions. | Training/evaluation code and model index; checkpoint task domains, state inputs and action spaces must match. [MIT code](https://github.com/nicklashansen/tdmpc2/blob/main/LICENSE). |
| [V-JEPA 2](https://github.com/facebookresearch/vjepa2) | Predictive video representations with an action-conditioned model for robot planning. | Checkpoint links and V-JEPA 2-AC documentation; distinguish the video encoder from the action-conditioned planning setup. Inspect model-specific terms. [MIT code](https://github.com/facebookresearch/vjepa2/blob/main/LICENSE). |

## World generation and simulation components

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [NVIDIA Cosmos](https://github.com/NVIDIA/Cosmos) | World foundation models for physical-world generation, reasoning and simulation workflows. | Model collections and examples; capabilities and action interfaces depend on the chosen model. Review third-party dependencies and access requirements. [OpenMDW-1.1](https://github.com/NVIDIA/Cosmos/blob/main/LICENSE). |

## Resources with noncommercial terms

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | World-model-action framework for learned simulation and action-head policy enhancement. | Training/inference code and model links; the root license is noncommercial and share-alike. Inspect weights/data terms separately. [CC BY-NC-SA 4.0](https://github.com/unitreerobotics/unifolm-world-model-action/blob/main/LICENSE). |

## Choosing a resource

1. Identify whether the release predicts pixels, latent states, rewards or executable actions. Follow the documented action head or planner instead of inferring control from generated video.
2. Match embodiment, action conditioning, observation history, planning horizon, uncertainty handling and inference compute to the task.
3. Keep prediction quality, model-based task success and real-robot transfer as separate measurements. Retain model/data revisions, failed rollouts and release-specific terms.

## Related directories

[RoboModels](https://github.com/RoboGoGoGo/RoboModels) is the broad model index.
[RoboVLA](https://github.com/RoboGoGoGo/RoboVLA), [RoboWMA](https://github.com/RoboGoGoGo/RoboWMA), [RoboHands](https://github.com/RoboGoGoGo/RoboHands), [RoboSim2Real](https://github.com/RoboGoGoGo/RoboSim2Real), [RoboSensors](https://github.com/RoboGoGoGo/RoboSensors) and [RoboDeploy](https://github.com/RoboGoGoGo/RoboDeploy) provide focused catalogs.
See [RoboData](https://github.com/RoboGoGoGo/RoboData) for datasets, [RoboBench](https://github.com/RoboGoGoGo/RoboBench) for evaluation suites, [RoboSim](https://github.com/RoboGoGoGo/RoboSim) for simulators, [RoboHardware](https://github.com/RoboGoGoGo/RoboHardware) for complete robot platforms, [RoboTeleop](https://github.com/RoboGoGoGo/RoboTeleop) for collection systems and [RoboTools](https://github.com/RoboGoGoGo/RoboTools) for general software.

## Review and licensing

Review dates record inspection of official project documentation and available license notices. Inclusion does not establish that we have installed, reproduced, benchmarked or integrated a project. Publisher-reported results retain their original evaluation conditions. No ranking or universal robot compatibility is implied.

Code, pretrained weights, datasets, hardware designs and dependencies may have different terms. A linked code license does not license every artifact. Publicly readable files with no stated license are not treated as permission to reuse them; contributions should label unresolved terms explicitly.

Original directory text is licensed under [CC BY 4.0](LICENSE). Original validation code is licensed under [Apache 2.0](LICENSE-APACHE). Listed resources retain their own licenses. See [LICENSING.md](LICENSING.md). Attribute RoboGoGoGo and contributors, link the source and license, and identify modifications when reusing directory text.

To contribute, follow [CONTRIBUTING.md](CONTRIBUTING.md). Validate locally with `python3 scripts/check.py` and `git diff --check`.
