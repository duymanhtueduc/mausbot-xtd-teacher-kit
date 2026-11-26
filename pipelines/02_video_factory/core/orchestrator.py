# -*- coding: utf-8 -*-
"""Bộ điều phối trung tâm (Central Pipeline Orchestrator) — Quản lý 6 vai agent trong MausBot Video Factory."""
import os
import sys
import json
import time
import hashlib
import subprocess
from pathlib import Path
from typing import Dict, Any, List, Optional

try:
    from ..adapters.local_template_adapter import LocalTemplateAdapter
    from ..adapters.ai_provider_adapter import AIProviderAdapter
    from .qa_verifier import QAVerifier
except (ImportError, ValueError):
    try:
        from adapters.local_template_adapter import LocalTemplateAdapter
        from adapters.ai_provider_adapter import AIProviderAdapter
        from core.qa_verifier import QAVerifier
    except (ImportError, ValueError):
        # Fallback when imported from root or test
        parent_dir = Path(__file__).resolve().parent.parent
        sys.path.insert(0, str(parent_dir))
        from adapters.local_template_adapter import LocalTemplateAdapter
        from adapters.ai_provider_adapter import AIProviderAdapter
        from core.qa_verifier import QAVerifier


class VideoFactoryOrchestrator:
    """Bộ điều phối sản xuất video bài giảng tự động cho giáo viên."""

    def __init__(self, workspace_dir: Path, config_type: str = "local",
                 ffmpeg_path: str = "ffmpeg", ffprobe_path: str = "ffprobe"):
        self.workspace_dir = Path(workspace_dir)
        self.workspace_dir.mkdir(parents=True, exist_ok=True)
        self.config_type = config_type
        self.ffmpeg = ffmpeg_path
        self.ffprobe = ffprobe_path

        # Khởi tạo adapter hình ảnh theo cấu hình
        if config_type == "paid_provider":
            self.visual_adapter = AIProviderAdapter("openai_dalle3")
        else:
            self.visual_adapter = LocalTemplateAdapter()

        self.qa_verifier = QAVerifier(ffprobe_path=self.ffprobe)

    def prepare_jobs(self, scenes: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Tạo danh sách công việc chuẩn hóa (Scene Jobs)."""
        jobs = []
        for idx, scene in enumerate(scenes, start=1):
            job = {
                "scene_id": idx,
                "title": scene.get("title", f"Cảnh {idx}"),
                "text": scene.get("text", "").strip(),
                "duration_est": scene.get("duration", 5.0),
                "status": "READY"
            }
            jobs.append(job)

        jobs_file = self.workspace_dir / "jobs.json"
        with open(jobs_file, "w", encoding="utf-8") as f:
            json.dump({"scenes": jobs, "total": len(jobs)}, f, indent=2, ensure_ascii=False)

        return {"status": "SUCCESS", "jobs_file": str(jobs_file), "total_jobs": len(jobs)}
