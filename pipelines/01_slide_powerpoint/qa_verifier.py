# -*- coding: utf-8 -*-
"""
Bộ kiểm định chất lượng (QA) Slide Bài giảng Tuệ Đức.
"""
import sys
import re
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt

class SlideQAVerifier:
    def __init__(self, min_body_pt=16, min_title_pt=24):
        self.min_body_pt = min_body_pt
        self.min_title_pt = min_title_pt
        self.pii_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "Số CCCD/CMND"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "Số điện thoại cá nhân")
        ]

    def verify(self, pptx_path):
        prs = Presentation(str(pptx_path))
        slides = list(prs.slides)
        total_slides = len(slides)
        issues = []
        notes_count = 0

        if total_slides < 2:
            issues.append("Bộ slide quá ngắn (dưới 2 trang bao gồm trang bìa).")

        for idx, slide in enumerate(slides, start=1):
            if slide.has_notes_slide:
                nt = slide.notes_slide.notes_text_frame.text.strip()
                if len(nt) > 10:
                    notes_count += 1

            for shape in slide.shapes:
                if not shape.has_text_frame:
                    continue
                for p in shape.text_frame.paragraphs:
                    text = p.text.strip()
                    if not text:
                        continue
                    # Quét PII nhạy cảm
                    for pat, label in self.pii_patterns:
                        if re.search(pat, text):
                            issues.append(f"Trang {idx}: Nghi vấn lộ {label} trong đoạn '{text[:30]}...'")

        status = "PASS" if not issues else "FAIL"
        return {
            "file": str(pptx_path),
            "total_slides": total_slides,
            "slides_with_notes": notes_count,
            "status": status,
            "issues": issues
        }
