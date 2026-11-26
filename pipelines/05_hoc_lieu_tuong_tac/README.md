# Pipeline 05: Thiết Kế Học Liệu Tương Tác

Pipeline hỗ trợ giáo viên xây dựng nhanh các tài nguyên học tập sinh động, giúp học sinh chủ động thực hành và củng cố kiến thức.

## 3 Hạng mục Học liệu Chính
1. **Phiếu bài tập & rèn luyện nhân cách (Worksheet)**:
   - Định dạng `.docx` A4 chuẩn, có sẵn phần thông tin học sinh, bài tập nhận diện tình huống, bảng phân tích Nhân - Quả và cam kết hành động 3 Gốc Rễ.
2. **Sơ đồ tư duy (Mindmap / Concept Map)**:
   - Định dạng `.pptx` 16:9 chữ sống 100%, phân nhánh cây trực quan (Nút gốc -> Chủ đề chính -> Ý chi tiết) theo bảng màu Tuệ Đức.
3. **Bộ câu hỏi trắc nghiệm chuẩn cho Google Forms**:
   - Xuất file `.csv` và `.txt` (chuẩn Aiken).
   - Giáo viên import trực tiếp vào Google Forms không cần gõ lại từng câu.
   - Hoàn toàn miễn phí, không phụ thuộc vào các nền tảng trả phí của bên thứ ba (Kahoot/Quizizz).

## Cách sử dụng
```python
from core.worksheet_builder import WorksheetBuilder
from core.mindmap_builder import MindmapBuilder
from core.google_forms_exporter import GoogleFormsExporter

# 1. Tạo phiếu bài tập
wb = WorksheetBuilder()
wb.build_docx(ws_data, "Phieu_Hoc_Tap.docx")

# 2. Tạo sơ đồ tư duy
mb = MindmapBuilder()
mb.build_pptx(mm_data, "So_Do_Tu_Duy.pptx")

# 3. Xuất Google Forms
gf = GoogleFormsExporter()
gf.export_csv(questions, "Questions.csv")
gf.export_aiken_text(questions, "Questions.txt")
```
