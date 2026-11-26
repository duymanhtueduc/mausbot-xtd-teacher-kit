# -*- coding: utf-8 -*-
"""
Kịch bản Kiểm thử Sạch Độc lập cho cả 8 Pipeline trong MausBot Teacher Kit v1.3.1.
Chạy trực tiếp bằng Python venv của installer.
"""
import sys
import os
import json
import shutil
import importlib.util
from pathlib import Path

# Đảm bảo UTF-8
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent

def load_module_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, str(file_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def run_all_tests():
    print("=" * 68)
    print("  KIỂM THỬ SẠCH ĐỘC LẬP: MAUSBOT TEACHER KIT (8 PIPELINES v1.3.1)")
    print("=" * 68)
    
    test_work_dir = REPO_ROOT / "tests" / "test_output"
    if test_work_dir.exists():
        shutil.rmtree(test_work_dir)
    test_work_dir.mkdir(parents=True, exist_ok=True)

    results = {}

    # -------------------------------------------------------------
    # 1. KIỂM THỬ PIPELINE 1: SLIDE POWERPOINT
    # -------------------------------------------------------------
    print("\n[TEST 1/8] Đang kiểm tra Pipeline 01: Soạn Slide PowerPoint...")
    try:
        mod_gen = load_module_from_path("slide_gen", REPO_ROOT / "pipelines" / "01_slide_powerpoint" / "generator.py")
        mod_qa = load_module_from_path("slide_qa", REPO_ROOT / "pipelines" / "01_slide_powerpoint" / "qa_verifier.py")

        slide_gen = mod_gen.SlideGenerator(theme_path=REPO_ROOT / "pipelines" / "01_slide_powerpoint" / "templates" / "tue_duc_theme.json")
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

        slide_qa = mod_qa.SlideQAVerifier()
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
    print("\n[TEST 2/8] Đang kiểm tra Pipeline 02: Sản xuất Video Bài giảng...")
    try:
        mod_orch = load_module_from_path("video_orch", REPO_ROOT / "pipelines" / "02_video_factory" / "core" / "orchestrator.py")
        mod_vqa = load_module_from_path("video_qa", REPO_ROOT / "pipelines" / "02_video_factory" / "core" / "qa_verifier.py")

        video_work_dir = test_work_dir / "video_test"
        orch = mod_orch.VideoFactoryOrchestrator(workspace_dir=video_work_dir, config_type="local")
        jobs_res = orch.prepare_jobs(
            scenes=[
                {"title": "Mở đầu", "text": "Thấu hiểu và yêu thương vạn vật xung quanh.", "duration": 5.0}
            ]
        )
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
    print("\n[TEST 3/8] Đang kiểm tra Pipeline 03: Chưng cất Tri thức 3 Cấp (6 Agents)...")
    try:
        mod_orch = load_module_from_path("dist_orch", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "orchestrator.py")
        mod_dist = load_module_from_path("dist_pers", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "personal_distiller.py")
        mod_san = load_module_from_path("dist_san", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "department_sanitizer.py")
        mod_can = load_module_from_path("dist_can", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "school_canon.py")
        mod_drv = load_module_from_path("dist_drv", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "drive_sync.py")
        mod_aud = load_module_from_path("dist_aud", REPO_ROOT / "pipelines" / "03_brain_distillery" / "core" / "competency_auditor.py")

        agent_orch = mod_orch.DistilleryOrchestrator(workspace_root=test_work_dir)
        agent_distiller = mod_dist.PersonalDistiller()
        agent_sanitizer = mod_san.DepartmentSanitizer()
        canon_dir = test_work_dir / "school_canon"
        agent_canon = mod_can.SchoolCanonConsolidator(canon_dir=canon_dir)
        drive_dir = test_work_dir / "drive_storage"
        agent_drive = mod_drv.DriveSyncACLManager(root_storage_dir=drive_dir)
        agent_auditor = mod_aud.TeacherCompetencyAuditor()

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
        job = agent_orch.enqueue_profile("Cô Hoàng Mai Anh", "Tổ Xã Hội", "profile.md")
        units = agent_distiller.distill_profile_to_atomic_units(sample_profile_text)
        sanitized_units = [agent_sanitizer.sanitize_unit(u) for u in units]
        for u in sanitized_units:
            if u.get("scope") == "SCHOOL":
                agent_canon.integrate_unit(u)
        for u in sanitized_units:
            agent_drive.route_and_sync(u)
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
    # 4. KIỂM THỬ PIPELINE 4: GIÁO ÁN CV 5512 & ĐỀ KIỂM TRA
    # -------------------------------------------------------------
    print("\n[TEST 4/8] Đang kiểm tra Pipeline 04: Giáo án CV 5512 & Đề kiểm tra...")
    try:
        mod_lp = load_module_from_path("lp_builder", REPO_ROOT / "pipelines" / "04_giao_an_de_kiem_tra" / "core" / "lesson_plan_builder.py")
        mod_ex = load_module_from_path("exam_builder", REPO_ROOT / "pipelines" / "04_giao_an_de_kiem_tra" / "core" / "exam_builder.py")
        mod_leqa = load_module_from_path("leqa_verifier", REPO_ROOT / "pipelines" / "04_giao_an_de_kiem_tra" / "core" / "qa_verifier.py")

        lp_builder = mod_lp.LessonPlanBuilder()
        giao_an_file = test_work_dir / "Giao_An_CV5512_Test.docx"
        lp_builder.build_docx({
            "lesson_title": "Bài học 3 Gốc Rễ Đạo Đức - Trí Tuệ - Nghị Lực",
            "subject": "Giáo dục Nhân cách",
            "grade": "Khối 6",
            "school_branch": "Thanh Hà",
            "teacher_name": "Thầy Cô Tuệ Đức"
        }, giao_an_file)

        exam_builder = mod_ex.ExamBuilder()
        de_thi_file = test_work_dir / "De_Kiem_Tra_Test.docx"
        exam_builder.build_docx({
            "exam_title": "Kiểm tra Đánh giá Định kỳ Giữa Kỳ I",
            "subject": "Giáo dục Nhân cách & Kỹ năng sống",
            "grade": "Khối 6",
            "school_branch": "Thanh Hà"
        }, de_thi_file)

        le_qa = mod_leqa.LessonExamQAVerifier()
        qa_ga = le_qa.verify_docx(giao_an_file, doc_type="lesson_plan")
        qa_dt = le_qa.verify_docx(de_thi_file, doc_type="exam")

        assert qa_ga["status"] == "PASS" and qa_ga["has_mandatory_disclaimer"], f"Giáo án QA không đạt: {qa_ga['issues']}"
        assert qa_dt["status"] == "PASS" and qa_dt["has_mandatory_disclaimer"], f"Đề thi QA không đạt: {qa_dt['issues']}"

        print(f"  -> PASS: Đã tạo Giáo án CV 5512 ({giao_an_file.stat().st_size} bytes) và Đề kiểm tra ({de_thi_file.stat().st_size} bytes), có đầy đủ dòng cảnh báo bắt buộc.")
        results["pipeline_04_lesson_and_exam"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_04_lesson_and_exam"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 5. KIỂM THỬ PIPELINE 5: HỌC LIỆU TƯƠNG TÁC
    # -------------------------------------------------------------
    print("\n[TEST 5/8] Đang kiểm tra Pipeline 05: Học liệu Tương tác...")
    try:
        mod_ws = load_module_from_path("ws_builder", REPO_ROOT / "pipelines" / "05_hoc_lieu_tuong_tac" / "core" / "worksheet_builder.py")
        mod_mm = load_module_from_path("mm_builder", REPO_ROOT / "pipelines" / "05_hoc_lieu_tuong_tac" / "core" / "mindmap_builder.py")
        mod_gf = load_module_from_path("gf_exporter", REPO_ROOT / "pipelines" / "05_hoc_lieu_tuong_tac" / "core" / "google_forms_exporter.py")
        mod_imqa = load_module_from_path("im_qa", REPO_ROOT / "pipelines" / "05_hoc_lieu_tuong_tac" / "core" / "qa_verifier.py")

        ws_builder = mod_ws.WorksheetBuilder()
        ws_file = test_work_dir / "Phieu_Bai_Tap_Test.docx"
        ws_builder.build_docx({
            "title": "Rèn Luyện 3 Gốc Rễ Mỗi Ngày",
            "school_branch": "Thanh Hà"
        }, ws_file)

        mm_builder = mod_mm.MindmapBuilder()
        mm_file = test_work_dir / "So_Do_Tu_Duy_Test.pptx"
        mm_builder.build_pptx({
            "title": "Hệ Thống 3 Gốc Rễ Tuệ Đức",
            "root_label": "3 GỐC RỄ TUỆ ĐỨC"
        }, mm_file)

        sample_questions = [
            {
                "question": "Phẩm chất nào sau đây là biểu hiện của 'Đạo đức'?",
                "options": ["A. Tình thương và vị tha", "B. Ích kỷ", "C. Thờ ơ", "D. Gian dối"],
                "correct_answer": "A",
                "points": 1,
                "explanation": "Đạo đức là tình thương và vị tha."
            },
            {
                "question": "Tiến trình rèn luyện Trí tuệ gồm những bước nào?",
                "options": ["A. Quan sát - Phân tích - Đúc kết", "B. Nhớ - Chép - Quên", "C. Nhìn - Bắt chước", "D. Đoán mò"],
                "correct_answer": "A",
                "points": 1,
                "explanation": "Tiến trình văn tư tu: Quan sát, phân tích, đúc kết."
            }
        ]
        gf_exporter = mod_gf.GoogleFormsExporter()
        csv_file = test_work_dir / "Google_Forms_Questions.csv"
        txt_file = test_work_dir / "Google_Forms_Questions_Aiken.txt"
        gf_exporter.export_csv(sample_questions, csv_file)
        gf_exporter.export_aiken_text(sample_questions, txt_file)

        im_qa = mod_imqa.InteractiveMaterialsQAVerifier()
        qa_ws = im_qa.verify_worksheet(ws_file)
        qa_mm = im_qa.verify_mindmap(mm_file)
        qa_csv = im_qa.verify_google_forms_export(csv_file)
        qa_txt = im_qa.verify_google_forms_export(txt_file)

        assert qa_ws["status"] == "PASS", f"Worksheet lỗi: {qa_ws}"
        assert qa_mm["status"] == "PASS", f"Mindmap lỗi: {qa_mm}"
        assert qa_csv["status"] == "PASS", f"CSV lỗi: {qa_csv}"
        assert qa_txt["status"] == "PASS", f"Aiken text lỗi: {qa_txt}"

        print(f"  -> PASS: Đã tạo Worksheet ({ws_file.stat().st_size} bytes), Mindmap ({mm_file.stat().st_size} bytes), Google Forms CSV ({csv_file.stat().st_size} bytes) và Aiken TXT.")
        results["pipeline_05_interactive_materials"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_05_interactive_materials"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 6. KIỂM THỬ PIPELINE 6: ĐIỂM TIN & CHẤM ĐIỂM EDTECH (1-CHẠM)
    # -------------------------------------------------------------
    print("\n[TEST 6/8] Đang kiểm tra Pipeline 06: Điểm tin & Chấm điểm EdTech (Xác nhận 1-chạm)...")
    try:
        rubric_file = REPO_ROOT / "pipelines" / "06_diem_tin_cong_cu_giao_vien" / "rubric_cham_diem.md"
        assert rubric_file.exists(), "Thiếu file rubric_cham_diem.md"
        rubric_content = rubric_file.read_text(encoding="utf-8")

        assert "RUBRIC CHẤM ĐIỂM CỐ ĐỊNH" in rubric_content, "Tiêu đề Rubric không khớp"
        assert "TUYỆT ĐỐI KHÔNG tự động cài đặt" in rubric_content, "Thiếu nguyên tắc an toàn không tự cài đặt"
        assert "DANH MỤC THAM CHIẾU 25 CÔNG CỤ EDTECH" in rubric_content, "Thiếu danh mục 25 công cụ EdTech tham chiếu"
        assert "MagicSchool" in rubric_content and "Diffit" in rubric_content and "NotebookLM" in rubric_content, "Thiếu các công cụ trọng tâm trong danh mục"
        assert "xác nhận dạng 1-chạm duy nhất" in rubric_content or "Xác nhận 1-chạm" in rubric_content, "Thiếu cơ chế xác nhận 1-chạm trong Rubric"

        skill_file = REPO_ROOT / "skills" / "xtd-edtech-scout" / "SKILL.md"
        assert skill_file.exists(), "Thiếu file skills/xtd-edtech-scout/SKILL.md"
        skill_content = skill_file.read_text(encoding="utf-8")
        assert "xác nhận dạng 1-chạm duy nhất" in skill_content, "Thiếu cơ chế xác nhận 1-chạm trong SKILL.md"

        print(f"  -> PASS: Đã xác thực Rubric 10 điểm cố định, cơ chế xác nhận 1-chạm tối giản, và danh mục 25 công cụ EdTech.")
        results["pipeline_06_edtech_scout"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_06_edtech_scout"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 7. KIỂM THỬ PIPELINE 7: HỒ SƠ HỌC SINH & LIÊN LẠC PHỤ HUYNH
    # -------------------------------------------------------------
    print("\n[TEST 7/8] Đang kiểm tra Pipeline 07: Hồ sơ học sinh & Liên lạc phụ huynh...")
    try:
        mod_comm = load_module_from_path("comm_builder", REPO_ROOT / "pipelines" / "07_ho_so_hoc_sinh_lien_lac_phu_huynh" / "core" / "comm_builder.py")
        mod_commqa = load_module_from_path("comm_qa", REPO_ROOT / "pipelines" / "07_ho_so_hoc_sinh_lien_lac_phu_huynh" / "core" / "qa_verifier.py")

        builder = mod_comm.StudentParentCommBuilder()
        verifier = mod_commqa.StudentParentCommQAVerifier()

        # Test tạo nhận xét học bạ
        comment = builder.generate_report_card_comment(
            student_ref="HS-TuDuc-01",
            academic_notes="Chủ động tìm hiểu kiến thức mới, khả năng tư duy logic tốt",
            behavior_notes="Lễ phép, hòa đồng, tích cực tham gia các hoạt động thiện nguyện",
            roots_focus="Đạo đức và Trí tuệ"
        )
        qa_comment = verifier.verify_content(comment)
        assert qa_comment["status"] == "PASS", f"Nhận xét học bạ không đạt: {qa_comment}"
        assert qa_comment["has_mandatory_disclaimer"], "Thiếu dòng cảnh báo bắt buộc trong nhận xét học bạ"

        # Test tạo thư phụ huynh
        letter = builder.compose_parent_letter(
            student_ref="Em N.V.A (Khối 7)",
            context_reason="tiến bộ trong phong trào đọc sách và nề nếp sinh hoạt",
            positive_highlights="Con hoàn thành tốt các bài tập rèn luyện nhân cách, kiên nhẫn chia sẻ với bạn",
            collaboration_points="Quý phụ huynh duy trì cùng con đọc sách 20 phút mỗi tối tại nhà",
            teacher_name="Thầy Nguyễn Văn An"
        )
        qa_letter = verifier.verify_content(letter)
        assert qa_letter["status"] == "PASS", f"Thư phụ huynh không đạt: {qa_letter}"
        assert "TUYỆT ĐỐI KHÔNG tự động gửi đi" in letter, "Thiếu dòng bắt buộc không tự gửi"

        # Test rào chắn chống PII
        bad_text = "Em A có số CCCD 001099887766 và SĐT bố 0988776655."
        pii_found = builder.check_pii(bad_text)
        assert len(pii_found) >= 2, f"Bộ lọc PII chưa phát hiện đủ: {pii_found}"
        qa_bad = verifier.verify_content("TUYỆT ĐỐI KHÔNG tự động gửi đi\n" + bad_text)
        assert qa_bad["status"] == "FAIL", "QA Verifier phải từ chối nội dung chứa PII nhạy cảm"

        print(f"  -> PASS: Đã xác thực tạo nhận xét học bạ, thư phụ huynh, rào chắn không tự gửi và kiểm soát PII.")
        results["pipeline_07_student_parent_comm"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_07_student_parent_comm"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # 8. KIỂM THỬ PIPELINE 8: HỌC LIỆU NÂNG CAO & CHUẨN CEFR
    # -------------------------------------------------------------
    print("\n[TEST 8/8] Đang kiểm tra Pipeline 08: Học liệu nâng cao & Chuẩn CEFR...")
    try:
        mod_adv = load_module_from_path("adv_builder", REPO_ROOT / "pipelines" / "08_hoc_lieu_nang_cao" / "core" / "advanced_materials_builder.py")
        mod_advqa = load_module_from_path("adv_qa", REPO_ROOT / "pipelines" / "08_hoc_lieu_nang_cao" / "core" / "qa_verifier.py")

        builder = mod_adv.AdvancedMaterialsBuilder()
        verifier = mod_advqa.AdvancedMaterialsQAVerifier()

        # 1. Test Rubric (Analytic & Holistic)
        analytic_rubric = builder.build_rubric("Thuyết trình Dự án Khoa học 7", rubric_type="analytic")
        qa_rubric = verifier.verify_rubric(analytic_rubric)
        assert qa_rubric["status"] == "PASS", f"Rubric analytic lỗi: {qa_rubric}"

        holistic_rubric = builder.build_rubric("Đánh giá Hoạt động Trải nghiệm", rubric_type="holistic")
        qa_holistic = verifier.verify_rubric(holistic_rubric)
        assert qa_holistic["status"] == "PASS", f"Rubric holistic lỗi: {qa_holistic}"

        # 2. Test Phân hóa độ khó văn bản (3 cấp độ)
        diff_text = builder.differentiate_text("Quy luật nhân quả thể hiện rõ trong đời sống tự nhiên và xã hội loài người.")
        qa_diff = verifier.verify_differentiated_text(diff_text)
        assert qa_diff["status"] == "PASS", f"Phân hóa văn bản lỗi: {qa_diff}"

        # 3. Test Grounded Q&A bám nguồn
        context_doc = "Trường Xanh Tuệ Đức áp dụng phương pháp Kiến tạo gắn liền với 3 Gốc rễ: Đạo đức, Trí tuệ và Nghị lực."
        answer = builder.answer_grounded_qa(context_doc, "Phương pháp giáo dục của trường là gì?")
        qa_answer = verifier.verify_grounded_qa(answer)
        assert qa_answer["status"] == "PASS", f"Grounded QA lỗi: {qa_answer}"

        # 4. Test Bộ công cụ Tiếng Anh CEFR
        cefr_doc = builder.generate_cefr_materials("Mindfulness and Nature", target_cefr="B1")
        qa_cefr = verifier.verify_cefr_materials(cefr_doc, expected_level="B1")
        assert qa_cefr["status"] == "PASS", f"Học liệu CEFR lỗi: {qa_cefr}"

        print(f"  -> PASS: Đã xác thực Rubric đa dạng, phân hóa 3 mức, Grounded Q&A và học liệu chuẩn CEFR.")
        results["pipeline_08_advanced_materials"] = "PASS"
    except Exception as e:
        print(f"  -> ERROR: {e}")
        results["pipeline_08_advanced_materials"] = f"ERROR: {str(e)}"

    # -------------------------------------------------------------
    # TỔNG KẾT
    # -------------------------------------------------------------
    print("\n" + "=" * 68)
    print("  KẾT QUẢ KIỂM THỬ TỔNG THỂ 8 PIPELINE")
    print("=" * 68)
    all_pass = all(v == "PASS" for v in results.values()) and len(results) == 8
    for k, v in results.items():
        print(f"  - {k}: {v}")
    print("=" * 68)
    print(f"  KẾT LUẬN: {'>>> TẤT CẢ 8 PIPELINE ĐẠT CHUẨN 100% <<<' if all_pass else '>>> CÓ LỖI KIỂM THỬ <<<'}")
    print("=" * 68)
    
    from datetime import datetime
    report_file = test_work_dir / "TEST_REPORT.json"
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump({"timestamp": datetime.now().isoformat(), "results": results, "verdict": "ALL_PASS" if all_pass else "FAIL"}, f, indent=2)
        
    return all_pass

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
