"""Kiểm nhất quán giữa dashboard, memo, bảng số chốt và TEAM.md (can thiệp I2).

Owner: Nguyễn Hoàng Trung.
Cách chạy từ thư mục gốc repo:
  python3 scripts/kiem_nhat_quan.py              # Kiểm nhất quán + liệt kê mục chờ chốt
  python3 scripts/kiem_nhat_quan.py --do-day26   # Đo nhanh M3–M6 hiện tại cho kỳ Day26
  python3 scripts/kiem_nhat_quan.py --chot-nop   # Cổng nộp cuối (exit 1 nếu còn mục chờ)

Kiểm 5 nhóm nhất quán (luôn báo LỖI nếu vi phạm):
  1. Mỗi giá trị trong report/so-lieu-chot.md có mặt nguyên văn trong dashboard và memo.
  2. Mọi mã A#/M#/I#/E#/W#/R0 nhắc trong memo đều có trong dashboard.
  3. Liên kết 2 chiều Khối A ↔ Khối B và đủ 2 cấp chỉ số (Sản phẩm + Workflow).
  4. Không bảng Markdown nào bị lệch số cột trong dashboard, memo, bảng số chốt và TEAM.md.
  5. Không còn ô mẫu "‹…›" hoặc "| … |" chưa điền trong memo và TEAM.md.

Cổng nộp (--chot-nop): kiểm 0 dòng "Chưa điền" trong bảng AI log, 0 dòng "chưa rà",
0 dòng "Trạng thái:"/"tự viết" trong TEAM.md và bảng kỳ đo Day26 đã chốt.
"""
import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "dashboard": ROOT / "report/dashboard-v2.md",
    "memo": ROOT / "report/decision-memo.md",
    "so-lieu-chot": ROOT / "report/so-lieu-chot.md",
    "TEAM.md": ROOT / "TEAM.md",
}


def kiem_bang_markdown(ten: str, noi_dung: str) -> list[str]:
    """Kiểm mọi bảng Markdown có số cột nhất quán giữa header và dòng dữ liệu."""
    loi_bang = []
    so_cot_chuan = None
    for idx, line in enumerate(noi_dung.splitlines(), start=1):
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cot = [c.strip() for c in s.strip("|").split("|")]
            if so_cot_chuan is None:
                so_cot_chuan = len(cot)
            elif len(cot) != so_cot_chuan:
                loi_bang.append(
                    f"[bảng] {ten}:{idx} lệch số cột (kỳ vọng {so_cot_chuan}, thực tế {len(cot)})"
                )
        else:
            so_cot_chuan = None
    return loi_bang


def tach_bang_ai_memo(memo: str) -> list[list[str]]:
    """Lấy các dòng dữ liệu trong mục '## Sử dụng AI' của memo."""
    match = re.search(r"^## Sử dụng AI\s*$(.*?)(?:^---|\Z)", memo, flags=re.M | re.S)
    if not match:
        return []
    rows = []
    for line in match.group(1).splitlines():
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.match(r"^:?-{3,}:?$", c) for c in cells):
                continue
            rows.append(cells)
    return rows[1:] if len(rows) > 1 else []


