# Handoff — chuyển đổi, nạp trọn và review Basel bcbs144 (Sound Principles)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Commit thay đổi của phiên này và phiên SRP50 trước (chưa commit, 72 mục trong `git status`).
- Chạy `/lint`: đã 11 lượt ingest/review từ lần lint gần nhất; triage hai mục `_inbox.md` đã xử lý.
- `/review-node` cho khoảng 57 trang mới của `basel_bcbs144`.
- Quyết câu mở đầu trang `tt50-sets-intraday-liquidity-duties-…` (việc mở từ phiên trước).

## Blocker
- Các ⚠️ Conflict B02/B04 (VBHN 04) và hai Conflict LCR chờ đối chiếu bis.org vẫn mở.
- So sánh stress test Basel với TT83/TT50: cần đọc lại TT83 Đ48, TT50 Đ14 khoản 9 trước khi tạo trang analysis.
- +các mục khác, xem `_open_items.md` mục A.

## Kết quả
- Chưa commit. PDF bcbs144 chuyển sang `.md` (báo cáo `Claude outputs/doi-chieu-2026-11-29-bcbs144.md`); người dùng chép vào `01_sources/basel/Liquidity/`; đăng ký `basel_bcbs144` (nguồn dài) và dựng `03_state/basel_bcbs144.md`.
- Nạp trọn 9 lượt: 8 chunk `phu`, 3 chunk `mien`; khoảng 57 trang mới, merge vào khoảng 20 trang có sẵn.
- Review 12 trang đã merge (3 lượt), tất cả đạt; sửa claim ở 7 trang. Chi tiết ở các mục 2026-11-29 trong `log.md`.

## Kiểm tra đã chạy
- `--all`: 1319 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--coverage basel_bcbs144`: 11 chunk, phu 8, mien 3.
- `--verify-sources`: 210 file trong bản kê, 0 lệch/thiếu, 10 file chưa kê.
- `--graph`: chạy sau mỗi lượt; so với HEAD +325 link, 0 link mất, 0 đổi loại.
- `--lint`, `--relations` toàn wiki: chưa chạy.
