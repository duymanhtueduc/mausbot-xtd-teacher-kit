# Pipeline 06: Điểm Tin & Chấm Điểm Công Cụ AI Giáo Dục

Pipeline chuyên trách trinh sát, sàng lọc và đánh giá khách quan các công cụ AI / EdTech mới trên thị trường theo nhu cầu thực tế của giáo viên Việt Nam.

## Điểm Khác Biệt & Cơ Chế Xác Nhận 1-Chạm An Toàn
1. **Không can thiệp ngầm vào máy giáo viên:** Hệ thống **tuyệt đối không tự cài đặt phần mềm lạ, không tự tạo tài khoản hay tự cấp quyền dữ liệu học sinh** dù điểm cao đến đâu.
2. **Cơ chế xác nhận 1-chạm tối giản:**
   - Khi công cụ đạt điểm cao (> 8.0/10) và an toàn (không vi phạm PII, không chi phí ẩn), hệ thống lập tức trình ra một xác nhận dạng 1-chạm duy nhất ("Đồng ý dùng" / "Không dùng") ngay trong bản đề xuất.
   - Thầy Cô không cần đọc tài liệu kỹ thuật dài dòng và không phải trải qua quy trình phê duyệt phức tạp. Sau khi bấm "Đồng ý dùng", Thầy Cô sẽ nhận được hướng dẫn 1-chạm để tự kích hoạt khi cần.
3. **Rubric chấm điểm cố định thang 10:** Đánh giá công tâm dựa trên 5 tiêu chuẩn khắt khe:
   - Khớp đúng các việc giáo viên hay làm (0 - 3.0đ).
   - Chi phí & rào cản thanh toán (0 - 2.0đ).
   - An toàn dữ liệu học sinh & bảo mật (0 - 2.0đ).
   - Phù hợp ngữ cảnh giáo dục Việt Nam (0 - 2.0đ).
   - Tính ổn định & dùng được ngay (0 - 1.0đ).
4. **Ngưỡng hành động:**
   - Điểm **> 8.0/10**: Soạn đề xuất tích hợp ngắn gọn kèm nút bấm xác nhận 1-chạm và audio Telegram.
   - Điểm **5.0 - 8.0/10**: Lưu vào danh sách "Theo dõi", định kỳ rà soát lại ở cuối mỗi bản tin.
5. **Vận hành trên nền tảng MausBot:** Sử dụng trực tiếp khả năng tự động hóa và trinh sát thông tin của MausBot mà không cần cài thêm thư viện phức tạp.

## Tài liệu trong thư mục
- `rubric_cham_diem.md`: Bảng tiêu chuẩn đánh giá chi tiết, danh mục 25 công cụ EdTech tham chiếu và cơ chế xác nhận 1-chạm.
- `PROMPT_THIET_LAP_DIEM_TIN_CONG_CU_GIAO_VIEN.md`: Câu lệnh 1-Click để giáo viên dán vào MausBot kích hoạt lịch chạy tự động.
