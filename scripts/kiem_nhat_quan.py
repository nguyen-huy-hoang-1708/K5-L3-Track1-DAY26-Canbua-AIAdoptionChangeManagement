"""Kiểm nhất quán giữa dashboard, memo và bảng số chốt (can thiệp I2).

Chạy từ thư mục gốc repo:  python3 scripts/kiem_nhat_quan.py
Kiểm 4 điều:
  1. Mỗi giá trị trong report/so-lieu-chot.md có mặt nguyên văn trong dashboard và memo.
  2. Mọi mã A#/M# nhắc trong memo đều có trong dashboard.
  3. Mỗi dòng A# trong Khối A nối ít nhất một mã M# có trong Khối B.
  4. Không còn ô mẫu "‹…›" hoặc "…" chưa điền trong memo và TEAM.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
dash = (ROOT / "report/dashboard-v2.md").read_text(encoding="utf-8")
memo = (ROOT / "report/decision-memo.md").read_text(encoding="utf-8")
chot = (ROOT / "report/so-lieu-chot.md").read_text(encoding="utf-8")
team = (ROOT / "TEAM.md").read_text(encoding="utf-8")

loi = []

# 1. Số chốt xuất hiện ở cả hai sản phẩm
for line in chot.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 4 and re.match(r"^[a-z0-9_]+$", cells[0]):
        khoa, gia_tri = cells[0], cells[1]
        for ten, noi_dung in (("dashboard", dash), ("memo", memo)):
            if gia_tri not in noi_dung:
                loi.append(f"[số chốt] {khoa} = '{gia_tri}' không có trong {ten}")

# 2. Mã trong memo phải có trong dashboard
for ma in sorted(set(re.findall(r"\b[AM]\d\b", memo))):
    if ma not in dash:
        loi.append(f"[mã] {ma} có trong memo nhưng không có trong dashboard")

# 3. Mỗi dòng A# nối M# có định nghĩa ở Khối B
m_dinh_nghia = set(re.findall(r"^\| \*\*(M\d)\*\* \|", dash, flags=re.M))
dong_a = re.findall(r"^\| \*\*(A\d)\*\* \|(.*)$", dash, flags=re.M)
if not dong_a:
    loi.append("[Khối A] không tìm thấy dòng A# nào")
for dong in dong_a:
    ma_a, phan_con = dong
    lien_ket = set(re.findall(r"\bM\d\b", phan_con.split("|")[-2]))
    if not lien_ket:
        loi.append(f"[liên kết] {ma_a} chưa nối mã M# nào")
    for m in lien_ket - m_dinh_nghia:
        loi.append(f"[liên kết] {ma_a} nối {m} nhưng {m} không có dòng trong Khối B")
if not m_dinh_nghia:
    loi.append("[Khối B] không tìm thấy dòng M# nào")

# 4. Ô mẫu chưa điền
for ten, noi_dung in (("memo", memo), ("TEAM.md", team)):
    if "‹…›" in noi_dung or re.search(r"\|\s*…\s*\|", noi_dung):
        loi.append(f"[ô trống] {ten} còn ô mẫu chưa điền")

if loi:
    print("CÓ LỖI:")
    for l in loi:
        print(" -", l)
    sys.exit(1)
print(f"OK · {len(m_dinh_nghia)} chỉ số M#, mọi A# đã nối, số chốt khớp dashboard và memo")
