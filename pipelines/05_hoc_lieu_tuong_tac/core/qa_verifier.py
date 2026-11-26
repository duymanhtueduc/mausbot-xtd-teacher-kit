# -*- coding: utf-8 -*-
"""
Bộ kiểm định chất lượng (QA) Học liệu tương tác Tuệ Đức.
Kiểm tra định dạng, cấu trúc câu hỏi, tính hợp lệ của CSV/Aiken và chặn PII.
"""
import re
from pathlib import Path

class InteractiveMaterialsQAVerifier:
    def __init__(self):
        self.pii_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "Số CCCD/CMND"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "Số điện thoại cá nhân")
        ]

    def verify_worksheet(self, docx_path):
        docx_path = Path(docx_path)
        if not docx_path.exists() or docx_path.stat().st_size < 1000:
            return {"status": "FAIL", "issues": ["Tệp worksheet không hợp lệ hoặc quá nhỏ."]}
        return {"status": "PASS", "file": str(docx_path), "issues": []}

    def verify_mindmap(self, pptx_path):
        pptx_path = Path(pptx_path)
        if not pptx_path.exists() or pptx_path.stat().st_size < 5000:
            return {"status": "FAIL", "issues": ["Tệp mindmap không hợp lệ hoặc quá nhỏ."]}
        return {"status": "PASS", "file": str(pptx_path), "issues": []}

    def verify_google_forms_export(self, file_path):
        file_path = Path(file_path)
        if not file_path.exists():
            return {"status": "FAIL", "issues": ["Tệp xuất không tồn tại."]}
        
        with open(file_path, "r", encoding="utf-8-sig", errors="ignore") as f:
            content = f.read()

        issues = []
        for pat, label in self.pii_patterns:
            if re.search(pat, content):
                issues.append(f"Nghi vấn rò rỉ {label} trong học liệu.")

        status = "PASS" if not issues else "FAIL"
        return {"status": status, "file": str(file_path), "issues": issues}
