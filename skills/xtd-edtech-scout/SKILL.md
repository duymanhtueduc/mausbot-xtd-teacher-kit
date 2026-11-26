---
name: xtd-edtech-scout
description: "Trinh sát, đánh giá và chấm điểm các công cụ AI / EdTech mới theo Rubric cố định 10 điểm chuyên sâu cho giáo viên Việt Nam, tham chiếu 25 công cụ EdTech phổ biến, kèm cơ chế xác nhận 1-chạm tối giản khi điểm > 8.0 mà không tự cài đặt vào máy."
---

# Skill Trinh Sát & Chấm Điểm Công Cụ AI Giáo Dục

Khi thực hiện nhiệm vụ điểm tin công nghệ AI hoặc khi thầy cô hỏi về một công cụ edtech mới:

1. **Đối chiếu Rubric Cố Định**:
   - Sử dụng `pipelines/06_diem_tin_cong_cu_giao_vien/rubric_cham_diem.md`.
   - Chấm điểm chi tiết theo 5 tiêu chí:
     (1) Khớp các việc giáo viên hay làm (0 - 3.0đ).
     (2) Chi phí & rào cản thanh toán (0 - 2.0đ).
     (3) An toàn dữ liệu học sinh & bảo mật sư phạm (0 - 2.0đ).
     (4) Phù hợp ngữ cảnh giáo dục Việt Nam (0 - 2.0đ).
     (5) Tính ổn định & dùng được ngay (0 - 1.0đ).

2. **Tham chiếu Danh mục 25 Công cụ EdTech phổ biến bên ngoài**:
   - Đối chiếu với 25 công cụ SaaS tham chiếu (ChatGPT, Gemini, Claude, MagicSchool, Diffit, NotebookLM, Canva, Quizizz, Kahoot, Padlet, Curipod, Edpuzzle, Brisk, SchoolAI, Khanmigo, Perplexity, Formative, ClassPoint, Mentimeter, Socrative, DeepL, Grammarly, Wooclap, Tome, Gamma).
   - Xác định rõ: Đây là các dịch vụ đám mây bên thứ ba, CHỈ đề xuất và phân tích ưu - nhược điểm, TUYỆT ĐỐI KHÔNG tự động cài đặt mã nguồn vào máy tính giáo viên.

3. **Cơ chế xác nhận 1-chạm tối giản & Quy tắc an toàn**:
   - Khi công cụ đạt điểm `> 8.0` và không có cờ đỏ an toàn (không vi phạm PII, không lỗ hổng bảo mật, không chi phí ẩn):
     • Soạn bản Đề xuất tích hợp ngắn gọn.
     • Trình ra **xác nhận dạng 1-chạm duy nhất** ("Đồng ý dùng" / "Không dùng") ngay trong bản đề xuất — không yêu cầu giáo viên đọc tài liệu kỹ thuật dài dòng, không có quy trình phê duyệt nhiều bước.
     • Chỉ sau khi giáo viên bấm "Đồng ý dùng", hệ thống mới cung cấp hướng dẫn 1-chạm để giáo viên tự kích hoạt. Hệ thống TUYỆT ĐỐI KHÔNG tự động cài đặt, tự tạo tài khoản hay tự cấp quyền dữ liệu học sinh thay giáo viên.
   - Luôn kết thúc bằng mục rà soát các công cụ trong danh sách Theo dõi cũ.
