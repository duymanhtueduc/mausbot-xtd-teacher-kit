# Pipeline 08: Học Liệu Nâng Cao & Hỗ Trợ Chuyên Biệt

Trợ lý học thuật chuyên sâu dành cho Thầy Cô giáo, cung cấp 4 bộ công cụ mạnh mẽ:
1. **Thiết kế Rubric chấm điểm:** Hỗ trợ Rubric phân tích chi tiết (Analytic Rubric) và Rubric đánh giá tổng thể (Holistic Rubric), tích hợp đánh giá thái độ theo 3 Gốc Rễ.
2. **Phân hóa độ khó ngữ liệu (Differentiated Text Leveling):** Phân chia văn bản bài đọc thành 3 mức độ (Cơ bản - Tiêu chuẩn - Mở rộng) phù hợp mọi đối tượng học sinh trong lớp.
3. **Hỏi - Đáp bám sát tài liệu nguồn (Grounded Q&A kiểu NotebookLM):** Trả lời chính xác dựa trên tài liệu SGK/nguồn được cung cấp, kiên quyết chống ảo giác (hallucination).
4. **Bộ công cụ Giáo viên Tiếng Anh theo chuẩn CEFR:** Tự động thiết kế từ vựng, đoạn văn và câu hỏi đọc hiểu theo khung tham chiếu trình độ Châu Âu (A1 đến C2).

---

## 📂 Cấu trúc thư mục

```
08_hoc_lieu_nang_cao/
├── core/
│   ├── __init__.py
│   ├── advanced_materials_builder.py  # Trình tạo Rubric, phân hóa bài đọc, Grounded Q&A, học liệu CEFR
│   └── qa_verifier.py                # Bộ kiểm định chất lượng, rào chắn bám nguồn và chuẩn CEFR
├── templates/
│   ├── mau_rubric_analytic.md
│   └── mau_cefr_worksheet.md
├── PROMPT_THIET_LAP_HOC_LIEU_NANG_CAO.md  # Câu lệnh thiết lập kích hoạt cho Thầy Cô dùng với MausBot
├── README.md
└── __init__.py
```

---

## 🚀 Hướng Dẫn Sử Dụng
- **Cách 1 (Dành cho Giáo viên dùng MausBot):** Sao chép toàn bộ nội dung trong file `PROMPT_THIET_LAP_HOC_LIEU_NANG_CAO.md` dán vào khung chat với MausBot.
- **Cách 2 (Lập trình viên / Tự động hóa nội bộ):**
  ```python
  from pipelines.08_hoc_lieu_nang_cao.core import AdvancedMaterialsBuilder, AdvancedMaterialsQAVerifier

  builder = AdvancedMaterialsBuilder()
  
  # 1. Tạo Rubric chấm điểm đa tiêu chí
  rubric = builder.build_rubric("Thuyết trình Dự án Khoa học Tự nhiên 7", rubric_type="analytic")

  # 2. Tạo học liệu Tiếng Anh chuẩn CEFR B1
  cefr_doc = builder.generate_cefr_materials("Mindful Habits & Nature", target_cefr="B1")

  verifier = AdvancedMaterialsQAVerifier()
  assert verifier.verify_rubric(rubric)["status"] == "PASS"
  assert verifier.verify_cefr_materials(cefr_doc, "B1")["status"] == "PASS"
  ```
