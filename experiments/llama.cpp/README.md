# llama.cpp 本機實驗環境

本目錄是與 Unified-AI-Project 分離的 llama.cpp 實驗環境，並有對應的研究庫副本及重建流程。

## 目的
獨立測試 llama.cpp 本機推論、模型載入、GPU offload、CLI／HTTP server，以及後續 AI 完成性研究的可重現執行條件。

## 本機硬體基線（2026-12-10）
- OS：Linux Mint 22.3 Zena；kernel 7.0.0-44-generic
- CPU：Intel i5-12400F，6C/12T
- RAM：16 GiB
- GPU：Intel Arc B570；Mesa 25.2.8；Vulkan 可辨識
- M.2：CT1000P3PSSD8；模型存放於獨立模型目錄

## 目錄配置
- src/llama.cpp：固定 commit 的官方原始碼（可重新下載）
- build/vulkan：Vulkan + CPU backend 編譯目錄（可重新編譯）
- toolchain/：本機獨立編譯工具鏈（可重新建立）
- models/：原機模型權重連結至 M.2；新電腦預設下載到此目錄，也可自行改接其他磁碟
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

預設只綁定 127.0.0.1、要求 API Key、停用內建 Web UI。HTTPS 尚未啟用，不要公開到區域網路或網際網路。

## 重建（重裝系統／換電腦）
不要複製原電腦的 build 目錄。依序照做：

1. 閱讀 `REBUILD.md`。
2. 安裝該文件列出的 Ubuntu 24.04 相容依賴及 Vulkan driver。
3. 執行 `scripts/prepare-source.sh` 固定取得 llama.cpp commit。
4. 執行 `scripts/build-vulkan-portable.sh` 重新編譯。
5. 執行 `scripts/download-model.sh` 下載模型並驗證 SHA-256。
6. 執行 `scripts/run-smoke-tests.sh` 重跑 CLI／HTTP 測試。
7. 執行 `scripts/run-tool-call-test.sh` 重跑工具呼叫往返測試。

## 研究庫保存項目
- `experiments/reproducibility-manifest-2026-12-10.md`：來源、模型、參數及可重現層級。
- `experiments/toolchain-lock-2026-12-10.md`：實際工具鏈版本及本機套件雜湊。
- `experiments/build-and-device-check-2026-12-10.md`：建置及 GPU 辨識證據。
- `experiments/model-baseline.md`：模型來源、固定 revision、大小與 SHA-256。
- `experiments/first-inference-and-server-smoke-2026-12-10.md`：CLI、Server、wrapper 測試結果。
- `experiments/tool-call-roundtrip-evidence-2026-12-10.md`：工具呼叫往返證據。
- `scripts/`：重建及重測腳本。

## 已完成
- [x] 建立獨立實驗目錄及 M.2 模型儲存位置
- [x] 固定 llama.cpp 原始碼 commit
- [x] CMake 設定及 Vulkan 編譯成功
- [x] Intel Arc B570 Vulkan0 辨識
- [x] Qwen3-4B Q4_K_M 下載、大小、GGUF v3 header 及 SHA-256 驗證
- [x] CLI 文字生成
- [x] 本機 HTTP health/chat API
- [x] 簡單 function tool-call round trip
- [x] CLI／Server launcher wrapper
- [x] 新增跨機重建腳本及依賴／模型鎖定資料

## 尚未完成
- [ ] 從研究庫乾淨 checkout，在另一個乾淨環境完整重建一次
- [ ] 重複性能基準與 CPU-only 對照
- [ ] 4K／8K／16K／32K context VRAM/RAM 測量
- [ ] 長時間 server 穩定性、併發及串流測試
- [ ] 多種工具 schema、複雜 agent 工作流測試
- [ ] 其他模型及量化版本比較

## 重要限制
- `GGML_NATIVE=ON` 是原機最佳化設定；跨 CPU 重建預設用 `OFF`。
- 當前 build 未找到 OpenSSL development files，HTTPS 停用。
- 單次 smoke test 的 tokens/s 不是穩態性能結論。
- 目前只有原機測試成功，尚未宣稱跨電腦重建已驗證。
