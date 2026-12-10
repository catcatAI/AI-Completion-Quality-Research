# llama.cpp build and device verification

Date: 2026-12-10
Host identifier: intentionally omitted; hardware/software identity is recorded below.

## Build source
- Repository: https://github.com/ggml-org/llama.cpp
- Commit: e571a692a21a9588bbd591c1f730f77cb2d8e963
- Commit date: 2026-12-10
- Version reported by binaries: 1.1.1-dev (build 1, commit e571a69)

## Toolchain
- GCC/G++: 13.3.0
- CMake: 4.5.1 (local Python wheel payload; no system install)
- Ninja: 1.13.2 (local Python wheel payload)
- Vulkan loader: system libvulkan.so.1; Vulkan instance version 1.3.275
- Vulkan physical-device API: 1.4.318
- Vulkan headers: extracted from Ubuntu libvulkan-dev package into local toolchain
- glslc: 2023.8-1build1, extracted locally with libshaderc1
- SPIRV-Headers: extracted locally
- No sudo or system package installation was used.

## Build configuration
- CMAKE_BUILD_TYPE=Release
- GGML_VULKAN=ON
- GGML_NATIVE=ON
- Build targets: llama-cli, llama-server, llama-bench
- Build parallelism: 1
- Build priority: nice 19 after observing an unrelated active CPU training job
- Result: successful; Ninja reported exit code 0 after 659.81 seconds.
- The convenience build script was run again after installation; CMake configured successfully and Ninja reported no outstanding work.
- UI assets were provisioned by the upstream build and then verified as unchanged on the second build-script run. The upstream build references the `latest` UI stamp, not a fully pinned immutable UI revision; this is a reproducibility limitation.
- OpenSSL development files were not found; HTTPS support is disabled in the current build. Local loopback HTTP is the intended test mode.
- `GGML_NATIVE=ON` targets this host CPU and should not be treated as a portable binary build.

## Vulkan device detection
`vulkaninfo --summary` reports:
- GPU0: Intel(R) Arc(tm) B570 Graphics (BMG G21), discrete GPU, vendor 0x8086, device 0xe20c; Intel open-source Mesa driver 25.2.8.
- GPU1: llvmpipe (LLVM 20.1.2), software CPU Vulkan implementation.

`llama-cli --list-devices` reports:
```
Available devices:
  Vulkan0: Intel(R) Arc(tm) B570 Graphics (BMG G21) (10171 MiB, 8579 MiB free)
```
llama.cpp selected the physical Arc GPU as Vulkan0; the llvmpipe software device was not selected for the tested inference.

## Binary checks
- llama-cli --version succeeded.
- llama-server --version succeeded.
- ldd reported no missing shared libraries for llama-cli.
- Built executables: llama-cli, llama-server, llama-bench.
- Shared library `libggml-vulkan.so.1.2.0` present in build output.

## What this proves / does not prove
- Proven: source configured, Vulkan backend compiled, CLI/server/bench executables linked, runtime device enumeration sees Arc B570.
- Subsequent model smoke tests additionally prove successful model loading, Vulkan layer assignment, short CLI generation, local HTTP generation and one tool-call round trip.
- Not yet proven: stable benchmark performance, long-context quality, sustained stability, concurrent serving, or general agent reliability.
