# Pipeline 04: Soạn Kế Hoạch Bài Dạy (CV 5512) & Đề Kiểm Tra

Pipeline tự động hóa dành riêng cho giáo viên Hệ thống Trường Xanh Tuệ Đức để soạn giáo án chuẩn hóa theo Công văn 5512/BGDĐT và biên soạn đề kiểm tra định kỳ có ma trận đặc tả.

## Tính năng Nổi bật
1. **Khung mẫu Công văn 5512 cố định**:
   - Phần I: Mục tiêu (Kiến thức, Năng lực, Phẩm chất 3 Gốc Rễ).
   - Phần II: Thiết bị dạy học và học liệu.
   - Phần III: Tiến trình dạy học gồm 4 hoạt động chuẩn hóa (Khởi động -> Hình thành kiến thức -> Luyện tập -> Vận dụng). Mỗi hoạt động đủ 4 bước (Mục tiêu, Nội dung, Sản phẩm, Tổ chức thực hiện).
   - Phần IV: Phụ lục phiếu học tập và rút kinh nghiệm chuyên môn.
2. **Đề kiểm tra & Ma trận đặc tả**:
   - Ma trận phân bổ tỷ lệ các mức độ nhận thức: Nhận biết (40%), Thông hiểu (30%), Vận dụng (20%), Vận dụng cao (10%).
   - Đề bài trắc nghiệm và tự luận.
   - Bảng đáp án và thang điểm chi tiết.
3. **Cảnh báo sư phạm bắt buộc**:
   - Mọi tệp sinh ra đều có hộp cảnh báo trang trọng: *"LƯU Ý BẮT BUỘC: Cần giáo viên duyệt lại nội dung chuyên môn trước khi dùng"*.
4. **Định dạng Microsoft Word (.docx) chữ sống**:
   - Giáo viên mở và chỉnh sửa trực tiếp trên máy tính.

## Cách sử dụng
```python
from core.lesson_plan_builder import LessonPlanBuilder
from core.exam_builder import ExamBuilder
from core.qa_verifier import LessonExamQAVerifier

# Tạo giáo án
lp_builder = LessonPlanBuilder()
lp_builder.build_docx(plan_data, "Giao_An.docx")

# Tạo đề kiểm tra
exam_builder = ExamBuilder()
exam_builder.build_docx(exam_data, "De_Kiem_Tra.docx")

# Kiểm định QA
qa = LessonExamQAVerifier()
qa.verify_docx("Giao_An.docx", doc_type="lesson_plan")
```
