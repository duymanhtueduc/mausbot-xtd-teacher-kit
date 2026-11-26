# MausBot Teacher Kit — Trường Xanh Tuệ Đức

**MausBot Teacher Kit** là bộ giải pháp tự động hóa toàn diện dành cho Giáo viên và Cán bộ Quản lý Hệ thống Trường Xanh Tuệ Đức, tích hợp 3 tác vụ cốt lõi:
1. **Soạn bài giảng Slide PowerPoint**: 100% chữ sống, chuẩn 16:9 widescreen, nhận diện Tuệ Đức, có sẵn Presenter Notes và kiểm định QA không lộ PII.
2. **Sản xuất Video bài giảng tự động**: VieNeu-TTS v3 Turbo giọng Hải Đăng Bắc chuẩn, FFmpeg 1080p 30fps, Whisper ASR phụ đề SRT, -14 LUFS.
3. **Chưng cất tri thức & Bộ não thứ 2 (3 cấp)**: 6 Agent thu nhận, chuẩn hóa, thẩm định, phân quyền Drive 3 cấp (Cá nhân, Tổ bộ môn, Toàn trường) và lập chỉ mục School Canon.

---

## Cài đặt Nhanh (1-Click)

### Dành cho Thầy Cô (Windows)
1. Tải bản phát hành mới nhất từ [GitHub Releases](https://github.com/duymanhtueduc/mausbot-xtd-teacher-kit/releases).
2. Giải nén tệp `.zip`.
3. Bấm đúp chuột vào tệp `install.cmd` và chờ màn hình báo thành công.
4. Mở khung chat với **MausBot**, copy toàn bộ nội dung trong tệp [PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md](PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md) và dán vào gửi để kích hoạt toàn bộ đội ngũ trợ lý.

---

## Kiến trúc Thư mục Dự án

```text
mausbot-xtd-teacher-kit/
├── README.md                                    # Hướng dẫn tổng quan
├── HUONG_DAN_MAUSBOT_CAI_DAT_TU_DONG.md         # Bản đặc tả cho MausBot tự cài đặt A-Z
├── PROMPT_THIET_LAP_MAUSBOT_TEACHER_KIT.md      # Prompt 1 lần kích hoạt đội ngũ trợ lý
├── team_preset_teacher_kit.json                 # Định nghĩa 15 vai chuyên trách của đội ngũ
├── install.ps1                                  # Script cài đặt độc lập vào %LOCALAPPDATA%
├── install.cmd                                  # File kích hoạt 1 chạm cho giáo viên
├── pipelines/
│   ├── 01_slide_powerpoint/                     # Pipeline Soạn slide bài giảng PowerPoint
│   ├── 02_video_factory/                        # Pipeline Sản xuất video bài giảng tự động
│   └── 03_brain_distillery/                     # Pipeline Chưng cất tri thức Bộ não thứ 2 (3 cấp)
├── skills/                                      # Bộ Skill cho OpenMausBot
│   ├── xtd-slide-builder/
│   ├── xtd-video-factory/
│   └── xtd-brain-distillery/
└── tests/
    └── run_clean_test_all_pipelines.py          # Kiểm thử tự động độc lập 3 pipeline
```

---

## Bản quyền & Bảo mật Dữ liệu
- Phát triển cho Hệ thống Trường Xanh Tuệ Đức theo triết lý **"Build to Own"**.
- Chạy 100% offline trên máy tính hoặc mạng nội bộ trường, không phụ thuộc các API dịch vụ trả phí của bên thứ ba, bảo vệ an toàn dữ liệu và quyền riêng tư của học sinh.
