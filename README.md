# Awesome Robot World Models and Actions

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robowma/).

A curated guide to robot world-model-action (WMA) and world-action model (WAM) research, with related predictive models, latent planning and learned simulation components.

**33 curated projects and resources.** The [19 December 2026 review](reviews/2026-12-19.md) adds nine projects and revisits Unitree. Earlier entries retain their [initial review](reviews/2026-12-17.md) and [research expansion](reviews/2026-12-17-round-2.md). See the [pinned sources](reviews/sources.json).

**World models** predict how a scene changes when given a camera movement or robot action. **World-action models** can also choose robot commands. Some releases do both. Start with [minWM](#interactive-video-world-models) for camera control, [DreamDojo](#robot-action-conditioned-simulation) for robot actions as input, and [Unitree’s UnifoLM-WMA-0](#joint-world-and-action-models) for prediction and control. General reactive language-conditioned policies are covered in RoboVLA.

**Contributions welcome:** [Suggest a resource or correction](CONTRIBUTING.md), open an issue, or submit a pull request. Small fixes are useful contributions.

## Contents

- [Joint world and action models](#joint-world-and-action-models)
- [Interactive video world models](#interactive-video-world-models)
- [Robot action-conditioned simulation](#robot-action-conditioned-simulation)
- [Latent dynamics and planning](#latent-dynamics-and-planning)
- [Future-feature-conditioned policies](#future-feature-conditioned-policies)
- [World generation and simulation components](#world-generation-and-simulation-components)
- [Resources with noncommercial terms](#resources-with-noncommercial-terms)
- [Observation rewriting for frozen policies](#observation-rewriting-for-frozen-policies)
- [Runtime modes and efficient world-action policies](#runtime-modes-and-efficient-world-action-policies)
- [Predictive representation supervision for policies](#predictive-representation-supervision-for-policies)
- [World-model-generated experience](#world-model-generated-experience)
- [Choosing a resource](#choosing-a-resource)
- [Related directories](#related-directories)
- [Review and licensing](#review-and-licensing)

## Joint world and action models

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Cosmos Policy](https://github.com/NVlabs/cosmos-policy) | Video-model policy producing robot actions, predicted observations/proprioception and a future-state value for optional planning. | Source, setup guide and model collection; base policy inference and best-of-N planning use different sampling and hardware budgets. [Apache-2.0 source](https://github.com/NVlabs/cosmos-policy/blob/18a2accadf4e7a3531e56754102af5a24d2316da/LICENSE). |
| [DreamZero](https://github.com/dreamzero0/dreamzero) | World-action model jointly predicting robot actions and future video from observations and instructions. | Code and checkpoint links; reviewed [DreamZero-DROID weights](https://huggingface.co/GEAR-Dreams/DreamZero-DROID) declare CC BY-NC 4.0, independently of the [Apache-2.0 code license](https://github.com/dreamzero0/dreamzero/blob/main/LICENSE). Check other releases individually. |
| [Genie Envisioner V1](https://github.com/AgibotTech/Genie-Envisioner-V1) | Video foundation platform with distinct GE-Base generation, GE-Act policy and GE-Sim action-conditioned simulation workflows. | Training and inference implementations with separately linked base, CALVIN policy and Cosmos-based simulator weights; README assigns mixed Apache-2.0 and CC BY-NC-SA 4.0 code terms, while base weights inherit LTX terms. [Source terms](https://github.com/AgibotTech/Genie-Envisioner-V1); a root license file was not confirmed. |
| [LingBot-VA](https://github.com/Robbyant/lingbot-va) | Autoregressive video/action framework using causal world modeling for robot control. | Base and post-trained checkpoints; match shared-backbone attention mode, history and task-specific inference interface. [Apache-2.0 code](https://github.com/Robbyant/lingbot-va/blob/7c6ffa9bfc4b83582cafc860fab4c82cc7deeeeb/LICENSE.txt). |
| [Motus](https://github.com/thu-ml/Motus) | Combines language and vision, video generation and action experts for forward prediction, inverse dynamics and joint video and action prediction. | [Paper](https://arxiv.org/abs/2512.13030). Training code and staged checkpoints. [Apache-2.0 source](https://github.com/thu-ml/Motus/blob/88f6fe30c62af033874b0a2e48ad1cbdaf12cfdf/LICENSE) and RoboTwin 2.0 card metadata. Wan and Qwen assets have separate terms. |
| [RepWAM](https://github.com/wdrink/RepWAM) | Learns visual tokens and latent actions together, then adapts their joint prediction to robot manipulation. | [Paper](https://arxiv.org/abs/2606.13674). Pretraining and RoboTwin 2.0 checkpoints at two sizes. [Apache-2.0 source](https://github.com/wdrink/RepWAM/blob/937fa3d10506aca864f6457bf7057cc3d96d1b58/LICENSE.txt). No model card or license file found in the inspected 1.3B evaluation release. |
| [RynnVLA-002 / former WorldVLA](https://github.com/alibaba-damo-academy/RynnVLA-002) | Unified action and world modeling with separate visual-action and future-image evaluation paths. | The former WorldVLA repository now documents RynnVLA-002. README/model card declare Apache-2.0, but a root license file was not confirmed. [Upstream terms](https://github.com/alibaba-damo-academy/RynnVLA-002); root license not confirmed. |
| [Unified Diffusion VLA](https://github.com/OpenHelix-Team/Unified-Diffusion-VLA) | Discrete diffusion model jointly denoising future-image and action tokens under configurable attention and masking. | Training/evaluation code and a CALVIN checkpoint; Emu3 visual/tokenizer and world-model initialization assets are separate requirements. [MIT source](https://github.com/OpenHelix-Team/Unified-Diffusion-VLA/blob/97756ccac92a99513d56000fbfe9d82b8ff1141c/LICENSE). |
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | Unitree’s decision mode predicts robot actions. Its interactive loop feeds those actions into a simulator that predicts video and robot state. | Base and Dual checkpoints. [CC BY-NC-SA 4.0 repository](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/LICENSE). The [Dual card](https://huggingface.co/unitreerobotics/UnifoLM-WMA-0-Dual/blob/88e73c19d72bead94da3d7fc2433ade6d468167c/README.md) says Apache-2.0 in metadata and CC BY-NC-SA 4.0 in its text. Terms unresolved. |
| [UniWAM](https://github.com/UniWAM/UniWAM) | Mixture-of-Transformers model connecting reasoning, future visual prediction and action generation. | Base/post-training checkpoint links; Wan and Qwen backbones plus task-specific data retain separate dependencies and terms. [Apache-2.0 code](https://github.com/UniWAM/UniWAM/blob/7f378850b3e39151c4554475351751bfa7f25511/LICENSE). |

## Interactive video world models

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay) | Generates streaming video along a camera path and retrieves earlier views to preserve scene geometry. | [Paper](https://arxiv.org/abs/2512.14614). Training code and multiple checkpoint variants. [Tencent community terms](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/License.txt) include geographic restrictions. The documented vision encoder requires access. |
| [LingBot-World 2.0](https://github.com/Robbyant/lingbot-world-v2) | Conditions a stream of generated scenes on user actions and text events, including character interactions. | [Paper](https://arxiv.org/abs/2607.07534). Chunked inference and multiple model sizes. [CC BY-NC-SA 4.0](https://github.com/Robbyant/lingbot-world-v2/blob/1895d300d8ac936401689b26389f51cbd36530eb/LICENSE.txt) also appears on the selected 1.3B fast card. |
| [minWM](https://github.com/shengshu-ai/minWM) | Turns video diffusion backbones into streaming generators that follow a camera trajectory. | [Paper](https://arxiv.org/abs/2605.30263). Wan and Hunyuan training recipes, inference and stage checkpoints. [Apache-2.0](https://github.com/shengshu-ai/minWM/blob/2a54f4da5ffc9676c02bb61aa1a2cb22a52a84ff/LICENSE), separate Hunyuan terms and [MIT card metadata](https://huggingface.co/MIN-Lab/minWM/blob/02cf0a0c8692119ae81bbd75e91e5dd93e5617f7/README.md). |

## Robot action-conditioned simulation

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Ctrl-World](https://github.com/Robert-gyj/Ctrl-World) | Robot action-conditioned video world model supporting recorded-action replay, interactive control and policy-in-the-loop evaluation. | DROID-trained checkpoint, example observations, training and rollout scripts; requires separate video backbone and selected policy assets. [MIT source; selected Ctrl-World card MIT](https://github.com/Robert-gyj/Ctrl-World/blob/99fb20683fd79dfa6d0c6feb9d49c6c55eecd50d/LICENSE.txt). |
| [DreamDojo](https://github.com/NVIDIA/DreamDojo) | Predicts robot video from supplied actions after learning motion from human video and adapting to a target robot. | [Paper](https://arxiv.org/abs/2602.06949). Training and distillation code, 2B and 14B checkpoints. [Apache-2.0 code](https://github.com/NVIDIA/DreamDojo/blob/02f119b759d5c7f84a399fdeea3c6e82e7ed6cff/LICENSE) and [NVIDIA Open Model License card](https://huggingface.co/nvidia/DreamDojo/blob/89d029e10816d2995d700cb8ba06f171e0504203/README.md). |
| [GE-Sim V2](https://github.com/AgibotTech/GE-Sim-V2) | Action-conditioned multi-view video simulator with a policy-in-the-loop environment and robot-specific released checkpoints. | G01/OmniPicker closed-loop demo and separate G02/YAM WorldOracle profiles; mixed Apache-2.0 and CC BY-NC-SA 4.0 notices, with additional policy/backbone conditions. [Apache-2.0 root; README and checkpoint component terms apply](https://github.com/AgibotTech/GE-Sim-V2/blob/508c60f1a737a54ad2aaa974e63489c7f0c1b1a2/LICENSE). |
| [RynnWorld-Teleop](https://github.com/alibaba-damo-academy/RynnWorld-Teleop) | Uses a reference image and hand-pose controls to synthesize first-person robot video for digital teleoperation. | [Paper](https://arxiv.org/abs/2607.06558). Wan2.2-based training and streaming recipes with separate supervised and causal checkpoints. [Apache-2.0 code](https://github.com/alibaba-damo-academy/RynnWorld-Teleop/blob/e0f4780fac1f2242444ee3f14faf1b75a0d272fa/LICENSE) and matching causal card metadata. |

## Latent dynamics and planning

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DINO-WM](https://github.com/gaoyuezhou/dino_wm) | Learns action-conditioned visual-feature dynamics and optimizes action sequences toward image goals. | Training/planning code and data links; goal-image planning is distinct from language-conditioned action generation. [MIT code](https://github.com/gaoyuezhou/dino_wm/blob/0a9492fa12044b852ae9e001cc74604b79c8bb0c/LICENSE). |
| [DreamerV3](https://github.com/danijar/dreamerv3) | World-model reinforcement learning that learns a policy using imagined latent trajectories. | Training implementation; an environment-specific agent must be trained. It is not a pretrained language-conditioned robot policy. [MIT code](https://github.com/danijar/dreamerv3/blob/e01491fad6434b2245a3b8ca201dd7faedcc458c/LICENSE). |
| [JEPA-WMs](https://github.com/facebookresearch/jepa-wms) | Action-conditioned joint-embedding world models for physical planning with environment-specific pretrained predictors and baselines. | Source, dataset/model links and planning evaluation tools; root project and reviewed checkpoint card use noncommercial terms. [CC BY-NC 4.0](https://github.com/facebookresearch/jepa-wms/blob/13cf1d9c7e476f53c17714d2e0f1dc239a883ce0/LICENSE). |
| [TD-MPC2](https://github.com/nicklashansen/tdmpc2) | Latent-dynamics learning with model-predictive control for continuous actions. | Training/evaluation code and model index; checkpoint task domains, state inputs and action spaces must match. [MIT code](https://github.com/nicklashansen/tdmpc2/blob/332f19e4aba4bffe2dc736f45ea7f7bdc585903a/LICENSE). |
| [V-JEPA 2](https://github.com/facebookresearch/vjepa2) | Predictive video representations with an action-conditioned model for robot planning. | Checkpoint links and V-JEPA 2-AC documentation; distinguish the video encoder from the action-conditioned planning setup. Inspect model-specific terms. [MIT code](https://github.com/facebookresearch/vjepa2/blob/204698b45b3712590f06245fbfba32d3be539812/LICENSE). |

## Future-feature-conditioned policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [DiT4DiT](https://github.com/Mondo-Robotics/DiT4DiT) | Uses intermediate features from a video diffusion transformer to condition a second transformer that predicts robot actions. | [Paper](https://arxiv.org/abs/2603.10448). LIBERO and RoboCasa-GR1 checkpoints require a Cosmos backbone. [MIT source](https://github.com/Mondo-Robotics/DiT4DiT/blob/25f75d84d8a3300d11f7c15f9db88f41de7d8398/LICENSE) and [Apache-2.0 checkpoint metadata](https://huggingface.co/mondo-robotics/dit4dit-model/blob/46237aebd3df427fcfb6a8ddc5ba5a3ab7b04a44/README.md). |
| [GAWM](https://github.com/gaoxiang12/ga-wm) | Task-conditioned future visual-feature prediction feeding an action-chunk decoder. | LIBERO and RoboTwin checkpoint links; the documented predictor is task-conditioned, so it is not a candidate-action dynamics simulator. [MIT code](https://github.com/gaoxiang12/ga-wm/blob/662e6d5c81194248156d139089716f3addcbc7ca/LICENSE). |
| [HiF-VLA](https://github.com/OpenHelix-Team/HiF-VLA) | Motion-representation policy combining hindsight dynamics and foresight reasoning with robot action generation. | Task-specific LIBERO/CALVIN checkpoints and trajectory-ID training data; benchmark policies are independently trained artifacts. [MIT source](https://github.com/OpenHelix-Team/HiF-VLA/blob/a76afc997b1924de619f6d3b288adeeb6c55dade/LICENSE). |

## World generation and simulation components

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [NVIDIA Cosmos](https://github.com/NVIDIA/Cosmos) | World foundation models for physical-world generation, reasoning and simulation workflows. | Model collections and examples; capabilities and action interfaces depend on the chosen model. Review third-party dependencies and access requirements. [OpenMDW-1.1](https://github.com/NVIDIA/Cosmos/blob/007eeb0961ae613ab2e1c9736bcada22cf86c94f/LICENSE). |
| [RoboDreamer](https://github.com/rainbow979/robodreamer) | Compositional world-model training implementation for language-conditioned robot video imagination. | Training entry point, configuration and example data with Open X-Embodiment data links; no ready-to-run trained policy checkpoint or root license was confirmed. [Source terms](https://github.com/rainbow979/robodreamer); a root license file was not confirmed. |

## Resources with noncommercial terms

Check the specific release before reuse. [Unitree’s Dual checkpoint](https://huggingface.co/unitreerobotics/UnifoLM-WMA-0-Dual) has conflicting notices. LingBot-World 2.0, SmolWAM weights, DreamZero-DROID and JEPA-WMs also carry noncommercial terms. See the conditions beside each project.

## Observation rewriting for frozen policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [World-as-Prompt](https://github.com/EmbodiedCity/WAP.code) | Generates robot camera observations from appearance references, current simulator depth and a scene prompt for a frozen downstream policy. | Single-frame inference for a specific 38B RoboTwin checkpoint; separate IBQ vision tokenizer, multi-GPU memory budget and original policy are required. [Source terms](https://github.com/EmbodiedCity/WAP.code); a root license file was not confirmed. |

## Runtime modes and efficient world-action policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [Faster Action Models / CAE](https://github.com/AMD-AGI/faster-action-models) | World-action inference optimizations and compact action experts for FastWAM and DiT4DiT workflows. | A CAE-FastWAM checkpoint is released; the reviewed model zoo marks CAE-DiT4DiT weights unreleased. Vendored baselines have separate notices. [Apache-2.0 AMD code; component notices apply](https://github.com/AMD-AGI/faster-action-models/blob/a5fa73101988870e51f04fe1e7be5da56dda3841/LICENSE). |
| [FastWAM](https://github.com/yuantianyuan01/FastWAM) | World-action policy implementation with optional future imagination and action-only inference modes. | LIBERO/RoboTwin code, checkpoint/statistics links and LeRobot v3 data support; runtime imagination and compile flags affect cost and behavior. [MIT source](https://github.com/yuantianyuan01/FastWAM/blob/7faa71108368fbb3b6885649f112af607427a2d4/LICENSE). |
| [SmolWAM](https://github.com/iitimii/SmolWAM) | Predicts 16 LIBERO actions and future features for two cameras from current images, robot state and language. | [Paper](https://github.com/iitimii/SmolWAM/blob/dde1e5bfe35c439499343c6d70e9cd32c96d0b36/paper/smolwam.pdf). Workshop paper, inference and evaluation code. [Apache-2.0 code](https://github.com/iitimii/SmolWAM/blob/dde1e5bfe35c439499343c6d70e9cd32c96d0b36/LICENSE), [NVIDIA One-Way Noncommercial weights](https://huggingface.co/timiiowolabi/SmolWAM/blob/c269c6e3a9c113b2b04187daf977c09486e2eadc/README.md) and a separate Wan VAE. |

## Predictive representation supervision for policies

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [frappe](https://github.com/OpenHelix-Team/frappe) | Generalist robot policy training augmented by multiple future visual-representation alignment objectives. | RoboTwin training/evaluation code and checkpoint collection links; numerous frozen visual/text/backbone assets are downloaded separately. [Source terms](https://github.com/OpenHelix-Team/frappe); a root license file was not confirmed. |

## World-model-generated experience

| Project · official source | What it provides | Available artifacts and conditions |
|---|---|---|
| [GR00T-Dreams](https://github.com/NVIDIA/GR00T-Dreams) | Workflow for adapting video world models, generating synthetic robot videos and extracting action labels with inverse dynamics. | Reference architecture, video-model adaptation instructions and LeRobot conversion code; pretrained world/IDM assets are separate. [Apache-2.0 workflow source](https://github.com/NVIDIA/GR00T-Dreams/blob/ec3881d44545016871997f8e17dd15f1d792e91d/LICENSE). |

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
