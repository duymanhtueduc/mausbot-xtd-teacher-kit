# -*- coding: utf-8 -*-
"""
Bộ kiểm định chất lượng (QA) Học Liệu Nâng Cao (Pipeline 08).
Kiểm tra các tiêu chuẩn:
1. Rubric: Phải rõ ràng tiêu chí, thang điểm hoặc phân bậc xếp loại.
2. Phân hóa văn bản: Phải thể hiện đủ 3 cấp độ tiếp thu.
3. Grounded Q&A: Phải có trích dẫn đối chiếu nguồn, từ chối bịa ngoài tài liệu.
4. Tiếng Anh CEFR: Khung trình độ chuẩn xác từ A1 đến C2.
"""
import re

VALID_CEFR = ["A1", "A2", "B1", "B2", "C1", "C2"]

class AdvancedMaterialsQAVerifier:
    def __init__(self):
        pass

    def verify_rubric(self, content):
        issues = []
        if "RUBRIC" not in content.upper() and "TIÊU CHÍ ĐÁNH GIÁ" not in content.upper():
            issues.append("Văn bản chưa đúng định dạng bảng tiêu chí đánh giá (Rubric).")
        if "Mức" not in content and "Thang điểm" not in content and "Trọng số" not in content:
            issues.append("Thiếu các cấp độ phân bậc đánh giá hoặc trọng số điểm.")
        status = "PASS" if not issues else "FAIL"
        return {"status": status, "issues": issues}

    def verify_differentiated_text(self, content):
        issues = []
        required_levels = ["CƠ BẢN", "TIÊU CHUẨN", "MỞ RỘNG"]
        for level in required_levels:
            if level not in content.upper():
                issues.append(f"Thiếu cấp độ phân hóa tiếp thu: '{level}'")
        status = "PASS" if not issues else "FAIL"
        return {"status": status, "issues": issues}

    def verify_grounded_qa(self, content):
        issues = []
        if "TÀI LIỆU NGUỒN" not in content.upper() and "CƠ SỞ TRÍCH DẪN" not in content.upper():
            issues.append("Thiếu trích dẫn đối chiếu từ tài liệu ngữ cảnh nguồn.")
        status = "PASS" if not issues else "FAIL"
        return {"status": status, "issues": issues}

    def verify_cefr_materials(self, content, expected_level=None):
        issues = []
        if "CEFR" not in content.upper():
            issues.append("Thiếu thông tin khung năng lực chuẩn CEFR.")
        if expected_level:
            expected_level = expected_level.upper()
            if expected_level not in VALID_CEFR:
                issues.append(f"Trình độ CEFR '{expected_level}' không hợp lệ (hợp lệ: A1-C2).")
            elif expected_level not in content:
                issues.append(f"Văn bản không khớp với trình độ CEFR yêu cầu: '{expected_level}'.")
        status = "PASS" if not issues else "FAIL"
        return {"status": status, "issues": issues}
