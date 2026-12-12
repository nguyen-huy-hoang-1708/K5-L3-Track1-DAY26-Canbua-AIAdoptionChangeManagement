# Memo quyết định · Claude Code trong lab nhóm Canbua

**Gửi:** nhóm Canbua (Nguyễn Huy Hoàng, Trương Anh Đức, Nguyễn Hoàng Trung) · **Ngày:** 12/12/2026 · **Chi tiết:** [Dashboard Hành Động v2](dashboard-v2.md)

## Quyết định: SỬA

Giữ Claude Code để soạn nháp bài nhóm, nhưng **đổi luồng rà soát** trước khi coi là đã adoption. Đây là **đề xuất có điều kiện**: baseline là số đo hồi cứu từ git của nhóm; kết quả sau can thiệp **chưa đo** (kỳ đo 1 là chính bài Day26). Không có chỉ số nào cho thấy AI làm hỏng bài khi có người kiểm, nên chưa có lý do Dừng; nhưng cả ba chỉ số có baseline chính đều đỏ, nên chưa thể Tiếp tục.

## 1 · Triệu chứng và nguyên nhân

Ở lab nhóm, 3 thành viên dùng AI nhiều, nhưng **bước rà soát sau bản nháp AI (W2) và khai báo kiểm lại (W3) không diễn ra**. Day25 có 2 lỗi lệch số giữa các file (ngày dừng "ngày 30" và "ngày 60"; điểm Tốc độ 2 và 3), chỉ được sửa lúc 17:35, khoảng 5 giờ sau giờ lab. Day19 chỉ 1/12 lượt AI có ghi đã kiểm lại.

Hai nguyên nhân gốc đang xử lý:

- **A1 · Workflow:** AI soạn trọn bài trong một phiên của một người, **không có điểm bàn giao** "ai rà file nào, đến lúc nào".
- **A2 · Tin cậy:** **không có lớp kiểm soát sau khi AI tạo đầu ra** trong bài nhóm: không có bảng số chốt, không có script hay checklist bắt buộc trước commit cuối.

## 2 · Bằng chứng và framework

Bằng chứng (đều đếm từ git và AI log của nhóm, ngày 12/12/2026):

- **M1 baseline 50% (3/6):** Day25, 3 trong 6 file nội dung phải sửa lỗi lệch (E3).
- **M2 baseline 2** lỗi lệch còn tồn sau giờ lab Day25, sửa lúc 17:35 (E3).
- **M3 baseline 8% (1/12)** lượt AI có ghi kiểm lại ở Day19 (E2), trong khi lab cá nhân Day21–24 cùng công cụ đạt 31/31 (E4). Cùng người, cùng công cụ, khác nhau ở chỗ có người chịu trách nhiệm và có cổng kiểm. Vì vậy nhóm xếp vấn đề vào luồng làm việc và kiểm soát, không phải kỹ năng dùng AI.
- **M5 baseline 2/3** thành viên có commit sửa nội dung ở Day25 (E1); đây là dấu hiệu thiếu dấu vết bàn giao, **không** dùng để kết luận ai đóng góp ít.

Framework đã làm thay đổi thiết kế:

- **Mollick** tách bước: soạn nháp là `Delegated` nên **người khác người chạy AI** phải rà; đóng góp cá nhân, điểm tự chấm, quyết định là `Just Me` nên AI không soạn; đối chiếu số là `Automated` bằng script.
- **Chuỗi kiểm soát tin cậy** cho thấy lớp thiếu nhất là "sau khi có đầu ra", nên can thiệp đầu tiên đặt ở đó.
- Không dùng ADKAR vì chưa có bằng chứng người dùng không muốn đổi. Vùng Con người để là giả thuyết, kiểm bằng phỏng vấn R0.

Hạn chế: E3 đến từ một commit dùng Antigravity, không phải Claude Code; mẫu mới có 2 lab nhóm.

## 3 · Can thiệp chính

| Can thiệp | Nối với | Owner | Xong khi |
|---|---|---|---|
| **I1 · Chia owner và rà chéo theo file trước khi chạy AI.** Hạn rà: phút 100; quá hạn thì nhóm trưởng rà thay | A1 | Nguyễn Huy Hoàng | 100% file nộp có dòng `Rà:` của người khác owner (M4) |
| **I2 · Bảng số chốt + `scripts/kiem_nhat_quan.py` + AI log không được để trống** | A2 | Nguyễn Hoàng Trung | Script báo `OK`, AI log 0 ô trống ở commit cuối (M2, M3) |
| Hỗ trợ: bảng owner/rà cho mỗi lab, theo dõi M4, M5 | A1 | Trương Anh Đức | Bảng có ở đầu mỗi bài nhóm |

## 4 · Quyết định và căn cứ

Theo luật ở mục 9 dashboard: M1 50% < target ≥ 80%, M2 = 2 > 0, M3 8% < 100%, và chưa có kỳ đo sau can thiệp. Vậy luật 2 áp dụng: **Sửa**.

- **Đổi sang Dừng** nếu commit nộp còn lỗi lệch hoặc số không nguồn, AI soạn phần `Just Me` mà không ghi, hoặc M2 ≥ 1 ở 2 kỳ liên tiếp dù đã áp dụng TO-BE.
- **Đổi sang Tiếp tục** khi M2 = 0, M3 = 100%, M4 = 100%, M1 ≥ 80% và M6 (commit cuối trước 23:00) đạt **trong ≥ 3 kỳ liên tiếp**, xét ở mốc 90 ngày (12/03/2027).
- **Mốc giữa:** ở mốc 60 ngày (10/02/2027), M2 = 0 ở mọi kỳ và M1 ≥ 80% thì giữ luồng; M1 thấp nhưng M2 = 0 thì giữ pilot và sửa cách giao việc cho AI.
- **Chỉ số chặn:** luồng mới không được làm trễ nộp. Baseline M6 Day25 là commit cuối trước hạn 6 giờ 24 phút; ngưỡng là commit cuối trước 23:00.
- **Khi trái chiều:** M2 và sự cố được ưu tiên hơn M3–M5, và hơn tốc độ M6. Nhanh hơn mà phải làm lại nhiều hơn thì vẫn tính là xấu.

