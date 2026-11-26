# -*- coding: utf-8 -*-
"""
Trình tạo Sơ đồ Tư duy (Mindmap / Concept Map) tự động (.pptx).
Tái dùng engine python-pptx, tỷ lệ 16:9 widescreen, chữ sống 100%, phong cách Tuệ Đức.
"""
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

XTD_GREEN    = RGBColor(0x1F, 0x8A, 0x4C)
XTD_NAVY     = RGBColor(0x1E, 0x3A, 0x5F)
XTD_CREAM    = RGBColor(0xFA, 0xF6, 0xED)
XTD_WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
XTD_AMBER    = RGBColor(0xE0, 0x79, 0x3E)
XTD_BORDER   = RGBColor(0xDC, 0xE4, 0xEC)

class MindmapBuilder:
    def __init__(self):
        pass

    def build_pptx(self, mindmap_data, output_path):
        prs = Presentation()
        prs.slide_width = Inches(13.333)
        prs.slide_height = Inches(7.5)
        blank_layout = prs.slide_layouts[6]

        slide = prs.slides.add_slide(blank_layout)

        # Nền kem dịu
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = XTD_CREAM
        bg.line.fill.background()

        # Banner nhận diện trên cùng
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.3))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = XTD_GREEN
        top_bar.line.fill.background()

        # Tiêu đề Mindmap
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.8))
        tf_t = title_box.text_frame
        p_t = tf_t.paragraphs[0]
        p_t.text = f"SƠ ĐỒ TƯ DUY: {mindmap_data.get('title', 'TỔNG KẾT TRI THỨC BÀI HỌC').upper()}"
        p_t.font.name = "Segoe UI"
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = XTD_NAVY

        # 1. NÚT TRUNG TÂM (ROOT NODE)
        root_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.6), Inches(3.2), Inches(2.2))
        root_box.fill.solid()
        root_box.fill.fore_color.rgb = XTD_NAVY
        root_box.line.color.rgb = XTD_GREEN
        root_box.line.width = Pt(2)
        tf_root = root_box.text_frame
        tf_root.word_wrap = True
        tf_root.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_r = tf_root.paragraphs[0]
        p_r.alignment = PP_ALIGN.CENTER
        p_r.text = mindmap_data.get("root_label", "3 GỐC RỄ NHÂN CÁCH")
        p_r.font.name = "Segoe UI"
        p_r.font.size = Pt(18)
        p_r.font.bold = True
        p_r.font.color.rgb = XTD_WHITE

        # 2. CÁC NHÁNH CẤP 1 & CẤP 2 (BRANCH NODES)
        branches = mindmap_data.get("branches", [
            {
                "branch_title": "ĐẠO ĐỨC (Vị tha)",
                "color": XTD_GREEN,
                "items": ["Yêu thương vạn vật", "Trung thực lời nói & việc làm", "Sẵn lòng sẻ chia"]
            },
            {
                "branch_title": "TRÍ TUỆ (Hiểu biết đúng)",
                "color": XTD_NAVY,
                "items": ["Quan sát đa chiều", "Phân tích nhân quả", "Đúc kết cốt lõi"]
            },
            {
                "branch_title": "NGHỊ LỰC (Dũng - Nhẫn - Tĩnh)",
                "color": XTD_AMBER,
                "items": ["Dũng cảm làm việc khó", "Nhẫn nại kiên trì", "Điềm tĩnh trước áp lực"]
            }
        ])

        start_y = 1.6
        gap_y = 1.8
        for b_idx, b in enumerate(branches):
            cur_y = start_y + (b_idx * gap_y)
            # Nhánh chính (Branch box)
            b_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.5), Inches(cur_y), Inches(3.0), Inches(1.4))
            b_box.fill.solid()
            b_box.fill.fore_color.rgb = b.get("color", XTD_GREEN)
            b_box.line.fill.background()
            tf_b = b_box.text_frame
            tf_b.word_wrap = True
            tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
            p_b = tf_b.paragraphs[0]
            p_b.alignment = PP_ALIGN.CENTER
            p_b.text = b["branch_title"]
            p_b.font.name = "Segoe UI"
            p_b.font.size = Pt(14)
            p_b.font.bold = True
            p_b.font.color.rgb = XTD_WHITE

            # Các nhánh con (Leaf items card)
            leaf_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.0), Inches(cur_y), Inches(4.5), Inches(1.4))
            leaf_box.fill.solid()
            leaf_box.fill.fore_color.rgb = XTD_WHITE
            leaf_box.line.color.rgb = XTD_BORDER
            leaf_box.line.width = Pt(1)
            tf_l = leaf_box.text_frame
            tf_l.word_wrap = True
            for i_idx, item in enumerate(b.get("items", [])):
                p_i = tf_l.paragraphs[0] if i_idx == 0 else tf_l.add_paragraph()
                p_i.text = f"•  {item}"
                p_i.font.name = "Segoe UI"
                p_i.font.size = Pt(12)
                p_i.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        prs.save(str(output_path))
        return output_path
