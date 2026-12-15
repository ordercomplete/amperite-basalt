# Amperite Documentation

## Table of Contents

1. [Getting Started](#getting-started)
2. [Building from Source](#building-from-source)
3. [Configuration](#configuration)
4. [Running Models](#running-models)
5. [API Reference](#api-reference)
6. [Performance Tuning](#performance-tuning)
7. [Troubleshooting](#troubleshooting)

## Getting Started

Amperite is a local inference engine for NVIDIA Ampere GPUs, forked from Basalt.

### Requirements
- NVIDIA Ampere GPU (sm_86)
- CUDA 13.1+
- 64+ GB RAM (recommended)
- NVMe SSD (recommended)

## Building from Source

See [README.md](../README.md#build-from-source) for build instructions.

## Configuration

Model configurations are stored in `configs/` directory.

## Running Models

```bash
# Start server
./bin/basalt serve --config configs/your_config.json

# Check health
curl http://localhost:8089/health
```

## API Reference

Amperite provides OpenAI-compatible API.

## Performance Tuning

See [FINAL_GITHUB_INFO.md](../FINAL_GITHUB_INFO.md) for benchmarks.

## Troubleshooting

Common issues and solutions in GitHub Issues.

