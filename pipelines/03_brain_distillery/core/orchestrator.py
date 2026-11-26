# -*- coding: utf-8 -*-
"""
Agent 1: Distillery Orchestrator (Điều phối chưng cất tri thức 3 cấp).
Quản lý hàng đợi tiếp nhận hồ sơ thầy cô, phân bổ tiến trình và theo dõi báo cáo tiến độ.
"""
import sys
import json
from pathlib import Path
from datetime import datetime

class DistilleryOrchestrator:
    def __init__(self, workspace_root=None):
        self.workspace_root = Path(workspace_root) if workspace_root else Path.cwd()
        self.queue_file = self.workspace_root / "distillery_queue.json"
        self._init_queue()

    def _init_queue(self):
        if not self.queue_file.exists():
            with open(self.queue_file, "w", encoding="utf-8") as f:
                json.dump({"pending": [], "processing": [], "completed": [], "rejected": []}, f, indent=2, ensure_ascii=False)

    def enqueue_profile(self, teacher_name, department, profile_path):
        with open(self.queue_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        job_id = f"DISTILL-{datetime.now().strftime('%Y%m%d%H%M%S')}-{len(data['pending']) + 1:02d}"
        job = {
            "job_id": job_id,
            "teacher_name": teacher_name,
            "department": department,
            "profile_path": str(profile_path),
            "created_at": datetime.now().isoformat(),
            "status": "PENDING"
        }
        data["pending"].append(job)
        
        with open(self.queue_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            
        return job

    def get_queue_status(self):
        with open(self.queue_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return {
            "total_pending": len(data["pending"]),
            "total_processing": len(data["processing"]),
            "total_completed": len(data["completed"]),
            "total_rejected": len(data["rejected"])
        }
