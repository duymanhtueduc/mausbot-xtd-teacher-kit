# -*- coding: utf-8 -*-
"""
Trình tạo Slide Bài giảng Tuệ Đức (python-pptx).
Tạo file .pptx 16:9 widescreen, chữ sống 100%, ghi chú bài giảng (Presenter Notes) đầy đủ.
"""
import sys
import os
import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return RGBColor(*(int(hex_str[i:i+2], 16) for i in (0, 2, 4)))

class SlideGenerator:
    def __init__(self, theme_path=None):
        if theme_path is None:
            theme_path = Path(__file__).parent / "templates" / "tue_duc_theme.json"
        
        with open(theme_path, "r", encoding="utf-8") as f:
            self.theme = json.load(f)
            
        c = self.theme["colors"]
        self.c_green = hex_to_rgb(c["primary_green"])
        self.c_navy = hex_to_rgb(c["primary_navy"])
        self.c_cream = hex_to_rgb(c["background_cream"])
        self.c_white = hex_to_rgb(c["card_white"])
        self.c_border = hex_to_rgb(c["card_border"])
        self.c_amber = hex_to_rgb(c["accent_amber"])
        self.c_dark = hex_to_rgb(c["text_dark"])
        self.c_muted = hex_to_rgb(c["text_muted"])
        
        self.font_heading = self.theme["fonts"]["heading"]
        self.font_body = self.theme["fonts"]["body"]

    def create_deck(self, lesson_data, output_path):
        prs = Presentation()
        dim = self.theme["dimensions"]
        prs.slide_width = Inches(dim["width_inches"])
        prs.slide_height = Inches(dim["height_inches"])
        blank_layout = prs.slide_layouts[6]

        # 1. Slide bìa
        s_title = prs.slides.add_slide(blank_layout)
        bg = s_title.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = self.c_cream
        bg.line.fill.background()

        top_bar = s_title.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.4))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = self.c_green
        top_bar.line.fill.background()

        school_box = s_title.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(0.6))
        tf_sc = school_box.text_frame
        p_sc = tf_sc.paragraphs[0]
        school_branch = lesson_data.get("school_branch", "HỆ THỐNG TRƯỜNG TOÀN QUỐC")
        p_sc.text = f"TRƯỜNG XANH TUỆ ĐỨC · {school_branch.upper()}"
        p_sc.font.name = self.font_heading
        p_sc.font.size = Pt(14)
        p_sc.font.bold = True
        p_sc.font.color.rgb = self.c_green

        title_box = s_title.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.333), Inches(2.2))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = lesson_data.get("title", "BÀI GIẢNG ĐIỆN TỬ")
        p_t.font.name = self.font_heading
        p_t.font.size = Pt(38)
        p_t.font.bold = True
        p_t.font.color.rgb = self.c_navy

        subtitle = lesson_data.get("subtitle", "")
        if subtitle:
            p_sub = tf_t.add_paragraph()
            p_sub.text = subtitle
            p_sub.font.name = self.font_body
            p_sub.font.size = Pt(20)
            p_sub.font.color.rgb = self.c_muted
            p_sub.space_before = Pt(14)

        tbox = s_title.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(5.2), Inches(7.0), Inches(1.2))
        tbox.fill.solid()
        tbox.fill.fore_color.rgb = self.c_white
        tbox.line.color.rgb = self.c_green
        tbox.line.width = Pt(1.5)
        tf_tbox = tbox.text_frame
        tf_tbox.vertical_anchor = MSO_ANCHOR.MIDDLE
        p_inst = tf_tbox.paragraphs[0]
        teacher = lesson_data.get("teacher_name", "Giáo viên Tuệ Đức")
        p_inst.text = f"Giáo viên giảng dạy: {teacher}"
        p_inst.font.name = self.font_heading
        p_inst.font.size = Pt(16)
        p_inst.font.bold = True
        p_inst.font.color.rgb = self.c_navy

        # 2. Slide nội dung
        slides = lesson_data.get("slides", [])
        for idx, s in enumerate(slides, start=1):
            slide = prs.slides.add_slide(blank_layout)

            bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
            bg.fill.solid()
            bg.fill.fore_color.rgb = self.c_cream
            bg.line.fill.background()

            top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.2))
            top_bar.fill.solid()
            top_bar.fill.fore_color.rgb = self.c_green
            top_bar.line.fill.background()

            header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.2))
            tf_h = header_box.text_frame
            tf_h.word_wrap = True
            
            p_chip = tf_h.paragraphs[0]
            p_chip.text = f"PHẦN {idx}: {s.get('section', 'NỘI DUNG TRỌNG TÂM').upper()}"
            p_chip.font.name = self.font_heading
            p_chip.font.size = Pt(12)
            p_chip.font.bold = True
            p_chip.font.color.rgb = self.c_amber

            p_st = tf_h.add_paragraph()
            p_st.text = s.get('title', f"Nội dung {idx}")
            p_st.font.name = self.font_heading
            p_st.font.size = Pt(26)
            p_st.font.bold = True
            p_st.font.color.rgb = self.c_navy
            p_st.space_before = Pt(4)

            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
            card.fill.solid()
            card.fill.fore_color.rgb = self.c_white
            card.line.color.rgb = self.c_border
            card.line.width = Pt(1)

            content_box = slide.shapes.add_textbox(Inches(1.2), Inches(2.1), Inches(10.933), Inches(4.2))
            tf_c = content_box.text_frame
            tf_c.word_wrap = True

            bullets = s.get('bullets', [])
            for b_idx, b_text in enumerate(bullets):
                p_b = tf_c.paragraphs[0] if b_idx == 0 else tf_c.add_paragraph()
                p_b.text = f"•  {b_text}"
                p_b.font.name = self.font_body
                p_b.font.size = Pt(18)
                p_b.font.color.rgb = self.c_dark
                p_b.space_before = Pt(14)
                p_b.line_spacing = 1.3

            footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.8), Inches(11.733), Inches(0.4))
            tf_f = footer_box.text_frame
            p_f = tf_f.paragraphs[0]
            p_f.text = f"Trường Xanh Tuệ Đức · Slide bài giảng điện tử · Trang {idx + 1}"
            p_f.font.name = self.font_body
            p_f.font.size = Pt(11)
            p_f.font.color.rgb = self.c_muted

            notes = s.get('notes', '')
            if notes:
                notes_slide = slide.notes_slide
                notes_slide.notes_text_frame.text = f"GHI CHÚ BÀI GIẢNG DÀNH CHO THẦY CÔ:\n\n{notes}"

        prs.save(str(output_path))
        return output_path
