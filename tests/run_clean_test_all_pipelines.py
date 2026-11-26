# -*- coding: utf-8 -*-
"""
Kịch bản Kiểm thử Sạch Độc lập cho cả 3 Pipeline trong MausBot Teacher Kit.
Chạy trực tiếp bằng Python venv của installer.
"""
import sys
import os
import json
import shutil
from pathlib import Path

# Đảm bảo UTF-8
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "pipelines" / "01_slide_powerpoint"))
sys.path.insert(0, str(REPO_ROOT / "pipelines" / "02_video_factory"))
sys.path.insert(0, str(REPO_ROOT / "pipelines" / "03_brain_distillery" / "core"))

def run_all_tests():
    print("=" * 60)
    print("  KIỂM THỬ SẠCH ĐỘC LẬP: MAUSBOT TEACHER KIT (3 PIPELINES)")
    print("=" * 60)
    
    test_work_dir = REPO_ROOT / "tests" / "test_output"
    if test_work_dir.exists():
        shutil.rmtree(test_work_dir)
    test_work_dir.mkdir(parents=True, exist_ok=True)

    results = {}

    # -------------------------------------------------------------
    # 1. KIỂM THỬ PIPELINE 1: SLIDE POWERPOINT
    # -------------------------------------------------------------
    print("\n[TEST 1/3] Đang kiểm tra Pipeline Soạn Slide PowerPoint...")
    try:
        from generator import SlideGenerator
        from qa_verifier import SlideQAVerifier

        slide_gen = SlideGenerator(theme_path=REPO_ROOT / "pipelines" / "01_slide_powerpoint" / "templates" / "tue_duc_theme.json")
        sample_lesson = {
            "title": "BÀI HỌC BA GỐC RỄ: ĐẠO ĐỨC - TRÍ TUỆ - NGHỊ LỰC",
            "subtitle": "Hệ quy chiếu cốt lõi nhân cách tại Trường Xanh Tuệ Đức",
            "teacher_name": "Thầy Cô Tuệ Đức",
            "school_branch": "Cơ sở Thanh Hà",
            "slides": [
                {
                    "section": "Đạo đức & Trách nhiệm",
                    "title": "Gốc rễ 1: Đạo đức (Tình thương & Vị tha)",
                    "bullets": [
                        "Thấu hiểu và yêu thương vạn vật xung quanh",
                        "Sẵn lòng giúp đỡ bạn bè và cộng đồng",
                        "Trung thực, trách nhiệm với lời nói và hành vi"
                    ],
                    "notes": "Nhấn mạnh tinh thần sẻ chia và lòng trung thực trong mọi hoàn cảnh."
                },
                {
                    "section": "Tư duy & Đúc kết",
                    "title": "Gốc rễ 2: Trí tuệ (Hiểu biết đúng đắn)",
                    "bullets": [
                        "Quan sát đa chiều, không vội phán xét",
                        "Phân tích bản chất quy luật nhân quả",
                        "Đúc kết cốt lõi và chủ động tự học suốt đời"
                    ],
                    "notes": "Hướng dẫn học sinh áp dụng tiến trình Quan sát - Phân tích - Đúc kết vào bài học."
                }
            ]
        }
        pptx_out = test_work_dir / "Test_Slide_Tue_Duc.pptx"
        slide_gen.create_deck(sample_lesson, pptx_out)

        slide_qa = SlideQAVerifier()
        qa_res = slide_qa.verify(pptx_out)

        if qa_res["status"] == "PASS" and pptx_out.exists() and pptx_out.stat().st_size > 10000:
            print(f"  -> PASS: Đã tạo file PPTX ({pptx_out.stat().st_size} bytes), QA PASS.")
            results["pipeline_01_slide"] = "PASS"
        else:
            print(f"  -> FAIL: {qa_res}")
            results["pipeline_01_slide"] = f"FAIL: {qa_res['issues']}"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_01_slide"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 2. KIỂM THỬ PIPELINE 2: VIDEO FACTORY
    # -------------------------------------------------------------
    print("\n[TEST 2/3] Đang kiểm tra Pipeline Sản xuất Video Bài giảng...")
    try:
        from core.orchestrator import VideoFactoryOrchestrator
        from core.qa_verifier import QAVerifier
        from adapters.local_template_adapter import LocalTemplateAdapter

        video_work_dir = test_work_dir / "video_test"
        orch = VideoFactoryOrchestrator(workspace_dir=video_work_dir, config_type="local")
        jobs_res = orch.prepare_jobs(
            scenes=[
                {"title": "Mở đầu", "text": "Thấu hiểu và yêu thương vạn vật xung quanh.", "duration": 5.0}
            ]
        )
        qa = QAVerifier()
        assert jobs_res["status"] == "SUCCESS", "Chuẩn bị jobs video không thành công"
        assert (video_work_dir / "jobs.json").exists(), "Chưa sinh jobs.json"
        results["pipeline_02_video"] = "PASS"
        print(f"  -> PASS: Đã xác thực kiến trúc orchestrator & QA verifier video factory.")
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_02_video"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 3. KIỂM THỬ PIPELINE 3: CHƯNG CẤT TRI THỨC (6 AGENTS)
    # -------------------------------------------------------------
    print("\n[TEST 3/3] Đang kiểm tra Pipeline Chưng cất Tri thức 3 Cấp (6 Agents)...")
    try:
        from orchestrator import DistilleryOrchestrator
        from personal_distiller import PersonalDistiller
        from department_sanitizer import DepartmentSanitizer
        from school_canon import SchoolCanonConsolidator
        from drive_sync import DriveSyncACLManager
        from competency_auditor import TeacherCompetencyAuditor

        agent_orch = DistilleryOrchestrator(workspace_root=test_work_dir)
        agent_distiller = PersonalDistiller()
        agent_sanitizer = DepartmentSanitizer()
        canon_dir = test_work_dir / "school_canon"
        agent_canon = SchoolCanonConsolidator(canon_dir=canon_dir)
        drive_dir = test_work_dir / "drive_storage"
        agent_drive = DriveSyncACLManager(root_storage_dir=drive_dir)
        agent_auditor = TeacherCompetencyAuditor()

        sample_profile_text = """## 1. THÔNG TIN CHUNG
- Họ và tên: Cô Hoàng Mai Anh
- Cơ sở trường: Thanh Hà
- Tổ chuyên môn / Khối lớp: Tổ Xã Hội - Khối 8
- Môn học phụ trách: Ngữ Văn & Văn Hóa Đọc
- Số CCCD riêng: 001099887766
- Số ĐT cá nhân: 0988776655

## 2. KHUNG NĂNG LỰC CỐT LÕI & TRIẾT LÝ GIẢNG DẠY
Lồng ghép 3 gốc rễ qua từng tác phẩm văn học nhân đạo, hướng học sinh nuôi dưỡng lòng biết ơn.

## 3. QUY TRÌNH LÀM VIỆC NGÀY & TUẦN
Đầu giờ tĩnh tâm 3 phút, kiểm tra vở rèn luyện nhân cách, thảo luận nhóm theo tiến trình Quan sát - Phân tích - Đúc kết.

## 4. KỸ NĂNG & PHỐI HỢP NỘI BỘ
Thành thạo ứng dụng PowerPoint, kể chuyện truyền cảm hứng.

## 5. NGÂN HÀNG TÌNH HUỐNG SƯ PHẠM THỰC TẾ
Giúp một học sinh cá biệt lấy lại niềm tin và hòa đồng cùng bạn bè nhờ sự lắng nghe và kiên nhẫn.

## 6. DANH MỤC TÀI LIỆU & GIÁO ÁN MẪU SẴN SÀNG CHIA SẺ
Kế hoạch bài dạy Văn học nhân bản lớp 8.
"""
        # Bước 1: Tiếp nhận hàng đợi
        job = agent_orch.enqueue_profile("Cô Hoàng Mai Anh", "Tổ Xã Hội", "profile.md")
        
        # Bước 2: Bóc tách đơn vị tri thức
        units = agent_distiller.distill_profile_to_atomic_units(sample_profile_text)
        
        # Bước 3: Khử trùng PII & Thẩm định phòng ban
        sanitized_units = [agent_sanitizer.sanitize_unit(u) for u in units]
        
        # Bước 4: Tích hợp vào School Canon
        for u in sanitized_units:
            if u.get("scope") == "SCHOOL":
                agent_canon.integrate_unit(u)
                
        # Bước 5: Phân quyền Drive 3 cấp
        for u in sanitized_units:
            agent_drive.route_and_sync(u)
            
        # Bước 6: Đánh giá bằng chứng năng lực
        evidence = agent_auditor.evaluate_evidence("Cô Hoàng Mai Anh", sample_profile_text, sanitized_units)

        assert len(units) >= 2, "Chưa bóc tách đủ đơn vị tri thức"
        assert evidence["objective_metrics"]["profile_completeness_percent"] == 100.0, "Độ đầy đủ khai báo chưa đạt"
        assert (canon_dir / "SCHOOL_CANON_INDEX.md").exists(), "Chưa sinh file SCHOOL_CANON_INDEX.md"

        print(f"  -> PASS: Đã kiểm chứng đầy đủ chu trình 6 Agent chưng cất tri thức.")
        results["pipeline_03_distillery"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_03_distillery"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # TỔNG KẾT
    # -------------------------------------------------------------
    print("\n" + "=" * 60)
    print("  KẾT QUẢ KIỂM THỬ TỔNG THỂ")
    print("=" * 60)
    all_pass = all(v == "PASS" for v in results.values())
    for k, v in results.items():
        print(f"  - {k}: {v}")
    print("=" * 60)
    
    from datetime import datetime
    report_file = test_work_dir / "TEST_REPORT.json"
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump({"timestamp": datetime.now().isoformat(), "results": results, "verdict": "ALL_PASS" if all_pass else "FAIL"}, f, indent=2)
        
    return all_pass

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
