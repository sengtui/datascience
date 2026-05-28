# 使用 PDFSAM Basic 來切割大的PDF 檔案

PDFsam Basic 用法大概是這樣：

下載安裝
到 PDFsam Basic 下載。選 Basic 就好，它是免費版。

開啟後選功能
常用的是這幾個：

Split：把 PDF 依頁數、每幾頁、指定頁碼拆開
Split by bookmarks：依 PDF 書籤/章節拆開，最適合資料手冊
Extract：只抽出某些頁面
Merge：把多個 PDF 合併
依章節拆資料手冊
如果你的 PDF 左側有目錄書籤：

打開 PDFsam
選 Split by bookmarks
把 PDF 拖進去
設定 bookmark level，通常先選 Level 1
選輸出資料夾
按 Run
如果沒有書籤
改用 Split：

先看目錄頁，記下每章起始頁碼
在 Split 裡選 Split after the following page numbers
輸入像這樣：12, 38, 74, 121
按 Run

拆完後建議把檔名改成清楚的章節名，例如：

01_Overview.pdf
02_Installation.pdf
03_Configuration.pdf
04_API_Reference.pdf

# 把 PDF 變成 MarkDown
NotebookLM 最喜歡的不是「漂亮排版」，而是 乾淨、有結構、可搜尋的文字。所以把 PDF 變成 NotebookLM 友善格式，通常目標是：

每章 PDF
→ 每章 Markdown / TXT / Google Doc
→ 保留標題階層、頁碼、表格文字、章節摘要

工具選擇

如果 PDF 本身是文字版：

pymupdf4llm input.pdf > output.md
或用 Docling：

docling input.pdf --to md

在每個 Markdown 開頭加 metadata
很有用，NotebookLM 之後回答時比較容易定位：

```
# Installation

Source file: 02_installation.pdf
Original pages: 13-42
Document type: product manual

## Short Summary

This chapter explains installation requirements, wiring, setup steps, and first-time configuration.
```
