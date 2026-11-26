# -*- coding: utf-8 -*-
"""
Agent 2: Personal Distiller (Chưng cất tri thức cá nhân).
Chuyển đổi bản khai hồ sơ thô và giáo án thành các Đơn vị Tri thức Độc lập (Atomic Knowledge Units).
"""
import re
from pathlib import Path

class PersonalDistiller:
    def __init__(self):
        pass

    def distill_profile_to_atomic_units(self, profile_text):
        """
        Bóc tách hồ sơ thành các khối tri thức có cấu trúc:
        - Triết lý giảng dạy
        - Quy trình thực hành chuẩn (SOP)
        - Ngân hàng bài học tình huống
        """
        units = []
        
        # 1. Trích xuất thông tin chung
        name_match = re.search(r"Họ và tên:\s*([^\n\r]+)", profile_text)
        teacher_name = name_match.group(1).strip() if name_match else "Giáo viên Tuệ Đức"
        
        dept_match = re.search(r"Tổ chuyên môn / Khối lớp:\s*([^\n\r]+)", profile_text)
        department = dept_match.group(1).strip() if dept_match else "Tổ chuyên môn"

        # 2. Bóc tách Quy trình làm việc
        proc_match = re.search(r"## 3\. QUY TRÌNH LÀM VIỆC NGÀY & TUẦN([\s\S]*?)## 4\.", profile_text)
        if proc_match and len(proc_match.group(1).strip()) > 30:
            units.append({
                "unit_id": f"SOP-{re.sub(r'[^a-zA-Z0-9]', '', teacher_name)[:10]}-01",
                "type": "WORKFLOW_SOP",
                "title": f"Quy trình giảng dạy chuẩn · {teacher_name}",
                "author": teacher_name,
                "department": department,
                "content": proc_match.group(1).strip(),
                "scope": "DEPARTMENT"
            })

        # 3. Bóc tách Tình huống sư phạm
        case_match = re.search(r"## 5\. NGÂN HÀNG TÌNH HUỐNG SƯ PHẠM THỰC TẾ([\s\S]*?)## 6\.", profile_text)
        if case_match and len(case_match.group(1).strip()) > 30:
            units.append({
                "unit_id": f"CASE-{re.sub(r'[^a-zA-Z0-9]', '', teacher_name)[:10]}-01",
                "type": "PEDAGOGICAL_CASE",
                "title": f"Tình huống sư phạm nhân cách · {teacher_name}",
                "author": teacher_name,
                "department": department,
                "content": case_match.group(1).strip(),
                "scope": "SCHOOL"
            })

        # 4. Bóc tách Phương pháp 3 Gốc Rễ
        method_match = re.search(r"## 2\. KHUNG NĂNG LỰC CỐT LÕI & TRIẾT LÝ GIẢNG DẠY([\s\S]*?)## 3\.", profile_text)
        if method_match and len(method_match.group(1).strip()) > 30:
            units.append({
                "unit_id": f"METHOD-{re.sub(r'[^a-zA-Z0-9]', '', teacher_name)[:10]}-01",
                "type": "CORE_METHODOLOGY",
                "title": f"Phương pháp lồng ghép 3 Gốc Rễ · {teacher_name}",
                "author": teacher_name,
                "department": department,
                "content": method_match.group(1).strip(),
                "scope": "SCHOOL"
            })

        return units
