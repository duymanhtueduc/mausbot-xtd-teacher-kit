# Pipeline Chưng Cất Tri Thức Thầy Cô & Bộ Não Thứ 2 (3 Cấp)

Pipeline tự động hóa thu nhận, chuẩn hóa, thẩm định và đưa tri thức sư phạm của 200 thầy cô thuộc 10 phòng ban vào Bộ Não Thứ 2 của Trường Xanh Tuệ Đức.

## Kiến trúc 6 Agent Chuyên trách
1. **`orchestrator.py` — Điều phối (Distillery Orchestrator)**: Tiếp nhận file hồ sơ bản khai từ thầy cô, phân bổ hàng đợi xử lý.
2. **`personal_distiller.py` — Chưng cất cá nhân (Personal Distiller)**: Chuyển đổi dữ liệu hồ sơ thô thành các Đơn vị Tri thức Độc lập (Atomic Knowledge Units: SOP, Case Study, Methodology).
3. **`department_sanitizer.py` — Thẩm định & Khử trùng Phòng ban (Department Gate & Sanitizer)**: Quét và khử trùng triệt để các thông tin PII nhạy cảm (CCCD, SĐT cá nhân), đối chiếu chuẩn nghiệp vụ tổ chuyên môn.
4. **`school_canon.py` — Tổng hợp Trường (School Canon Consolidator)**: Đưa các đơn vị tri thức được duyệt vào Kho Tri thức Chung Toàn Trường, lập chỉ mục tra cứu chéo.
5. **`drive_sync.py` — Đồng bộ & Phân quyền Drive 3 cấp (Drive Sync & ACL)**: Phân luồng tài liệu theo 3 cấp: Cá nhân (Private) -> Tổ/Phòng ban (Shared) -> Toàn trường (Canon). Tự động chặn vượt cấp nếu chưa khử trùng PII.
6. **`competency_auditor.py` — Đánh giá Năng lực Khách quan (Competency Auditor)**: CHỈ tổng hợp số liệu bằng chứng khách quan (độ đầy đủ khai báo, số lượng bài học duyệt Canon, tần suất tái sử dụng); TUYỆT ĐỐI KHÔNG tự quyết thưởng phạt.

## Biểu mẫu chuẩn
- `HO_SO_CHUYEN_MON_THAY_CO.md`: Giáo viên điền thông tin chuyên môn, quy trình ngày/tuần, tình huống sư phạm thực tế và giáo án chia sẻ.
