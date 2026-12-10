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

## Initial checkpoint conclusion (superseded by the 2026-12-11 validation below)
At the time this section was first written, the clean configuration had succeeded but the full build had not yet completed. The build was subsequently resumed and completed successfully; executable version checks, clean-build CLI/HTTP smoke tests, function-tool round trip, and explicit Vulkan inference checks are recorded in the later sections below. Cross-machine and fresh-OS replication remain unperformed.


## Follow-up: remote UI input removed from the build
The portable build now sets `LLAMA_BUILD_UI=OFF` and `LLAMA_USE_PREBUILT_UI=OFF`. The pinned llama.cpp source defaults the latter to ON and, with a shallow checkout, can otherwise resolve a mutable Hugging Face UI asset version named `latest`. This experiment uses CLI and HTTP API only; its server wrapper passes `--no-webui`, so the embedded chat UI is outside the test scope.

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
- The successful build used the experiment-local staged CMake 4.5.1, Ninja 1.13.2, glslc 2023.8 and Vulkan development payload paths. These are recorded in `toolchain-lock-2026-12-10.md`; they are not all installed as system apt packages on this host.
- Therefore this test is a clean build-directory build, not a clean-OS or tracked-files-only rebuild. The separate `REBUILD.md` path installs distribution packages (including CMake, Ninja, glslc and Vulkan development files) on a fresh Ubuntu-compatible machine; that exact package-install route has not yet been executed here.
- The local experiment working directory itself is not a Git checkout. The authoritative rebuild scripts and records are in the research repository. This audit found no missing runtime shared-library dependency for the tested executable, but it does not establish the full build-time dependency closure.


## Explicit Vulkan inference confirmation

A separate verbose CLI generation was run against the clean portable binary with `-ngl 99`. The debug output identified `Vulkan0` on the Intel Arc B570 for transformer KV-cache layers (layer 0 through layer 35), reported a 144 MiB Vulkan KV buffer and an 83.01 MiB Vulkan compute buffer, and the runtime memory report assigned approximately 2.49 GB of model memory to Vulkan0 (with a smaller host allocation). The prompt completed with the expected `GPU_OFFLOAD_CHECK` marker. This is direct runtime evidence that the clean build used the Vulkan backend during inference, not merely that the GPU was enumerated by `--version`.
