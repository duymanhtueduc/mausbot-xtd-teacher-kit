# -*- coding: utf-8 -*-
"""
Trình tạo Đề kiểm tra & Ma trận đặc tả chuẩn Bộ GD&ĐT và Tuệ Đức.
Xuất file Microsoft Word (.docx) chữ sống gồm:
- Ma trận đặc tả kiểm tra (Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao).
- Đề kiểm tra chính thức (Trắc nghiệm + Tự luận).
- Đáp án chi tiết và thang điểm chấm.
BẮT BUỘC có dòng cảnh báo: 'Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng'.
"""
import sys
import os
import json
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

REQUIRED_DISCLAIMER = "LƯU Ý BẮT BUỘC: Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng."

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

class ExamBuilder:
    def __init__(self):
        pass

    def build_docx(self, exam_data, output_path):
        doc = Document()

        for section in doc.sections:
            section.top_margin = Inches(0.79)
            section.bottom_margin = Inches(0.79)
            section.left_margin = Inches(0.98)
            section.right_margin = Inches(0.79)

        # 1. Hộp cảnh báo bắt buộc
        tbl_disc = doc.add_table(rows=1, cols=1)
        tbl_disc.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl_disc.cell(0, 0)
        c.width = Inches(6.5)
        set_cell_background(c, "FAF6ED")
        p_disc = c.paragraphs[0]
        p_disc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_disc = p_disc.add_run(f"⚠️ {REQUIRED_DISCLAIMER}")
        r_disc.font.name = "Segoe UI"
        r_disc.font.size = Pt(10.5)
        r_disc.font.bold = True
        r_disc.font.color.rgb = RGBColor(0xBA, 0x3A, 0x1A)

        doc.add_paragraph()

        # 2. Tiêu đề Đề kiểm tra
        p_head = doc.add_paragraph()
        p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_sc = p_head.add_run(f"TRƯỜNG XANH TUỆ ĐỨC · {exam_data.get('school_branch', 'CƠ SỞ TOÀN QUỐC').upper()}\n")
        r_sc.font.name = "Segoe UI"
        r_sc.font.size = Pt(11)
        r_sc.font.bold = True
        r_sc.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

        r_title = p_head.add_run(f"{exam_data.get('exam_title', 'ĐỀ KIỂM TRA ĐÁNH GIÁ ĐỊNH KỲ').upper()}\n")
        r_title.font.name = "Segoe UI"
        r_title.font.size = Pt(15)
        r_title.font.bold = True
        r_title.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        r_sub = p_head.add_run(f"Môn: {exam_data.get('subject', 'Môn học')} · Khối: {exam_data.get('grade', 'Khối')} · Thời gian làm bài: {exam_data.get('duration_minutes', 45)} phút")
        r_sub.font.name = "Segoe UI"
        r_sub.font.size = Pt(10)
        r_sub.font.italic = True

        doc.add_paragraph()

        # 3. MA TRẬN ĐẶC TẢ ĐỀ KIỂM TRA
        p_m = doc.add_paragraph()
        r_m = p_m.add_run("A. MA TRẬN ĐẶC TẢ ĐỀ KIỂM TRA")
        r_m.font.name = "Segoe UI"
        r_m.font.size = Pt(12)
        r_m.font.bold = True
        r_m.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        matrix = exam_data.get("matrix", [
            {"topic": "Chủ đề 1: Đạo đức & Lối sống", "nb": "2 câu (1.0đ)", "th": "1 câu (1.0đ)", "vd": "1 câu (1.0đ)", "vdc": "0 câu", "total": "3.0đ (30%)"},
            {"topic": "Chủ đề 2: Trí tuệ & Tư duy nhân quả", "nb": "2 câu (1.0đ)", "th": "2 câu (2.0đ)", "vd": "1 câu (1.0đ)", "vdc": "0 câu", "total": "4.0đ (40%)"},
            {"topic": "Chủ đề 3: Nghị lực & Vận dụng đời sống", "nb": "0 câu", "th": "1 câu (1.0đ)", "vd": "1 câu (1.0đ)", "vdc": "1 câu (1.0đ)", "total": "3.0đ (30%)"}
        ])

        tbl_mat = doc.add_table(rows=len(matrix) + 2, cols=6)
        tbl_mat.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl_mat.style = 'Table Grid'

        headers = ["Chủ đề / Mạch nội dung", "Nhận biết (40%)", "Thông hiểu (30%)", "Vận dụng (20%)", "Vận dụng cao (10%)", "Tổng điểm"]
        for c_idx, h_text in enumerate(headers):
            cell = tbl_mat.cell(0, c_idx)
            set_cell_background(cell, "1F8A4C")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(h_text)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.font.size = Pt(9.5)

        for r_idx, row_data in enumerate(matrix, start=1):
            vals = [row_data["topic"], row_data["nb"], row_data["th"], row_data["vd"], row_data["vdc"], row_data["total"]]
            for c_idx, val in enumerate(vals):
                cell = tbl_mat.cell(r_idx, c_idx)
                if r_idx % 2 == 0:
                    set_cell_background(cell, "F9FBF9")
                p = cell.paragraphs[0]
                p.add_run(val).font.size = Pt(9)

        # Dòng tổng cộng ma trận
        total_row = tbl_mat.cell(len(matrix) + 1, 0)
        total_row.paragraphs[0].add_run("TỔNG CỘNG").font.bold = True
        set_cell_background(total_row, "EAEAEA")
        summary_vals = ["4 câu (2.0đ)", "4 câu (4.0đ)", "3 câu (3.0đ)", "1 câu (1.0đ)", "10.0đ (100%)"]
        for c_idx, s_val in enumerate(summary_vals, start=1):
            cell = tbl_mat.cell(len(matrix) + 1, c_idx)
            set_cell_background(cell, "EAEAEA")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(s_val)
            run.font.bold = True
            run.font.size = Pt(9)

        doc.add_paragraph()

        # 4. ĐỀ KIỂM TRA CHÍNH THỨC
        p_ex = doc.add_paragraph()
        r_ex = p_ex.add_run("B. ĐỀ BÀI KIỂM TRA CHÍNH THỨC")
        r_ex.font.name = "Segoe UI"
        r_ex.font.size = Pt(12)
        r_ex.font.bold = True
        r_ex.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        questions = exam_data.get("questions", [
            {
                "num": 1,
                "type": "TRẮC NGHIỆM",
                "text": "Theo triết lý 3 Gốc Rễ, 'Đạo đức' được thể hiện rõ nét nhất qua phẩm chất nào sau đây?",
                "options": ["A. Tình thương và vị tha", "B. Tự cao và kiêu hãnh", "C. Thờ ơ trước khó khăn của bạn bè", "D. Chỉ quan tâm đến lợi ích bản thân"]
            },
            {
                "num": 2,
                "type": "TRẮC NGHIỆM",
                "text": "Tiến trình rèn luyện tư duy sâu sắc để phát triển 'Trí tuệ' gồm 3 bước nào?",
                "options": ["A. Nghe - Nhớ - Chép", "B. Quan sát - Phân tích - Đúc kết", "C. Phán đoán - Bắt chước - Thực hành", "D. Đọc - Thuộc lòng - Nhắc lại"]
            },
            {
                "num": 3,
                "type": "TỰ LUẬN",
                "text": "Em hãy phân tích một tình huống trong đời sống học đường thể hiện phẩm chất 'Dũng cảm' (dám nhận lỗi và bảo vệ lẽ phải). Qua đó, em rút ra bài học gì cho bản thân? (3.0 điểm)"
            }
        ])

        for q in questions:
            p_q = doc.add_paragraph()
            r_qn = p_q.add_run(f"Câu {q['num']} ({q['type']}): ")
            r_qn.font.bold = True
            p_q.add_run(q["text"])
            if "options" in q:
                for opt in q["options"]:
                    doc.add_paragraph(f"    {opt}")

        doc.add_paragraph()

        # 5. ĐÁP ÁN & THANG ĐIỂM
        p_ans = doc.add_paragraph()
        r_ans = p_ans.add_run("C. ĐÁP ÁN VÀ THANG ĐIỂM CHI TIẾT")
        r_ans.font.name = "Segoe UI"
        r_ans.font.size = Pt(12)
        r_ans.font.bold = True
        r_ans.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        answers = exam_data.get("answers", [
            {"num": 1, "key": "A", "score": "0.5 điểm", "note": "Đạo đức là sống có lòng nhân ái, vị tha và trung thực."},
            {"num": 2, "key": "B", "score": "0.5 điểm", "note": "Tiến trình đúng: Quan sát đa chiều -> Phân tích nhân quả -> Đúc kết cốt lõi."},
            {"num": 3, "key": "Tự luận", "score": "3.0 điểm", "note": "Nêu đúng bối cảnh (1.0đ), phân tích hành động dũng cảm (1.0đ), bài học chuyển hóa bản thân sâu sắc (1.0đ)."}
        ])

        tbl_ans = doc.add_table(rows=len(answers) + 1, cols=4)
        tbl_ans.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl_ans.style = 'Table Grid'
        ans_headers = ["Câu số", "Đáp án / Hướng dẫn chấm", "Điểm số", "Tiêu chí chấm chi tiết"]
        for c_idx, h_text in enumerate(ans_headers):
            cell = tbl_ans.cell(0, c_idx)
            set_cell_background(cell, "1E3A5F")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(h_text)
            run.font.bold = True
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            run.font.size = Pt(9.5)

        for r_idx, a_data in enumerate(answers, start=1):
            vals = [f"Câu {a_data['num']}", a_data["key"], a_data["score"], a_data["note"]]
            for c_idx, val in enumerate(vals):
                cell = tbl_ans.cell(r_idx, c_idx)
                p = cell.paragraphs[0]
                p.add_run(val).font.size = Pt(9)

        # Footer
        footer = doc.sections[0].footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_ft = p_ft.add_run(f"Trường Xanh Tuệ Đức · Đề kiểm tra & Ma trận đặc tả | {REQUIRED_DISCLAIMER}")
        r_ft.font.size = Pt(8.5)
        r_ft.font.italic = True
        r_ft.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(output_path))
        return output_path
