# Clean portable build validation — 2026-12-10

## Objective
Test the portable Vulkan build path from a fresh build directory, with the pinned llama.cpp source and `GGML_NATIVE=OFF`. This is a same-host clean-build check, not a second-computer replication.

## Initial issue found
The local `scripts/env.sh` prepended the Python wheel's `toolchain/python/bin/cmake` launcher ahead of the actual CMake binary. The launcher failed with `ModuleNotFoundError: No module named 'cmake'`. This was a local PATH ordering defect; it did not invalidate the already-built primary binary.

## Corrections
- Reordered local PATH so the actual CMake binary in `toolchain/python/cmake/data/bin` is selected, while Ninja remains available from `toolchain/python/bin`.
- Added local paths for `glslc`, Vulkan headers/library/pkg-config metadata and SPIR-V CMake package data.
- Made `LLAMA_BUILD_DIR` overridable, so clean builds can use a separate directory without overwriting the primary build.
- Updated `build-vulkan-portable.sh` to source the environment helper, verify the exact llama.cpp commit, and use the staged Vulkan development files when present. On a fresh machine without these local files, CMake falls back to the installed system Vulkan development packages.

## Observed clean configure result
Command:
```bash
LLAMA_BUILD_DIR="$LLAMA_LAB_ROOT/build/vulkan-portable-clean" \
  bash scripts/build-vulkan-portable.sh
```

CMake successfully:
- identified GCC/G++ 13.3.0;
- found the pinned llama.cpp source commit `e571a692`;
- found Vulkan 1.3.275 and the local `glslc` compiler;
- configured the Vulkan backend;
- generated the clean Ninja build directory.

It reported expected environment limitations:
- OpenSSL development files were absent, so HTTPS support remained disabled;
- ccache was absent (performance warning only);
- upstream UI assets were resolved as a shallow clone with prebuilt UI version `latest`, so the UI asset input is not yet immutable.

## Build progress and stop reason
The clean build reached Ninja step 210/559, including Vulkan shader generation and compilation of CPU/Vulkan backend objects. It was intentionally interrupted with SIGINT because another high-memory CPU training workload was active on the same workstation and available memory was low. Ninja exited 130 with “build stopped: interrupted by user”; this was not a compiler error and must not be counted as a successful clean build.

The partial build directory is retained so the same build can be resumed later:
```bash
LLAMA_BUILD_DIR="$LLAMA_LAB_ROOT/build/vulkan-portable-clean" \
  bash scripts/build-vulkan-portable.sh
```

## Reproducibility hardening after the configure inspection
The pinned llama.cpp source defaults `LLAMA_USE_PREBUILT_UI=ON`. Its UI provisioning script can download the mutable Hugging Face bucket version `latest` when a shallow source checkout has no exact build tag. The experiment's server wrapper always passes `--no-webui`, and the research test surface is CLI plus HTTP API, not the embedded chat UI. Therefore the portable build now explicitly sets both `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`. This removes the mutable remote UI artifact from the experiment's build inputs. It is a deliberate scope choice, not a claim that the UI was built or tested.

## Current conclusion
- Environment helper and CMake/Vulkan configuration defects were identified and corrected.
- Clean configuration succeeded.
- Full clean build is **incomplete / not yet passed**.
- No second-computer or fresh-OS replication has been performed.
- Do not claim portable build success until the resumed build finishes, executable versions are checked, and CLI/server/tool-call smoke tests run using the clean-build binaries.


## Follow-up: remote UI input removed from the build
The portable build now sets `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`. The pinned llama.cpp source defaults the latter to ON and, with a shallow checkout, can otherwise resolve a mutable Hugging Face UI asset version named `latest`. This experiment uses CLI and HTTP API only; its server wrapper passes `--no-webui`, so the embedded chat UI is outside the test scope.

The clean build's `llama-ui-assets` target was run after changing these flags. It completed successfully and reported `UI: embedded 0 assets`; the CMake cache confirmed both options OFF. The warning that no embedded UI assets are available is expected for this explicitly headless/API-only experiment. It does not affect CLI or HTTP API functionality, but the resulting server must not be used with the built-in UI enabled.
