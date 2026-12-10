# Handoff — lấp 3 stub LCR (lint S1, S3, S8) sau research TT50–Basel

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Hỏi người dùng có commit và push 3 stub đã lấp (6 file) lên `20261203_ver` không; message tiếng Việt đề xuất: `feat(wiki): lấp nội dung stub haircut, run-off-rate, deposit-insurance (lint S1, S3, S8)`
- Nạp lại `basel_srp50` theo bản `_normalized` (chặn lint I7 và stub S5)
- Chạy `/lint`: các việc dồn từ research ở mục D của `_open_items.md`

## Blocker
- Commit lượt lấp stub: chưa hỏi người dùng xong (đã đề xuất message, chưa có trả lời)
- Lint 2026-12-10 K1–K4: chờ người dùng chọn hướng cho 4 ⚠️ Conflict
- Stub S2, S4, S6, S7, S9, S10: người dùng tạm không làm; S5 chờ nguồn `basel_srp50`
- +15 mục chờ quyết khác, xem `_open_items.md` mục A

## Kết quả
- Đã commit và push `f83c3b3` (lint 1280 trang, research TT50 vs Basel LCR S1–S4, handoff trước) lên `origin/20261203_ver`.
- Chưa commit: `haircut`, `run-off-rate`, `deposit-insurance` từ stub thành draft (During Ch.14, Bindseil Ch.9, basel_lcr LCR30/40, TT50 Đ21, Cargill 9.4.1); `index.md`, snapshot đồ thị, `log.md`.

## Kiểm tra đã chạy
- `--all`: 1.284 trang, 0 lỗi, 0 mồ côi, 0 sót index
- `--relations`: 0 cặp lệch; `--style`, `--size`: 0 cờ trên 3 trang
- `--coverage cargill_central_bank_policy`: mục 9.4.1 đã phủ
- `--graph`: +14 link, 0 link mất
