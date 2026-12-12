# Bảng số chốt · Day26 · Nhóm Canbua

Owner: **Nguyễn Hoàng Trung**. Đã kiểm đối chiếu trực tiếp bằng `git log --numstat`, `git show`, và đọc AI log gốc (Day19, Day21–25) ngày 12/12/2026. Mọi số/ngày/ngưỡng dùng ở [dashboard](dashboard-v2.md) và [memo](decision-memo.md) phải lấy từ bảng này. Thêm số mới thì ghi nguồn. `scripts/kiem_nhat_quan.py` kiểm mỗi giá trị trong cột **Giá trị** xuất hiện đúng nguyên văn ở cả dashboard và memo.

| Khóa | Giá trị | Nguồn / cách đo | Trạng thái |
|---|---|---|---|
| m1_baseline | 50% (3/6) | Day25, `git show df4310b`: 3/6 file nội dung trong `report/` phải sửa lỗi lệch | Đã đo |
| m2_baseline | 2 | Day25, `git show 65d5d7f` vs `df4310b`: lỗi (a) ngày dừng 30/60 (kèm ngưỡng 15%/25%), (b) điểm Tốc độ 2/3; sửa lúc 17:35 | Đã đo |
| m3_baseline | 8% (1/12) | Day19 `ai-support-log.md`: 13 dòng, loại dòng 6 (dựng khung) còn 12 lượt; 1 dòng có nội dung cụ thể hơn mẫu (dù vẫn trong `‹…›`), 9 dòng mẫu, 2 dòng thiếu ô | Đã đo |
| m3_doi_chung | 31/31 | AI log lab cá nhân Day21–24 của nhóm trưởng (14 + 6 + 7 + 4 dòng); kiểm bổ sung trên 4 repo cá nhân của Trung: 20/20 dòng (7 + 3 + 5 + 5) | Đã đo |
| m5_baseline | 2/3 | Day25 `git log --numstat` theo tác giả (Hoàng +113/−64, Trung +83/−68; Đức +2/−2 chỉ điền MSSV ở `TEAM.md`) | Đã đo |
| m6_baseline | 6 giờ 24 phút | Day25 commit cuối `df4310b` lúc 17:35, hạn 23:59 | Đã đo |
| gio_sua_day25 | 17:35 | Day25 commit `df4310b` (`2026-12-11 17:35:03 +0700`) | Đã đo |
| target_m1 | ≥ 80% | Nhóm đặt cho đầu ra AI thô đạt nhất quán ngay lần đầu | Mục tiêu |
| target_m2 | M2 = 0 | Nhóm đặt: 0 lỗi lệch nhất quán còn tồn sau giờ lịch lab | Mục tiêu |
| target_m3 | M3 = 100% | Nhóm đặt: 100% lượt AI tạo nội dung có ghi kiểm lại cụ thể | Mục tiêu |
| target_m4 | M4 = 100% | Nhóm đặt: 100% file nộp có người rà khác owner | Mục tiêu |
| target_m6 | trước 23:00 | Chỉ số chặn năng suất: commit nội dung cuối trước 23:00 (còn ≥ 59 phút trước hạn 23:59) | Mục tiêu |
| han_ra_phut | phút 100 | Hạn bàn giao rà chéo trong luồng TO-BE (quá hạn nhóm trưởng rà thay) | Quy ước |
| so_ky_tiep_tuc | ≥ 3 kỳ liên tiếp | Điều kiện đổi quyết định sang Tiếp tục ở mốc 90 ngày | Ngưỡng |
| ngay_30 | 11/01/2027 | Ngày 0 = 12/12/2026 | Mốc |
| ngay_60 | 10/02/2027 | Ngày 0 = 12/12/2026 | Mốc |
| ngay_90 | 12/03/2027 | Ngày 0 = 12/12/2026 | Mốc |
