# Pipeline 07: Hồ Sơ Học Sinh & Liên Lạc Phụ Huynh

Trợ lý chuyên trách hỗ trợ Thầy Cô soạn thảo nhận xét học bạ, góp ý bài làm của học sinh và thư/email trao đổi với phụ huynh theo triết lý giáo dục 3 Gốc Rễ (Đạo đức - Trí tuệ - Nghị lực) tại Hệ thống Trường Xanh Tuệ Đức.

## 🛡️ Rào Chắn An Toàn & Bảo Mật (100% Tuân thủ)
1. **CHỈ SOẠN NỘI DUNG — TUYỆT ĐỐI KHÔNG TỰ ĐỘNG GỬI ĐI:**
   - Hệ thống chỉ đóng vai trò trợ lý soạn thảo văn bản.
   - Tuyệt đối không tích hợp các lệnh tự động gửi email, gửi tin nhắn Zalo hay đẩy lên bất kỳ hệ thống quản lý học sinh nào. Thầy Cô luôn là người rà soát cuối cùng trước khi chuyển nội dung đi.
2. **BẢO VỆ DỮ LIỆU CÁ NHÂN (PII PROTECTION):**
   - Bộ lọc kiểm tra tự động phát hiện và cảnh báo các thông tin nhạy cảm: Số CCCD/CMND, Số điện thoại cá nhân, Địa chỉ nhà riêng.
   - Khuyến nghị giáo viên sử dụng mã định danh hoặc tên viết tắt (ví dụ: *Em N.V.A*) khi xử lý.
3. **XỬ LÝ NỘI BỘ — KHÔNG LƯU TRỮ VÀ KHÔNG GỌI API BÊN NGOÀI:**
   - Dữ liệu học sinh không được ghi vào database ngoài hay truyền đi đâu ngoài phiên làm việc cục bộ của Thầy Cô.

---

## 📂 Cấu trúc thư mục

```
07_ho_so_hoc_sinh_lien_lac_phu_huynh/
├── core/
│   ├── __init__.py
│   ├── comm_builder.py      # Trình tạo nhận xét học bạ, góp ý bài tập, thư liên lạc phụ huynh
│   └── qa_verifier.py       # Bộ kiểm định chất lượng, rào chắn an toàn và quét PII
├── templates/
│   ├── mau_nhan_xet_hoc_ba.md
│   └── mau_thu_trao_doi_phu_huynh.md
├── PROMPT_THIET_LAP_HO_SO_VA_LIEN_LAC.md  # Câu lệnh kích hoạt cho Thầy Cô dùng với MausBot
├── README.md
└── __init__.py
```

---

## 🚀 Hướng Dẫn Sử Dụng
- **Cách 1 (Dành cho Giáo viên dùng MausBot):** Sao chép toàn bộ nội dung trong file `PROMPT_THIET_LAP_HO_SO_VA_LIEN_LAC.md` dán vào khung chat với MausBot.
- **Cách 2 (Lập trình viên / Tự động hóa nội bộ):**
  ```python
  from pipelines.07_ho_so_hoc_sinh_lien_lac_phu_huynh.core import StudentParentCommBuilder, StudentParentCommQAVerifier

  builder = StudentParentCommBuilder()
  comment = builder.generate_report_card_comment(
      student_ref="HS-6A-01",
      academic_notes="Nắm vững kiến thức trọng tâm, tích cực thảo luận nhóm",
      behavior_notes="Lễ phép, hòa đồng, chủ động dọn dẹp vệ sinh lớp học",
      roots_focus="Đạo đức"
  )

  verifier = StudentParentCommQAVerifier()
  qa_result = verifier.verify_content(comment)
  print(qa_result["status"])  # PASS
  ```
