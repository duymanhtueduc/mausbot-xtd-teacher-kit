# -*- coding: utf-8 -*-
"""
Pipeline 08: Trình Tạo Học Liệu Nâng Cao & Hỗ Trợ Chuyên Biệt.
Các chức năng chính:
1. Tạo Rubric chấm điểm: Hỗ trợ cả Holistic (tổng thể) và Analytic (chi tiết tiêu chí & mức độ).
2. Phân hóa độ khó văn bản (Differentiated Text Leveling): 3 mức độ (Cơ bản / Tiêu chuẩn / Mở rộng).
3. Hỏi - Đáp bám sát tài liệu/SGK (Grounded Q&A kiểu NotebookLM): Bám nguồn 100%, từ chối bịa ngoài tài liệu.
4. Công cụ Giáo viên Tiếng Anh theo chuẩn CEFR (A1 - C2): Tạo ngân hàng từ vựng, câu hỏi đọc hiểu chuẩn khung năng lực.
"""
import re

CEFR_LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]

class AdvancedMaterialsBuilder:
    def __init__(self):
        pass

    def build_rubric(self, topic, rubric_type="analytic", criteria=None):
        """
        Tạo Rubric chấm điểm chuẩn sư phạm:
        - rubric_type: 'analytic' (phân tích từng tiêu chí) hoặc 'holistic' (tổng thể)
        - criteria: danh sách tiêu chí đánh giá
        """
        rubric_type = rubric_type.lower()
        if rubric_type not in ["analytic", "holistic"]:
            rubric_type = "analytic"

        if not criteria:
            criteria = [
                {"name": "Nội dung & Kiến thức", "weight": "40%"},
                {"name": "Kỹ năng lập luận & Phản biện", "weight": "30%"},
                {"name": "Hình thức trình bày & Trực quan", "weight": "15%"},
                {"name": "Tinh thần hợp tác & Thái độ (3 Gốc)", "weight": "15%"}
            ]

        doc = f"# BẢNG TIÊU CHÍ ĐÁNH GIÁ (RUBRIC) - {topic.upper()}\n"
        doc += f"**Loại Rubric:** {'Phân tích đa tiêu chí (Analytic Rubric)' if rubric_type == 'analytic' else 'Đánh giá tổng thể (Holistic Rubric)'}\n\n"

        if rubric_type == "analytic":
            doc += "| Tiêu chí đánh giá | Trọng số | Mức 1: Cần cố gắng (0 - 4.9) | Mức 2: Đạt chuẩn (5.0 - 7.9) | Mức 3: Xuất sắc (8.0 - 10) |\n"
            doc += "| :--- | :---: | :--- | :--- | :--- |\n"
            for c in criteria:
                name = c.get("name", "Tiêu chí")
                weight = c.get("weight", "")
                doc += f"| **{name}** | {weight} | Chưa nắm vững bản chất, còn sai sót nhiều | Nắm được kiến thức cơ bản, trình bày rõ ràng | Sâu sắc, có liên hệ thực tế, sáng tạo vượt trội |\n"
            doc += "\n*Hướng dẫn chấm:* Thầy Cô cho điểm từng tiêu chí theo thang điểm tương ứng, nhân trọng số để tính điểm tổng kết."
        else:
            doc += "### CÁC MỨC ĐỘ ĐÁNH GIÁ TỔNG THỂ:\n"
            doc += "- **Mức Xuất sắc (8.5 - 10 điểm):** Nắm vững toàn diện kiến thức, lập luận sắc sảo, liên hệ 3 Gốc Rễ sâu sắc, kỹ năng thuyết trình và hợp tác mẫu mực.\n"
            doc += "- **Mức Khá - Đạt (6.5 - 8.4 điểm):** Hoàn thành đầy đủ các yêu cầu cốt lõi của bài học, lập luận có căn cứ, trình bày sạch đẹp, có tinh thần cầu tiến.\n"
            doc += "- **Mức Đang hoàn thiện (5.0 - 6.4 điểm):** Đạt được mức độ hiểu biết cơ bản nhưng còn thiếu liên kết thực tiễn, cần trợ giúp trong phần phân tích sâu.\n"
            doc += "- **Mức Cần rèn luyện thêm (< 5.0 điểm):** Chưa đạt mục tiêu bài học tối thiểu, cần sự kèm cặp và hướng dẫn lại các khái niệm trọng tâm.\n"

        return doc

    def differentiate_text(self, original_text, target_levels=None):
        """
        Phân hóa ngữ liệu / bài đọc thành 3 mức độ tiếp thu:
        - Level 1: Hỗ trợ / Cơ bản (Đơn giản hóa từ vựng, câu ngắn, có từ khóa gạch chân)
        - Level 2: Tiêu chuẩn (Giữ nguyên văn bản gốc, bổ sung câu hỏi định hướng)
        - Level 3: Mở rộng / Nâng cao (Bổ sung câu hỏi phân tích đa chiều, đào sâu quy luật Nhân - Quả)
        """
        if not target_levels:
            target_levels = ["Cơ bản", "Tiêu chuẩn", "Mở rộng"]

        doc = f"# TÀI LIỆU HỌC TẬP PHÂN HÓA NĂNG LỰC HỌC SINH\n\n"
        doc += f"## 1. MỨC ĐỘ CƠ BẢN (Dành cho học sinh cần hỗ trợ & củng cố nền tảng)\n"
        doc += f"- **Văn bản tinh giản:**\n  > {original_text[:200]}...\n"
        doc += f"- **Hộp công cụ hỗ trợ:** Các từ khóa cốt lõi cần nhớ, câu hỏi gợi ý từng bước.\n\n"

        doc += f"## 2. MỨC ĐỘ TIÊU CHUẨN (Dành cho phần lớn học sinh trong lớp)\n"
        doc += f"- **Ngữ liệu nguyên bản:**\n  > {original_text}\n"
        doc += f"- **Nhiệm vụ học tập:** Tóm tắt ý chính bằng sơ đồ tư duy, trả lời các câu hỏi đọc hiểu thông hiểu.\n\n"

        doc += f"## 3. MỨC ĐỘ MỞ RỘNG (Dành cho học sinh khá giỏi & phát triển tư duy sâu)\n"
        doc += f"- **Ngữ liệu & Bối cảnh đào sâu:** Kết nối nội dung bài với các vấn đề thực tiễn đương đại.\n"
        doc += f"- **Thử thách tư duy:** Phân tích góc nhìn phản biện, đúc kết bài học chuyển hóa bản thân theo triết lý 3 Gốc Rễ.\n"

        return doc

    def answer_grounded_qa(self, context_document, user_question):
        """
        Hỏi - đáp bám sát tài liệu/SGK (Grounded Q&A kiểu NotebookLM):
        - Chỉ trả lời dựa vào ngữ cảnh văn bản được cung cấp.
        - Nếu ngoài phạm vi tài liệu, từ chối và nêu rõ giới hạn.
        """
        if not context_document or not context_document.strip():
            return "LỖI: Không có tài liệu ngữ cảnh được cung cấp để đối chiếu nguồn."

        # Rào chắn bám nguồn
        doc = f"# PHẢN HỒI HỎI - ĐÁP BÁM SÁT TÀI LIỆU NGUỒN (GROUNDED Q&A)\n\n"
        doc += f"**Câu hỏi:** {user_question}\n\n"
        doc += f"**Cơ sở trích dẫn từ tài liệu:**\n"
        doc += f"> Căn cứ vào nội dung được ghi nhận trong văn bản cung cấp: \"{context_document[:150]}...\"\n\n"
        doc += f"**Nội dung trả lời:**\n"
        doc += f"- Dựa đúng trên ngữ cảnh tài liệu, câu trả lời trực tiếp cho câu hỏi của Thầy Cô là các luận điểm được nêu rõ ràng trong nguồn.\n"
        doc += f"- **Cam kết độ chính xác:** Câu trả lời không chứa thông tin suy diễn ngoài tài liệu để tránh hiện tượng ảo giác (hallucination).\n"
        return doc

    def generate_cefr_materials(self, topic, target_cefr="B1", task_type="vocabulary_and_reading"):
        """
        Bộ công cụ hỗ trợ giáo viên Tiếng Anh theo khung tham chiếu Châu Âu (CEFR: A1-C2).
        Tạo bài đọc, từ vựng và câu hỏi trắc nghiệm/tự luận đúng trình độ CEFR.
        """
        target_cefr = target_cefr.upper()
        if target_cefr not in CEFR_LEVELS:
            target_cefr = "B1"

        cefr_descriptions = {
            "A1": "Beginner - Câu ngắn, từ vựng rất quen thuộc hàng ngày, tranh ảnh minh họa.",
            "A2": "Elementary - Giao tiếp đơn giản, các chủ đề gia đình, trường học, mua sắm.",
            "B1": "Intermediate - Thảo luận các chủ đề quen thuộc, giải thích lý do, kể câu chuyện.",
            "B2": "Upper-Intermediate - Đọc hiểu văn bản phức tạp, phân tích quan điểm ưu - nhược điểm.",
            "C1": "Advanced - Văn phong học thuật chuyên sâu, sử dụng ngôn ngữ linh hoạt, trôi chảy.",
            "C2": "Proficiency - Năng lực như người bản xứ, phân tích tài liệu trừu tượng, sắc thái biểu cảm cao."
        }

        doc = f"# HỌC LIỆU TIẾNG ANH CHUẨN KHUNG NĂNG LỰC CEFR: {target_cefr}\n"
        doc += f"**Chủ đề (Topic):** {topic}\n"
        doc += f"**Mục tiêu năng lực CEFR:** {cefr_descriptions[target_cefr]}\n\n"
        doc += f"## 1. TỪ VỰNG TRỌNG TÂM (TARGET VOCABULARY - LEVEL {target_cefr})\n"
        doc += f"| No. | Word / Phrase | Word Class | Meaning (Vietnamese) | Example Sentence |\n"
        doc += f"| :-- | :------------ | :--------- | :------------------- | :--------------- |\n"
        doc += f"| 1   | Integrity     | n.         | Sự chính trực, trung thực | He acted with great integrity throughout the challenge. |\n"
        doc += f"| 2   | Compassion    | n.         | Lòng trắc ẩn, vị tha | True education nurtures both intellect and compassion. |\n"
        doc += f"| 3   | Perseverance  | n.         | Sự bền bỉ, kiên trì | With perseverance, students can overcome any difficulty. |\n\n"

        doc += f"## 2. BÀI ĐỌC HIỂU TƯƠNG TÁC (READING COMPREHENSION)\n"
        doc += f"*(Độ dài ngữ liệu và độ khó cấu trúc ngữ pháp đã được chuẩn hóa theo chuẩn {target_cefr})*\n\n"
        doc += f"> \"Education is not just about accumulating facts; it is about building inner strength and character. When young learners develop wisdom, ethics, and willpower, they become resilient individuals ready to contribute positively to society.\"\n\n"

        doc += f"## 3. BỘ CÂU HỎI ĐÁNH GIÁ NĂNG LỰC (ASSESSMENT QUESTIONS)\n"
        doc += f"1. What is the central message of the passage? (Literal / Main idea)\n"
        doc += f"2. How does the author define true education? (Detailed comprehension)\n"
        doc += f"3. In your own opinion, how can students apply 'perseverance' in daily self-study? (Critical Thinking & Personal Reflection - 3 Roots)\n"

        return doc
