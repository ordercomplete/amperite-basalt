# Contributing to Amperite

Thank you for your interest in contributing to Amperite!

## How to Contribute

### Reporting Bugs
- Use GitHub Issues
- Include: OS, GPU model, CUDA version, steps to reproduce
- Attach logs if possible

### Suggesting Enhancements
- Use GitHub Issues with `enhancement` label
- Describe the use case and expected behavior

### Pull Requests
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Development Setup

### Requirements
- CUDA 13.1+
- CMake 3.24+
- GCC 13+
- Python 3.12+

### Building
```bash
git clone https://github.com/ordercomplete/amperite-basalt
cd amperite-basalt
cmake --preset amperite
cmake --build --preset amperite
```

### Testing
```bash
# Run unit tests
ctest --test-dir build

# Run benchmarks
./build/bin/basalt-bench --config configs/benchmark.json
```

## Code Style
- Follow existing code formatting
- Add comments for complex logic
- Update documentation for new features

## License
By contributing, you agree that your contributions will be licensed under the MIT License.

