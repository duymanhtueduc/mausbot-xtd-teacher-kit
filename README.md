# MausBot Teacher Kit — Trường Xanh Tuệ Đức

**MausBot Teacher Kit** là bộ giải pháp tự động hóa toàn diện dành cho Giáo viên và Cán bộ Quản lý Hệ thống Trường Xanh Tuệ Đức, tích hợp 8 tác vụ cốt lõi:
1. **Soạn bài giảng Slide PowerPoint (`01_slide_powerpoint`)**: 100% chữ sống, chuẩn 16:9 widescreen, nhận diện Tuệ Đức, có sẵn Presenter Notes và kiểm định QA không lộ PII.
2. **Sản xuất Video bài giảng tự động (`02_video_factory`)**: VieNeu-TTS v3 Turbo giọng Hải Đăng Bắc chuẩn, FFmpeg 1080p 30fps, Whisper ASR phụ đề SRT, -14 LUFS.
3. **Chưng cất tri thức & Bộ não thứ 2 (`03_brain_distillery`)**: 6 Agent thu nhận, chuẩn hóa, thẩm định, phân quyền Drive 3 cấp (Cá nhân, Tổ bộ môn, Toàn trường) và lập chỉ mục School Canon.
4. **Giáo án CV 5512 & Đề kiểm tra (`04_giao_an_de_kiem_tra`)**: Kế hoạch bài dạy đúng khung cố định Công văn 5512/BGDĐT, ma trận đặc tả đề kiểm tra + đáp án thang điểm (.docx chữ sống), bắt buộc dòng cảnh báo giáo viên duyệt chuyên môn.
5. **Học liệu tương tác (`05_hoc_lieu_tuong_tac`)**: Phiếu bài tập worksheet (.docx), Sơ đồ tư duy Mindmap (.pptx 16:9) và Xuất câu hỏi trắc nghiệm sạch dạng CSV/Aiken cho Google Forms.
6. **Điểm tin & Chấm điểm công cụ AI giáo dục (`06_diem_tin_cong_cu_giao_vien`)**: Trinh sát công cụ EdTech cho giáo viên, chấm điểm theo Rubric cố định 10 điểm, tham chiếu 25 công cụ EdTech phổ biến; tích hợp **cơ chế xác nhận 1-chạm tối giản** ("Đồng ý dùng" / "Không dùng") khi công cụ > 8.0đ và an toàn; tuyệt đối không tự động cài đặt hay can thiệp vào máy tính giáo viên.
7. **Hồ sơ học sinh & Liên lạc phụ huynh (`07_ho_so_hoc_sinh_lien_lac_phu_huynh`)**: Soạn nhận xét học bạ, góp ý bài làm học sinh, soạn thư/email gửi phụ huynh theo 3 Gốc Rễ; rào chắn bắt buộc: CHỈ SOẠN THẢO, TUYỆT ĐỐI KHÔNG TỰ ĐỘNG GỬI ĐI, chặn rò rỉ thông tin cá nhân PII.
8. **Học liệu nâng cao & Chuyên biệt (`08_hoc_lieu_nang_cao`)**: Thiết kế Rubric chấm điểm (analytic/holistic), phân hóa độ khó ngữ liệu 3 cấp độ (Cơ bản - Tiêu chuẩn - Mở rộng), hỏi - đáp bám sát tài liệu nguồn kiểu NotebookLM chống ảo giác, bộ công cụ cho giáo viên Tiếng Anh theo khung năng lực CEFR (A1-C2).

---

## Cài đặt Nhanh (1-Click)

