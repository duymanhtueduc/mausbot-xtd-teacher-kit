# CẨM NANG HƯỚNG DẪN MAUSBOT TỰ ĐỘNG CÀI ĐẶT A-Z
*(Dành riêng cho MausBot tự đọc và thiết lập tự động cho Thầy Cô Trường Xanh Tuệ Đức)*

---

## Mục tiêu
Tự động hóa hoàn toàn quy trình triển khai gói **MausBot Teacher Kit** trên máy tính mới của giáo viên mà thầy cô không cần biết lập trình hay cấu hình thủ công.

---

## 3 Tác Vụ Cốt Lõi Được Thiết Lập
1. **Soạn bài giảng Slide PowerPoint (`01_slide_powerpoint`)**: Chữ sống 100%, 16:9 widescreen, chuẩn nhận diện Tuệ Đức, có sẵn Presenter Notes và kiểm định QA không lộ PII.
2. **Sản xuất Video bài giảng (`02_video_factory`)**: VieNeu-TTS v3 Turbo giọng Hải Đăng Bắc chuẩn, FFmpeg 1080p 30fps độc lập, phụ đề SRT Whisper, -14 LUFS.
3. **Chưng cất tri thức & Bộ não thứ 2 (`03_brain_distillery`)**: 6 Agent tự động hóa thu nhận bản khai `HO_SO_CHUYEN_MON_THAY_CO.md`, khử trùng PII, phân quyền Drive 3 cấp và lập chỉ mục School Canon.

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
  2. Tự cài đặt các thư viện cần thiết: `python-pptx`, `pillow`, `numpy`, `scipy`, `vieneu`.
  3. Cấu hình FFmpeg và ffprobe vào `%LOCALAPPDATA%\MausBotTeacherKit\bin\`.
  4. Tạo tệp cấu hình `%LOCALAPPDATA%\MausBotTeacherKit\config.json`.

### BƯỚC 3: Đăng Ký Đội Ngũ Trợ Lý (Agents) & Kỹ Năng (Skills)
- MausBot đọc tệp `team_preset_teacher_kit.json` và đăng ký phòng ban *"MausBot Teacher Kit — Trường Xanh Tuệ Đức"* với đủ 15 vai chuyên trách (3 vai Slide, 6 vai Video, 6 vai Tri thức).
- Nạp các thư mục kỹ năng trong `skills/`:
  - `skills/xtd-slide-builder`
  - `skills/xtd-video-factory`
  - `skills/xtd-brain-distillery`
  vào thư viện kỹ năng nội bộ của giáo viên.

### BƯỚC 4: Kiểm Chứng Tự Động (Self-Check Test)
- MausBot kích hoạt tệp `tests/run_clean_test_all_pipelines.py` bằng chính Python venv của installer:
  ```powershell
  & "$env:LOCALAPPDATA\MausBotTeacherKit\.venv\Scripts\python.exe" tests\run_clean_test_all_pipelines.py
  ```
- Nếu cả 3 pipeline trả về kết quả `ALL PASS`: MausBot gửi thông báo ngắn gọn chào mừng thầy cô kèm danh sách 3 lệnh mẫu để thầy cô bắt đầu sử dụng.
