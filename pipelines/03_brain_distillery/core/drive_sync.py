# -*- coding: utf-8 -*-
"""
Agent 5: Drive Sync & ACL Manager (Đồng bộ & Phân quyền Drive 3 Cấp).
Phân luồng và điều phối tài liệu vào 3 cấp lưu trữ:
- Cấp 1 (Cá nhân): Bản thảo gốc, ghi chép riêng của thầy cô (Private).
- Cấp 2 (Tổ / Phòng ban): SOP giảng dạy, biên bản sinh hoạt tổ, giáo án dùng chung nội bộ tổ.
- Cấp 3 (Toàn trường): Bài học tình huống tiêu biểu, cẩm nang 3 Gốc Rễ, tài liệu được duyệt vào School Canon.
Tự động chặn PII hoặc tài liệu chưa qua thẩm định khi đồng bộ lên Cấp 2 và Cấp 3.
"""
from pathlib import Path
import shutil

class DriveSyncACLManager:
    def __init__(self, root_storage_dir):
        self.root_storage = Path(root_storage_dir)
        self.level_1_personal = self.root_storage / "01_CANHAN_PRIVATE"
        self.level_2_dept = self.root_storage / "02_PHONGBAN_SHARED"
        self.level_3_school = self.root_storage / "03_TOANTRUONG_CANON"
        
        for p in [self.level_1_personal, self.level_2_dept, self.level_3_school]:
            p.mkdir(parents=True, exist_ok=True)

    def route_and_sync(self, unit, source_file_path=None):
        scope = unit.get("scope", "PERSONAL").upper()
        sanitized = unit.get("sanitized", False)
        gate_status = unit.get("gate_status", "PENDING")

        # Rào chắn bảo mật: Không cho phép lên Cấp 2 hoặc 3 nếu chưa khử trùng PII hoặc chưa duyệt
        if scope in ["DEPARTMENT", "SCHOOL"] and (not sanitized or gate_status != "APPROVED"):
            target_dir = self.level_1_personal / unit.get("department", "Chung")
            final_scope = "PERSONAL_FALLBACK_SAFETY"
        elif scope == "SCHOOL":
            target_dir = self.level_3_school / unit.get("department", "Chung")
            final_scope = "SCHOOL"
        elif scope == "DEPARTMENT":
            target_dir = self.level_2_dept / unit.get("department", "Chung")
            final_scope = "DEPARTMENT"
        else:
            target_dir = self.level_1_personal / unit.get("department", "Chung")
            final_scope = "PERSONAL"

        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / f"{unit['unit_id']}.md"
        
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(f"# {unit['title']}\n\n{unit['content']}\n")

        return {
            "unit_id": unit["unit_id"],
            "requested_scope": scope,
            "assigned_scope": final_scope,
            "synced_path": str(target_path)
        }
