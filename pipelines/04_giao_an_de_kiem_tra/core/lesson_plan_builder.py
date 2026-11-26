# -*- coding: utf-8 -*-
"""
Trình tạo Kế hoạch bài dạy (Giáo án) chuẩn Công văn 5512/BGDĐT.
Xuất file Microsoft Word (.docx) chữ sống, định dạng chuẩn Tuệ Đức.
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
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

REQUIRED_DISCLAIMER = "LƯU Ý BẮT BUỘC: Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng."

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

class LessonPlanBuilder:
    def __init__(self, template_path=None):
        if template_path is None:
            template_path = Path(__file__).resolve().parent.parent / "templates" / "cv5512_template.json"
        with open(template_path, "r", encoding="utf-8") as f:
            self.template = json.load(f)

    def build_docx(self, plan_data, output_path):
        doc = Document()

        # Cài đặt lề trang A4 chuẩn (Top 2cm, Bottom 2cm, Left 2.5cm, Right 2cm)
        for section in doc.sections:
            section.top_margin = Inches(0.79)
            section.bottom_margin = Inches(0.79)
            section.left_margin = Inches(0.98)
            section.right_margin = Inches(0.79)

        # 1. Hộp cảnh báo bắt buộc (Disclaimer Banner)
        tbl_disc = doc.add_table(rows=1, cols=1)
        tbl_disc.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl_disc.cell(0, 0)
        c.width = Inches(6.5)
        set_cell_background(c, "FAF6ED")  # Màu kem Tuệ Đức
        p_disc = c.paragraphs[0]
        p_disc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_disc = p_disc.add_run(f"⚠️ {REQUIRED_DISCLAIMER}")
        r_disc.font.name = "Segoe UI"
        r_disc.font.size = Pt(10.5)
        r_disc.font.bold = True
        r_disc.font.color.rgb = RGBColor(0xBA, 0x3A, 0x1A)  # Màu đỏ cam cảnh báo

        doc.add_paragraph()  # Dòng trống

        # 2. Tiêu ngữ trường & Tên bài
        p_school = doc.add_paragraph()
        p_school.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_sc = p_school.add_run(f"HỆ THỐNG TRƯỜNG XANH TUỆ ĐỨC · {plan_data.get('school_branch', 'CƠ SỞ TOÀN QUỐC').upper()}\n")
        r_sc.font.name = "Segoe UI"
        r_sc.font.size = Pt(10)
        r_sc.font.bold = True
        r_sc.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

        r_dept = p_school.add_run(f"Tổ chuyên môn: {plan_data.get('department', 'Tổ chuyên môn')} | Giáo viên: {plan_data.get('teacher_name', 'Giáo viên Tuệ Đức')}")
        r_dept.font.name = "Segoe UI"
        r_dept.font.size = Pt(9.5)
        r_dept.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

        p_title = doc.add_paragraph()
        p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_t1 = p_title.add_run("KẾ HOẠCH BÀI DẠY (GIÁO ÁN)\n")
        r_t1.font.name = "Segoe UI"
        r_t1.font.size = Pt(16)
        r_t1.font.bold = True
        r_t1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        r_t2 = p_title.add_run(f"BÀI: {plan_data.get('lesson_title', 'TÊN BÀI HỌC').upper()}\n")
        r_t2.font.name = "Segoe UI"
        r_t2.font.size = Pt(14)
        r_t2.font.bold = True
        r_t2.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

        r_meta = p_title.add_run(f"Môn học: {plan_data.get('subject', 'Môn học')} · Khối lớp: {plan_data.get('grade', 'Khối')} · Thời lượng: {plan_data.get('duration', '1 tiết (45 phút)')}")
        r_meta.font.name = "Segoe UI"
        r_meta.font.size = Pt(10)
        r_meta.font.italic = True

        doc.add_paragraph()

        # 3. Nội dung theo khung chuẩn CV 5512
        # PHẦN I
        p_i = doc.add_paragraph()
        r_i = p_i.add_run("I. MỤC TIÊU BÀI HỌC")
        r_i.font.name = "Segoe UI"
        r_i.font.size = Pt(12)
        r_i.font.bold = True
        r_i.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        p_i1 = doc.add_paragraph()
        p_i1.add_run("1. Kiến thức:\n").font.bold = True
        p_i1.add_run(plan_data.get("objectives_knowledge", "Học sinh hiểu rõ các khái niệm, quy luật và bản chất nội dung bài học."))

        p_i2 = doc.add_paragraph()
        p_i2.add_run("2. Năng lực:\n").font.bold = True
        p_i2.add_run(f"- Năng lực chung: {plan_data.get('objectives_general_competencies', 'Tự chủ và tự học, giao tiếp và hợp tác, giải quyết vấn đề sáng tạo.')}\n")
        p_i2.add_run(f"- Năng lực đặc thù: {plan_data.get('objectives_subject_competencies', 'Vận dụng kiến thức môn học vào thực tế.')}")

        p_i3 = doc.add_paragraph()
        p_i3.add_run("3. Phẩm chất (Tích hợp 3 Gốc Rễ Tuệ Đức):\n").font.bold = True
        p_i3.add_run(f"• Đạo đức (Tình thương & Vị tha): {plan_data.get('qualities_ethics', 'Yêu thương, tương trợ bạn bè, trung thực trong học tập.')}\n")
        p_i3.add_run(f"• Trí tuệ (Hiểu biết sâu sắc): {plan_data.get('qualities_wisdom', 'Tư duy đa chiều, phân tích nhân quả, tự đúc kết bài học.')}\n")
        p_i3.add_run(f"• Nghị lực (Dũng - Nhẫn - Tĩnh): {plan_data.get('qualities_grit', 'Kiên trì làm bài tập khó, vượt qua trở ngại, điềm tĩnh thảo luận.')}")

        # PHẦN II
        p_ii = doc.add_paragraph()
        r_ii = p_ii.add_run("\nII. THIẾT BỊ DẠY HỌC VÀ HỌC LIỆU")
        r_ii.font.name = "Segoe UI"
        r_ii.font.size = Pt(12)
        r_ii.font.bold = True
        r_ii.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        doc.add_paragraph(f"- Giáo viên: {plan_data.get('equipment_teacher', 'Kế hoạch bài dạy, bài giảng PowerPoint 16:9, máy chiếu, phiếu học tập.')}")
        doc.add_paragraph(f"- Học sinh: {plan_data.get('equipment_student', 'Sách giáo khoa, vở ghi chép rèn luyện, đồ dùng học tập theo yêu cầu.')}")

        # PHẦN III: TIẾN TRÌNH DẠY HỌC (4 HOẠT ĐỘNG CHUẨN CV 5512)
        p_iii = doc.add_paragraph()
        r_iii = p_iii.add_run("\nIII. TIẾN TRÌNH DẠY HỌC")
        r_iii.font.name = "Segoe UI"
        r_iii.font.size = Pt(12)
        r_iii.font.bold = True
        r_iii.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        activities = plan_data.get("activities", [
            {
                "name": "Hoạt động 1: Xác định vấn đề / Khởi động (5 phút)",
                "goal": "Tạo tâm thế tích cực, kết nối tri thức thực tế với bài học mới.",
                "content": "Quan sát tình huống hoặc xem video ngắn mở đầu.",
                "product": "Câu trả lời phỏng đoán ban đầu của học sinh.",
                "execution": "Giáo viên nêu câu hỏi gợi mở -> Học sinh thảo luận cặp đôi -> Giáo viên dẫn dắt vào bài."
            },
            {
                "name": "Hoạt động 2: Hình thành kiến thức mới (20 phút)",
                "goal": "Học sinh khám phá và đúc kết nội dung trọng tâm theo tiến trình Quan sát - Phân tích - Đúc kết.",
                "content": "Nghiên cứu tài liệu, thảo luận nhóm để tìm ra bản chất quy luật.",
                "product": "Sơ đồ đúc kết hoặc câu trả lời hoàn chỉnh trong phiếu học tập.",
                "execution": "Giao nhiệm vụ nhóm -> Học sinh trao đổi và ghi nhận -> Đại diện nhóm trình bày -> Giáo viên chuẩn hóa kiến thức."
            },
            {
                "name": "Hoạt động 3: Luyện tập (12 phút)",
                "goal": "Củng cố kiến thức và rèn luyện kỹ năng giải quyết bài tập.",
                "content": "Hoàn thành các bài tập ứng dụng cơ bản và nâng cao trong phiếu học tập.",
                "product": "Bài làm cụ thể của từng học sinh trên vở/phiếu.",
                "execution": "Học sinh làm việc độc lập -> Trao đổi chéo bài -> Giáo viên chữa bài mẫu và đúc kết lưu ý."
            },
            {
                "name": "Hoạt động 4: Vận dụng (8 phút)",
                "goal": "Mở rộng và chuyển hóa kiến thức vào đời sống hàng ngày theo 3 gốc rễ.",
                "content": "Thực hiện hành động cụ thể ở gia đình hoặc trường lớp thể hiện lòng biết ơn và tính trách nhiệm.",
                "product": "Bản cam kết hành động hoặc nhật ký rèn luyện cá nhân.",
                "execution": "Giáo viên giao nhiệm vụ về nhà -> Hướng dẫn tiêu chí hoàn thành -> Đánh giá trong tiết học sau."
            }
        ])

        for act in activities:
            p_act = doc.add_paragraph()
            r_act = p_act.add_run(f"• {act['name']}")
            r_act.font.name = "Segoe UI"
            r_act.font.size = Pt(11)
            r_act.font.bold = True
            r_act.font.color.rgb = RGBColor(0x1F, 0x8A, 0x4C)

            # Bảng tiến trình 4 bước chuẩn 5512
            tbl_act = doc.add_table(rows=4, cols=2)
            tbl_act.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl_act.style = 'Table Grid'
            steps = [
                ("a) Mục tiêu", act.get("goal", "")),
                ("b) Nội dung", act.get("content", "")),
                ("c) Sản phẩm", act.get("product", "")),
                ("d) Tổ chức thực hiện", act.get("execution", ""))
            ]
            for s_idx, (s_name, s_val) in enumerate(steps):
                c_lbl = tbl_act.cell(s_idx, 0)
                c_lbl.width = Inches(1.8)
                set_cell_background(c_lbl, "F0F4F8")
                c_lbl.paragraphs[0].add_run(s_name).font.bold = True

                c_val = tbl_act.cell(s_idx, 1)
                c_val.width = Inches(4.7)
                c_val.paragraphs[0].add_run(s_val)

            doc.add_paragraph()

        # PHẦN IV
        p_iv = doc.add_paragraph()
        r_iv = p_iv.add_run("IV. PHỤ LỤC & ĐIỀU CHỈNH SAU BÀI DẠY")
        r_iv.font.name = "Segoe UI"
        r_iv.font.size = Pt(12)
        r_iv.font.bold = True
        r_iv.font.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)

        doc.add_paragraph(f"- Phiếu học tập đính kèm: {plan_data.get('appendix', 'Phiếu học tập số 01 kèm bài giảng.')}")
        doc.add_paragraph(f"- Rút kinh nghiệm của giáo viên: {plan_data.get('teacher_notes', 'Nội dung tiếp thu tốt, cần tăng thời lượng thảo luận nhóm.')}")

        # Footer nhắc nhở
        footer = doc.sections[0].footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_ft = p_ft.add_run(f"Trường Xanh Tuệ Đức · Giáo án CV 5512 | {REQUIRED_DISCLAIMER}")
        r_ft.font.size = Pt(8.5)
        r_ft.font.italic = True
        r_ft.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        doc.save(str(output_path))
        return output_path
