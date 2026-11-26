# -*- coding: utf-8 -*-
"""
Bộ kiểm định chất lượng (QA) Giáo án & Đề kiểm tra Tuệ Đức.
Kiểm tra bắt buộc:
1. Có dòng cảnh báo: 'Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng'.
2. Đủ cấu trúc chuẩn (CV 5512 hoặc Ma trận đề kiểm tra).
3. Không rò rỉ thông tin cá nhân (PII như CCCD, SĐT riêng).
"""
import sys
import re
from pathlib import Path
from docx import Document

REQUIRED_DISCLAIMER_KEYWORD = "Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng"

class LessonExamQAVerifier:
    def __init__(self):
        self.pii_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "Số CCCD/CMND"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "Số điện thoại cá nhân")
        ]

    def verify_docx(self, docx_path, doc_type="lesson_plan"):
        docx_path = Path(docx_path)
        if not docx_path.exists():
            return {"status": "FAIL", "issues": [f"Tệp không tồn tại: {docx_path}"]}

        doc = Document(str(docx_path))
        full_text = []
        for p in doc.paragraphs:
            full_text.append(p.text)
        for tbl in doc.tables:
            for row in tbl.rows:
                for c in row.cells:
                    full_text.append(c.text)
        all_content = "\n".join(full_text)

        issues = []

        # 1. Kiểm tra dòng cảnh báo bắt buộc
        if REQUIRED_DISCLAIMER_KEYWORD not in all_content:
            issues.append(f"THIẾU DÒNG CẢNH BÁO BẮT BUỘC: '{REQUIRED_DISCLAIMER_KEYWORD}'")

        # 2. Kiểm tra cấu trúc theo loại tài liệu
        if doc_type == "lesson_plan":
            required_cv5512 = ["I. MỤC TIÊU", "II. THIẾT BỊ DẠY HỌC", "III. TIẾN TRÌNH DẠY HỌC", "IV. PHỤ LỤC"]
            for sec in required_cv5512:
                if sec not in all_content:
                    issues.append(f"Thiếu phần chuẩn CV 5512: '{sec}'")
        elif doc_type == "exam":
            required_exam = ["MA TRẬN ĐẶC TẢ", "ĐỀ BÀI KIỂM TRA", "ĐÁP ÁN VÀ THANG ĐIỂM"]
            for sec in required_exam:
                if sec not in all_content:
                    issues.append(f"Thiếu phần chuẩn Đề kiểm tra: '{sec}'")

        # 3. Quét PII nhạy cảm
        for pat, label in self.pii_patterns:
            matches = re.findall(pat, all_content)
            if matches:
                issues.append(f"Nghi vấn rò rỉ {label}: {matches}")

        status = "PASS" if not issues else "FAIL"
        return {
            "file": str(docx_path),
            "doc_type": doc_type,
            "status": status,
            "has_mandatory_disclaimer": REQUIRED_DISCLAIMER_KEYWORD in all_content,
            "issues": issues
        }
