---
name: xtd-lesson-planner
description: "Tự động soạn Kế hoạch bài dạy (giáo án) chuẩn Công văn 5512/BGDĐT và Đề kiểm tra định kỳ có ma trận đặc tả (.docx chữ sống), bắt buộc có dòng cảnh báo giáo viên duyệt lại chuyên môn."
---

# Skill Soạn Giáo Án CV 5512 & Đề Kiểm Tra Tuệ Đức

Khi thầy cô yêu cầu soạn kế hoạch bài dạy, làm giáo án theo Công văn 5512 hoặc lập đề kiểm tra:

1. **Tuân thủ khung mẫu Công văn 5512 cố định**:
   - Sử dụng `pipelines/04_giao_an_de_kiem_tra/templates/cv5512_template.json` làm cấu trúc bắt buộc.
   - Không tự ý bịa cấu trúc khác lạ không bám chương trình giáo dục Việt Nam.
   - Luôn tích hợp 3 Gốc Rễ (Đạo đức - Trí tuệ - Nghị lực) vào mục tiêu phẩm chất.
2. **Biên soạn đề kiểm tra có ma trận đặc tả**:
   - Lập bảng ma trận các mức độ Nhận biết, Thông hiểu, Vận dụng, Vận dụng cao.
   - Đủ câu hỏi trắc nghiệm / tự luận kèm đáp án và thang điểm chấm.
3. **Quy tắc an toàn**:
   - Luôn chèn dòng cảnh báo bắt buộc: `Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng`.
   - Xuất file `.docx` chữ sống để giáo viên tự tay rà soát và điều chỉnh.
