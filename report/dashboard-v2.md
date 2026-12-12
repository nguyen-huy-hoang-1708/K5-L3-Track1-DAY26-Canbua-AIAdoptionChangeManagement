# Dashboard Hành Động v2 · Nhóm Canbua · Day26

> **Một câu:** Claude Code, dành cho 3 thành viên nhóm Canbua làm lab nhóm, đang vướng ở **bước rà soát sau khi AI soạn nháp**: AI viết nhanh, nhưng không ai được giao nhận và kiểm phần AI viết, nên lỗi lệch số giữa các file lọt qua giờ lab và cột "đã kiểm lại" trong AI log bị bỏ trống.
>
> **Quyết định đề xuất: SỬA** (giữ Claude Code để soạn nháp, đổi luồng rà soát của nhóm). Đây là **đề xuất có điều kiện**: baseline đo hồi cứu từ git của nhóm, còn kết quả sau can thiệp **chưa đo**. Xem [memo](decision-memo.md).

**Ngày lập:** 12/12/2026 · **Nguồn số liệu:** git log và AI log của chính nhóm (repo Day19, Day21–25 trên GitHub của nhóm trưởng; đối chiếu bổ sung 4 repo cá nhân Day21–24 của Trung), đã kiểm bằng lệnh `git log --numstat`, `git show`. Chỉ dùng siêu dữ liệu commit và nội dung bài của nhóm, không có dữ liệu cá nhân bên ngoài. Bảng số dùng chung nằm ở [so-lieu-chot.md](so-lieu-chot.md).

**Quy ước trạng thái số:** `Đã đo` = nhóm tự đếm được từ git/AI log, ghi rõ nguồn · `Chưa đo` = chưa có dữ liệu, kèm người đo và ngày đo · `Mục tiêu` = mức cần đạt, không phải kết quả.

**Ai làm phần nào trong dashboard** (áp dụng luôn luồng TO-BE ở mục 5 cho chính bài này):

| Mục | Owner (chịu trách nhiệm nội dung) | Người rà chéo | Bản nháp |
|---|---|---|---|
| 1 Phạm vi · 2 Triệu chứng | Nguyễn Huy Hoàng (điều phối) | Nguyễn Hoàng Trung | Claude Code |
| 3 Quét năm vùng · 4 Khối A (bằng chứng, nguyên nhân) | Nguyễn Hoàng Trung (bằng chứng & QA) | Trương Anh Đức | Claude Code |
| 5 AS-IS/TO-BE · 6 Kiểm soát · 7 Lộ trình | Trương Anh Đức (workflow) | Nguyễn Huy Hoàng | Claude Code |
| 8 Khối B · 9 Luật quyết định · memo | Nguyễn Huy Hoàng (đo lường & quyết định) | Nguyễn Hoàng Trung | Claude Code |

---

## 1. Phạm vi

| Trường | Nội dung |
|---|---|
| **Công cụ AI** | **Claude Code** (Anthropic), chạy trong ứng dụng Claude desktop trên repo bài lab. Chức năng dùng: đọc đề và repo, soạn nháp các file Markdown, đối chiếu số với file nguồn, chạy script kiểm. |
| **Nhóm người dùng chính** | 3 thành viên nhóm Canbua (K5 · Track 1) khi làm **lab nhóm** trong khung khoảng 120 phút và nộp một repo chung: Nguyễn Huy Hoàng (nhóm trưởng), Trương Anh Đức, Nguyễn Hoàng Trung. |
| **Phân biệt vai** | Người dùng: cả 3 thành viên. Người quyết định nộp: nhóm trưởng. Người chịu trách nhiệm dữ liệu/số liệu: thành viên phụ trách bằng chứng & QA. Người nhận đầu ra: người chấm của lớp (chấm theo `RUBRIC.md`). |
| **Mục tiêu công việc** | Nộp đúng hạn một bài nhóm **nhất quán, có nguồn, mỗi thành viên giải thích được phần của mình**. Một bài được tính là xong khi commit cuối trước hạn có: số/ngày/ngưỡng khớp giữa các file, AI log ghi rõ đã kiểm thế nào, `TEAM.md` đủ người. "Dùng AI nhiều hơn" **không** phải mục tiêu. |
| **Ranh giới** | Trong phạm vi: lab **nhóm** (Day19, Day25, Day26 và các lab nhóm sau; từ chặng 31–90 ngày áp dụng cùng luồng cho báo cáo 1 trang nhóm ngày 30/60/90 của dự án Trợ lý đặt vé, xem mục 7–8). Ngoài phạm vi: lab cá nhân Day21–24 (chỉ dùng làm nhóm đối chứng), viết code ứng dụng, công cụ AI khác. **Ghi chú:** Trung dùng Antigravity (Gemini) cho cùng chức năng soạn nháp ở Day19 và Day25; nhóm không phân tích công cụ này, nhưng giữ bằng chứng E3 vì lỗi nằm ở bước thiếu kiểm soát sau AI, không phụ thuộc công cụ (xem hạn chế ở mục 4). |

### Workflow trong phạm vi

