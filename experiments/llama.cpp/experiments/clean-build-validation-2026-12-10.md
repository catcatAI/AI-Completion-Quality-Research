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
The pinned llama.cpp source defaults `LLAMA_USE_PREBUILT_UI=ON`. Its UI provisioning script can download the mutable Hugging Face bucket version `latest` when a shallow source checkout has no exact build tag. The experiment's server wrapper always passes `--no-webui`, and the research test surface is CLI plus HTTP API, not the embedded chat UI. Therefore the portable build now explicitly sets both `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`. This disables building the embedded UI and selecting prebuilt UI assets for the experiment. The configure log still prints a shallow-clone `latest` UI version stamp; the subsequent provisioning target reported zero embedded assets. We therefore record the observed no-assets result, but do not claim that no remote metadata lookup of any kind occurred. It is a deliberate scope choice, not a claim that the UI was built or tested.

## Initial checkpoint conclusion (superseded by the 2026-12-11 validation below)
At the time this section was first written, the clean configuration had succeeded but the full build had not yet completed. The build was subsequently resumed and completed successfully; executable version checks, clean-build CLI/HTTP smoke tests, function-tool round trip, and explicit Vulkan inference checks are recorded in the later sections below. Cross-machine and fresh-OS replication remain unperformed.


## Follow-up: remote UI input removed from the build
The portable build sets `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`. The pinned llama.cpp source defaults the latter to ON and, with a shallow checkout, its configure log can still print a mutable Hugging Face UI version stamp named `latest`. This experiment uses CLI and HTTP API only; its server wrapper passes `--no-webui`, so the embedded chat UI is outside the test scope. The later provisioning target reported zero embedded assets; remote metadata access itself was not independently traced.

The clean build's `llama-ui-assets` target was run after changing these flags. It completed successfully and reported `UI: embedded 0 assets`; the CMake cache confirmed both options OFF. The warning that no embedded UI assets are available is expected for this explicitly headless/API-only experiment. It does not affect CLI or HTTP API functionality, but the resulting server must not be used with the built-in UI enabled.


## Follow-up: smoke-test build-directory selection corrected
A static script audit found that `scripts/run-smoke-tests.sh` still hard-coded `build/vulkan`, unlike the build and launcher scripts that honor `LLAMA_BUILD_DIR`. This would cause the post-build smoke tests to exercise the primary build instead of the portable clean build when the documented override is used. The script now sources `scripts/env.sh` and resolves CLI/server binaries through `$LLAMA_BUILD_DIR`. Local `bash -n` passed. The corrected script was committed to the research repository and read back; its blob SHA is `a160cb7fe12794bb3fe17a3596b8047bcf633b87`. At that historical checkpoint runtime smoke tests were pending; they subsequently passed using the clean binaries, as recorded in the final validation section.

## Resource gate at 2026-12-10 18:31 +0800
The build was not resumed: available memory was approximately 1.6 GiB while a separate Python process held approximately 9.8 GiB RSS and used about 391% CPU. The existing `build/vulkan-portable-clean` directory and Ninja state were preserved. This is a deliberate resource-safety pause, not a build failure.


## Final clean portable build and runtime validation

### Build completion
- Build directory: `build/vulkan-portable-clean`.
- Command: `LLAMA_BUILD_DIR="$ROOT/build/vulkan-portable-clean" bash "$ROOT/scripts/build-vulkan-portable.sh"`.
- Ninja completed all 352 scheduled steps; wrapper reported `Build complete` and process exit code 0.
- Source commit: `e571a692a21a9588bbd591c1f730f77cb2d8e963`.
- Cache confirmed: `GGML_NATIVE=OFF`, `GGML_VULKAN=ON`, `LLAMA_BUILD_UI=OFF`, `LLAMA_USE_PREBUILT_UI=OFF`.

### Executable identity and Vulkan detection
All three expected executables existed and ran their version command:
- `llama-cli`: 1.1.1-dev, commit e571a69, GNU 13.3.0, Linux x86_64.
- `llama-server`: 1.1.1-dev, commit e571a69, GNU 13.3.0, Linux x86_64.
- `llama-bench`: same version/commit/compiler/platform; startup detected Intel Arc B570 (BMG G21) through the Intel open-source Mesa Vulkan driver.

