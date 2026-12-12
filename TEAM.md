# TEAM — Danh sách thành viên nhóm

- **Tên nhóm:** Canbua
- **Nhóm trưởng:** Nguyễn Huy Hoàng · GitHub [nguyen-huy-hoang-1708](https://github.com/nguyen-huy-hoang-1708)
- **Tình huống:** Claude Code trong lab nhóm của chính nhóm Canbua · Quyết định: **Sửa** (đề xuất có điều kiện) · [Dashboard](report/dashboard-v2.md) · [Memo](report/decision-memo.md)

## Thành viên

| STT | Họ và tên | MSSV | Vai trò | Phân công |
|---:|---|---|---|---|
| 1 | Nguyễn Huy Hoàng | 2A202603366 | Nhóm trưởng · Điều phối + Đo lường & quyết định | Owner mục 1–2 (phạm vi, triệu chứng), mục 8–9 (Khối B, luật quyết định) và memo; owner can thiệp I1; rà chéo mục 5–7; phỏng vấn R0; nộp link fork |
| 2 | Trương Anh Đức | 2A202604096 | Workflow | Owner mục 5–7 (AS-IS/TO-BE, kiểm soát ba thời điểm, lộ trình 30–60–90); phân loại Mollick; owner M4, M5; rà chéo mục 3–4 |
| 3 | Nguyễn Hoàng Trung | 2A202603826 | Bằng chứng & QA | Owner mục 3–4 (quét năm vùng, bằng chứng E1–E4, Khối A); owner can thiệp I2 (bảng số chốt, `scripts/kiem_nhat_quan.py`); đo M1–M6 kỳ Day26; rà chéo mục 1–2, 8–9 và memo |

Cả 3 người phải giải thích được đường đi triệu chứng → E# → A# → I# → M# → quyết định. Phản biện chéo: người không viết phần đó chọn ngẫu nhiên một dòng A# và lần theo đến memo.

## INDIVIDUAL — Đóng góp của từng thành viên

> Bản nháp do Claude Code soạn theo phân công. **Mỗi người tự sửa mục của mình cho đúng việc thực tế đã làm** (luồng TO-BE: phần `Just Me`), rồi xóa dòng "Trạng thái" trước khi nộp.

### NguyenHuyHoang-2A202603366

- **Công việc đã làm:** Chọn tình huống (Claude Code trong lab nhóm, thay cho dự án Trợ lý đặt vé vì pilot chưa chạy nên chưa có triệu chứng quan sát được); điều phối phiên Claude Code thu bằng chứng từ git Day19, Day21–25; chốt phạm vi W1–W3, Khối B và luật quyết định; chốt quyết định Sửa trong memo.
- **Minh chứng:** `report/dashboard-v2.md` mục 1, 2, 8, 9; `report/decision-memo.md`; bảng "Ai làm phần nào" đầu dashboard.
- **Điều đã học:** Có lượt dùng AI cao chưa phải adoption. Lab cá nhân ghi kiểm lại 31/31 dòng, còn lab nhóm chỉ 1/12, dù cùng người và cùng công cụ. Chỗ khác nhau là có người nhận việc rà và có cổng kiểm, không phải kỹ năng dùng AI.
- **Trạng thái:** chờ Hoàng tự xác nhận.

### TruongAnhDuc-2A202604096

- **Công việc đã làm:** Theo phân công: dựng AS-IS/TO-BE cho W1–W3, điểm bàn giao (điều kiện, người nhận, hạn phút 100, phương án quá hạn), ba ca thử luồng, lộ trình 30–60–90; rà chéo mục 3–4. 
- **Minh chứng:** `report/dashboard-v2.md` mục 5, 6, 7; dòng `Rà:` ở mục 3–4.
- **Điều đã học:** Điểm bàn giao phải gắn với lúc bài thay đổi, không chỉ gắn với một mốc giờ. Lỗi Day25 vào repo lúc 13:49, sau giờ lab, nên hạn rà ở phút 100 không chặn được; luồng mới cần thêm bước rà lại khi bài bị sửa sau khi đã rà. Script cũng không thay được người rà: nó vẫn báo `OK` khi một file chứa hai số trái nhau.
- **Trạng thái:** mục "Điều đã học" do  Đức(12/12/2026), dựa trên kết quả rà mục 3–7.

### NguyenHoangTrung-2A202603826

- **Công việc đã làm:** Kiểm chứng độc lập toàn bộ bằng chứng E1–E4 bằng `git log --numstat`, `git show 65d5d7f`, `git show df4310b`, `git shortlog -sn HEAD` trên repo Day19/Day25 và đếm lại AI log gốc Day19 cùng 4 repo cá nhân Day21–24 của bản thân (20/20 dòng, cả 4 ngày đều có `kiem_nop_bai.py`); hoàn thiện mục 3–4 (quét năm vùng, E1–E4, Khối A); rà chéo mục 1–2, 8–9 của dashboard và toàn bộ memo (phát hiện và sửa lỗi bảng Khối B thiếu cột `A#` ở cả 6 dòng M1–M6, đồng bộ ranh giới mục 1 với mục 7–8, siết định nghĩa M3/M4 và phủ kín nhánh Luật 2); mở rộng `report/so-lieu-chot.md` lên 17 khóa dùng chung; nâng cấp `scripts/kiem_nhat_quan.py` (thêm kiểm liên kết 2 chiều Khối A ↔ B, số cột bảng Markdown, mã `I#/E#/W#`, cổng nộp `--chot-nop` và đo nhanh `--do-day26`); cập nhật tiến độ đo trung gian kỳ Day26 và điền dòng sử dụng AI của bản thân trong memo.
- **Minh chứng:** `report/dashboard-v2.md` (mục 3–4, sửa bảng Khối B & Luật 2 ở mục 8–9, bảng kỳ đo Day26 và 2 dòng `Rà:` ở mục 1–2, 8–9); `report/so-lieu-chot.md`; `scripts/kiem_nhat_quan.py`; `report/decision-memo.md` (dòng AI log và dòng `Rà:` của Trung).
- **Điều đã học:** Chính bằng chứng Day25 (commit `65d5d7f` dùng AI dù AI log ghi đã tự kiểm nhưng vẫn lọt 2 lỗi lệch) và lỗi Day26 (bản nháp AI bỏ sót cột `A#` trên cả 6 dòng Khối B mà script cũ không bắt được) cho thấy tự kiểm cảm tính không chặn được lỗi sau AI; chỉ khi có bảng số chốt, người rà độc lập khác owner và script kiểm cấu trúc/cổng nộp tự động thì chất lượng đầu ra nhóm mới giữ ổn định được.
