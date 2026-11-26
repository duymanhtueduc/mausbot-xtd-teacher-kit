---
name: xtd-slide-builder
description: "Tự động thiết kế và tạo bài giảng PowerPoint (.pptx) chuẩn nhận diện Trường Xanh Tuệ Đức với chữ sống 100%, ghi chú giảng viên (Presenter Notes) và kiểm định QA không lộ lọt PII."
---

# Skill Soạn Slide PowerPoint Tuệ Đức

Khi thầy cô yêu cầu soạn bài giảng, làm slide PowerPoint hoặc chuyển giáo án thành slide trình chiếu:

1. **Thu thập nội dung bài giảng**:
   - Tên bài giảng, chủ đề, khối lớp.
   - Các phần chính theo tiến trình sư phạm (Quan sát - Phân tích - Đúc kết).
   - Nội dung từng trang và lời giảng / lưu ý cho thầy cô trong Presenter Notes.
2. **Kích hoạt bộ sinh slide**:
   - Sử dụng thư viện `python-pptx` và template `tue_duc_theme.json`.
   - Sinh file `.pptx` 16:9 với font Segoe UI rõ ràng, nền kem `#FAF6ED` và màu chủ đạo Tuệ Đức.
3. **Kiểm định QA**:
   - Chạy `SlideQAVerifier` để xác nhận không sót ghi chú bài giảng, không rò rỉ CCCD / SĐT riêng tư và đạt chuẩn trực quan.
