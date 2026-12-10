# 2026-12-11 — llama.cpp fresh checkout rebuild checkpoint

## Purpose and scope
This record closes the current local reproducibility work session and returns the primary research effort to AI completion quality / ACQJ-PILOT-10. The llama.cpp lab is a supporting experimental capability, not the primary research question.

## Verified result
A separate fresh checkout was created at:
`/home/cxuo/文件/AI-Experiments/llama.cpp-rebuild-checkout-2026-12-11`

The research repository checkout was synchronized to:
`3985e6f89ef3c03dc128e69a29143b622cceae66`

The build fetched the pinned llama.cpp source commit:
`e571a692a21a9588bbd591c1f730f77cb2d8e963`

The model was linked from the original M.2-backed model path; the verified model size was 2,497,280,256 bytes and SHA-256 was:
`7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`

The fresh checkout used a different toolchain set from the first clean build:
- CMake 3.28.3-1build7
- Ninja 1.11.1-2
- glslc / libshaderc 2023.8-1build1
- SPIR-V Headers 1.6.1+1.4.309.0-1~ubuntu0.24.04.2
- GCC/G++ 13.3.0
- Vulkan loader 1.3.275.0-1build1
- Mesa 25.2.8
- Intel Arc B570

The tools and development package payloads were downloaded and extracted privately into the checkout because the host lacked several system packages. No system-wide package installation or privileged system modification was performed. Exact downloaded package SHA-256 hashes are recorded in `experiments/llama.cpp/experiments/toolchain-lock-2026-12-10.md`.

## Build and runtime evidence
- Portable clean build completed 558/558 Ninja steps; wrapper reported build complete; exit code 0; elapsed 545.20 seconds.
- CMake cache: `GGML_NATIVE=OFF`, `GGML_VULKAN=ON`, `LLAMA_BUILD_UI=OFF`, `LLAMA_USE_PREBUILT_UI=OFF`.
- `llama-cli`, `llama-server`, `llama-bench` all ran version checks (1.1.1-dev, commit e571a692a); `ldd` showed no unresolved shared-library dependencies.
- CLI and HTTP health/chat smoke tests passed; marker `REPRODUCIBLE_HTTP_OK`; exit code 0.
- Function tool-call round trip passed: `add_numbers(a=19,b=23)` returned 42; markers `TOOL_ROUNDTRIP_OK` and `TOOL_CALL_TEST_PASSED`; exit code 0.
- Verbose inference with `-ngl 99` assigned transformer KV-cache layers 0–35 to Vulkan0 on Intel Arc B570; KV buffer 144 MiB, compute buffer 83.01 MiB, model allocation approximately 2.49 GB on Vulkan0; prompt marker `CLEAN_CHECKOUT_GPU_OK` observed.

## Corrections and caveats
1. Model size verification follows symlinks (`stat -L`); checking the symlink inode itself was incorrect.
2. UI flags were OFF and provisioning reported zero embedded assets, but `ui.cpp` was still compiled and configure output printed a shallow-clone `latest` UI version stamp. No independent network trace was performed. Therefore the evidence supports zero embedded UI assets, not a categorical claim that no remote metadata lookup occurred.
3. The fresh checkout is a same-host rebuild, not a second-computer or clean-OS replication. Host kernel, compiler, base libraries, Vulkan loader/driver, firmware and GPU remain external inputs.
4. The documented system package installation route was not executed; packages were privately extracted. Full transitive dependency closure and apt snapshot are not pinned.
5. HTTPS, embedded Web UI, long-duration/concurrency tests, broad tool-schema coverage and performance equivalence are not established.

## Repository artifacts updated and read back
- `experiments/llama.cpp/experiments/clean-build-validation-2026-12-10.md`
- `experiments/llama.cpp/experiments/toolchain-lock-2026-12-10.md`
- `experiments/llama.cpp/README.md`
- `experiments/llama.cpp/REBUILD.md`
- `records/RESEARCH_LOG.md` includes the fresh checkout result and caveats; a stale status sentence in the long log was not safely replaced due connector update failures. The detailed current record here and corrected README / validation files take precedence over that stale sentence.

## Closure decision
The local llama.cpp task is closed at the level of **same-host fresh repository checkout rebuild and runtime validation**. It is not closed as cross-machine reproducibility.

Next reproducibility work, if resumed later:
1. Execute `REBUILD.md` on a second computer or genuinely clean OS.
2. Pin apt repository snapshot / package provenance and audit transitive dependencies.
3. Trace build network activity if claiming zero remote UI metadata access.
4. Keep CPU/headless build validation distinct from Arc B570 Vulkan hardware validation.

## Return to primary research
Resume AI completion quality research at ACQJ-PILOT-10 preparation. Do not allow the llama.cpp support environment to block the primary research line. PILOT-10 remains a design/preparation stage: independent scoring-key review, final frozen C prompt extraction/hash, environment consistency, randomization, sealed task set and independent evaluator are still unresolved.