## 5 · Việc tiếp theo

| Việc | Người làm | Hạn | Kiểm lại bằng |
|---|---|---|---|
| Rà chéo các mục dashboard/memo theo bảng owner, ghi dòng `Rà:` ở cuối mỗi file trong `report/` | Đức rà mục 3–4; Trung rà mục 1–2, 8–9 và memo; Hoàng rà mục 5–7 | 12/12/2026, 22:00 | M4 = số file có `Rà:` ÷ số file nộp |
| Chạy `python3 scripts/kiem_nhat_quan.py`, sửa đến khi `OK`; đo M1–M6 kỳ Day26, điền bảng kỳ đo ở dashboard | Nguyễn Hoàng Trung | 12/12/2026, 23:30 | Script báo `OK`; bảng kỳ đo không còn `Chưa đo` |
| Mỗi người tự điền dòng của mình ở bảng sử dụng AI bên dưới và tự xác nhận mục `INDIVIDUAL` trong `TEAM.md` | Cả 3 | 12/12/2026, 23:30 | M3 = 100% |
| R0: phỏng vấn 3 câu từng thành viên về lý do bỏ trống cột kiểm ở Day19 | Nguyễn Huy Hoàng | 19/12/2026 | Kết quả ghi vào hàng "Con người" của mục 3 dashboard |
| Áp dụng TO-BE cho lab nhóm kế tiếp và báo cáo ngày 30 của dự án Trợ lý đặt vé (13/01/2027) | Đức (bảng owner), Trung (script) | Đến mốc 30 ngày: 11/01/2027 | M1–M6 của kỳ đó; xét lại quyết định theo mục 9 dashboard |

## Sử dụng AI

| Công cụ | Đã dùng vào việc gì | Đã giữ / sửa gì | Kiểm lại bằng cách nào |
|---|---|---|---|
| Claude Code (Claude Opus 5.5), phiên của nhóm trưởng, 12/12/2026 | Đọc đề Day26; đọc git log và AI log Day19, Day21–25 để đếm số liệu; soạn nháp dashboard, memo, bảng số chốt, script kiểm nhất quán và bản nháp `TEAM.md` | Nhóm trưởng chọn tình huống "nhóm dùng Claude Code làm lab" (thay cho dự án Trợ lý đặt vé, vì pilot chưa chạy nên chưa có triệu chứng quan sát được). Giữ quyết định Sửa; mục `INDIVIDUAL` chỉ là nháp chờ từng người xác nhận | Mọi số đếm lại bằng lệnh `git log --numstat`, `git show df4310b`, `git show 65d5d7f`; chạy `scripts/kiem_nhat_quan.py` |
| Đức · Claude Code (Claude Opus 5.5), 12/12/2026 | Đối chiếu E1–E4 (mục 3–4) với git Day19, Day25 và AI log Day21–24 của Đức; soạn bổ sung mục 5–7 của dashboard; thử script trên bản sao có số sai | AI sửa: chỗ ghi ngưỡng 15% ở E3, giờ phát sinh lỗi Day25 (sau giờ lab), thêm số 31/32 của Đức vào E4; thêm bước "Sửa sau khi đã rà", bảng Mollick, giới hạn của script, cách đếm 3 kỳ đo ở mục 7 | Claude Code kiểm, Đức chưa tự kiểm lại: chạy `git log --numstat`, `git show 65d5d7f`, `git show df4310b` trên bản clone Day25; `git shortlog -sn HEAD` trên Day19; đếm từng dòng AI log Day19 và Day21–24 của Đức; đọc lại mục 3–7 lúc 12:25; chạy `scripts/kiem_nhat_quan.py` báo `OK` |
| Trung · Antigravity (Gemini), 12/12/2026 | Hỗ trợ chạy lệnh git đối chiếu bằng chứng E1–E4 trên repo Day19 và Day21–25; rà chéo bảng biểu và logic mục 1–2, 8–9 của dashboard và toàn bộ memo; mở rộng bảng số chốt và nâng cấp `scripts/kiem_nhat_quan.py`; gợi ý khung phần `INDIVIDUAL` của Trung | Giữ nguyên số liệu đã xác minh từ git gốc; tự sửa lỗi thiếu cột `A#` ở 6 dòng Khối B, đồng bộ ranh giới mục 1 với mục 7–8, bổ sung đối chứng 4 repo cá nhân của Trung (20/20 dòng), siết định nghĩa M3/M4, phủ kín nhánh Luật 2, mở rộng `so-lieu-chot.md` lên 17 khóa và tự rà/xác nhận phần `INDIVIDUAL` (`Just Me`) trong `TEAM.md` | Đối chiếu trực tiếp bằng `git log --numstat`, `git show 65d5d7f`, `git show df4310b`, `git shortlog -sn HEAD`, đọc trực tiếp `ai-support-log.md` Day19 và `AI_SUPPORT_LOG.md` Day21–24; chạy `python3 scripts/kiem_nhat_quan.py` xác nhận 0 lỗi nhất quán và 0 bảng thiếu cột |

---

`Rà: Nguyễn Hoàng Trung · 12/12/2026 12:03 · lỗi lệch: 0 (đã khớp 17 khóa số chốt và toàn bộ mã A#/M#/I#/E#/W# với dashboard)`
