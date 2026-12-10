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


## Fresh-checkout same-host rebuild toolchain (2026-12-11)

A second build was performed from a fresh research-repository checkout using Ubuntu 24.04 package payloads extracted privately into that checkout. These versions differ from the original locally staged Python-wheel toolchain above. No packages were installed system-wide during this test.

| Package file | Version | SHA-256 |
|---|---|---|
| `cmake_3.28.3-1build7_amd64.deb` | CMake 3.28.3 | `4b0a7f8c0daf27b26b46997d994ae5d1ee7a3d11dfcda9f7627bb1462c162295` |
| `cmake-data_3.28.3-1build7_all.deb` | CMake data 3.28.3 | `20a3b644211ce82f35c24f1f5052199adeb0ac159978a8740fd6c0959611557f` |
| `ninja-build_1.11.1-2_amd64.deb` | Ninja 1.11.1 | `6a17f76a0f75586f1292f6c61a9b07fd0dec963baf6a102b17673f601c6b323a` |
| `glslc_2023.8-1build1_amd64.deb` | glslc 2023.8-1build1 | `ee5f737e570b4b1713b4db9c8f9ead8258726af457391af00264350e59810bd4` |
| `libshaderc1_2023.8-1build1_amd64.deb` | libshaderc1 2023.8-1build1 | `ebd699ab3feaf00676a7da0644dd74290f60cd1b34057256db90f60e126655b1` |
| `libvulkan-dev_1.3.275.0-1build1_amd64.deb` | Vulkan development files 1.3.275.0-1build1 | `9577a2c5379372ca8231e700728390fa7d4991a0d8c6484ad83da849c728e76e` |
| `spirv-headers_1.6.1+1.4.309.0-1~ubuntu0.24.04.2_all.deb` | SPIR-V Headers 1.6.1+1.4.309.0 | `6b5ed445af49a980584a0b294b0b9af60cd1b34057256db90f60be0fd639ca` |
| `librhash0_1.4.3-3build1_amd64.deb` | librhash0 1.4.3-3build1 | `e9ee69963ff1a56378b9c5ffdd21ea0feaec9647c522349b7612b25103490528` |
| `libjsoncpp25_1.9.5-6build1_amd64.deb` | libjsoncpp25 1.9.5-6build1 | `8efea5b75952f3ad1c40e6b5b31de687c297ea29f87f8b63efebb55e13467211` |

The fresh-checkout build used CMake 3.28.3, Ninja 1.11.1, glslc 2023.8, GCC 13.3.0, Vulkan loader 1.3.275.0-1build1, Mesa 25.2.8 and Intel Arc B570. It completed 558/558 Ninja steps and passed CLI/HTTP/tool-call/Vulkan inference checks. See `clean-build-validation-2026-12-10.md` for exact evidence.

These hashes identify the downloaded package files used in this trial; they do not pin the apt repository snapshot or the full transitive runtime/build dependency closure. Host base libraries, compiler, Vulkan driver, kernel and firmware remain external inputs.
