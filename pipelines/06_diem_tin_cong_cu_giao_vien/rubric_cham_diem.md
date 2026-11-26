# RUBRIC CHẤM ĐIỂM CỐ ĐỊNH: ĐÁNH GIÁ CÔNG CỤ AI / EDTECH DÀNH CHO GIÁO VIÊN
*(Hệ thống Trường Xanh Tuệ Đức — Thang điểm 10.0 chuẩn hóa)*

> **Nguyên tắc an toàn & Cơ chế xác nhận 1-chạm (Quy chuẩn kho công khai):** 
> - Rubric này được sử dụng cố định cho mọi lượt quét tự động. AI tuyệt đối KHÔNG tự ý thay đổi thang điểm hay tiêu chí.
> - Dù công cụ đạt điểm cao (> 8.0/10), hệ thống **TUYỆT ĐỐI KHÔNG tự động cài đặt, tự tạo tài khoản hay tự cấp quyền truy cập dữ liệu học sinh thay giáo viên**.
> - **Cơ chế xác nhận 1-chạm tối giản:** Khi công cụ đạt > 8.0 điểm và không có cờ đỏ an toàn (không vi phạm PII, không lỗ hổng bảo mật, không chi phí ẩn), hệ thống lập tức trình ra một xác nhận dạng 1-chạm duy nhất ("Đồng ý dùng" / "Không dùng") ngay trong bản đề xuất — không yêu cầu đọc tài liệu kỹ thuật dài dòng, không có quy trình phê duyệt nhiều bước phức tạp.
> - Chỉ sau khi giáo viên bấm "Đồng ý dùng", hệ thống mới cung cấp các bước hướng dẫn 1-chạm để giáo viên tự kích hoạt và kết nối an toàn.

---

## 1. THANG ĐIỂM ĐÁNH GIÁ (TỔNG 10.0 ĐIỂM)

### Tiêu chí 1: Khớp đúng 1 trong các việc giáo viên hay làm (0 — 3.0 điểm)
Công cụ phải giải quyết trực tiếp ít nhất một trong các nhóm tác vụ sư phạm thường nhật:
1. Soạn giáo án (Kế hoạch bài dạy CV 5512) & Đề kiểm tra có ma trận đặc tả.
2. Soạn slide bài giảng PowerPoint (ưu tiên chữ sống, chuẩn 16:9 widescreen).
3. Sản xuất video bài giảng (TTS tiếng Việt chuẩn, phụ đề, minh họa sư phạm).
4. Thiết kế học liệu tương tác (Phiếu bài tập Nhân - Quả, Sơ đồ tư duy Mindmap, câu hỏi Google Forms).
5. Chưng cất, lưu trữ và chia sẻ tri thức chuyên môn / kinh nghiệm giảng dạy (Bộ Não Thứ 2).
6. Soạn nhận xét học bạ, góp ý bài làm và thư trao đổi phụ huynh (không tự gửi, chống PII).
7. Xây dựng học liệu nâng cao: Rubric chấm điểm, phân hóa độ khó bài đọc, Grounded Q&A bám nguồn, chuẩn CEFR.

*Thang chấm:*
- **3.0 điểm**: Khớp hoàn hảo và tối ưu sâu cho ít nhất 1 tác vụ sư phạm trên.
- **1.5 — 2.0 điểm**: Hỗ trợ một phần nhưng cần thao tác chuyển đổi định dạng thủ công.
- **0.0 điểm**: Không khớp bất kỳ tác vụ nào trong các nhóm trên. **(BỊ LOẠI NGAY LẬP TỨC KHỎI ĐỀ XUẤT TÍCH HỢP)**.

### Tiêu chí 2: Chi phí & Rào cản tiếp cận (0 — 2.0 điểm)
- **2.0 điểm**: Hoàn toàn miễn phí (Open-Source / Free Tier vĩnh viễn), không yêu cầu thẻ thanh toán quốc tế (Visa/Mastercard), không giới hạn lượt tạo gây nghẽn công việc.
- **1.0 điểm**: Có bản miễn phí đủ dùng cơ bản; gói nâng cao chi phí thấp, thanh toán nội địa thuận tiện.
- **0.0 điểm**: Bắt buộc trả phí định kỳ cao, yêu cầu thẻ tín dụng quốc tế, hoặc giới hạn dùng thử quá ngặt nghèo.

