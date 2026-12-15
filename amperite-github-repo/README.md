# Amperite — Local Inference Engine for NVIDIA Ampere

**Amperite** is a fork of [Basalt](https://github.com/jesdga95/basalt) optimized for NVIDIA Ampere GPUs (sm_86, RTX 3060–3090).

## Features

- 🚀 **High-performance inference** for large MoE models
- 🎯 **Multi-GPU support** (peer mode, split mode)
- 💾 **Expert tiering** (VRAM → RAM → SSD)
- 🔧 **Speculative decoding** (DFly2, MTP, DSpark)
- 📊 **OpenAI-compatible API**

## Supported Models

| Model | Architecture | Drafter | Pack Size | Context |
|-------|--------------|---------|-----------|---------|
| Qwen4-35B-A3B | qwen4exp | MTP | 33 GB | 524K |
| Hy4-flash | hy4flash | DFly2 | 148 GB | 262K |
| Inkling 2 Mini | inkling2 | DSpark | ~50 GB | 1M |
| ERNIE 5.5 | ernie55 | DSpark | ~40 GB | 1M |
| GLM 5.3 | glm5next | next-n | ~30 GB | 262K |

## Quick Start

### Build from Source

```bash
# Clone repository
git clone https://github.com/ordercomplete/amperite-basalt
cd amperite-basalt

# Build (requires CUDA 13.1+)
cmake --preset amperite
cmake --build --preset amperite
```

### Run a Model

```bash
# Qwen4 on GPU0
./bin/basalt serve --config configs/basalt_config.qwen4_gpu0_nvme.json

# Hy4-flash on GPU1+GPU2
./bin/basalt serve --config configs/basalt_config.hy4_test_8093.json
```

### API Usage

```bash
curl http://localhost:8089/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen4-35B-A3B",
    "messages": [{"role": "user", "content": "Hello!"}],
    "max_tokens": 100
  }'
```

## Documentation

- [Full Build Information](FINAL_GITHUB_INFO.md)
- [Changelog](CHANGELOG.md)
- [Contributing Guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)

## Requirements

- **GPU:** NVIDIA Ampere (sm_86) — RTX 3060, 3070, 3080, 3090
- **CUDA:** 13.1+
- **RAM:** 64+ GB recommended for large models
- **Disk:** NVMe SSD recommended for fast model loading

## Performance / Продуктивність

### Speed Comparison on RTX 3090 / Порівняння швидкодії на RTX 3090

| Workload | Amperite | llama.cpp | Improvement |
|:---|---:|---:|---:|
| **Decode (avg)** | 220 t/s | 151.5 t/s | **+45%** |
| **Reasoning (think)** | 369 t/s | 171 t/s | **+115%** |
| **Coding** | 301 t/s | — | — |
| **Prefill (16K)** | 5,726 t/s | 4,609 t/s | **+31%** |

### Why Amperite is Faster / Чому Amperite швидший

**EN:**
1. **DFlash 2 Block Drafter** — Speculative decoding built into the pack, not external
2. **Optimized sm_86 Kernels** — Native Ampere compilation, no Blackwell overhead
3. **Expert Tiering** — Hot experts in VRAM, cold in RAM/SSD with zero-copy streaming
4. **MTP + DFlash 2** — Multi-token prediction combined with block drafting

**UA:**
1. **DFlash 2 Block Drafter** — Спекулятивне декодування вбудоване в pack, не зовнішнє
2. **Оптимізовані sm_86 kernels** — Нативна Ampere компіляція, без overhead від Blackwell
3. **Expert Tiering** — Гарячі експерти в VRAM, холодні в RAM/SSD з zero-copy streaming
4. **MTP + DFlash 2** — Multi-token prediction поєднаний з block drafting

### Real-World Results / Реальні результати

**EN:**
- **Qwen4-35B-A3B** (UD-IQ3_XXS): 220 t/s avg, 369 t/s reasoning, 21.9 GB VRAM
- **DeepSeek-V4.1-Flash** (2× RTX 3090): 62 t/s decode, 2000 t/s prefill
- **Qwen3.8-Flash-Next**: 87 t/s prose, 1178 t/s prefill

**UA:**
- **Qwen4-35B-A3B** (UD-IQ3_XXS): 220 т/сavg, 369 т/с reasoning, 21.9 GB VRAM
- **DeepSeek-V4.1-Flash** (2× RTX 3090): 62 т/с decode, 2000 т/с prefill
- **Qwen3.8-Flash-Next**: 87 т/с prose, 1178 т/с prefill

<sub>Full benchmarks: [FINAL_GITHUB_INFO.md](FINAL_GITHUB_INFO.md) · Sources: [llamaperf.com](https://llamaperf.com/gpu/rtx-3090), [Reddit r/LocalLLM](https://www.reddit.com/r/LocalLLM/comments/1yildj1/)</sub>

## Credits & License

Built on [Basalt](https://github.com/jesdga95/basalt) (MIT, forked via [Adamant](https://github.com/nixcat-dev/adamant) and [Strata](https://github.com/Niko1221/Strata)), with kernels and methods adapted from [ggml / llama.cpp](https://github.com/ggml-org/llama.cpp), [Infernix](https://github.com/Wallawalla47/Infernix), [NInfer](https://github.com/Neroued/ninfer), [QTIP](https://arxiv.org/abs/2406.11235) / [exllamav3](https://github.com/turboderp-org/exllamav3), [MS (Mad Shift)](https://doi.org/10.5281/zenodo.24145285), and [LoopCD](https://arxiv.org/abs/2610.02185). See [THIRD_PARTY_LICENSES](THIRD_PARTY_LICENSES) and [LICENSE](LICENSE) (MIT).

**Model weights are not distributed in this repository.** Each model pack is downloaded separately from Hugging Face and keeps its own license: Qwen4-35B-A3B (Apache-2.0), DeepSeek-V4.1 (MIT), ERNIE-5.5-Flash (Apache-2.0), Hy4-flash-Basalt (Tencent HY License 1.0), Qwen3.8-Flash-Next-Basalt (Qwen Community License 1.0). The MIT license above covers the code of this repository only, not the model weights.

## Support

- **Issues:** [GitHub Issues](https://github.com/ordercomplete/amperite-basalt/issues)
- **Discussions:** [GitHub Discussions](https://github.com/ordercomplete/amperite-basalt/discussions)

---

**Current Build:** v0.7.3 code (commit 34a5541)  
**Status:** STABLE, production-ready  
**Last Updated:** 2026-12-14
