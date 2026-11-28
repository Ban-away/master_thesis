# -*- coding: utf-8 -*-
"""图3-1续修：修复“重构误差打分”框并移除旧白色补丁。

直接以论文当前使用的 source.pdf 为基线，删除旧补丁内容层，
仅覆盖该框内部并重排文字；其余模块、公式、连线和字体均保留原矢量对象。
运行：python make_figure.py；依赖 PyMuPDF。
可通过 FIGURE_OUTPUT_DIR 环境变量将候选输出写到其他目录。
"""
from pathlib import Path
import os
import pymupdf

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source.pdf"
OUT = Path(os.environ.get("FIGURE_OUTPUT_DIR", str(HERE.parent))).resolve()
OUT.mkdir(parents=True, exist_ok=True)


def centered_text(page, center_x, baseline_y, text, font_path, font_name,
                  font_size, color):
    font = pymupdf.Font(fontfile=str(font_path))
    width = font.text_length(text, fontsize=font_size)
    page.insert_text(
        (center_x - width / 2, baseline_y), text,
        fontname=font_name, fontfile=str(font_path), fontsize=font_size,
        color=color, overlay=True,
    )


def main():
    doc = pymupdf.open(SOURCE)
    if len(doc) != 1:
        raise RuntimeError("Expected one-page vector source")
    page = doc[0]

    # 基线末尾的内容层是早期覆盖修补：一块超出右侧框线的白底和旧公式。
    # 精确识别并移除该层，避免白块残留；主图形内容层保持不变。
    contents = page.get_contents()
    if len(contents) != 2:
        raise RuntimeError(f"Unexpected source content layers: {contents}")
    patch_stream = doc.xref_stream(contents[1])
    if b"1 1 1 RG 1 1 1 rg B" not in patch_stream or b"Times-Roman" not in patch_stream:
        raise RuntimeError("The trailing content layer is not the expected white patch")
    page.set_contents(contents[0])

    # 原框为 (14,80)-(78,106)。仅覆盖边框以内的文字区域，保留圆角框线。
    page.draw_rect(
        pymupdf.Rect(15.0, 81.0, 77.0, 104.0),
        color=None, fill=(250 / 255, 240 / 255, 238 / 255), overlay=True,
    )
    centered_text(
        page, 46.0, 90.5, "重构误差打分",
        Path(r"C:\Windows\Fonts\msyh.ttc"), "YaHeiRepair", 7.9,
        (34 / 255, 38 / 255, 42 / 255),
    )
    formula = "s=max_i(mean_t s)"
    formula_font = pymupdf.Font("tiro")
    formula_size = 5.8
    formula_width = formula_font.text_length(formula, fontsize=formula_size)
    page.insert_text(
        (46.0 - formula_width / 2, 101.2), formula,
        fontname="tiro", fontsize=formula_size,
        color=(34 / 255, 38 / 255, 42 / 255), overlay=True,
    )

    page.draw_line(
        (16.0, 106.0), (76.0, 106.0),
        color=(168 / 255, 56 / 255, 44 / 255), width=0.8, overlay=True,
    )

    pdf_path = OUT / "fig-framework-arch.pdf"
    if pdf_path.exists():
        pdf_path.unlink()
    doc.subset_fonts()
    doc.save(pdf_path, garbage=4, deflate=True)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(4, 4), alpha=False)
    pix.save(OUT / "fig-framework-arch.png")
    print("saved", pdf_path)
    print("PDF page:", page.rect)
    print("title occurrences:", len(page.search_for("重构误差打分")))
    doc.close()


if __name__ == "__main__":
    main()
