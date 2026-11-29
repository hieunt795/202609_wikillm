# Handoff — nạp và review Basel SRP50 (thanh khoản trong ngày, công cụ giám sát)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Commit thay đổi phiên này (commit message tiếng Việt).
- Quyết câu mở đầu trang `tt50-sets-intraday-liquidity-duties-…`; review `unencumbered-assets`.
- Việc B02–B04 từ phiên trước vẫn mở.

## Blocker
- `tt50-sets-intraday-liquidity-duties-…`: thêm câu mở đầu theo title hay không.
- ⚠️ Conflict `b02-other-liabilities` (B.VII → V.22 / V.21), d.1499–1507.
- ⚠️ Conflict tiền và tương đương tiền B04 so với B05 VII.34, d.2566–2575 và d.4605–4611.
- ⚠️ Conflict B04 hoạt động tài chính dòng 03, d.2502–2509.
- B02 XII.5 dẫn V.14.3, B05 để dự phòng ở V.14.5.
- ⚠️ Conflict hai trang LCR chờ đối chiếu bis.org (`LCR.md` d.978–1010; d.325–332, d.1352).
- +các mục khác, xem `_open_items.md` mục A.

## Kết quả
- Chưa commit. Nguồn mới `basel_srp50` (nguồn ngắn, đã đăng ký manifest), nạp trọn 50.1–50.92: 23 trang mới, 1 stub, merge trang sẵn có; đổi title trang so sánh TT50–Basel.
- Đã review mọi trang mới trừ stub (6 lượt cộng 1 lần đổi title); chi tiết ở các mục 2026-11-29 trong `log.md`.
- `.claude/skills/handoff/SKILL.md` đã ở trạng thái sửa và `_open_items.md` chưa track từ đầu phiên.

## Kiểm tra đã chạy
- `--all`: 1271 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--verify-sources`: 208 file, 0 lệch/thiếu, 10 file chưa kê.
- `--graph`: chạy sau mỗi lượt; lần cuối 7 "LINK MẤT" đều do đổi tên trang.
- `--lint`, `--relations` toàn wiki: chưa chạy.