### Tiêu chí 3: An toàn dữ liệu học sinh & Bảo mật sư phạm (0 — 2.0 điểm)
- **2.0 điểm**: Chạy cục bộ (Local/Offline) hoặc có cam kết bảo vệ dữ liệu giáo dục nghiêm ngặt; không yêu cầu nạp dữ liệu định danh học sinh (PII: họ tên đầy đủ, ngày sinh, CCCD, địa chỉ, số điện thoại phụ huynh).
- **1.0 điểm**: Xử lý dữ liệu đám mây nhưng có chính sách quyền riêng tư rõ ràng, cho phép tùy chọn không dùng dữ liệu người dùng để huấn luyện AI.
- **0.0 điểm**: Yêu cầu bắt buộc nạp thông tin học sinh lên máy chủ không rõ nguồn gốc, vi phạm quyền riêng tư trẻ em.

### Tiêu chí 4: Phù hợp ngữ cảnh giáo dục Việt Nam (0 — 2.0 điểm)
- **2.0 điểm**: Hỗ trợ tiếng Việt tự nhiên, chuẩn chính tả UTF-8; nếu liên quan thể thức văn bản/giáo án thì phải bám sát chương trình GDPT 2018 và khung Công văn Bộ GD&ĐT (như CV 5512), không tự suy diễn cấu trúc nước ngoài.
- **1.0 điểm**: Tiếng Việt ở mức dịch máy tạm được, cần giáo viên chỉnh sửa lại câu từ.
- **0.0 điểm**: Không hỗ trợ tiếng Việt hoặc sai lệch hoàn toàn thể thức giáo dục Việt Nam.

### Tiêu chí 5: Tính ổn định & Dùng được ngay (0 — 1.0 điểm)
- **1.0 điểm**: Phần mềm chính thức (Stable release), cài đặt đơn giản hoặc chạy web mượt mà, tài liệu hướng dẫn dễ hiểu cho giáo viên không chuyên CNTT.
- **0.5 điểm**: Bản Beta nhưng chạy tương đối ổn định, giao diện còn một vài điểm chưa tối ưu.
- **0.0 điểm**: Thường xuyên lỗi kết nối, quá phức tạp về môi trường cài đặt lệnh (CLI nâng cao).

---

## 2. QUY CHUẨN ĐÁNH GIÁ & HÀNH ĐỘNG HỆ THỐNG

| Tổng điểm | Xếp loại | Hành động của MausBot |
| :---: | :---: | :--- |
| **> 8.0 / 10** | **ĐẠT CHUẨN CAO** | **Soạn bản Đề xuất tích hợp kèm Nút bấm Xác nhận 1-chạm**: Gửi báo cáo ngắn gọn kèm audio Telegram, trình nút bấm 1-chạm ("Đồng ý dùng" / "Không dùng"). Khi giáo viên bấm "Đồng ý dùng", cung cấp sẵn hướng dẫn 1-chạm để giáo viên tự kích hoạt. Tuyệt đối không tự động cài đặt hay nạp dữ liệu thay giáo viên. |
| **5.0 — 8.0 / 10** | **THEO DÕI** | Đưa vào danh sách "Công cụ chờ nâng cấp". Chỉ liệt kê ngắn 1 dòng trong bản tin, không đề xuất tích hợp. |
| **< 5.0 / 10** | **KHÔNG ĐẠT** | Loại bỏ khỏi bản tin để tránh làm loãng thông tin của thầy cô. |

> **Quy tắc cuối bản tin:** Mọi bản tin điểm tin hằng ngày/hằng tuần luôn dành một mục ngắn cuối cùng để **rà soát lại các công cụ từng được xếp loại Theo dõi** (xem có bản cập nhật mới nào khắc phục được rào cản chi phí, tiếng Việt hay an toàn dữ liệu để nâng điểm hay không).

---

