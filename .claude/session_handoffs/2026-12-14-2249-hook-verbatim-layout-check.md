# Handoff — hook kiểm bố cục nguyên văn [2026-12-14]

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- Ingest lại bcbs144 Principle 11–17 theo dạng [2026-12-14]; hook giờ chặn trang sai bố cục ngay khi ghi.
- Đổi dần 55 trang dạng cũ ("Ý nghĩa:") khi review.

## Blocker
- Title `intragroup-liquidity-limits-…` và `funding-stickiness-…` chờ người dùng duyệt.
- `downgrade-triggers-…`: ⚠️ Conflict LCR 40.51/40.52/40.56 chờ quyết.
- `--verify-sources` exit 2 (SRP50 `_normalized` thiếu, ICAAP, EBA, ssm-ilaap): nguồn ECB/EBA chưa kê.
- +20 mục, xem `_open_items.md`.

## Kết quả
- `validate_wiki_page.py`: hàm `layout_problems` kiểm `quotes:`, khớp hai phía, dòng `---`, "Dịch:", cấm "Ý nghĩa:" cho trang từ 2026-12-14; chạy trong hook, `--all`, `--quotes`.
- `00_schema.md` §7 luật 4 ý "Kiểm" ghi phần hook mới kiểm; `_open_items.md` xoá mục hook.
- Đã commit và push trên branch `20261203_ver`.

## Kiểm tra đã chạy
- Script thử 10 trường hợp: trang mẫu 0 lỗi, 8 biến thể lỗi đều bị bắt, trang nguồn thường 0 lỗi.
- `--all` (cả `WIKI_HOOK_DEBUG=1`): 1352 trang, 0 vấn đề; giả lập hook trên trang mẫu: exit 0.
