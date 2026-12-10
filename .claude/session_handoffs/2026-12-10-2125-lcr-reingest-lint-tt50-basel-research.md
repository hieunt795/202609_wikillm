# Handoff — nạp lại basel_lcr LCR40.75–LCR99, lint 1280 trang, research TT50 vs Basel LCR (S1–S4)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Hỏi người dùng có commit lint và research S1–S4 không (58 file); message đề xuất: `feat(wiki): lint 2026-12-10 fixes and TT50 vs Basel LCR research S1–S4`
- Nạp lại `basel_srp50` theo bản `_normalized` (lệch dòng 161 chú thích trên 29 trang); xong thì làm lint I7 (so TT50 với Sound Principles/SRP50)
- Chạy `/lint`: các việc dồn từ research ghi ở mục D của `_open_items.md`

## Blocker
- Commit: người dùng chưa trả lời câu hỏi commit (đã hỏi sau S1, S2, S3, S4)
- Lint 2026-12-10 K1–K4: chờ người dùng chọn hướng cho 4 ⚠️ Conflict (`downgrade-triggers-…`, `b02-other-liabilities`, `b04-cash-and-cash-equivalents-…`, `b04-financing-cash-flows-…`)
- +15 mục chờ quyết khác, xem `_open_items.md` mục A

## Kết quả
- Đã commit `2297e10` (basel_lcr LCR40.75–LCR99; gỡ ⚠️ Conflict BBB−; `basel_lcr` đối chiếu xong toàn bộ với bản chuẩn hoá).
- Chưa commit: lint 1280 trang (R1–R5, I1, I4, I6, I17, I19, I22, I27, G1 một phần) và research `tt50-vs-basel-lcr-run-off` S1–S4: 4 trang analysis `tt50-copies-basel-…` mới, 15 trang TT50 thêm câu so Basel, backlink từ trang Basel.
- Map `Claude outputs/research-map-tt50-vs-basel-lcr-run-off.md`: cả 4 sub `done 2026-12-10`; báo cáo từng sub ở `Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S1..S4.md`.

## Kiểm tra đã chạy
- `--all` (sau S4): 1.284 trang, 0 lỗi, 0 mồ côi, 0 sót index
- `--relations`: 0 cặp lệch; `--size`, `--style`: 0 cờ trên các trang sub S4
- `--graph` so với HEAD: +134 link, 0 link mất; 5 DOI LOAI từ lượt lint; nhóm dòng vào TT50 ↔ LCR dòng vào 0 → 28
- `--verify-sources`: chạy trong `--lint` đầu phiên lint, còn 4 lệch/thiếu, 32 chưa kê; chưa chạy lại sau G1