| Mã | Tên | Điểm bắt đầu | Đầu vào | Các bước chính hiện tại (AS-IS) | Đầu ra và điểm kết thúc | Ngoài phạm vi |
|---|---|---|---|---|---|---|
| **W1** | Soạn bản nháp bài lab nhóm bằng AI | Nhóm trưởng fork repo đề; buổi lab bắt đầu | Đề trong `docs/`, rubric, dữ liệu dự án các ngày trước (Day21/23/25) | Một thành viên mở Claude Code, giao "đọc đề và hoàn thành bài", AI soạn trọn các file; commit lên `main` | Bản nháp đủ mọi file trên `main`. Kết thúc khi có commit chứa đủ các file nộp | Phần thảo luận miệng của nhóm (không có dấu vết để đo) |
| **W2** | Rà soát và kiểm nhất quán trước khi nộp | Có commit bản nháp đầy đủ trên `main` | Bản nháp; file nguồn số liệu; rubric | Ai rảnh thì đọc và sửa; không chia ai rà file nào, không có danh sách số cần khớp; sửa trực tiếp trên `main` | Commit cuối trước hạn 23:59. **Xong khi** số/ngày/ngưỡng khớp giữa mọi file và với nguồn | Sửa sau hạn (không được chấm) |
| **W3** | Khai báo dùng AI và đóng góp cá nhân | Bài gần xong | Lịch sử phiên AI, commit, việc từng người đã làm | Một người điền AI log/`TEAM.md` cho cả nhóm; cột "đã kiểm lại/tự sửa" để mẫu chờ từng người điền | AI log có cột kiểm lại cho **mỗi** lượt dùng AI; mục `INDIVIDUAL` do chính người đó xác nhận. Kết thúc cùng commit cuối | Nhật ký chat riêng của từng người (không đưa lên repo) |

## 2. Triệu chứng quan sát được

**Ai, bước nào:** cả 3 thành viên, ở **W2** (rà soát sau bản nháp AI) và **W3** (cột "đã kiểm lại" trong AI log).

**Dấu hiệu (đã đo hồi cứu từ git):**

1. **Day25:** commit chuyển bài sang đội 3 người (13:49, có dùng AI) đưa vào **2 lỗi lệch số giữa các file**: ngày dừng "ngày 30" ở 2 file trái với "ngày 60" ở file RACI; điểm Tốc độ của một thành viên ghi 2 ở bảng Bài 4 (trung bình 2,3) trong khi phiếu cá nhân ghi 3 (trung bình đúng 2,7). Cả 2 lỗi **chỉ được phát hiện và sửa lúc 17:35**, sau giờ kết thúc lịch lab (12:35) khoảng 5 giờ. 3/6 file nội dung phải sửa.
2. **Day19:** AI log có 12 lượt AI tạo nội dung, nhưng cột "Phần nhóm đã tự chỉnh sửa / bác bỏ" chỉ có nội dung ở **1/12 dòng**; 9 dòng còn để mẫu `‹…›`, 2 dòng không có ô.
3. **Đối chứng:** ở 4 lab **cá nhân** Day21–24 (cùng công cụ, một người tự làm và tự kiểm), cột kiểm lại có nội dung ở **31/31 dòng**.

Nhóm **không** viết "thành viên lười rà" hay "thiếu kỹ năng": đó là giả thuyết, được kiểm ở mục 3–4.

**Đơn vị quan sát:**

- **Ca chính = một lượt AI tạo nội dung được đưa vào repo nhóm** (tương ứng một dòng AI log). Loại ra: lượt AI chỉ dựng khung trống không có nội dung (ví dụ dòng 6 AI log Day19). Nhiều commit của cùng một lượt chỉ tính 1.
- **Lỗi lệch nhất quán = một con số/ngày/ngưỡng mang hai giá trị khác nhau ở ≥ 2 file của cùng bài.** Tính một lần cho mỗi sự kiện, dù xuất hiện ở bao nhiêu file. Lỗi đã có từ repo đề không tính.
- **Kỳ quan sát = một lab nhóm** (từ commit fork đến commit cuối trước hạn).

## 3. Quét năm vùng

| Vùng | Tín hiệu đã thấy | Điều chưa biết | Đánh dấu |
|---|---|---|---|
| **Sẵn sàng** | Cả 3 người đều có công cụ AI và đã dùng ở nhiều lab. Nhóm chưa thống nhất **một** công cụ: Claude Code (Hoàng, Đức), Antigravity (Trung) ở Day19, Day25. Mục tiêu đo được đã có sẵn (rubric từng lab). | Mỗi người có đủ hạn mức dùng Claude Code trong giờ lab không. | Có tín hiệu (nhẹ) |
| **Workflow** | AI soạn trọn bài trong **một phiên của một người**, không có bước bàn giao "ai rà file nào, đến lúc nào". Day25: 1 thành viên chỉ có commit điền MSSV (+2/−2 dòng) dù `TEAM.md` ghi người đó phụ trách Bài 3; tức là nội dung của họ vào repo qua phiên AI của người khác, không ghi ai đã rà. Day19: lỗi "trùng/mất cột sau khi merge 3 nhánh" (AI log dòng 11). | Thời gian thực tế dành cho rà soát trong mỗi lab (chưa ghi). | **Có tín hiệu** |
| **Con người** | Ở lab cá nhân, cùng người dùng cùng công cụ vẫn ghi đủ 31/31 dòng kiểm lại (kiểm bổ sung: Trung 20/20 dòng, Đức 31/32 dòng), nên chưa thấy dấu hiệu "không biết cách kiểm". Day19 có 1 lượt AI soạn nháp đoạn đóng góp cá nhân (dòng 13), việc mà khung AI log Day19 xếp vào phạm vi cấm, cho thấy ranh giới "việc người phải tự làm" chưa rõ. | Lý do bỏ trống cột kiểm: không có thời gian, nghĩ người khác điền, hay không coi là việc của mình? Chưa hỏi. | Chưa đủ dữ liệu |
| **Tin cậy** | Không có lớp kiểm **sau khi AI tạo đầu ra** ở bài nhóm: không danh sách số chốt, không script đối chiếu. 2 lỗi lệch Day25 đi thẳng lên `main` dù bảng AI log trong `TEAM.md` Day25 ghi đã tự kiểm điểm trung bình Bài 4. Ở lab cá nhân Day21–24 có script `kiem_nop_bai.py` của đề làm cổng kiểm và AI log ghi đã chạy. | Có lỗi lệch nào ở bài nhóm cũ còn chưa phát hiện không (chưa rà toàn bộ Day19). | **Có tín hiệu** |
| **Đo lường** | Nhóm chỉ theo dõi "đã nộp/chưa"; checklist README Day25 vẫn còn 2 ô chưa tick khi nộp. Chưa đếm lỗi lệch, chưa ghi ai rà file nào, nên không so được trước/sau. | Chưa có baseline thời gian rà soát. | Có tín hiệu |

