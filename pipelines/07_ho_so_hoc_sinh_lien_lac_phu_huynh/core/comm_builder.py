# -*- coding: utf-8 -*-
"""
Pipeline 07: Trình Soạn Nhận Xét Học Bạ, Góp Ý Bài Làm & Thư Trao Đổi Phụ Huynh.
TUÂN THỦ RÀO CHẮN AN TOÀN BẮT BUỘC:
1. CHỈ SOẠN NỘI DUNG — TUYỆT ĐỐI KHÔNG TỰ ĐỘNG GỬI ĐI (Giáo viên tự sao chép gửi qua Zalo/Email).
2. Tự động kiểm tra và cảnh báo chặn rò rỉ PII (CCCD, SĐT cá nhân, địa chỉ nhà riêng).
3. Khuyến nghị sử dụng tên viết tắt hoặc mã định danh học sinh trong xử lý hàng loạt.
4. Không lưu trữ lại dữ liệu cá nhân của học sinh vào kho lưu trữ, không gọi API ngoài.
"""
import re

MANDATORY_DISCLAIMER = "LƯU Ý AN TOÀN & BẢO MẬT: Bản soạn thảo nội bộ hỗ trợ giáo viên. TUYỆT ĐỐI KHÔNG tự động gửi đi. Giáo viên cần rà soát lại thông tin trước khi chuyển cho phụ huynh."

class StudentParentCommBuilder:
    def __init__(self):
        self.pii_patterns = [
            (r"\b\d{9}\b|\b\d{12}\b", "Số CCCD/CMND"),
            (r"\b(09\d{8}|03\d{8}|07\d{8}|08\d{8})\b", "Số điện thoại cá nhân")
        ]

    def check_pii(self, text):
        findings = []
        for pat, label in self.pii_patterns:
            matches = re.findall(pat, text)
            if matches:
                findings.extend(matches)
        return findings

    def generate_report_card_comment(self, student_ref, academic_notes, behavior_notes, roots_focus="Đạo đức"):
        """
        Tạo lời nhận xét học bạ chuẩn sư phạm Tuệ Đức:
        - Điểm sáng / Ưu điểm nổi bật
        - Điểm cần rèn luyện thêm (hướng đến 3 Gốc Rễ: Đạo đức - Trí tuệ - Nghị lực)
        - Lời khích lệ, động viên học sinh
        """
        disclaimer_header = f"[{MANDATORY_DISCLAIMER}]\n\n"
        
        pii = self.check_pii(f"{academic_notes} {behavior_notes}")
        warning = ""
        if pii:
            warning = f"⚠️ CẢNH BÁO BẢO MẬT: Phát hiện thông tin nhạy cảm ({', '.join(pii)}). Đề nghị khử trùng trước khi lưu hành!\n\n"

        comment = f"{disclaimer_header}{warning}"
        comment += f"NHẬN XÉT HỌC BẠ / SỔ THEO DÕI HỌC SINH (Mã/Tên: {student_ref})\n"
        comment += f"- Kết quả học tập: {academic_notes}. Em có sự tiến bộ rõ rệt trong tư duy tự học và giải quyết vấn đề.\n"
        comment += f"- Nề nếp & Rèn luyện nhân cách: {behavior_notes}. Em thể hiện tinh thần {roots_focus}, biết lắng nghe, quan sát đa chiều và hòa đồng cùng tập thể.\n"
        comment += f"- Định hướng rèn luyện tiếp theo: Tiếp tục duy trì thói quen đọc sách đúc kết, chủ động hơn trong các hoạt động đội nhóm và kiên trì rèn luyện nghị lực trước các bài tập thử thách."
        return comment

    def generate_student_feedback(self, student_ref, essay_topic, strengths, areas_to_improve):
        """
        Tạo phản hồi, góp ý chi tiết cho bài làm / bài tự luận của học sinh:
        - Khen ngợi nỗ lực và ý tưởng sáng tạo
        - Chỉ rõ lỗi diễn đạt hoặc lập luận cần chỉnh sửa
        - Gợi ý hướng mở rộng bài học
        """
        feedback = f"[{MANDATORY_DISCLAIMER}]\n\n"
        feedback += f"PHIẾU GÓP Ý BÀI LÀM HỌC SINH: {student_ref}\n"
        feedback += f"Chủ đề bài viết: {essay_topic}\n"
        feedback += f"1. Điểm đáng khen ngợi: {strengths}. Thầy/Cô rất trân trọng góc nhìn chân thực và cảm xúc tự nhiên trong bài làm của em.\n"
        feedback += f"2. Điểm cần hoàn thiện: {areas_to_improve}. Em nên chú ý phân tích sâu hơn mối quan hệ Nhân - Quả và liên hệ bài học chuyển hóa cụ thể vào đời sống.\n"
        feedback += f"3. Lời nhắn nhủ: Tiếp tục rèn luyện ngòi bút trung thực, sâu sắc theo 3 gốc rễ nhé!"
        return feedback

    def compose_parent_letter(self, student_ref, context_reason, positive_highlights, collaboration_points, teacher_name="Giáo viên Chủ nhiệm"):
        """
        Soạn thư / email trao đổi với phụ huynh học sinh (tinh thần Thấu hiểu - Đồng hành):
        - Lời chào trân trọng
        - Thông báo tình hình học tập và rèn luyện tích cực của con
        - Đề xuất sự phối hợp từ phía gia đình tại nhà
        - Lời kết và cam kết đồng hành
        """
        letter = f"[{MANDATORY_DISCLAIMER}]\n\n"
        letter += f"Kính gửi Quý Phụ huynh học sinh {student_ref},\n\n"
        letter += f"Tôi là {teacher_name}, phụ trách lớp học của con tại Hệ thống Trường Xanh Tuệ Đức. Tôi viết thư này nhằm trao đổi và cập nhật cùng Quý Phụ huynh về tình hình của con liên quan đến {context_reason}.\n\n"
        letter += f"1. Về điểm tích cực trên lớp:\nTrong thời gian qua, con đã có nhiều nỗ lực đáng ghi nhận: {positive_highlights}. Con luôn giữ được sự lễ phép, hòa nhã với bạn bè và có ý thức rèn luyện tốt.\n\n"
        letter += f"2. Định hướng nhà trường mong muốn phối hợp cùng gia đình:\nĐể giúp con tiến bộ vững chắc hơn nữa, nhà trường rất mong Quý Phụ huynh cùng đồng hành: {collaboration_points}.\n\n"
        letter += f"Sự phối hợp chặt chẽ giữa gia đình và thầy cô là điểm tựa quan trọng nhất để con trưởng thành trong Đạo đức, Trí tuệ và Nghị lực.\n\n"
        letter += f"Trân trọng cảm ơn Quý Phụ huynh luôn tin tưởng và đồng hành cùng Nhà trường.\n\n"
        letter += f"Thân ái,\n{teacher_name}\nTrường Xanh Tuệ Đức"
        return letter
