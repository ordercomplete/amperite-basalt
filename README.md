<div align="center">

# Amperite

**High-throughput MoE inference for NVIDIA Ampere (`sm_86`) — forked from [Basalt](https://github.com/jesdga95/basalt).**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE_COMPLETE_FULL.md)
![CUDA 13](https://img.shields.io/badge/CUDA-13-76b900?style=flat-square&logo=nvidia&logoColor=white)
![Ampere sm_86](https://img.shields.io/badge/Arch-Ampere%20sm__86-76b900?style=flat-square)
![Platforms](https://img.shields.io/badge/OS-Linux%20%7C%20Windows%20x64-475569?style=flat-square)

[Quick start](#quick-start) · [Models](#models) · [Benchmarks](#benchmarks) · [Overlay & Sync](#overlay--upstream-sync) · [Docs](#documentation)

<br>

<img src="docs/img/frontend.gif" alt="Amperite web UI streaming a reply" width="760">

<br>

</div>

---

> [!NOTE]
> **Active development.** Targets NVIDIA Ampere `sm_86` exclusively (RTX 3060–3090 Ti, RTX A2000–A6000; other cards are refused). See [Ampere precision & validation](docs/precision/ampere.md) for current parity status.

### Why Amperite? / Чому Amperite?

**EN:** Basalt-Ampere delivers **+45% decode speed** vs llama.cpp (220 t/s vs 151.5 t/s) and **+115% reasoning speed** (369 t/s vs 171 t/s) on Qwen4-35B-A3B with DFlash 2 drafter. Native Ampere support (RTX 3060–3090 Ti) without Blackwell-only workarounds. Latest Basalt features merged (0.6.2, 0.7.1, 0.7.3). Massive MoE models on 24 GB VRAM with expert tiering.

**UA:** Amperite дає **+45% швидкодії decode** проти llama.cpp (220 т/с проти 151.5 т/с) та **+115% швидкості reasoning** (369 т/с проти 171 т/с) на Qwen4-35B-A3B з DFlash 2 drafter. Нативна підтримка Ampere (RTX 3060–3090 Ti) без обхідних шляхів для Blackwell. Оновлення з розробки Basalt (0.6.2, 0.7.1, 0.7.3). Масивні MoE моделі на 24 GB VRAM з expert tiering.

---

- **🚀 RTX 3090 Power** — **+45% decode** vs llama.cpp, **+115% reasoning** on Qwen4-35B-A3B with DFlash 2 drafter.
- **🎯 Native Ampere Support** — Unlike upstream Basalt (Blackwell-only), runs natively on **RTX 3060–3090 Ti** with optimized sm_86 kernels. No peer-mode workarounds.
- **⚡ Latest Basalt Features** — Merged upstream Basalt 0.6.2, 0.7.1, 0.7.3 with full Ampere adaptation. DFlash 2, DFly2, DSpark drafters working on sm_86.
- **💾 Massive MoE on 24 GB** — Hot experts in VRAM; cold experts stream from page-locked RAM or peer GPU. 100% VRAM utilization for IQ3_XXS quant.
- **🔧 Thin Overlay Architecture** — Ampere twins in [`amperite/`](amperite/README.md) for clean upstream merges.
- **🌐 Drop-in `.basalt` Compatible** — Reads upstream Basalt packs unchanged, serves **OpenAI** + **Anthropic** APIs with built-in web UI.

### Benchmarks on RTX 3090 (24 GB) / Бенчмарки на RTX 3090

#### Qwen4-35B-A3B (Single GPU, GPU1 — free, no monitors)

| Test | Prompt Tokens | Prefill (t/s) | Decode (t/s) | Notes |
|:---|---:|---:|---:|:---|
| Short | 30 | 61.6 | 102.7 | baseline |
| Medium | 46 | 38.8 | 168.7 | |
| Long prompt | 97 | 44.3 | 228.5 | |
| Very long | 113 | 25.9 | 229.4 | |
| ~700 tok | 2523 | 5322 | — | prefill measurement |
| ~1400 tok | 5023 | 6818 | — | prefill measurement |
| ~2800 tok | 10023 | 7039 | — | prefill measurement |
| ~5600 tok | 20023 | 7456 | — | prefill measurement |
| ~8400 tok | 30023 | **7674** | — | **peak prefill** |

**Peak decode: 229.4 t/s** | **Peak prefill: 7674 t/s** (30K token prompts)

<sub>GPU1 — вільна карта без моніторів, найвища швидкість серед усіх трьох RTX 3090. Заміри: 2026-12-16, Basalt Qwen4-35B-A3B NVFP4.</sub>

#### Qwen4-35B-A3B — External comparison (llama.cpp vs Amperite)

| Model | Quant | Engine | Decode Avg | Think Decode | Prefill | VRAM |
|:---|:---|:---|---:|---:|---:|---:|
| Qwen4-35B-A3B | UD-IQ3_XXS | llama.cpp (MTP n2) | 151.5 t/s | 171.3 t/s | 4,609 t/s | 20.4 GB |
| Qwen4-35B-A3B | UD-IQ3_XXS | **Amperite (DFlash 2)** | **220.0 t/s (+45%)** | **369.1 t/s (2.15×)** | **5,726 t/s (+31%)** | **21.9 GB** |
| Qwen4-35B-A3B | UD-Q3_K_XL | llama.cpp (MTP n2) | 153.8 t/s | 189.0 t/s | 4,709 t/s | 22.4 GB |
| Qwen4-35B-A3B | UD-Q3_K_XL | **Amperite (DFlash 2)** | **162.3 t/s (+6%)** | **253.8 t/s (+34%)** | **5,547 t/s (+57%)** | **23.6 GB + 0.9 GB RAM** |

#### Hy4-flash (Multi-GPU)

| Model | Config | GPUs | Short | Medium | Long | Completion | Temp Avg | Peak Decode | Peak Prefill | Power | Efficiency |
|:---|:---|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hy4-flash NVFP4 | 2-GPU peer | 2 | 29.4 t/s | 32.4 t/s | 23.8 t/s | 44.7 t/s | 50.2 t/s | — | — | ~400 W | — |
| Hy4-flash NVFP4 | 3-GPU peer | 3 | 48.4 t/s | 54.7 t/s | 36.1 t/s | 66.4 t/s | 69.7 t/s | **130 t/s** | **1200-1300 t/s** | 604 W | 0.094 tok/s/W |
| **Приріст 3-GPU** | | | **+64.6%** | **+68.8%** | **+51.7%** | **+48.5%** | **+38.8%** | | | | |

<sub>**Decode** = генерація токенів, **Prefill** = обробка вхідного запиту. Peak values з реальних тестів на 3× RTX 3090.</sub>

<sub>DeepSeek-V4.1-Flash on 2× RTX 3090: 62 t/s decode, 2000 t/s prefill. Sources: [llamaperf.com](https://llamaperf.com/gpu/rtx-3090), [Reddit r/LocalLLM](https://www.reddit.com/r/LocalLLM/comments/1yildj1/), internal benchmarks 2026-12-14.</sub>

---

### About the Developer / Про розробника

**EN:** This project is developed in Ukraine by an independent developer passionate about making large language models accessible on consumer hardware. The focus is on optimizing inference for NVIDIA Ampere GPUs (RTX 30 series), bringing Blackwell-level performance to older generation cards.

**UA:** Цей проект розроблений в Україні незалежним розробником, який прагне зробити великі мовні моделі доступними на звичайному обладнанні. Основна увага — оптимізація inference для GPU NVIDIA Ampere (серія RTX 30), щоб принести продуктивність рівня Blackwell на карти попереднього покоління.

---

## Quick start

**Requirements:** RTX 30/A-series (`sm_86`) · CUDA 13 · CMake 3.25+ · Ninja · GCC 13+ (Linux) or VS 2022 (Windows) · Python 3.12+ · AVX2 CPU (AVX-512 used when available).

```sh
git clone https://github.com/ordercomplete/amperite-basalt && cd amperite-basalt
cmake --preset amperite                 # sm_86, Release, Ninja -> build/
cmake --build --preset amperite         # bin/basalt, basalt-bench, basalt-vision
pip install -r requirements.txt
hf download jesdga/Qwen3.8-Flash-Next-Basalt Qwen3.8-FN-NVFP4-DQ6_K.basalt --local-dir models
```

Create `basalt_config.json` and launch:

```json
{
  "version": 2,
  "models": [{ "model": "models/Qwen3.8-FN-NVFP4-DQ6_K.basalt", "gpu": "0", "kv": "int8" }],
  "engine": { "expert-cache": "auto", "resident-experts": true },
  "server": { "port": 8080 }
}
```

```sh
bin/basalt serve --config basalt_config.json
```

<sub>Windows: run the two `cmake` commands from an x64 VS 2022 prompt (<a href="docs/platforms.md#building-on-windows">guide</a>). Build a subset of models with <code>-DBASALT_MODELS="qwen4exp;inkling2"</code> (<a href="docs/building.md#building-only-some-models">details</a>). Multi-GPU peer experts: <code>"gpu": "0,1", "gpu-mode": "peer"</code> (<a href="docs/configuration/gpus.md">GPUs</a>).</sub>

---

## Models

| Model | Target | Drafter | Pack | Docs |
| :--- | :--- | :--- | :--- | :--- |
| **Qwen4-35B-A3B** | `qwen4exp` | DFlash 2, MTP | Local convert ([pack](docs/models/qwen4-35b-a3b.md#pack)) · NVFP4 / EXL3 / MS | [Guide](docs/models/qwen4-35b-a3b.md) |
| **Qwen3.8-Flash-Next** | `qwen4exp` | MTP | [Hugging Face](https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt) | [Guide](docs/models/qwen38-flash-next.md) |
| **Hy4-flash** | `hy4flash`, `hy4` | DFly2 | [Hugging Face](https://huggingface.co/jesdga/Hy4-flash-Basalt) | [Guide](docs/models/hy4-flash.md) |
| **Inkling 2 Mini** | `inkling2` | DSpark | [Hugging Face](https://huggingface.co/jesdga/Inkling-2-Mini-Basalt) | [Guide](docs/models/inkling2.md) |
| **ERNIE-5.5-Flash** | `ernie55` | DSpark | [Hugging Face](https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt) | [Guide](docs/models/ernie55.md) |
| **GLM-5.3-Flash** | `glm5next` | next-n | From GGUF ([pack](docs/models/glm-5-3-flash.md#pack)) | [Guide](docs/models/glm-5-3-flash.md) |
| **GigaChat4-37B-A4B** | `gigachat4` | MTP | Converter in tree *(WIP)* | [Status](docs/models/gigachat4.md) |

<sub>ERNIE-5.5-Flash and GLM-5.3-Flash build for `sm_86` but are not yet benchmarked on Ampere. Full matrix: <a href="docs/models/index.md">docs/models</a>.</sub>

---

## Benchmarks

Single **RTX 3090 (24 GB)**, `basalt-bench`, `expert-cache: auto`, remaining experts in page-locked RAM:

| Model & Pack | Power | Prefill 16k | Conv | Struct | Prose |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Qwen4-35B-A3B** NVFP4, MTP, `int8` KV | 350 W | 4,593 t/s | 206 tok/s | 272 tok/s | 205 tok/s |
| **Inkling 2 Mini** NVFP4-MX8, DSpark | 350 W | 4,282 t/s | 135 tok/s | 289 tok/s | 115 tok/s |
| **Qwen3.8-Flash-Next** UD-IQ3_XXS, MTP, `int8` KV | 350 W | 1,178 t/s | 54 tok/s | 148 tok/s | 87 tok/s |
| **Hy4-flash** AD-IQ2_S-IQ2_XXS, DFly2 | 304 W | 1,377 t/s | 50 tok/s | 81 tok/s | 46 tok/s |

<sub>Note: Numbers in Basalt's model/precision pages outside <code>ampere.md</code> and <code>qwen4-35b-a3b.md</code> are upstream Blackwell runs.</sub>

---

## Overlay & Upstream Sync

Amperite keeps upstream Basalt files untouched wherever possible. All `sm_86` kernel twins, extra formats (**EXL3**, **MS trellis**, **LoopCD**, **Hy4 GGUF engine**), and tests live under [`amperite/`](amperite/README.md).

<details>
<summary><strong>How the <code>amperite/</code> overlay works</strong></summary>

| Path | Role |
| :--- | :--- |
| `amperite/overlay.cmake`, `twins.cmake` | Included once from root `CMakeLists.txt`; swaps listed `src/` files for `amperite/sm86/` twins at configure time. |
| `amperite/sm86/` | `sm_86` kernel and host twins mirroring `src/` and `include/`. Originals stay untouched. |
| `amperite/overrides.toml` | Manifest of every twin/patch and the upstream Basalt commit it was reconciled with. |
| `amperite/drift.py`, `sync.sh`, `setup.sh` | Automated upstream drift inspection (`--diff`, `--bump`) and `sync/upstream` merge tooling. |

</details>

<details>
<summary><strong>Syncing with upstream Basalt</strong></summary>

Trigger **Actions → upstream sync → Run workflow** (set repo secret `SYNC_TOKEN` so CI runs on the generated PR), or sync manually:

```sh
amperite/setup.sh                   # once per clone
git merge upstream/main             # resolve conflicts
python3 amperite/drift.py --diff    # inspect upstream changes to overridden files
python3 amperite/drift.py --bump    # record the reconciled upstream commit
```

</details>

---

## Documentation

| Topic | Links |
| :--- | :--- |
| **Run & configure** | [Running](docs/running.md) · [Configuration](docs/configuration/index.md) · [Examples](docs/configuration/examples.md) · [Multi-GPU](docs/configuration/gpus.md) · [Adaptive tier](docs/configuration/adaptive.md) · [Platforms](docs/platforms.md) |
| **Models & packs** | [Model matrix](docs/models/index.md) · [`.basalt` format](docs/model-file.md) · [MS trellis](docs/ms-trellis-qwen4exp.md) · [LoopCD](docs/precision/inkling2-options.md#loopcd) |
| **Quality & port** | [Ampere validation](docs/precision/ampere.md) · [Qwen4-35B-A3B precision](docs/precision/qwen4-35b-a3b.md) · [Methodology](docs/precision/quality.md) |
| **Develop** | [Building](docs/building.md) · [Overlay guide](amperite/README.md) · [Contributing](CONTRIBUTING.md) |

---

## Credits & License

Built on [Basalt](https://github.com/jesdga95/basalt) (MIT, forked via [Adamant](https://github.com/nixcat-dev/adamant) and [Strata](https://github.com/Niko1221/Strata)), with kernels and methods adapted from [ggml / llama.cpp](https://github.com/ggml-org/llama.cpp), [Infernix](https://github.com/Wallawalla47/Infernix), [NInfer](https://github.com/Neroued/ninfer), [QTIP](https://arxiv.org/abs/2406.11235) / [exllamav3](https://github.com/turboderp-org/exllamav3), [MS (Mad Shift)](https://doi.org/10.5281/zenodo.24145285), and [LoopCD](https://arxiv.org/abs/2610.02185). See [LICENSE_COMPLETE_FULL.md](LICENSE_COMPLETE_FULL.md) for complete licensing documentation.

**Model weights are not distributed in this repository.** Each model pack is downloaded separately from Hugging Face and keeps its own license: Qwen4-35B-A3B (Apache-2.0), DeepSeek-V4.1 (MIT), ERNIE-5.5-Flash (Apache-2.0), Hy4-flash-Basalt (Tencent HY License 1.0), Qwen3.8-Flash-Next-Basalt (Qwen Community License 1.0). The MIT license covers the code of this repository only, not the model weights.
