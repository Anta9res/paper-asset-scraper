# 论文资产采集工具（paper asset scraper）

实训项目：为 VHR 遥感图像分类论文的训练样本构建提供数据采集支撑。包含两个独立的小工具：

1. **`process_pdf.py`** — 学术 PDF 资产批量提取：一键提取论文全文文本、逐页内嵌图片和表格，输出为结构化目录。
2. **`download_images.py`** — 网络图片批量下载：读取 `image_urls.txt` 中的 URL 列表，按格式自动判断扩展名（jpg/png/gif/webp）批量落盘。

## 用法

```bash
pip install -r requirements.txt   # PyMuPDF, pdfplumber, requests

# 1) PDF 提取（位置参数为 PDF 路径；--no-text / --no-images / --no-tables 可关闭对应提取）
python process_pdf.py paper.pdf

# 2) 批量下载图片（输入 image_urls.txt，输出 images/）
python download_images.py
```

## 目录约定

```text
├── process_pdf.py          # PDF 文本/图片/表格提取
├── download_images.py      # URL 图片批量下载
├── image_urls.txt          # 下载 URL 列表（示例）
└── requirements.txt
```

实际采集产物（论文原文、提取出的图表、训练样本图）不随仓库分发，按上述脚本即可复现。

## 背景

采集目标论文为 *Training Samples Enriching Approach for Classification Improvement of VHR Remote Sensing Image*：从论文中提取图表与文本资产、从相关网页补充图片样本，为后续遥感图像分类的训练样本增强提供素材。

## 环境

- Python 3.8+
- `PyMuPDF (fitz)`、`pdfplumber`、`requests`