### Clean-build runtime smoke tests
Commands were run with `LLAMA_BUILD_DIR="$ROOT/build/vulkan-portable-clean"` so they selected the clean-build binaries:
- `bash scripts/run-smoke-tests.sh`: CLI output marker found; HTTP server health and chat endpoint passed; response marker `REPRODUCIBLE_HTTP_OK`; exit code 0.
- `bash scripts/run-tool-call-test.sh`: model issued `add_numbers(a=19,b=23)`; local harness returned 42; model final answer contained 42; markers `TOOL_ROUNDTRIP_OK` and `TOOL_CALL_TEST_PASSED`; exit code 0.

### Conclusion and boundaries
The same-host clean portable build and its CLI, loopback HTTP health/chat, and simple function-tool round trip are now verified for the pinned source/model setup. This closes the previous clean-build blocker. It does not establish cross-machine reproduction, a hermetic dependency closure, HTTPS, embedded Web UI, long-duration stability, concurrency, broad tool-schema reliability, or performance equivalence with the host-native build. The HTTP server remains loopback-only and API-key protected.


## Post-validation dependency audit

- `ldd` on the clean-build `llama-cli` found no unresolved shared-library dependencies. Its Vulkan loader path resolves through the experiment-local staged path to the host's Vulkan loader file.
- The first clean build-directory validation (`build/vulkan-portable-clean`) used the original lab's staged CMake 4.5.1, Ninja 1.13.2, glslc 2023.8 and Vulkan development payload paths. These are recorded in `toolchain-lock-2026-12-10.md`; they are not all installed as system apt packages on this host.
- That first test was a clean build-directory build, not a clean-OS or tracked-files-only rebuild. The separate `REBUILD.md` path installs distribution packages (including CMake, Ninja, glslc and Vulkan development files) on a fresh Ubuntu-compatible machine; that exact package-install route has not yet been executed here.
- The original lab working directory itself is not a Git checkout. A separate fresh research-repository checkout was subsequently rebuilt and validated; see the 2026-12-11 section below. This audit found no missing runtime shared-library dependency for the tested executable, but it does not establish the full build-time dependency closure.


## Explicit Vulkan inference confirmation

A separate verbose CLI generation was run against the clean portable binary with `-ngl 99`. The debug output identified `Vulkan0` on the Intel Arc B570 for transformer KV-cache layers (layer 0 through layer 35), reported a 144 MiB Vulkan KV buffer and an 83.01 MiB Vulkan compute buffer, and the runtime memory report assigned approximately 2.49 GB of model memory to Vulkan0 (with a smaller host allocation). The prompt completed with the expected `GPU_OFFLOAD_CHECK` marker. This is direct runtime evidence that the clean build used the Vulkan backend during inference, not merely that the GPU was enumerated by `--version`.


## 2026-12-11 — fresh repository checkout rebuild and runtime validation

