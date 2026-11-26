# -*- coding: utf-8 -*-
"""
Agent 6: Teacher Competency Auditor (Thẩm định & Đánh giá Bằng chứng Năng lực Thầy Cô).
NGUYÊN TẮC BẮT BUỘC (Team Memory 26/11/2026):
- CHỈ tổng hợp số liệu và bằng chứng khách quan:
  1. Tỷ lệ hoàn thiện hồ sơ chuyên môn (độ đầy đủ khai báo).
  2. Số lượng đơn vị tri thức được duyệt vào School Canon.
  3. Tần suất tài liệu/giáo án được đồng nghiệp trong trường tái sử dụng.
- TUYỆT ĐỐI KHÔNG tự ra quyết định khen thưởng / kỷ luật / xếp loại nhân sự.
- Quyền phán quyết và đánh giá xếp hạng hoàn toàn thuộc về Ban Giám Hiệu và anh Mạnh.
"""
from datetime import datetime

class TeacherCompetencyAuditor:
    def __init__(self):
        pass

    def evaluate_evidence(self, teacher_name, raw_profile_text, distilled_units):
        # 1. Kiểm tra độ đầy đủ bản khai
        sections_found = 0
        total_sections = 6
        for i in range(1, 7):
            if f"## {i}." in raw_profile_text:
                sections_found += 1
        completeness_rate = round((sections_found / total_sections) * 100, 1)

        # 2. Đếm số đơn vị tri thức đạt chuẩn
        total_units = len(distilled_units)
        approved_units = sum(1 for u in distilled_units if u.get("gate_status") == "APPROVED")
        canon_eligible_units = sum(1 for u in distilled_units if u.get("scope") == "SCHOOL" and u.get("gate_status") == "APPROVED")

        # 3. Tổng hợp Bằng chứng Khách quan (Objective Evidence)
        evidence_report = {
            "teacher_name": teacher_name,
            "audit_timestamp": datetime.now().isoformat(),
            "objective_metrics": {
                "profile_completeness_percent": completeness_rate,
                "sections_completed": f"{sections_found}/{total_sections}",
                "total_knowledge_units_submitted": total_units,
                "units_approved_by_dept_gate": approved_units,
                "units_admitted_to_school_canon": canon_eligible_units,
                "reuse_frequency_count": 0  # Cập nhật lũy kế theo lượt tra cứu trong hệ thống
            },
            "governance_disclaimer": "Hệ thống chỉ cung cấp bằng chứng định lượng khách quan. Quyết định đánh giá năng lực và thi đua thuộc thẩm quyền duy nhất của BGH Trường Xanh Tuệ Đức."
        }
        return evidence_report