**Vùng chọn xử lý:** Workflow và Tin cậy (có bằng chứng mạnh nhất, giải thích trực tiếp triệu chứng). Con người để ở dạng giả thuyết, kiểm bằng phỏng vấn ngắn ở kỳ 0–30 ngày (việc R0 ở mục 7).

## 4. Khối A · Chẩn đoán và can thiệp

### Bằng chứng dùng trong bài

| Mã | Bằng chứng | Cách đo / thời điểm / mẫu số | Hạn chế |
|---|---|---|---|
| **E1** | Day25: thay đổi theo thành viên. Hoàng 2 commit (`669d198`, `df4310b`: +113/−64 dòng), Trung 1 commit (`65d5d7f`: +83/−68), Đức 1 commit (`00d6bae`: +2/−2, chỉ điền MSSV ở `TEAM.md`). Số thành viên có commit sửa nội dung bài: **2/3**. Day19: **3/3** (Hoàng 4, Đức 5, Trung 4 commit nội dung). | `git log --numstat` (Day25) và `git shortlog -sn HEAD` (Day19) theo tác giả, bỏ commit của repo đề và merge commit. Trung đã đối chiếu lại ngày 12/12/2026. | Số commit không bằng đóng góp: có thể đóng góp qua thảo luận hoặc nhờ người khác commit. Bằng chứng này chỉ cho thấy **không có dấu vết bàn giao/rà**, không chứng minh ai làm ít. `TEAM.md` Day25 có ghi chung "cả 3 thành viên tự soát phần việc", nhưng không ghi ai rà file nào, lúc nào. |
| **E2** | Day19 AI log: 13 dòng, loại dòng 6 (chỉ dựng khung, `—`) còn **12 lượt**. Cột tự sửa/bác bỏ chỉ có **1/12** dòng có nội dung cụ thể hơn mẫu (dòng 11); 9 dòng để mẫu (`#1–5`: `‹…›`, `#7–10`: `‹Tên ghi phần tự sửa / bác bỏ›`), 2 dòng (`#12–13`) thiếu hẳn cột 6. | Đọc và đếm trực tiếp từng dòng bảng `ai-support-log.md` Day19. Trung kiểm lại ngày 12/12/2026. | Ngay cả dòng 11 (`‹Trung rà soát lại…›`) vẫn nằm trong dấu `‹…›` gợi ý; nếu tính chặt thì tỷ lệ còn có thể là 0/12. Ngoài ra chưa phân biệt được "không kiểm" với "kiểm mà không ghi". |
| **E3** | Day25: commit `65d5d7f` lúc 13:49 (chuyển sang 3 người, dùng Antigravity) đưa vào 2 lỗi lệch: (a) "cổng dừng ngày 30" ở `01-stakeholder.md` và `02-pitch-ca-nhan.md` (riêng pitch cá nhân còn ghi ngưỡng sửa từ 15%) trái với "ngày 60" (ngưỡng ≥ 25%) ở `02-pitch-raci.md`; (b) điểm Tốc độ của Trung ghi 2 ở bảng Bài 4 (TB 2,3) khác phiếu cá nhân 3 (TB 2,7). Đáng chú ý, `TEAM.md` Day25 vẫn ghi đã kiểm lại điểm TB Bài 4 nhưng lỗi vẫn lọt. Sửa ở commit `df4310b` lúc 17:35, **sau giờ lab 12:35 khoảng 5 giờ** (tồn tại 3 giờ 46 phút sau commit gây lỗi). File phải sửa: **3/6** file nội dung trong `report/`. | `git show 65d5d7f`, `git show df4310b`, đối chiếu cả `669d198` để xác nhận commit nào đưa lỗi vào. Trung kiểm lại ngày 12/12/2026. | Commit 13:49 dùng Antigravity, không phải Claude Code. Commit này vào **sau** giờ lab (12:35) 1 giờ 14 phút, nên lỗi phát sinh ở lần sửa muộn chứ không có sẵn trong giờ lab; hạn rà trong giờ lab không đủ để chặn, phải rà lại khi bài đổi (mục 5). Chỉ 1 lab nhóm; cần thêm kỳ đo để khái quát hóa. |
| **E4** | Đối chứng lab cá nhân Day21–24: trên 4 repo của nhóm trưởng (Claude Code), cột "đã kiểm lại" có nội dung ở **31/31 dòng** (14 + 6 + 7 + 4). Kiểm bổ sung trên 4 repo cá nhân Day21–24 của Trung (Antigravity/Gemini) cũng đạt **20/20 dòng** (7 + 3 + 5 + 5), và cả 4 ngày đều có `scripts/kiem_nop_bai.py` của đề làm cổng kiểm. 4 repo của Đức (Claude Code) đạt **31/32 dòng** có dùng AI (13/14 + 5/5 + 9/9 + 4/4); dòng trống là "README, AI log" ở Day21. | Đếm dòng bảng trong `AI_SUPPORT_LOG.md` của 4 repo nhóm trưởng và đối chiếu thêm 4 repo cá nhân của Trung ngày 12/12/2026. | Lab cá nhân có mẫu log yêu cầu cột kiểm rõ hơn và có script kiểm của đề; một phần khác biệt có thể do thiết kế đề, không chỉ do cách làm nhóm. Log Day23 của Đức chép một phần từ log của Hoàng nên không độc lập; bỏ Day23 thì Đức còn 22/23. Có ghi ở cột kiểm chưa chứng minh là đã kiểm kỹ. |