## 3. DANH MỤC THAM CHIẾU 25 CÔNG CỤ EDTECH PHỔ BIẾN BÊN NGOÀI
*(Lưu ý: Toàn bộ là dịch vụ SaaS/đám mây bên thứ ba. Hệ thống CHỈ sử dụng danh mục này để đối chiếu, theo dõi và chấm điểm đề xuất cho giáo viên tham khảo, TUYỆT ĐỐI KHÔNG tự động cài đặt mã nguồn vào máy tính).*

| STT | Tên công cụ EdTech | Nhà phát triển / Nền tảng | Nhóm tác vụ sư phạm tham chiếu | Điểm sơ bộ & Xếp loại |
| :-: | :----------------- | :------------------------ | :----------------------------- | :--------------------: |
| 1   | **ChatGPT (Custom GPTs)** | OpenAI | Soạn giáo án, đề thi, trợ lý học tập | `7.5 / 10` (Theo dõi - Phí Plus, đám mây) |
| 2   | **Gemini (Gems)** | Google | Tích hợp Google Workspace, soạn bài | `7.5 / 10` (Theo dõi - Cần tài khoản Google) |
| 3   | **Claude (Artifacts)** | Anthropic | Lập luận sư phạm sâu, tạo code tương tác | `8.0 / 10` (Theo dõi - Giới hạn lượt tạo) |
| 4   | **MagicSchool AI** | MagicSchool Inc. | Bộ công cụ sư phạm toàn diện 60+ công cụ | `8.2 / 10` (Đạt chuẩn - Bản Free đủ dùng) |
| 5   | **Diffit for Teachers** | Diffit | Phân hóa văn bản, tạo bài đọc đa cấp độ | `8.5 / 10` (Đạt chuẩn - Rất tốt cho phân hóa) |
| 6   | **NotebookLM** | Google | Hỏi đáp bám sát tài liệu nguồn, tạo audio | `8.5 / 10` (Đạt chuẩn - Chống ảo giác tốt) |
| 7   | **Canva for Education** | Canva Pty Ltd | Thiết kế slide, infographic, phiếu bài tập | `8.5 / 10` (Đạt chuẩn - Miễn phí cho GV) |
| 8   | **Gamma App** | Gamma Tech | Tạo bài trình chiếu & web tài liệu bằng AI | `6.5 / 10` (Theo dõi - Giới hạn credit) |
| 9   | **Quizizz AI** | Quizizz Inc. | Tạo câu hỏi trắc nghiệm & game lớp học | `8.0 / 10` (Theo dõi - Phù hợp khởi động bài) |
| 10  | **Kahoot! AI** | Kahoot! ASA | Trò chơi trắc nghiệm tương tác nhóm | `7.0 / 10` (Theo dõi - Giới hạn người chơi free) |
| 11  | **Padlet** | Wallwisher, Inc. | Bảng thảo luận, thu thập ý kiến học sinh | `7.5 / 10` (Theo dõi - Giới hạn số padlet free) |
| 12  | **Wayground (Curipod)** | Curipod AS | Slide tương tác trực tiếp với phản hồi HS | `7.5 / 10` (Theo dõi - Hỗ trợ tương tác tốt) |
| 13  | **Edpuzzle** | Edpuzzle Inc. | Chèn câu hỏi tương tác vào video bài giảng | `8.0 / 10` (Theo dõi - Bản free lưu trữ hạn chế) |
| 14  | **Brisk Teaching** | Brisk Inc. | Tiện ích Chrome hỗ trợ phản hồi & soạn bài | `8.2 / 10` (Đạt chuẩn - Tiện lợi cho trình duyệt) |
| 15  | **SchoolAI** | SchoolAI Inc. | Không gian trợ lý AI có kiểm soát cho HS | `7.5 / 10` (Theo dõi - Cần thiết lập trường học) |
| 16  | **Khanmigo** | Khan Academy | Gia sư AI đồng hành học tập theo định hướng | `7.5 / 10` (Theo dõi - Tiếng Việt đang phát triển) |
| 17  | **Perplexity AI** | Perplexity Inc. | Tra cứu kiến thức có trích dẫn nguồn uy tín | `8.0 / 10` (Theo dõi - Hữu ích cho giáo viên tra cứu) |
| 18  | **Formative AI** | Formative (Smart) | Đánh giá quá trình và chấm bài tự luận | `7.5 / 10` (Theo dõi - Gói nâng cao yêu cầu phí) |
| 19  | **ClassPoint AI** | Inknoe | Tạo trắc nghiệm trực tiếp trong PowerPoint | `7.5 / 10` (Theo dõi - Phụ thuộc add-in PPT) |
| 20  | **Mentimeter** | Mentimeter AB | Thăm dò ý kiến thời gian thực, word cloud | `7.0 / 10` (Theo dõi - Giới hạn slide bản free) |
| 21  | **Socrative** | Showbie Inc. | Kiểm tra nhanh, exit ticket đánh giá cuối giờ | `7.0 / 10` (Theo dõi - Giới hạn sĩ số bản free) |
| 22  | **DeepL** | DeepL SE | Dịch thuật tài liệu học thuật ngữ cảnh cao | `8.0 / 10` (Theo dõi - Hỗ trợ dịch tài liệu tham khảo) |
| 23  | **Grammarly / QuillBot**| Grammarly Inc. | Soát lỗi ngữ pháp và viết lại tiếng Anh | `8.0 / 10` (Theo dõi - Dành cho GV tiếng Anh) |
| 24  | **Wooclap** | Wooclap SA | Bảng câu hỏi tương tác chống xao nhãng | `7.0 / 10` (Theo dõi - Giao diện tiếng Việt hạn chế) |
| 25  | **Tome App** | Tome | Tạo tài liệu số và câu chuyện trực quan bằng AI| `6.0 / 10` (Theo dõi - Giới hạn credit cao) |

