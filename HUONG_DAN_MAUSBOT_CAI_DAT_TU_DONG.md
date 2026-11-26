# CẨM NANG HƯỚNG DẪN MAUSBOT TỰ ĐỘNG CÀI ĐẶT A-Z
*(Dành riêng cho MausBot tự đọc và thiết lập tự động cho Thầy Cô Trường Xanh Tuệ Đức)*

---

## Mục tiêu
Tự động hóa hoàn toàn quy trình triển khai gói **MausBot Teacher Kit** trên máy tính mới của giáo viên mà thầy cô không cần biết lập trình hay cấu hình thủ công.

---

## 8 Tác Vụ Cốt Lõi Được Thiết Lập
1. **Soạn bài giảng Slide PowerPoint (`01_slide_powerpoint`)**: Chữ sống 100%, 16:9 widescreen, chuẩn nhận diện Tuệ Đức, có sẵn Presenter Notes và kiểm định QA không lộ PII.
2. **Sản xuất Video bài giảng (`02_video_factory`)**: VieNeu-TTS v3 Turbo giọng Hải Đăng Bắc chuẩn, FFmpeg 1080p 30fps độc lập, phụ đề SRT Whisper, -14 LUFS.
3. **Chưng cất tri thức & Bộ não thứ 2 (`03_brain_distillery`)**: 6 Agent tự động hóa thu nhận bản khai `HO_SO_CHUYEN_MON_THAY_CO.md`, khử trùng PII, phân quyền Drive 3 cấp và lập chỉ mục School Canon.
4. **Giáo án CV 5512 & Đề kiểm tra (`04_giao_an_de_kiem_tra`)**: Kế hoạch bài dạy khung cố định CV 5512/BGDĐT, ma trận đặc tả đề kiểm tra + đáp án thang điểm (.docx chữ sống), bắt buộc dòng cảnh báo giáo viên duyệt chuyên môn.
5. **Học liệu tương tác (`05_hoc_lieu_tuong_tac`)**: Phiếu bài tập worksheet (.docx), Sơ đồ tư duy Mindmap (.pptx 16:9) và Xuất câu hỏi trắc nghiệm sạch dạng CSV/Aiken cho Google Forms.
6. **Điểm tin & Chấm điểm công cụ AI (`06_diem_tin_cong_cu_giao_vien`)**: Trinh sát công cụ EdTech cho giáo viên, chấm điểm rubric cố định 10 điểm, tham chiếu danh mục 25 công cụ EdTech, tích hợp xác nhận 1-chạm tối giản khi điểm > 8.0đ và an toàn, tuyệt đối không tự cài vào máy.
7. **Hồ sơ học sinh & Liên lạc phụ huynh (`07_ho_so_hoc_sinh_lien_lac_phu_huynh`)**: Soạn nhận xét học bạ, góp ý bài làm học sinh, soạn thư/email gửi phụ huynh theo 3 Gốc Rễ; rào chắn bắt buộc: CHỈ SOẠN THẢO, TUYỆT ĐỐI KHÔNG TỰ ĐỘNG GỬI ĐI, chặn rò rỉ thông tin cá nhân PII.
8. **Học liệu nâng cao & Chuyên biệt (`08_hoc_lieu_nang_cao`)**: Thiết kế Rubric chấm điểm (analytic/holistic), phân hóa độ khó ngữ liệu 3 cấp độ (Cơ bản - Tiêu chuẩn - Mở rộng), hỏi - đáp bám sát tài liệu nguồn kiểu NotebookLM chống ảo giác, bộ công cụ cho giáo viên Tiếng Anh theo khung năng lực CEFR (A1-C2).

---

## Tiến Trình Thực Thi Tự Động 4 Bước Của MausBot

### BƯỚC 1: Tải Về Và Giải Nén Bộ Cài
- Tải gói phát hành chính thức:
  `https://github.com/duymanhtueduc/mausbot-xtd-teacher-kit/releases/latest/download/mausbot-xtd-teacher-kit.zip`
- Giải nén tệp zip vào thư mục làm việc của thầy cô.

### BƯỚC 2: Chạy Script Cài Đặt Tự Động
- MausBot thực thi lệnh:
  ```powershell
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\install.ps1"
  ```
- Trình cài đặt tự động:
  1. Khởi tạo môi trường ảo Python độc lập tại `%LOCALAPPDATA%\MausBotTeacherKit\.venv\`.
  2. Tự cài đặt các thư viện cần thiết: `python-docx`, `python-pptx`, `pillow`, `numpy`, `scipy`, `vieneu`.
  3. Cấu hình FFmpeg và ffprobe vào `%LOCALAPPDATA%\MausBotTeacherKit\bin\`.
  4. Tạo tệp cấu hình `%LOCALAPPDATA%\MausBotTeacherKit\config.json`.

### BƯỚC 3: Đăng Ký Đội Ngũ Trợ Lý (Agents) & Kỹ Năng (Skills)
- MausBot đọc tệp `team_preset_teacher_kit.json` và đăng ký phòng ban *"MausBot Teacher Kit — Trường Xanh Tuệ Đức"* với đủ 22 vai chuyên trách (3 vai Slide, 6 vai Video, 6 vai Tri thức, 2 vai Giáo án, 2 vai Học liệu, 1 vai Trinh sát EdTech, 1 vai Hồ sơ & Liên lạc phụ huynh, 1 vai Học liệu nâng cao & CEFR).
- Nạp 8 thư mục kỹ năng trong `skills/`:
  - `skills/xtd-slide-builder`
  - `skills/xtd-video-factory`
  - `skills/xtd-brain-distillery`
  - `skills/xtd-lesson-planner`
  - `skills/xtd-interactive-materials`
  - `skills/xtd-edtech-scout`
  - `skills/xtd-student-parent-comm`
  - `skills/xtd-advanced-materials`
  vào thư viện kỹ năng nội bộ của giáo viên.

### BƯỚC 4: Kiểm Chứng Tự Động (Self-Check Test)
- MausBot kích hoạt tệp `tests/run_clean_test_all_pipelines.py` bằng chính Python venv của installer:
  ```powershell
  & "$env:LOCALAPPDATA\MausBotTeacherKit\.venv\Scripts\python.exe" tests\run_clean_test_all_pipelines.py
  ```
- Nếu kiểm thử trả về kết quả `ALL PASS`: MausBot gửi thông báo ngắn gọn chào mừng thầy cô kèm danh sách các lệnh mẫu để thầy cô bắt đầu sử dụng.
