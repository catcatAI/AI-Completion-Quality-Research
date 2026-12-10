# Toolchain lock and provenance — 2026-12-10

This records the observed machine, not a universal minimum. Package repositories can change; the pinned upstream source and model hash are the stronger reproducibility anchors.

## Host packages observed

| Component | Observed version / identity |
|---|---|
| OS | Linux Mint 22.3 Zena, Ubuntu 24.04 base |
| Kernel | 7.0.0-44-generic |
| GCC | 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1) |
| G++ | 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1) |
| Vulkan loader package | libvulkan1 1.3.275.0-1build1 |
| Vulkan tools | 1.3.275.0+dfsg1-1 |
| Mesa Vulkan driver | 25.2.8-0ubuntu0.24.04.5 |
| Vulkan instance | 1.3.275 |
| Arc B570 physical-device API | 1.4.318 |
| GPU | Intel Arc B570 / BMG G21 / PCI 8086:e20c |

## Locally staged build tools

CMake and Ninja were provisioned from Python wheels under the experiment directory, not from the system PATH:

| Tool | Version |
|---|---|
| CMake | 4.5.1 |
| Ninja | 1.13.2 |
| glslc | 2023.8-1build1 |

The fresh-machine path in `REBUILD.md` uses distribution packages instead. Record actual versions after rebuilding; do not assume the fresh machine reproduces these versions.

## Locally extracted Ubuntu 24.04 package payloads

These package files were staged under the local `debs/` directory and extracted into the experiment-local toolchain. They are intentionally excluded from the Git repository; hashes below identify the exact local payloads.

| Package file | SHA-256 |
|---|---|
| glslc_2023.8-1build1_amd64.deb | `ee5f737e570b4b1713b4db9c8f9ead8258726af457391af00264350e59810bd4` |
| libshaderc1_2023.8-1build1_amd64.deb | `ebd699ab3feaf00676a7da0644dd74290f60cd1b34057256db90f60e126655b1` |
| libvulkan-dev_1.3.275.0-1build1_amd64.deb | `9577a2c5379372ca8231e700728390fa7d4991a0d8c6484ad83da849c728e76e` |
| spirv-headers_1.6.1+1.4.309.0-1~ubuntu0.24.04.2_all.deb | `6b5ed445af49a980584a0b294b0b9af60b7d9d5778896a2a3c6b24be0fd639ca` |

## Build caveat

The observed local build used `GGML_NATIVE=ON`, Release, Vulkan backend, and one Ninja job. This is a machine-specific optimization. The portable rebuild script defaults to `GGML_NATIVE=OFF`; this avoids compiling for the original CPU but changes the build configuration. Both settings must be recorded when comparing performance.

## What is not pinned yet

- The complete transitive apt dependency closure and exact package repository snapshot.
- A container or Nix/Guix environment capturing every system library.
- Immutable upstream llama.cpp UI asset inputs if the upstream build resolves a moving `latest` stamp.
- GPU firmware, BIOS, kernel modules and hardware-specific runtime behavior.

Therefore the current package supports a documented rebuild, but it is not yet a bit-for-bit hermetic build.