### Bảng Khối A

| A# | Triệu chứng · vùng · workflow | Bằng chứng | Nguyên nhân gốc (và chỗ chưa chắc) | Framework và lý do chọn | Can thiệp chính · owner · dấu hiệu hoàn thành | Chỉ số liên kết |
|---|---|---|---|---|---|---|
| **A1** | Lỗi lệch còn tồn sau giờ lab (phát sinh ở lần sửa 13:49, đến 17:35 mới sửa); nội dung của thành viên vào repo qua phiên AI của người khác, không ai ghi đã rà · **Workflow** · W1 → W2 | E1, E3; đối chứng E4 | **Luồng nhóm không có điểm bàn giao sau bản nháp AI:** AI soạn trọn bài trong một phiên của một người, không ai được giao rà file cụ thể với hạn cụ thể. Vì vậy rà soát chỉ diễn ra khi có người tình cờ đọc lại (Day25: 17:35). E4 cho thấy cùng người, cùng công cụ, khi có người chịu trách nhiệm rõ (lab cá nhân) thì bước kiểm vẫn diễn ra. **Chưa chắc:** chưa loại trừ được lý do thiếu thời gian (kiểm ở R0). | **Mollick** · chọn vì câu hỏi đúng là "bước nào AI làm, bước nào người phải giữ". Kết quả làm đổi thiết kế: soạn nháp = `Delegated` (AI làm, **người khác người chạy AI** phải rà); đóng góp cá nhân, điểm tự chấm, quyết định cuối = `Just Me` (AI không soạn); đối chiếu số giữa file = `Automated` (script, rủi ro thấp, có đường lui là đối chiếu tay). | **I1 · Chia owner + rà chéo theo file trước khi chạy AI.** Phút 0–12: nhóm trưởng chia mỗi file một owner và một người rà khác owner, ghi bảng "Ai làm phần nào" ở đầu bài. AI chỉ soạn theo yêu cầu của owner file. Phút 90–100: người rà đọc, đánh dấu `Rà: tên · giờ` ở cuối file. Owner: **Hoàng**. Xong khi 100% file nộp có dòng `Rà:` của người khác owner. | M3, M4, M5 |
| **A2** | 2 lỗi lệch số đi thẳng lên `main`; cột kiểm lại trong AI log bỏ trống 11/12 dòng · **Tin cậy** · W2, W3 | E2, E3; đối chứng E4 | **Thiếu lớp kiểm soát sau khi AI tạo đầu ra trong bài nhóm:** không có danh sách số chốt để đối chiếu, không có script hoặc checklist bắt buộc trước commit cuối, và AI log không bị chặn khi cột kiểm còn trống. Lab cá nhân có cổng kiểm (script của đề) và hầu như không có hiện tượng này (E4). **Chưa chắc:** E2 chưa phân biệt "không kiểm" với "kiểm mà không ghi". | **Chuỗi kiểm soát tin cậy** · chọn vì lỗi không bị chặn ở đâu cả. Theo dấu lỗi E3: *trước* AI: không có số chốt → AI chép số từ file cũ; *trong*: không ai so với nguồn; *sau*: không có QA mẫu trước khi nộp. Lớp thiếu nhất là "sau", nên can thiệp đặt ở đó trước. | **I2 · Bảng số chốt + script kiểm nhất quán + AI log bắt buộc.** Trước AI: `report/so-lieu-chot.md` giữ mọi số/ngày/ngưỡng dùng chung, AI chỉ được lấy số từ đây. Sau AI: chạy `scripts/kiem_nhat_quan.py` (mã A#/M# và số chốt khớp giữa dashboard và memo) trước commit cuối; AI log không có ô trống mới được nộp. Owner: **Trung**. Xong khi script báo `OK` và 0 ô trống trong AI log ở commit cuối. | M1, M2, M3 |

**Phản biện chéo đã làm cho A1/A2:** (1) "Có phải chỉ do thiếu thời gian?" Nếu đúng, lỗi lệch phải xuất hiện cả ở lab cá nhân khi vội; E4 gần như không thấy bỏ trống cột kiểm (nhóm trưởng 31/31, Trung 20/20, Đức 31/32). Nhưng E4 có khác biệt về đề (có script), nên giữ "thiếu thời gian" là giả thuyết phụ, kiểm ở R0. (2) "E3 xảy ra trên Antigravity chứ không phải Claude Code thì sao kết luận cho Claude Code?" Bản nháp Claude Code của chính bài Day26 (commit `4a578d2`) cũng bỏ sót cột `A#` trên cả 6 dòng Khối B và chỉ bị phát hiện khi Trung rà chéo — củng cố thêm rằng lỗi nằm ở việc thiếu lớp kiểm soát sau AI chứ không phụ thuộc riêng một công cụ.

## 5. Workflow trước/sau (cùng đơn vị: một lab nhóm)

Cả ba workflow đều đổi: **W1** đổi người giao việc cho AI (A1), **W2** thêm bàn giao và cổng kiểm (A1, A2), **W3** đổi người khai báo (A2).

| Mục so sánh | AS-IS · trước can thiệp | TO-BE · sau can thiệp |
|---|---|---|
| **Bắt đầu, kết thúc** | Fork repo đề → commit cuối trước 23:59 | **Giữ nguyên** để so trước/sau được |
| **W1 · Phút 0–12 · khóa phạm vi** | Một người đọc đề, các bạn đọc riêng | Hoàng chia **owner + người rà** cho từng file (bảng ở đầu bài). Trung tạo `so-lieu-chot.md` với các số đã biết từ nguồn. *(Just Me)* |
| **W1 · Soạn nháp** | 1 người chạy Claude Code: "đọc đề và hoàn thành bài", AI viết mọi file | Owner từng file chạy Claude Code cho file của mình, yêu cầu AI chỉ dùng số trong `so-lieu-chot.md`; số mới phải thêm vào bảng chốt kèm nguồn. *(Delegated: AI tạo nháp, owner duyệt)* |
| **W3 · Phần chỉ người làm** | AI có thể soạn cả đóng góp cá nhân, điểm tự chấm | Mục `INDIVIDUAL`, điểm tự chấm, quyết định Tiếp tục/Sửa/Dừng: **người tự viết hoặc tự xác nhận từng dòng**; AI chỉ gợi ý định dạng. *(Just Me)* |
| **W2 · Bàn giao rà soát** | Không có; ai rảnh thì đọc | **Điều kiện:** owner commit file với lời nhắn `Nháp xong: <file>`. **Người chuyển:** owner file. **Người nhận:** người rà đã ghi ở bảng. **Thông tin tối thiểu:** file, số mới thêm vào bảng chốt, chỗ AI không chắc. **Hạn:** phút 100. **Quá hạn:** Hoàng rà thay và ghi `Rà thay`; nếu Hoàng là owner thì Trung rà. |
| **W2 · Kiểm nhất quán** | Không có | `Automated`: chạy `python3 scripts/kiem_nhat_quan.py` sau khi rà. Lỗi → owner file sửa, chạy lại. **Giới hạn:** script chỉ báo khi giá trị chốt **vắng mặt** ở dashboard hoặc memo; nếu giá trị đúng còn ở một chỗ và giá trị sai nằm ở chỗ khác, script vẫn báo `OK`. Vì vậy script không thay người rà. |
| **W2 · Sửa sau khi đã rà** | Sửa thẳng lên `main`, không ai rà lại (Day25: commit 13:49 đưa 2 lỗi vào sau giờ lab) | **Điều kiện:** có commit đổi nội dung sau giờ ghi ở dòng `Rà:`. Dòng `Rà:` đó hết hiệu lực. **Người chuyển:** người sửa, báo file và chỗ đã đổi. **Người nhận:** người rà của file; nếu chính người rà sửa thì owner đọc lại. **Hạn:** 30 phút và trước 23:00. Người nhận đọc `git diff`, cập nhật giờ ở dòng `Rà:`. **Quá hạn:** Hoàng rà thay; không ai rà kịp thì `git revert` về bản đã rà rồi nộp. |
| **W3 · Khai báo AI** | Một người điền cho cả nhóm, ô kiểm để mẫu | Mỗi người tự điền dòng của mình trong bảng AI ở memo/`TEAM.md`: việc AI làm, đã giữ/sửa gì, kiểm bằng cách nào. Còn ô trống thì **không nộp**. |
| **Đường lui** | Không rõ | **AI không đủ căn cứ** (không có nguồn số): ghi `Chưa đo` + người đo + ngày, không để AI điền số. **AI trả sai nghe hợp lý** (số lệch bảng chốt): script/người rà chặn, owner sửa theo nguồn. **AI không dùng được** (hết hạn mức, lỗi mạng): owner tự viết theo khung đề, giữ nguyên bước rà và kiểm. **Lỗi phát hiện sau commit cuối nhưng trước hạn:** owner sửa, người rà xác nhận lại. |

**Bốn ca thử luồng TO-BE:** *Ca chuẩn* – owner nháp bằng AI → rà → script OK → nộp. *Ca thiếu dữ liệu* – AI đề xuất số không có nguồn → owner thay bằng `Chưa đo` và kế hoạch đo. *Ca AI sai nghe hợp lý* – AI chép "ngày 30" từ bản cũ trong khi bảng chốt ghi "ngày 60" → người rà so từng số với bảng chốt và thấy lệch → owner sửa trước phút 110 → chạy lại script. Script chỉ tự bắt được ca này nếu "ngày 60" biến mất hoàn toàn khỏi file. *Ca sửa muộn* (như Day25) – có người dùng AI sửa bài sau khi đã rà → dòng `Rà:` hết hiệu lực → rà lại phần thay đổi, hoặc quay về bản đã rà.

**Phân loại bước theo Mollick (ranh giới người–AI):**

| Bước | Loại | Vì sao xếp như vậy | Ai chịu trách nhiệm đầu ra |
|---|---|---|---|
| Chia owner và người rà; chốt số và nguồn | `Just Me` | Đây là chỗ giao trách nhiệm; AI không nhận trách nhiệm thay người được | Hoàng (chia việc); Trung (số chốt) |
| Soạn nháp từng file | `Delegated` | AI viết nhanh nhưng có thể chép số cũ (E3), nên phải có người khác owner rà | Owner file duyệt; người rà ký `Rà:` |
| Đối chiếu số chốt và mã giữa các file | `Automated` | Rủi ro thấp: script chỉ đọc, luật kiểm cố định, chạy lại được. Đường lui: đối chiếu tay theo bảng chốt | Trung |
| Rà nội dung, ký `Rà:` | `Just Me` | Script không bắt được hai số trái nhau trong cùng file; AI tự rà bài AI viết thì không có người kiểm độc lập | Người rà của file |
| Đóng góp cá nhân, điểm tự chấm | `Just Me` | Chỉ người đó biết mình đã làm và học gì. Day19 từng để AI nháp phần này (AI log dòng 13) | Từng thành viên |
| Quyết định Tiếp tục/Sửa/Dừng và nộp | `Just Me` | Ảnh hưởng cả nhóm, cần người chịu trách nhiệm | Hoàng |

## 6. Kiểm soát ở ba thời điểm

| Thời điểm | Cơ chế | Owner | Dấu hiệu theo dõi |
|---|---|---|---|
| **Trước khi AI xử lý** | AI chỉ đọc repo đề và repo của nhóm; số/ngày/ngưỡng lấy từ `so-lieu-chot.md`; dữ liệu đã ẩn danh mới được đưa vào repo (theo `RULES.md`). Thiếu nguồn thì chặn: ghi `Chưa đo`. | Trung | Mỗi số trong bảng chốt có cột nguồn |
| **Khi có đầu ra AI** | Owner đọc toàn bộ file trước khi commit; câu nghe hợp lý mà không có nguồn → xóa hoặc ghi giả thuyết. Người rà khác owner đọc, so từng số với bảng chốt rồi ký `Rà:`. Chưa có dòng `Rà:` thì file chưa được nộp. | Owner từng file; người rà | Dòng `Rà: tên · giờ` (M4) |
| **Sau khi dùng đầu ra** | Script kiểm nhất quán trước commit cuối; commit sau khi rà thì rà lại phần đổi trong 30 phút (mục 5); ai thấy lỗi thì báo owner file và Hoàng, owner sửa trước hạn nộp; phản biện chéo 1 dòng A# → M# → memo; lỗi phát hiện sau nộp ghi vào mục "Lỗi sau nộp" của memo lab đó và thêm kiểm tra tương ứng vào script. Lỗi cùng loại lặp ở 2 lab liên tiếp → bỏ bước AI soạn file đó, owner tự viết (bước đó quay về `Just Me`). | Trung (script); Đức (theo dõi rà lại); Hoàng (đóng lỗi) | M1, M2; giờ commit cuối không muộn hơn giờ ở dòng `Rà:` trừ khi đã rà lại |

## 7. Lộ trình 30–60–90 ngày

Ngày 0 = 12/12/2026 (Day26). Đây là mốc triển khai đề xuất, không phải hạn nộp lab. Ngoài các lab nhóm, nhóm áp dụng cùng luồng cho **báo cáo 1 trang ngày 30/60/90 của dự án Trợ lý đặt vé** (13/01, 12/02, 14/03/2027) vì đó cũng là sản phẩm nhóm do AI soạn nháp. **Người quyết định qua mốc:** Hoàng, dựa trên số Trung đo.

**Đủ kỳ đo không?** Dù không có thêm lab nhóm nào, nhóm vẫn có 3 kỳ trước mốc 90 ngày: Day26 (12/12/2026), báo cáo ngày 30 (13/01/2027) và báo cáo ngày 60 (12/02/2027). Báo cáo ngày 90 (14/03/2027) ra sau mốc 12/03/2027 nên không tính vào quyết định này. Nếu một trong 3 kỳ không đạt và không có lab nhóm bù, nhóm giữ trạng thái Sửa.

| Chặng | Việc phải xong | Phụ trách | Dữ liệu xem | Điều kiện qua mốc | Nếu không qua |
|---|---|---|---|---|---|
| **0–30 ngày** (đến 11/01/2027) | Áp dụng TO-BE ngay ở Day26 (kỳ đo 1). **R0:** phỏng vấn ngắn 3 câu từng thành viên về lý do bỏ trống cột kiểm ở Day19 (kiểm giả thuyết "thiếu thời gian" và vùng Con người). Thống nhất dùng Claude Code cho bài nhóm. Script kiểm nhất quán chạy được. | Hoàng (điều phối, R0); Trung (bảng chốt, script); Đức (bảng owner/rà mỗi lab) | M1–M6 của mọi lab nhóm trong kỳ | ≥ 1 kỳ đo đủ dữ liệu; M2 = 0; M3 = 100%; M4 = 100% | Nếu thiếu dữ liệu: kéo dài kỳ 0–30 thêm 1 lab nhóm. Nếu M2 ≥ 1: rà vì sao script/người rà bỏ sót, thêm kiểm tra vào script trước lab sau. |
| **31–60 ngày** (đến 10/02/2027) | Có ≥ 2 kỳ đo cộng dồn từ Day26 (báo cáo dự án ngày 30, cộng lab nhóm nếu có). Gom lỗi bị chặn thành nhóm lỗi để sửa yêu cầu giao AI. | Trung (gom lỗi); Đức (sửa luồng); Hoàng (báo cáo) | M1–M6, danh sách lỗi bị chặn | M2 = 0 ở mọi kỳ; M1 ≥ 80%; M6 đạt | M1 < 80% nhưng M2 = 0: **giữ pilot, sửa** cách giao việc cho AI. M2 ≥ 1 ở 2 kỳ liên tiếp: áp dụng luật Dừng (mục 9). |
| **61–90 ngày** (đến 12/03/2027) | Chốt người vận hành luồng (owner bảng chốt + script), viết luồng thành checklist 1 trang để dùng cho mọi bài nhóm sau. | Hoàng (quyết định); Trung (vận hành) | Tổng hợp 3 kỳ trở lên | Đủ điều kiện **Tiếp tục** ở mục 9 trong ≥ 3 kỳ liên tiếp | Chưa đủ 3 kỳ đạt: giữ trạng thái Sửa, không coi là đã adoption. |

## 8. Khối B · Đo lường và quyết định

**Kỳ đo:** mỗi lab nhóm (hoặc báo cáo nhóm), đo ngay sau commit cuối. **Nguồn:** git log, file trong repo, AI log. Không dùng lượt mở AI làm chỉ số.

| M# | Cấp · tầng | Định nghĩa · công thức · đơn vị | Baseline | Target · ngưỡng | Dữ liệu đo | Owner | Hành động nếu xấu | A# |
|---|---|---|---|---|---|---|---|---|
| **M1** | **Sản phẩm** · chất lượng | Tỷ lệ file nội dung do AI soạn **đạt kiểm nhất quán ngay lần đầu** = số file AI soạn không chứa lỗi lệch so với bảng chốt/nguồn ở lần rà đầu ÷ số file nội dung AI soạn. Đầu ra AI **thô**, trước khi người sửa. Mẫu số = 0 → ghi "không áp dụng", không ghi 0%. | **50% (3/6)** · Day25, đã đo hồi cứu (E3) | ≥ 80% · Đỏ: < 80% | Danh sách file + kết quả rà lần đầu (ghi ở cuối mỗi file: `Rà: … · lỗi lệch: n`); `git show` | Trung | Đỏ: xem nhóm lỗi, bổ sung số vào bảng chốt và sửa yêu cầu giao AI trước lab sau; nếu một file đỏ 2 kỳ, owner tự viết file đó | A2 |
| **M2** | Workflow · chất lượng/rủi ro | **Số lỗi lệch nhất quán còn trong bài sau giờ kết thúc lịch lab** (lỗi/kỳ). Đầu ra **đã qua người rà**. Đếm theo định nghĩa ở mục 2. | **2** · Day25, đã đo (E3; còn tồn tới 17:35) | **0** · Đỏ: ≥ 1 | `git log` sau giờ lab; script; phản biện chéo | Hoàng | ≥ 1: sửa ngay trước hạn, tìm lớp kiểm bỏ sót, thêm kiểm tra vào script. Có lỗi lệch trong **commit nộp**: sự cố, xem luật Dừng | A2 |
| **M3** | Workflow · hành vi/tin cậy | Tỷ lệ lượt AI tạo nội dung **có ghi kiểm lại cụ thể** = dòng AI log có nội dung kiểm (không trống, không `‹…›`, không "—", không "Chưa điền") ÷ số lượt AI tạo nội dung. Mẫu số = 0 → ghi "không áp dụng". | **8% (1/12)** · Day19, đã đo (E2). Đối chứng cá nhân 100% (31/31, E4) | **100%** · Đỏ: < 100% ở commit nộp | Bảng AI của bài (memo hoặc `TEAM.md`) | Hoàng | Còn ô trống: không nộp; người chạy lượt AI đó điền trong 15 phút. Lặp 2 kỳ: hỏi lý do (R0) và đơn giản hóa mẫu ghi | A1, A2 |
| **M4** | Workflow · hành vi | Tỷ lệ file nộp **có người rà khác owner** = file có dòng `Rà:` của người ≠ owner ÷ số file nộp (file chia nhiều mục như dashboard chỉ tính đạt khi đủ các dòng `Rà:` theo bảng đầu bài). Mẫu số = 0 → ghi "không áp dụng". | **Chưa đo** – AS-IS không ghi người rà nên không có dữ liệu. Đo lần đầu ở Day26 (Trung, 12/12/2026, đếm dòng `Rà:` trong `report/`) | **100%** · Đỏ: < 100% | Dòng `Rà:` trong file; bảng owner đầu bài | Đức | File thiếu rà: Hoàng rà thay trước nộp (`Rà thay`). Thiếu ở 2 kỳ: đổi hạn rà sớm hơn (phút 90) | A1 |
| **M5** | Workflow · hành vi | Số thành viên có ít nhất một commit **sửa nội dung bài** (không tính chỉ điền tên/MSSV) ÷ số thành viên | **2/3** · Day25, đã đo (E1). Day19: 3/3 | **3/3** · Đỏ: ≤ 2/3 | `git log --numstat` theo tác giả | Đức | Thành viên chưa có commit: tự commit phần rà/sửa của mình (không nhờ người khác commit hộ). Chỉ số phụ: không dùng một mình để kết luận ai đóng góp ít (xem hạn chế E1) | A1 |
| **M6** | Workflow · năng suất (chỉ số chặn) | Thời điểm commit nội dung cuối so với hạn 23:59 (giờ:phút còn lại). Kiểm tra luồng mới không làm trễ nộp | **6 giờ 24 phút** trước hạn · Day25, đã đo (commit 17:35) | Commit cuối **trước 23:00** · Đỏ: sau 23:00 | `git log -1` | Hoàng | Đỏ: cắt phạm vi rà (rà các file có số trước), không bỏ bước rà | A1, A2 (chỉ số chặn) |

**Kết quả kỳ đo 1 · Day26 (12/12/2026):** **Chưa chốt (đang đo).** Bài Day26 được Claude Code soạn nháp trong một phiên của nhóm trưởng; Trung đã rà xong mục 1–2, 8–9 và memo, sửa lỗi cấu trúc thiếu cột `A#` ở Khối B và chạy `scripts/kiem_nhat_quan.py`, nhưng còn chờ Đức rà mục 3–4 (và điền AI log/commit) cùng Hoàng rà mục 5–7 trước commit cuối. Trung chốt lại số chính thức M1–M6 bằng `python3 scripts/kiem_nhat_quan.py --do-day26` **trước 23:30 ngày 12/12/2026**.

| Kỳ | M1 | M2 | M3 | M4 | M5 | M6 | Người đo |
|---|---|---|---|---|---|---|---|
| Day26 · 12/12/2026 *(tạm tính sau phần rà của Trung — chưa chốt trước commit cuối)* | Chưa chốt *(phần Trung rà: 0 lỗi lệch số; 1 lỗi thiếu cột A# bảng Khối B đã sửa; chờ Đức/Hoàng rà nốt)* | Chưa chốt *(0 lỗi lệch hiện tại; chốt sau giờ lab & commit cuối)* | Chưa chốt *(tạm 2/3 dòng AI log: Hoàng, Trung đã điền; chờ Đức)* | Chưa chốt *(tạm 1/2 file, 3/5 mục `Rà:`: Trung xong 1–2, 8–9, memo; chờ Đức 3–4 & Hoàng 5–7)* | Chưa chốt *(tạm 2/3: Hoàng, Trung; chờ Đức commit)* | Chưa chốt *(chờ commit cuối trước 23:00)* | Nguyễn Hoàng Trung |

## 9. Luật quyết định (xét theo thứ tự, luật trên thắng luật dưới)

| Thứ tự | Quyết định | Kích hoạt | Kỳ đo / thời điểm | Hành động | Người thực hiện | Kiểm lại |
|---|---|---|---|---|---|---|
| 1 | **Dừng** (dừng để AI soạn nháp bài nhóm; quay về mỗi owner tự viết, AI chỉ dùng để hỏi và kiểm) | Bất kỳ: (a) có lỗi lệch hoặc số không có nguồn trong **commit nộp**; (b) AI soạn phần `Just Me` (đóng góp cá nhân, điểm tự chấm) mà không ghi; (c) M2 ≥ 1 ở **2 kỳ liên tiếp** dù đã áp dụng TO-BE | Ngay khi phát hiện; xét lại sau mỗi kỳ | Ghi sự cố vào memo lab đó, bàn giao: owner file sửa, Trung thêm kiểm tra vào script | Hoàng quyết định; Trung xử lý | Thử lại AI soạn nháp sau 1 kỳ không có sự cố với cách làm thủ công |
| 2 | **Sửa** | Không vi phạm luật 1, nhưng có bất kỳ: M1 < 80%, hoặc M2 ≥ 1 ở 1 kỳ đơn lẻ (chưa đủ 2 kỳ liên tiếp), hoặc M3 < 100%, hoặc M4 < 100%, hoặc M6 đỏ, hoặc chưa đủ dữ liệu / chưa đủ 3 kỳ đạt liên tiếp | Sau mỗi kỳ | Sửa đúng bước gây đỏ (bảng hành động ở Khối B); không mở rộng luồng sang bài khác | Owner chỉ số | Kỳ đo kế tiếp |
| 3 | **Tiếp tục** (giữ luồng TO-BE làm chuẩn cho mọi bài nhóm) | M2 = 0 **và** M3 = 100% **và** M4 = 100% **và** M1 ≥ 80% **và** M6 đạt, trong **≥ 3 kỳ liên tiếp** | Mốc 90 ngày (12/03/2027) | Viết checklist 1 trang; chốt Trung vận hành bảng chốt + script | Hoàng | Rà lại mỗi 30 ngày |

**Khi chỉ số trái chiều:** chất lượng/rủi ro (M2, sự cố luật 1) **luôn ưu tiên** hơn hành vi (M3, M4, M5), và hành vi ưu tiên hơn tốc độ (M6). Ví dụ: nộp sớm hơn (M6 tốt) nhưng có lỗi lệch (M2 xấu) → quyết định theo M2. M1 thấp nhưng M2 = 0 nghĩa là người rà đang chặn được lỗi của AI: vẫn là **Sửa** (đầu ra thô chưa đủ tốt, tốn công rà), không phải Dừng.

**Trạng thái hiện tại:** baseline M1 = 50%, M2 = 2, M3 = 8% đều ở vùng đỏ; chưa có kỳ đo sau can thiệp → theo luật 2, quyết định là **SỬA**.

---

**Rà chéo (luồng TO-BE, điền khi rà xong):**

- Mục 1–2 · `Rà: Nguyễn Hoàng Trung · 12/12/2026 12:02 · lỗi lệch: 0 (đã đồng bộ ranh giới phạm vi với mục 7–8)`
- Mục 3–4 · `Rà: Trương Anh Đức · 12/12/2026 12:25 · lỗi lệch: 0 giữa các file, 1 chỗ sai so với nguồn (ngưỡng 15% ở E3, đã sửa)`
- Mục 5–7 · `Rà: Nguyễn Huy Hoàng · chưa rà · lỗi lệch: chưa đếm`
- Mục 8–9 · `Rà: Nguyễn Hoàng Trung · 12/12/2026 12:02 · lỗi lệch: 0 (phát hiện & sửa lỗi thiếu cột A# ở 6 dòng Khối B, siết M3/M4 và phủ kín nhánh Luật 2)`
