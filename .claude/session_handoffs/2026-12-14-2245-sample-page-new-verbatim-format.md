# Handoff — trang mẫu dạng nguyên văn [2026-12-14]

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- Sửa hook kiểm `quotes:`, luật "khớp hai phía" và dòng `---` (`validate_wiki_page.py`).
- Ingest lại bcbs144 Principle 11–17 theo dạng mới, trang mẫu `collateral-position-management`.
- Đổi dần 55 trang dạng cũ khi review; `_inbox.md` dòng 36 (TT50 7a, 7b của trang mẫu) đã xử lý, chờ lint xoá.

## Blocker
- Title `intragroup-liquidity-limits-…` và `funding-stickiness-…` chờ người dùng duyệt.
- `downgrade-triggers-…`: ⚠️ Conflict LCR 40.51/40.52/40.56 chờ quyết.
- `--verify-sources` exit 2 (SRP50 `_normalized` thiếu, ICAAP, EBA, ssm-ilaap): nguồn ECB/EBA chưa kê.
- +20 mục, xem `_open_items.md`.

## Kết quả
- Review đạt `collateral-position-management`, trang đầu tiên theo dạng [2026-12-14]: thêm nguyên văn TT50 Điều 14 khoản 7a, 7b; bcbs144 Principle 9 dời xuống khối cuối trang; "Ý nghĩa:" thành claim có chú thích và một câu suy luận.
- Đã commit và push trên branch `20261203_ver`.

## Kiểm tra đã chạy
- `--quotes collateral-position-management`: 0 lệch; `--style`, `--size`: 0.
- `--all`: 1352 trang, 0 vấn đề; `--graph`: không thay đổi vượt ngưỡng, đã lưu ảnh chụp.
