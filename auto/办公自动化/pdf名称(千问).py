import pdfplumber
import re
def extract_main_title_from_pdf(pdf_path):
    """
    从 PDF 第一页提取“大标题”：
    - 只看第一页
    - 提取所有文本块及其字体大小
    - 过滤掉页眉/页脚（通过 y 坐标）
    - 返回字体最大的非空文本（合并多行）
    """
    with pdfplumber.open(pdf_path) as pdf:
        if not pdf.pages:
            return ""
        page = pdf.pages

        # 获取所有单词及其属性（包括字体大小）
        words = page.extract_words(
            extra_attrs=["fontname", "size"],
            keep_blank_chars=True,
            x_tolerance=3,
            y_tolerance=3
        )

        if not words:
            return ""

        # 估算页面高度，排除页眉页脚（通常标题在上1/3区域）
        page_height = page.height
        title_zone_top = page_height * 0.4  # 只考虑上半部分

        # 过滤：只保留上半区域的文字
        candidate_words = [
            w for w in words
            if w['top'] < title_zone_top and w['size'] > 8  # 排除小字号
        ]

        if not candidate_words:
            return ""

        # 找出最大字体大小
        max_size = max(w['size'] for w in candidate_words)

        # 允许微小误差（比如99%的最大值也算）
        threshold = max_size * 0.95
        title_words = [w for w in candidate_words if w['size'] >= threshold]

        # 按 y 坐标（top）和 x 坐标排序，还原阅读顺序
        title_words.sort(key=lambda w: (w['top'], w['x0']))

        # 合并文本
        title = " ".join(w['text'] for w in title_words).strip()

        # 清理多余空格
        title = re.sub(r'\s+', ' ', title)

        return title


# === 使用示例 ===
pdf_file =r"C:\Users\29787\Desktop\作业1\4.pdf"
title = extract_main_title_from_pdf(pdf_file)
print("提取的大标题：", title)