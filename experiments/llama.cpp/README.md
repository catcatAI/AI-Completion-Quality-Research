# llama.cpp 本機實驗環境

本目錄是與 Unified-AI-Project 分離的 llama.cpp 實驗環境，並有對應的研究庫副本及重建流程。

## 目的
獨立測試 llama.cpp 本機推論、模型載入、GPU offload、CLI／HTTP server，以及後續 AI 完成性研究的可重現執行條件。

## 本機硬體基線（2026-12-10）
- OS：Linux Mint 22.3 Zena；kernel 7.0.0-44-generic
- CPU：Intel i5-12400F，6C/12T
- RAM：16 GiB
- GPU：Intel Arc B570；Mesa 25.2.8；Vulkan 可辨識
- M.2：CT1000P3PSSD8；原機模型存放於獨立模型目錄

## 目錄配置
- src/llama.cpp：固定 commit 的官方原始碼（可重新下載）
- build/vulkan：原機已通過測試的 Vulkan + CPU backend 編譯目錄
- build/vulkan-portable-clean：同機乾淨 portable 建置已完成，CLI／HTTP／tool-call smoke tests 通過
- toolchain/：原機獨立編譯工具鏈（可重新建立）
- models/：原機模型權重連結至 M.2；新電腦預設下載到此目錄，也可自行改接其他磁碟。模型驗證支援符號連結，大小檢查會跟隨連結目標
- experiments/：測試規格、結果、鎖定清單
- logs/：本機原始日誌（不直接上傳，避免絕對路徑／機器資訊）
- scripts/：環境、建置及啟動腳本

## 快速使用（目前這台機器）
進入本目錄後：

```bash
source scripts/env.sh
bash scripts/run-cli.sh "$LLAMA_MODELS_DIR/Qwen3-4B-Q4_K_M.gguf" \
  --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 \
  --presence-penalty 1.5 -n 256 -p "你的提示詞 /no_think"
```

本機 HTTP server：

```bash
source scripts/env.sh
export LLAMA_API_KEY="$(openssl rand -hex 32)"
bash scripts/run-server-local.sh "$LLAMA_MODELS_DIR/Qwen3-4B-Q4_K_M.gguf"
```

Server 預設只綁定 127.0.0.1、要求 API Key、停用內建 Web UI。建置設定 `-DLLAMA_BUILD_UI=OFF`、`-DLLAMA_USE_PREBUILT_UI=OFF`；實際建置的 UI provisioning step 回報 0 embedded assets，但仍會編譯 `ui.cpp`，configure log 也會印出 `latest` 版本戳記。尚未獨立追蹤所有網路活動，因此不宣稱完全沒有遠端 metadata lookup。本實驗只測 API／CLI，server 必須維持 `--no-webui`。HTTPS 尚未啟用，不要公開到區域網路或網際網路。

工具呼叫往返測試（自動產生臨時 API Key、啟動／清理 Server）：

```bash
bash scripts/run-tool-call-test.sh
```

## 重建（重裝系統／換電腦）
不要複製原電腦的 build 目錄。依序照做：

1. 閱讀 `REBUILD.md`。
2. 安裝該文件列出的 Ubuntu 24.04 相容依賴及 Vulkan driver。
3. 執行 `bash scripts/prepare-source.sh` 固定取得 llama.cpp commit。
4. 執行 `bash scripts/build-vulkan-portable.sh` 重新編譯。
5. 執行 `bash scripts/download-model.sh` 下載模型並驗證 SHA-256。
6. 執行 `bash scripts/run-smoke-tests.sh` 重跑 CLI／HTTP 測試。
7. 執行 `bash scripts/run-tool-call-test.sh` 重跑工具呼叫往返測試。

建置前應確認沒有其他大型編譯／訓練工作造成記憶體壓力。原機乾淨建置曾因另一個高記憶體工作正在執行而主動中斷；目前已完成原機 clean build 與研究庫乾淨 checkout 的同機重建、CLI／HTTP／tool-call 及 Vulkan 推論驗收；另一台電腦／乾淨 OS 重建仍未完成。

## 研究庫保存項目
- [可重現性 manifest](experiments/reproducibility-manifest-2026-12-10.md)：來源、模型、參數及可重現層級。
- [工具鏈版本與雜湊鎖定](experiments/toolchain-lock-2026-12-10.md)：實際工具鏈版本及本機套件雜湊。
- [建置與裝置檢查](experiments/build-and-device-check-2026-12-10.md)：原機建置及 GPU 辨識證據。
- [模型基線](experiments/model-baseline.md)：模型來源、固定 revision、大小與 SHA-256。
- [首次推論與 Server smoke](experiments/first-inference-and-server-smoke-2026-12-10.md)：CLI、Server、wrapper 測試結果。
- [工具呼叫往返證據](experiments/tool-call-roundtrip-evidence-2026-12-10.md)：工具呼叫往返證據。
- [乾淨建置驗證](experiments/clean-build-validation-2026-12-10.md)：乾淨建置測試與中斷原因。
- `scripts/`：重建及重測腳本。

## 已完成
- [x] 建立獨立實驗目錄及 M.2 模型儲存位置
- [x] 固定 llama.cpp 原始碼 commit
- [x] 原機 Vulkan 編譯成功
- [x] Intel Arc B570 Vulkan0 辨識
- [x] Qwen3-4B Q4_K_M 下載、大小、GGUF v3 header 及 SHA-256 驗證
- [x] CLI 文字生成
- [x] 本機 HTTP health/chat API
- [x] 簡單 function tool-call round trip
- [x] CLI／Server launcher wrapper
- [x] 新增跨機重建腳本及依賴／模型鎖定資料
- [x] 修正原機 env helper 的 CMake PATH 順序及本機 Vulkan 工具鏈路徑
- [x] 乾淨 build directory 的 CMake/Vulkan configure 成功

## 尚未完成
- [x] 完成同機乾淨 portable build（352/352，exit code 0，GGML_NATIVE=OFF）
- [x] 使用乾淨 build 的 CLI／Server 二進位檔重跑 CLI／HTTP health/chat smoke tests
- [x] 使用乾淨 build 重跑 function tool-call round trip（19+23=42）
- [x] 從研究庫乾淨 checkout，在同機新目錄完成 portable build（558/558，exit code 0）及 CLI／HTTP／tool-call／Vulkan 推論驗收\n- [ ] 在另一台電腦或乾淨 OS 依 REBUILD.md 的系統套件安裝流程完整重建一次
- [ ] 重複性能基準與 CPU-only 對照
- [ ] 4K／8K／16K／32K context VRAM/RAM 測量
- [ ] 長時間 server 穩定性、併發及串流測試
- [ ] 多種工具 schema、複雜 agent 工作流測試
- [ ] 其他模型及量化版本比較

## 重要限制
- 原機已測 build 使用 `GGML_NATIVE=ON`；portable build 預設用 `OFF`，兩者不能混為同一性能配置。
- 當前 build 未找到 OpenSSL development files，HTTPS 停用。
- UI 資產未嵌入；本實驗停用內建 Web UI，且不驗證其可用性。
- 單次 smoke test 的 tokens/s 不是穩態性能結論。
- 目前兩次 clean build 與新 checkout 重建均在同一台主機；尚未宣稱跨電腦／乾淨 OS 重建已驗證。
