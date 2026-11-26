# Pipeline Soạn Bài Giảng Slide PowerPoint (Trường Xanh Tuệ Đức)

Pipeline tự động hóa chuyển đổi nội dung giáo án thành tệp trình chiếu PowerPoint (`.pptx`) tỷ lệ 16:9 widescreen, sử dụng 100% chữ sống (editable text) và bộ nhận diện thương hiệu Tuệ Đức.

## Điểm nổi bật
1. **Chữ sống 100%**: Giáo viên mở bằng Microsoft PowerPoint, WPS Office hoặc Google Slides để chỉnh sửa, thêm bớt nội dung, đổi hình ảnh dễ dàng.
2. **Ghi chú bài giảng (Presenter Notes)**: Mỗi trang slide đều có sẵn phần ghi chú chi tiết để thầy cô tự tin đứng lớp hoặc ôn bài.
3. **Chuẩn nhận diện Tuệ Đức**: Gam màu Xanh lục `#1F8A4C`, Xanh navy `#1E3A5F`, nền kem dịu mắt `#FAF6ED` giúp học sinh tập trung mà không mỏi mắt.
4. **Kiểm định QA tự động**: Quét sạch rò rỉ thông tin cá nhân (PII như CCCD, số điện thoại riêng), đảm bảo tỷ lệ tương phản và độ lớn cỡ chữ khi chiếu lên máy chiếu lớp học.

## Cách sử dụng
```python
from generator import SlideGenerator
from qa_verifier import SlideQAVerifier

gen = SlideGenerator()
gen.create_deck(lesson_data, "Bai_Giang.pptx")

verifier = SlideQAVerifier()
result = verifier.verify("Bai_Giang.pptx")
print(result)
```
