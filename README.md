# PUMA F1 27FW 坐定單（經銷線上訂貨＋Excel 訂單本）

Ferrari＋McLaren 27FW 分站特別版（Replica／Fanwear Special Edition H2）預訂。13 款色／13 款，**不限數量**，經銷商下單後業務彙整向原廠下單。

架構照 PUMA F1 27SS 現貨站（`puma-f1-27ss-stock-order`，2XU H2-27／DSTC 架構），拿掉現貨扣量。交接規則看 DSTC repo 的 `ORDER_SYSTEMS_HANDOFF.md`（唯一正本）。

## 檔案

| 檔案 | 說明 |
|---|---|
| `index.html` | 前台（單一檔）。由 2XU 的 index.html 經 `tools/adapt_from_2xu.py` 產生，不要直接改，改腳本再重跑 |
| `config.js` | `SUBMIT_URL`。留空＝傳單模式 |
| `data.js` | `window.SDR_ITEMS`，一筆＝一個款色 |
| `imgs.js`、`big/` | 商品圖（型錄裁切）縮圖與大圖、型錄整頁 `pg_<deck>_<頁>.jpg` |
| `rp.js` | 型錄頁對照（卡片「型錄頁」按鈕） |
| `apps-script/Code.gs` | 收單程式，由 `tools/adapt_codegs.py` 從 2XU 版產生 |
| `tools/build_data.py` | Excel＋型錄 PDF → data.js、imgs.js、rp.js、big/ |
| `tools/zh.json` | 品名、說明繁中翻譯（人工） |

## 來源（Drive「New 27FW_Ferrari&McLaren RPFW SE H2」）

- `27FW_Ferrari&McLaren RPFW SE H2_NTD Pricing.xlsx`：款號、尺寸、上市日、台幣建議售價
- `27AW Scuderia Ferrari Replica Specials_No Prices.pdf`、`27AW McLaren Replica Fanwear Specials H2_No Prices.pdf`：商品圖、材質、說明

```
# sources/ 放 f1.xlsx、sf.pdf、mcl.pdf
pdftoppm -r 120 -jpeg sources/sf.pdf sources/hi/sf; pdftoppm -r 120 -jpeg sources/mcl.pdf sources/hi/mcl
python3 tools/build_data.py sources
python3 tools/adapt_from_2xu.py
python3 tools/adapt_codegs.py
```

## 待確認

- 交單折數未確認，暫用 5 折（交單檔總表 B4 可改）。
- 701247708 SF 巴西站 Hamilton 網帽：Excel 寫 Puma Black，型錄寫「001 - Vine」，網站照 Excel，卡片有註明。
- 701247583 SF 新加坡站 Leclerc 帽：兩邊都寫 Puma Black，但型錄模糊圖是淺色。
- 除墨西哥站兩款外，原廠型錄圖都是保密模糊圖。
- 訂單編號前綴 `PF1F27-`，localStorage 前綴 `pf1-27fw-`／`pf1f-`。
