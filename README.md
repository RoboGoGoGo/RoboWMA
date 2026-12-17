# Awesome Robot World Models and Actions

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robowma/).

A curated guide to robot world-model-action (WMA) and world-action model (WAM) research, with related predictive models, latent planning and learned simulation components.

**12 curated projects and resources.** Source review: **2026-12-17**. Read the [project reviews and findings](reviews/2026-12-17.md), with [exact source revisions](reviews/sources.json). See the [research expansion](reviews/2026-12-17-round-2.md) for additional project reviews.

Categories distinguish models that jointly produce actions and predicted futures, models used by a planner, and video/representation components. A video generator alone is not a robot controller. WMA and WAM are publisher terminology; entry descriptions state the actual action interface. General reactive language-conditioned policies are covered in RoboVLA.

**Contributions welcome:** [Suggest a resource or correction](CONTRIBUTING.md), open an issue, or submit a pull request. Small fixes are useful contributions.

## Contents

- [Joint world and action models](#joint-world-and-action-models)
- [Latent dynamics and planning](#latent-dynamics-and-planning)
- [Future-feature-conditioned policies](#future-feature-conditioned-policies)
- [World generation and simulation components](#world-generation-and-simulation-components)
- [Resources with noncommercial terms](#resources-with-noncommercial-terms)
- [Observation rewriting for frozen policies](#observation-rewriting-for-frozen-policies)
- [Choosing a resource](#choosing-a-resource)
- [Related directories](#related-directories)
- [Review and licensing](#review-and-licensing)

## Joint world and action models

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DreamZero](https://github.com/dreamzero0/dreamzero) | World-action model jointly predicting robot actions and future video from observations and instructions. | Code and checkpoint links; reviewed [DreamZero-DROID weights](https://huggingface.co/GEAR-Dreams/DreamZero-DROID) declare CC BY-NC 4.0, independently of the [Apache-2.0 code license](https://github.com/dreamzero0/dreamzero/blob/main/LICENSE). Check other releases individually. |
| [LingBot-VA](https://github.com/Robbyant/lingbot-va) | Autoregressive video/action framework using causal world modeling for robot control. | Base and post-trained checkpoints; match shared-backbone attention mode, history and task-specific inference interface. [Apache-2.0 code](https://github.com/Robbyant/lingbot-va/blob/7c6ffa9bfc4b83582cafc860fab4c82cc7deeeeb/LICENSE.txt). |
| [RynnVLA-002 / former WorldVLA](https://github.com/alibaba-damo-academy/RynnVLA-002) | Unified action and world modeling with separate visual-action and future-image evaluation paths. | The former WorldVLA repository now documents RynnVLA-002. README/model card declare Apache-2.0, but a root license file was not confirmed. [Upstream terms](https://github.com/alibaba-damo-academy/RynnVLA-002); root license not confirmed. |
| [UniWAM](https://github.com/UniWAM/UniWAM) | Mixture-of-Transformers model connecting reasoning, future visual prediction and action generation. | Base/post-training checkpoint links; Wan and Qwen backbones plus task-specific data retain separate dependencies and terms. [Apache-2.0 code](https://github.com/UniWAM/UniWAM/blob/7f378850b3e39151c4554475351751bfa7f25511/LICENSE). |

## Latent dynamics and planning

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DINO-WM](https://github.com/gaoyuezhou/dino_wm) | Learns action-conditioned visual-feature dynamics and optimizes action sequences toward image goals. | Training/planning code and data links; goal-image planning is distinct from language-conditioned action generation. [MIT code](https://github.com/gaoyuezhou/dino_wm/blob/0a9492fa12044b852ae9e001cc74604b79c8bb0c/LICENSE). |
| [DreamerV3](https://github.com/danijar/dreamerv3) | World-model reinforcement learning that learns a policy using imagined latent trajectories. | Training implementation; an environment-specific agent must be trained. It is not a pretrained language-conditioned robot policy. [MIT code](https://github.com/danijar/dreamerv3/blob/e01491fad6434b2245a3b8ca201dd7faedcc458c/LICENSE). |
| [TD-MPC2](https://github.com/nicklashansen/tdmpc2) | Latent-dynamics learning with model-predictive control for continuous actions. | Training/evaluation code and model index; checkpoint task domains, state inputs and action spaces must match. [MIT code](https://github.com/nicklashansen/tdmpc2/blob/332f19e4aba4bffe2dc736f45ea7f7bdc585903a/LICENSE). |
| [V-JEPA 2](https://github.com/facebookresearch/vjepa2) | Predictive video representations with an action-conditioned model for robot planning. | Checkpoint links and V-JEPA 2-AC documentation; distinguish the video encoder from the action-conditioned planning setup. Inspect model-specific terms. [MIT code](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/LICENSE). |

## Future-feature-conditioned policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [GAWM](https://github.com/gaoxiang12/ga-wm) | Task-conditioned future visual-feature prediction feeding an action-chunk decoder. | LIBERO and RoboTwin checkpoint links; the documented predictor is task-conditioned, so it is not a candidate-action dynamics simulator. [MIT code](https://github.com/gaoxiang12/ga-wm/blob/662e6d5c81194248156d139089716f3addcbc7ca/LICENSE). |

## World generation and simulation components

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [NVIDIA Cosmos](https://github.com/NVIDIA/Cosmos) | World foundation models for physical-world generation, reasoning and simulation workflows. | Model collections and examples; capabilities and action interfaces depend on the chosen model. Review third-party dependencies and access requirements. [OpenMDW-1.1](https://github.com/NVIDIA/Cosmos/blob/007eeb0961ae613ab2e1c9736bcada22cf86c94f/LICENSE). |

## Resources with noncommercial terms

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | World-model-action framework for learned simulation and action-head policy enhancement. | Training/inference code and model links; the root license is noncommercial and share-alike. Inspect weights/data terms separately. [CC BY-NC-SA 4.0](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/LICENSE). |

## Observation rewriting for frozen policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [World-as-Prompt](https://github.com/EmbodiedCity/WAP.code) | Generates robot camera observations from appearance references, current simulator depth and a scene prompt for a frozen downstream policy. | Single-frame inference for a specific 38B RoboTwin checkpoint; separate IBQ vision tokenizer, multi-GPU memory budget and original policy are required. [Source terms](https://github.com/EmbodiedCity/WAP.code); a root license file was not confirmed. |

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
