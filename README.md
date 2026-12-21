# 311 地震分析整合包（V5.22 GitHub Pages 分離版）

本整合包將原本內嵌於 HTML 的測站資料與前端分析介面分離，並加入 Canvas 渲染加速、多底圖備援切換與 0.12 秒事件起點時鐘修正。

## 目錄內容

* `index.html`：主分析網頁（改用 `./stations_311.json` 非同步載入，並保留「匯入測站 JSON」備援）。
* `stations_311.json`：測站 JSON 檔（**本包內含 3 筆範例測站**；正式上線前請用完整 2,900 筆測站覆蓋）。
* `extract_stations_from_v520.py`：從原本 `311_地震分析_V5.20_底圖穩定修正版_3.html` 一鍵抽出完整 2,900 筆測站成為 `stations_311.json`。
* `README.md`：部署與嵌入說明。

## 快速產生完整 2,900 筆 `stations_311.json`

將您原有的 `311_地震分析_V5.20_底圖穩定修正版_3.html` 放在同資料夾後執行：

```bash
python extract_stations_from_v520.py
```

若沒有 Python，也可在原 V5.20 網頁按 `F12` 開啟 Console 執行：

```javascript
const a = document.createElement('a');
a.href = URL.createObjectURL(new Blob([JSON.stringify(DATA)], { type: 'application/json' }));
a.download = 'stations_311.json';
a.click();
```

## 部署至 GitHub Pages

1. 建立公開 Repository，將 `index.html`、`stations_311.json`（完整版）與 `README.md` 上傳至根目錄。
2. 前往 **Settings → Pages**，選擇 **Deploy from a branch**（`main` / `/ (root)`）。
3. 取得 `https://<帳號>.github.io/<repo名>/` 後確認 `stations_311.json` 狀態碼為 `200`。

## 嵌入 Google 協作平台（Google Sites）

1. 進入目標分頁（例如「地震」或「災情及復興」）。
2. 點選 **插入 → 內嵌 → 以網址內嵌**，貼上 GitHub Pages 網址。
3. 建議將內嵌區塊高度設為 `720–900px` 以上，再按 **發佈**。

## NIED K-NET / KiK-net ASCII 波形使用提醒

* 外部 ZIP 或多檔 ASCII 可直接在網頁波形面板匯入（KiK-net 井下 `1` 不與地表 `2` 混算）。
* 建議不將大型原始 NIED 分割檔直接塞進一般 Git 歷史紀錄，改由使用者於本機匯入。