def do_nhanh_day26(dash: str, memo: str) -> dict[str, str]:
    """Đo nhanh các chỉ số có thể tự đếm từ repo & git cho kỳ Day26."""
    # M3: dòng AI log trong memo có nội dung kiểm hợp lệ
    ai_rows = tach_bang_ai_memo(memo)
    m3_dat = 0
    for r in ai_rows:
        o_kiem = r[-1] if r else ""
        if o_kiem and o_kiem not in ("Chưa điền", "—", "‹…›") and "‹…›" not in o_kiem:
            m3_dat += 1
    m3_str = f"{m3_dat}/{len(ai_rows)}" if ai_rows else "không áp dụng"

    # M4: đếm dòng ký Rà: ở cuối dashboard và memo (không đếm ví dụ trong nội dung)
    ra_dash = re.findall(r"^- Mục [^\n]*?`Rà:\s*([^`]+)`\s*$", dash, flags=re.M)
    ra_memo = re.findall(r"^`Rà:\s*([^`]+)`\s*$", memo, flags=re.M)
    ra_all = ra_dash + ra_memo
    ra_xong = [r for r in ra_all if "chưa rà" not in r.lower()]
    file_dat = int(bool(ra_dash) and all("chưa rà" not in r.lower() for r in ra_dash)) + int(
        bool(ra_memo) and all("chưa rà" not in r.lower() for r in ra_memo)
    )
    m4_str = f"{file_dat}/2 file ({len(ra_xong)}/{len(ra_all)} mục Rà:)"

    # M5 & M6: từ git log (loại commit repo đề chứa docs/)
    m5_str = "không đọc được git"
    m6_str = "không đọc được git"
    try:
        out = subprocess.check_output(
            ["git", "-C", str(ROOT), "log", "--numstat", "--format=COMMIT|%an|%ad", "--date=iso"],
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        tac_gia_noi_dung: set[str] = set()
        cur_author = None
        cur_files: list[str] = []
        latest_dt = None

        def chot_commit(author: str | None, files: list[str]) -> None:
            if not author or not files:
                return
            # Bỏ commit khởi tạo repo đề (chứa docs/ và chưa có report/dashboard-v2.md)
            if any(f.startswith("docs/") for f in files) and "report/dashboard-v2.md" not in files:
                return
            if any(f.startswith(("report/", "scripts/")) for f in files):
                tac_gia_noi_dung.add(author)

        for line in out.splitlines():
            if line.startswith("COMMIT|"):
                chot_commit(cur_author, cur_files)
                _, cur_author, ad = line.split("|", 2)
                cur_files = []
                if latest_dt is None:
                    try:
                        latest_dt = datetime.strptime(ad[:19], "%Y-%m-%d %H:%M:%S")
                    except ValueError:
                        pass
            elif "\t" in line:
                parts = line.split("\t")
                if len(parts) == 3:
                    cur_files.append(parts[2].strip())
        chot_commit(cur_author, cur_files)

        m5_str = f"{len(tac_gia_noi_dung)}/3 ({', '.join(sorted(tac_gia_noi_dung)) or 'chưa có'})"
        if latest_dt is not None:
            han = latest_dt.replace(hour=23, minute=59, second=0)
            con_phut = int((han - latest_dt).total_seconds() // 60)
            gio, phut = divmod(abs(con_phut), 60)
            dau = "trước hạn" if con_phut >= 0 else "SAU HẠN"
            trang_thai = "Đạt (<23:00)" if (latest_dt.hour < 23) else "Đỏ (≥23:00)"
            m6_str = f"commit cuối {latest_dt:%H:%M} ({gio} giờ {phut} phút {dau} · {trang_thai})"
    except (OSError, subprocess.SubprocessError):
        pass

    return {"M3": m3_str, "M4": m4_str, "M5": m5_str, "M6": m6_str}


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm nhất quán bài Day26 nhóm Canbua")
    parser.add_argument(
        "--chot-nop",
        action="store_true",
        help="Cổng nộp cuối: exit 1 nếu còn mục chờ đồng đội chốt trước 23:30",
    )
    parser.add_argument(
        "--do-day26",
        action="store_true",
        help="In số đo hiện tại cho M3–M6 kỳ Day26 từ repo và git log",
    )
    args = parser.parse_args()

    texts = {k: p.read_text(encoding="utf-8") for k, p in FILES.items()}
    dash = texts["dashboard"]
    memo = texts["memo"]
    chot = texts["so-lieu-chot"]
    team = texts["TEAM.md"]

    loi: list[str] = []
    cho_chot: list[str] = []

    # 1. Số chốt xuất hiện nguyên văn ở cả dashboard và memo
    so_khoa = 0
    for line in chot.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and re.match(r"^[a-z0-9_]+$", cells[0]):
            so_khoa += 1
            khoa, gia_tri = cells[0], cells[1]
            for ten, noi_dung in (("dashboard", dash), ("memo", memo)):
                if gia_tri not in noi_dung:
                    loi.append(f"[số chốt] {khoa} = '{gia_tri}' không có trong {ten}")

    # 2. Mọi mã A#/M#/I#/E#/W#/R0 trong memo đều phải có trong dashboard
    for ma in sorted(set(re.findall(r"\b(?:[AMIEW]\d|R0)\b", memo))):
        if ma not in dash:
            loi.append(f"[mã] {ma} có trong memo nhưng không có trong dashboard")

    # 3. Liên kết 2 chiều Khối A ↔ Khối B và đủ 2 cấp chỉ số
    dong_a = re.findall(r"^\| \*\*(A\d)\*\* \|(.*)$", dash, flags=re.M)
    a_dinh_nghia = {ma_a for ma_a, _ in dong_a}
    dong_b = re.findall(r"^\| \*\*(M\d)\*\* \|(.*)$", dash, flags=re.M)
    m_dinh_nghia = {ma_m for ma_m, _ in dong_b}

    if not dong_a:
        loi.append("[Khối A] không tìm thấy dòng A# nào")
    if not dong_b:
        loi.append("[Khối B] không tìm thấy dòng M# nào")

    for ma_a, phan_con in dong_a:
        cot = [c.strip() for c in phan_con.strip().rstrip("|").split("|")]
        lien_ket = set(re.findall(r"\bM\d\b", cot[-1])) if cot else set()
        if not lien_ket:
            loi.append(f"[liên kết A→B] {ma_a} chưa nối mã M# nào")
        for m in sorted(lien_ket - m_dinh_nghia):
            loi.append(f"[liên kết A→B] {ma_a} nối {m} nhưng {m} không có trong Khối B")

    co_cap_sp = False
    co_cap_wf = False
    for ma_m, phan_con in dong_b:
        cot = [c.strip() for c in phan_con.strip().rstrip("|").split("|")]
        if cot:
            if "Sản phẩm" in cot[0]:
                co_cap_sp = True
            if "Workflow" in cot[0]:
                co_cap_wf = True
        if len(cot) < 8:
            loi.append(f"[Khối B] {ma_m} thiếu cột (cần 9 cột kể cả mã M# và cột A#)")
        else:
            lien_ket_a = set(re.findall(r"\bA\d\b", cot[-1]))
            if not lien_ket_a:
                loi.append(f"[liên kết B→A] {ma_m} chưa ghi mã A# ở cột cuối")
            for a in sorted(lien_ket_a - a_dinh_nghia):
                loi.append(f"[liên kết B→A] {ma_m} nối {a} nhưng {a} không có trong Khối A")

    if not (co_cap_sp and co_cap_wf):
        loi.append("[Khối B] cần đủ cả chỉ số cấp Sản phẩm và chỉ số cấp Workflow")

    # 4. Cấu trúc bảng Markdown
    for ten, noi_dung in texts.items():
        loi.extend(kiem_bang_markdown(ten, noi_dung))

    # 5. Ô mẫu chưa điền (chặn cứng)
    for ten, noi_dung in (("memo", memo), ("TEAM.md", team)):
        if "‹…›" in noi_dung or re.search(r"\|\s*…\s*\|", noi_dung):
            loi.append(f"[ô mẫu] {ten} còn ký hiệu mẫu chưa điền")

    # 6. Cổng nộp cuối (kiểm các mục chờ đồng đội chốt trước 23:30)
    for r in tach_bang_ai_memo(memo):
        if any(c == "Chưa điền" for c in r):
            cho_chot.append(f"[AI log · memo] còn dòng chưa điền: {r[0]}")

    for ten, noi_dung in (("dashboard", dash), ("memo", memo)):
        for m in re.finditer(r"`(Rà:[^`]*chưa rà[^`]*)`", noi_dung, flags=re.I):
            cho_chot.append(f"[rà chéo · {ten}] {m.group(1)}")

    for m in re.finditer(r"^- \*\*Trạng thái:\*\*\s*(.+)$", team, flags=re.M):
        cho_chot.append(f"[TEAM.md] còn dòng Trạng thái: {m.group(1)}")
    for m in re.finditer(r"^- \*\*Điều đã học:\*\*\s*(.*tự viết.*)$", team, flags=re.M | re.I):
        cho_chot.append(f"[TEAM.md] còn mục chưa tự viết: {m.group(1)}")

    if re.search(r"^\| Day26.*(Chưa đo|Chưa chốt)", dash, flags=re.M):
        cho_chot.append("[dashboard] bảng kỳ đo Day26 chưa chốt số cuối (chốt sau commit cuối trước 23:30)")

    if loi:
        print("CÓ LỖI NHẤT QUÁN:")
        for item in loi:
            print(" -", item)
        return 1

    print(
        f"OK · {so_khoa} khóa số chốt khớp, {len(a_dinh_nghia)} dòng A# ↔ {len(m_dinh_nghia)} chỉ số M# (đủ 2 cấp), 0 lỗi bảng"
    )

    if args.do_day26:
        so_do = do_nhanh_day26(dash, memo)
        print("ĐO NHANH KỲ DAY26 (từ repo & git hiện tại):")
        for k, v in so_do.items():
            print(f" - {k}: {v}")

    if cho_chot:
        nhan = "CHẶN CỔNG NỘP" if args.chot_nop else "CỔNG NỘP (chờ đồng đội chốt trước 23:30)"
        print(f"{nhan} · còn {len(cho_chot)} mục:")
        for item in cho_chot:
            print(" -", item)
        if args.chot_nop:
            return 1
    elif args.chot_nop:
        print("SẴN SÀNG NỘP · 0 mục chờ.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
