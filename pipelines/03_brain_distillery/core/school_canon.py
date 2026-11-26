# -*- coding: utf-8 -*-
"""
Agent 4: School Canon Consolidator (Tổng hợp Kho Tri Thức Chuẩn Toàn Trường).
Tích hợp các tri thức đã được thẩm định vào Bộ Não Thứ 2 của trường,
tạo mục lục tra cứu chéo (Cross-Index) và chỉ mục tìm kiếm cho 200 thầy cô.
"""
from pathlib import Path
import json
from datetime import datetime

class SchoolCanonConsolidator:
    def __init__(self, canon_dir):
        self.canon_dir = Path(canon_dir)
        self.canon_dir.mkdir(parents=True, exist_ok=True)
        self.index_file = self.canon_dir / "SCHOOL_CANON_INDEX.md"

    def integrate_unit(self, unit):
        unit_id = unit["unit_id"]
        filename = f"{unit_id}.md"
        target_path = self.canon_dir / filename

        md_content = f"""# {unit['title']}
- **Mã tri thức:** `{unit_id}`
- **Tác giả:** {unit['author']}
- **Tổ chuyên môn:** {unit['department']}
- **Phạm vi lưu hành:** {unit['scope']}
- **Ngày tích hợp:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Trạng thái thẩm định:** {unit.get('gate_status', 'APPROVED')}

---

## Nội dung tri thức đúc kết
{unit['content']}
"""
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(md_content)

        self._update_index(unit)
        return target_path

    def _update_index(self, unit):
        entry = f"- [{unit['unit_id']}]({unit['unit_id']}.md) · **{unit['title']}** — *{unit['author']} ({unit['department']})*\n"
        if not self.index_file.exists():
            header = "# KHO TRI THỨC CHUẨN TRƯỜNG XANH TUỆ ĐỨC (SCHOOL CANON)\n\n"
            with open(self.index_file, "w", encoding="utf-8") as f:
                f.write(header + entry)
        else:
            with open(self.index_file, "a", encoding="utf-8") as f:
                f.write(entry)