---

## 4. VÍ DỤ CHẤM ĐIỂM THỰC TẾ MINH HỌA

### Ví dụ 1: Thư viện `python-pptx` kết hợp Mẫu nhận diện Tuệ Đức (Công cụ nội bộ)
- **Tiêu chí 1 (Khớp việc giáo viên):** `3.0 / 3.0` (Tạo slide bài giảng chữ sống 100%, có sẵn Presenter Notes).
- **Tiêu chí 2 (Chi phí & rào cản):** `2.0 / 2.0` (Mã nguồn mở miễn phí 100%, chạy offline).
- **Tiêu chí 3 (An toàn dữ liệu):** `2.0 / 2.0` (Chạy hoàn toàn trên máy tính giáo viên, 0 rủi ro rò rỉ PII).
- **Tiêu chí 4 (Ngữ cảnh Việt Nam):** `2.0 / 2.0` (Font tiếng Việt Segoe UI chuẩn, màu sắc nhận diện Tuệ Đức).
- **Tiêu chí 5 (Ổn định):** `1.0 / 1.0` (Chạy ổn định, đã đóng gói 1-Click).
- **TỔNG ĐIỂM:** **10.0 / 10.0** ➔ **ĐẠT (Đã tích hợp vào Pipeline 01)**.

### Ví dụ 2: Diffit for Teachers (Công cụ phân hóa bài đọc đám mây)
- **Tiêu chí 1 (Khớp việc giáo viên):** `3.0 / 3.0` (Phân hóa độ khó tài liệu bài đọc theo từng trình độ học sinh).
- **Tiêu chí 2 (Chi phí & rào cản):** `1.5 / 2.0` (Có gói miễn phí đủ tính năng cơ bản cho giáo viên).
- **Tiêu chí 3 (An toàn dữ liệu):** `1.5 / 2.0` (Không bắt buộc nạp thông tin học sinh, chạy tài liệu công khai).
- **Tiêu chí 4 (Ngữ cảnh Việt Nam):** `1.5 / 2.0` (Hỗ trợ tiếng Việt tương đối mượt, có thể xuất sang Google Docs/Forms).
- **Tiêu chí 5 (Ổn định):** `1.0 / 1.0` (Chạy trên web mượt mà, dễ dùng).
- **TỔNG ĐIỂM:** **8.5 / 10.0** ➔ **ĐẠT CHUẨN CAO (Trình xác nhận 1-chạm "Đồng ý dùng" / "Không dùng" để Thầy Cô quyết định nhanh)**.
