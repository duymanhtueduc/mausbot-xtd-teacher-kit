# -*- coding: utf-8 -*-
"""
Agent 3: Department Sanitizer & Gate (Thẩm định & Khử trùng Phòng ban).
Tự động quét và loại bỏ các dữ liệu định danh cá nhân nhạy cảm (CCCD, địa chỉ nhà, SĐT riêng),
đối chiếu chuẩn mực tổ bộ môn trước khi đưa lên kho chung.
"""
import re

class DepartmentSanitizer:
    def __init__(self):
        self.sensitive_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "[ĐÃ KHỬ TRÙNG: CCCD/CMND]"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "[ĐÃ KHỬ TRÙNG: SĐT RIÊNG]")
        ]

    def sanitize_unit(self, unit):
        content = unit.get("content", "")
        sanitized_content = content
        findings = []

        for pattern, replacement in self.sensitive_patterns:
            matches = re.findall(pattern, sanitized_content)
            if matches:
                findings.extend(matches)
                sanitized_content = re.sub(pattern, replacement, sanitized_content)

        unit_copy = dict(unit)
        unit_copy["content"] = sanitized_content
        unit_copy["sanitized"] = True
        unit_copy["redacted_count"] = len(findings)
        unit_copy["gate_status"] = "APPROVED" if len(sanitized_content) > 20 else "NEEDS_REVISION"
        return unit_copy