### Dành cho Thầy Cô (Windows)
1. Tải bản phát hành mới nhất từ [GitHub Releases](https://github.com/duymanhtueduc/mausbot-xtd-teacher-kit/releases).
2. Giải nén tệp `.zip`.
3. Bấm đúp chuột vào tệp `install.cmd` và chờ màn hình báo thành công.
4. Mở khung chat với **MausBot**, copy toàn bộ nội dung trong tệp [PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md](PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md) và dán vào gửi để kích hoạt toàn bộ đội ngũ trợ lý.
5. Để kích hoạt chuyên biệt từng nhiệm vụ, Thầy Cô có thể sử dụng các file câu lệnh tương ứng trong từng thư mục pipeline (ví dụ: `PROMPT_THIET_LAP_DIEM_TIN_CONG_CU_GIAO_VIEN.md`, `PROMPT_THIET_LAP_HO_SO_VA_LIEN_LAC.md`, `PROMPT_THIET_LAP_HOC_LIEU_NANG_CAO.md`, v.v.).

---

## Kiến trúc Thư mục Dự án

```text
mausbot-xtd-teacher-kit/
├── README.md                                    # Hướng dẫn tổng quan
├── HUONG_DAN_MAUSBOT_CAI_DAT_TU_DONG.md         # Bản đặc tả cho MausBot tự cài đặt A-Z
├── PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md      # Prompt 1 lần kích hoạt đội ngũ trợ lý
├── team_preset_teacher_kit.json                 # Định nghĩa 22 vai chuyên trách của đội ngũ
├── install.ps1                                  # Script cài đặt độc lập vào %LOCALAPPDATA%
├── install.cmd                                  # File kích hoạt 1 chạm cho giáo viên
├── pipelines/
│   ├── 01_slide_powerpoint/                     # Pipeline Soạn slide bài giảng PowerPoint
│   ├── 02_video_factory/                        # Pipeline Sản xuất video bài giảng tự động
│   ├── 03_brain_distillery/                     # Pipeline Chưng cất tri thức Bộ não thứ 2 (3 cấp)
│   ├── 04_giao_an_de_kiem_tra/                  # Pipeline Soạn giáo án CV 5512 & Đề kiểm tra
│   ├── 05_hoc_lieu_tuong_tac/                   # Pipeline Thiết kế học liệu tương tác
│   ├── 06_diem_tin_cong_cu_giao_vien/           # Pipeline Điểm tin & Chấm điểm công cụ AI (Xác nhận 1-chạm)
│   ├── 07_ho_so_hoc_sinh_lien_lac_phu_huynh/   # Pipeline Hồ sơ học sinh & Liên lạc phụ huynh
│   └── 08_hoc_lieu_nang_cao/                    # Pipeline Học liệu nâng cao & Chuẩn CEFR
├── skills/                                      # Bộ Skill cho OpenMausBot
│   ├── xtd-slide-builder/
│   ├── xtd-video-factory/
│   ├── xtd-brain-distillery/
│   ├── xtd-lesson-planner/
│   ├── xtd-interactive-materials/
│   ├── xtd-edtech-scout/
│   ├── xtd-student-parent-comm/
│   └── xtd-advanced-materials/
└── tests/
    └── run_clean_test_all_pipelines.py          # Kiểm thử tự động độc lập cả 8 pipeline
```

---

## Bản quyền & Bảo mật Dữ liệu
- Phát triển cho Hệ thống Trường Xanh Tuệ Đức theo triết lý **\"Build to Own\"**.
- Chạy 100% offline trên máy tính hoặc mạng nội bộ trường, không phụ thuộc các API dịch vụ trả phí của bên thứ ba, bảo vệ an toàn dữ liệu và quyền riêng tư của học sinh.
- Rào chắn bảo mật nghiêm ngặt: Tuyệt đối không tự động gửi thư/tin nhắn cho phụ huynh, ngăn ngừa hoàn toàn lộ lọt PII.
- Cơ chế kiểm soát an toàn: Mọi công cụ AI đề xuất đều qua xác nhận 1-chạm rõ ràng của giáo viên, không tự động cài đặt ngầm.
- Tuyệt đối không can thiệp hay phụ thuộc các hệ thống quản lý học sinh bên ngoài không có API mở (SMAS, VnEdu).
