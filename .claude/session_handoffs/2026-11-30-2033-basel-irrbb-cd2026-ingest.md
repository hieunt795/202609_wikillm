# Handoff — nạp trọn bản tham vấn Basel IRRBB Pillar 2 (basel_irrbb_cd2026)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Quyết ba mục mới ở `_open_items.md` mục A: ⚠️ Conflict IDR (nay ở trang đối chiếu bảng cú sốc), deposit beta Tata vs PTR BCBS, bảng cân đối động SRP98 vs SRP31.
- `/review-node` cho 30 trang mới `basel_irrbb_cd2026` và các trang merge (xem mục B).
- Chạy `/lint`: nhiều lượt ingest từ lần lint gần nhất, cộng 7 lượt `basel_irrbb_cd2026`.

## Blocker
- ⚠️ Conflict IDR dài hạn: Basel 300 bp vs TT83 350 bp (`current-basel-shock-table-…`).
- `basel_srp31` là bản SRP31 hiệu lực 15/12/2019; Table 2 hiện hành (2000–2023) lấy từ phần không đánh dấu của bản tham vấn, người dùng đã duyệt dùng bộ số này.
- +các mục khác, xem `_open_items.md` mục A.

## Kết quả
- Nạp trọn `basel_irrbb_cd2026` trong 7 lượt (log 2026-11-30 19-01 → 20-32): đề xuất `<ins>`/`<del>` (lượt 1–2), cú sốc hiện hành (A), SRP98 hiện hành (B–D), ghi bỏ qua chunk SRP31 trùng (E). 30 trang mới, khoảng 20 trang merge; đổi title trang sáu kịch bản sốc (bỏ "calibrated-on-2000-2015-data").
- Commit và push cùng phiên (xem `git log`).

## Kiểm tra đã chạy
- `--all`: 1.375 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--coverage basel_irrbb_cd2026`: 17 chunk, phu 11, mien 6.
- `--graph` sau mỗi lượt có ghi trang: tổng +33 trang, 0 link mất.
- `--size`, `--style` trên trang đã chạm: 0 trang vượt ngưỡng; còn cảnh báo "nên" (nghĩa "cho nên").
- `--lint`, `--relations`, `--verify-sources`: chưa chạy.
