# -*- coding: utf-8 -*-
"""
Trình tạo Phiếu Bài Tập / Worksheet học sinh (.docx).
Định dạng A4 chữ sống, bố cục rõ ràng, nhận diện Trường Xanh Tuệ Đức.
"""
import sys
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

class WorksheetBuilder:
    def __init__(self):
        pass

    def build_docx(self, worksheet_data, output_path):
        doc = Document()
        for section in doc.sections:
            section.top_margin = Inches(0.7)
            section.bottom_margin = Inches(0.7)
            section.left_margin = Inches(0.8)
            section.right_margin = Inches(0.8)

        # Header phiếu bài tập
        p_head = doc.add_paragraph()
        r_sc = p_head.add_run(f"HỆ THỐNG TRƯỜNG XANH TUỆ ĐỨC · {worksheet_data.get('school_branch', 'CƠ SỞ TOÀN QUỐC').upper()}\n")
        r_sc.font.name = "Segoe UI"
        r_sc.font.size = Pt(10)
        r_sc.font.bold = True
        r_sc.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

        r_title = p_head.add_run(f"PHIẾU HỌC TẬP & RÈN LUYỆN: {worksheet_data.get('title', 'PHIẾU BÀI TẬP').upper()}\n")
        r_title.font.name = "Segoe UI"
        r_title.font.size = Pt(14)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        # Khung điền thông tin học sinh
        tbl_info = doc.add_table(rows=1, cols=3)
        tbl_info.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl_info.style = 'Table Grid'
        
        c0 = tbl_info.cell(0, 0)
        c0.width = Inches(3.0)
        c0.paragraphs[0].add_run("Họ và tên học sinh: .......................................").font.size = Pt(9.5)
        
        c1 = tbl_info.cell(0, 1)
        c1.width = Inches(1.8)
        c1.paragraphs[0].add_run("Lớp: .............").font.size = Pt(9.5)

        c2 = tbl_info.cell(0, 2)
        c2.width = Inches(2.0)
        c2.paragraphs[0].add_run("Ngày rèn luyện: ..../..../20....").font.size = Pt(9.5)

        doc.add_paragraph()

        # Phần 1: Câu hỏi / Bài tập rèn luyện
        exercises = worksheet_data.get("exercises", [
            {
                "num": 1,
                "title": "Quan sát & Nhận diện tình huống",
                "content": "Đọc tình huống dưới đây và gạch chân các hành động thể hiện phẩm chất 'Vị tha':",
                "sub_items": ["Bạn Nam chia sẻ nửa phần cơm trưa cho bạn cùng bàn bị quên đồ ăn.", "Bạn Mai dũng cảm nhận lỗi khi vô tình làm đổ bình hoa của lớp."]
            },
            {
                "num": 2,
                "title": "Phân tích Nhân - Quả",
                "content": "Hoàn thiện bảng Nhân Quả theo suy nghĩ của em:",
                "is_table": True,
                "table_rows": [
                    ("Hành động (Nhân)", "Kết quả tương ứng (Quả)"),
                    ("Trung thực, không gian lận trong giờ kiểm tra", "................................................................"),
                    ("Kiên trì tập thể dục và đọc sách mỗi ngày", "................................................................")
                ]
            },
            {
                "num": 3,
                "title": "Đúc kết hành động 3 Gốc Rễ",
                "content": "Viết 1 - 2 việc tốt cụ thể em cam kết thực hiện trong tuần này để giúp đỡ gia đình và thầy cô:",
                "lines": 3
            }
        ])

        for ex in exercises:
            p_ex = doc.add_paragraph()
            r_ex = p_ex.add_run(f"Bài {ex['num']}: {ex['title']}\n")
            r_ex.font.name = "Segoe UI"
            r_ex.font.size = Pt(11)
            r_ex.font.bold = True
            r_ex.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

            p_cnt = doc.add_paragraph(ex["content"])
            p_cnt.paragraph_format.left_indent = Inches(0.2)

            if ex.get("sub_items"):
                for it in ex["sub_items"]:
                    p_it = doc.add_paragraph(f"- {it}")
                    p_it.paragraph_format.left_indent = Inches(0.4)

            if ex.get("is_table"):
                t_data = ex["table_rows"]
                tbl = doc.add_table(rows=len(t_data), cols=len(t_data[0]))
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                tbl.style = 'Table Grid'
                for r_idx, r_vals in enumerate(t_data):
                    for col_idx, col_val in enumerate(r_vals):
                        cell = tbl.cell(r_idx, col_idx)
                        if r_idx == 0:
                            set_cell_background(cell, "EEF6F1")
                            cell.paragraphs[0].add_run(col_val).font.bold = True
                        else:
                            cell.paragraphs[0].add_run(col_val)
                doc.add_paragraph()

            if ex.get("lines"):
                for _ in range(ex["lines"]):
                    p_l = doc.add_paragraph(". . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .")
                    p_l.paragraph_format.left_indent = Inches(0.2)

        # Footer
        footer = doc.sections[0].footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_ft = p_ft.add_run("Trường Xanh Tuệ Đức · Phiếu rèn luyện nhân cách")
        r_ft.font.size = Pt(8.5)
        r_ft.font.italic = True

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(output_path))
        return output_path
