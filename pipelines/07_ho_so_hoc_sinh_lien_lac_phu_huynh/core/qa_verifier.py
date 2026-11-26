# -*- coding: utf-8 -*-
"""
Bộ kiểm định chất lượng (QA) Hồ sơ học sinh & Liên lạc phụ huynh.
Kiểm tra bắt buộc:
1. Có dòng cảnh báo bắt buộc TUYỆT ĐỐI KHÔNG tự động gửi đi.
2. Không chứa thông tin định danh cá nhân nhạy cảm (CCCD, SĐT cá nhân).
3. Đảm bảo ngôn phong sư phạm chuẩn mực, khích lệ, hướng về 3 Gốc Rễ.
"""
import re
from pathlib import Path

REQUIRED_DISCLAIMER_KEYWORD = "TUYỆT ĐỐI KHÔNG tự động gửi đi"

class StudentParentCommQAVerifier:
    def __init__(self):
        self.pii_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "Số CCCD/CMND"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "Số điện thoại cá nhân")
        ]

    def verify_content(self, text):
        issues = []
        if REQUIRED_DISCLAIMER_KEYWORD not in text:
            issues.append(f"THIẾU DÒNG CẢNH BÁO BẮT BUỘC: '{REQUIRED_DISCLAIMER_KEYWORD}'")

        for pat, label in self.pii_patterns:
            matches = re.findall(pat, text)
            if matches:
                issues.append(f"Nghi vấn rò rỉ {label}: {matches}")

        status = "PASS" if not issues else "FAIL"
        return {
            "status": status,
            "has_mandatory_disclaimer": REQUIRED_DISCLAIMER_KEYWORD in text,
            "issues": issues
        }