### Checkout and provenance
- Created a separate shallow clone at `/home/cxuo/文件/AI-Experiments/llama.cpp-rebuild-checkout-2026-12-11`; after syncing documentation/script fixes, checkout HEAD was `3985e6f89ef3c03dc128e69a29143b622cceae66`.
- Original lab directory was not overwritten. The new checkout fetched and verified llama.cpp commit `e571a692a21a9588bbd591c1f730f77cb2d8e963` via `scripts/prepare-source.sh`.
- The model was linked from the original M.2-backed model path instead of duplicating 2.5 GB. The updated `download-model.sh` followed the symlink and verified size 2,497,280,256 bytes and SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`.

### Toolchain preparation
The host did not have CMake, Ninja, glslc, SPIR-V Headers, or Vulkan development headers installed as system packages. To avoid privileged system modification, package payloads were obtained using `apt-get download` and extracted inside the new checkout; no system packages were installed. The CMake runtime also required locally extracted `librhash0` and `libjsoncpp25`. The exact package versions and SHA-256 hashes are listed in `toolchain-lock-2026-12-10.md`.

Build tools used in this fresh checkout:
- CMake 3.28.3-1build7.
- Ninja 1.11.1-2.
- glslc / libshaderc 2023.8-1build1.
- SPIR-V Headers 1.6.1+1.4.309.0-1~ubuntu0.24.04.2.
- GCC/G++ 13.3.0 from the host.
- Host Vulkan loader 1.3.275.0-1build1 and Mesa 25.2.8; Intel Arc B570 driver/device.

The private extraction required two layout corrections: resolve the staged `libvulkan.so` link to the host's Vulkan loader, and place SPIR-V Headers under the `toolchain/spirv/usr` prefix expected by `scripts/env.sh`. These are specific to the unprivileged package-extraction test; the documented `sudo apt install` route installs files in system paths and was not executed.

### Build result
- Build directory: `build/vulkan-rebuild-clean`.
- Command: `LLAMA_BUILD_DIR="$ROOT/build/vulkan-rebuild-clean" bash scripts/build-vulkan-portable.sh` with the private CMake runtime library path exported.
- Ninja completed all 558 steps; wrapper reported `Build complete`; process exit code 0; runtime 545.20 seconds.
- Cache confirmed: `GGML_NATIVE=OFF`, `GGML_VULKAN=ON`, `LLAMA_BUILD_UI=OFF`, `LLAMA_USE_PREBUILT_UI=OFF`.
- `llama-cli`, `llama-server`, and `llama-bench` all ran version checks: 1.1.1-dev, commit e571a692a, GNU 13.3.0, Linux x86_64. `ldd` reported no unresolved shared-library dependencies for the three executables.
- llama-bench startup identified Intel Arc B570 (BMG G21) through the Intel open-source Mesa Vulkan driver.

### UI build observation
The configure log still printed `UI: shallow clone, prebuilt UI version: latest`. During the build, the UI provisioning step warned that no assets were available and reported `UI: embedded 0 assets`; `ui.cpp` was still compiled into a static library. The CMake flags were OFF as intended. This confirms no UI assets were embedded; it does not establish that no remote metadata lookup occurred. The server remains configured for `--no-webui`.

### Runtime validation using only the new checkout's binaries
- `LLAMA_BUILD_DIR=.../build/vulkan-rebuild-clean bash scripts/run-smoke-tests.sh`: CLI output marker found; HTTP health and chat passed with `REPRODUCIBLE_HTTP_OK`; exit code 0.
- `LLAMA_BUILD_DIR=.../build/vulkan-rebuild-clean bash scripts/run-tool-call-test.sh`: model called `add_numbers(a=19,b=23)`; harness returned 42; model final answer contained 42; markers `TOOL_ROUNDTRIP_OK` and `TOOL_CALL_TEST_PASSED`; exit code 0.
- A verbose CLI generation with `-ngl 99` assigned KV-cache layers 0–35 to Vulkan0 on Intel Arc B570; Vulkan KV buffer 144 MiB, compute buffer 83.01 MiB, and approximately 2.49 GB model allocation on Vulkan0. The expected `CLEAN_CHECKOUT_GPU_OK` prompt output was produced.

### Conclusion and limits
A clean repository checkout on the same host can now rebuild the pinned source with a different CMake/Ninja version set, run CLI and HTTP API tests, complete a function-tool round trip, and execute Vulkan inference. This is stronger than merely reusing a clean build directory and demonstrates the documented source/model path is not tied to the original lab's CMake 4.5.1 / Ninja 1.13.2 toolchain.

It is still **not** a second-computer or clean-OS replication. The trial used the existing host's GCC, base system libraries, Vulkan loader/driver, kernel, and GPU. It used privately extracted apt payloads rather than executing the documented system package installation. The full transitive dependency closure and package repository snapshot remain unpinned. No HTTPS, embedded Web UI, long-duration, concurrency, broad tool-schema, or performance-equivalence claim is made.
