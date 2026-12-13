# Handoff — review bcbs144 Principle 1–9 (10 lượt)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- Duyệt đổi title 2 trang bị giữ lại (đề xuất ở `_inbox.md` 2026-12-13), rồi `/review-node` lại hai trang đó.
- Kê lại SRP50 (`--verify-sources`), rồi review hub `principles-for-sound-…` và `correspondent-banking`.
- Ingest lại bcbs144 Principle 11–17 theo mẫu `Claude outputs/ingest_proposals/MASTER_PROPOSAL.md`.

## Blocker
- Title `intragroup-liquidity-limits-…` và `funding-stickiness-…` chờ người dùng duyệt.
- `downgrade-triggers-…`: ⚠️ Conflict LCR 40.51/40.52/40.56 chờ quyết, chưa review được.
- `--verify-sources` exit 2 (SRP50 `_normalized` thiếu, ICAAP, EBA, ssm-ilaap): chặn review hai trang dẫn SRP50.
- +20 mục, xem `_open_items.md`.

## Kết quả
- 52 trang Principle 1–9: 47 đạt (`reviewed: 2026-12-13`), 2 giữ lại vì title, 3 bị chặn.
- Sửa 4 claim lệch nguồn (`funding-strategy-…` đoạn 76, `securitisation-creates-…` Ý nghĩa đoạn 38, `board-of-directors-…` chú thích 4, chú thích đoạn 29 ở `funding-stickiness-…`); gắn hoặc sửa loại cho khoảng 24 link; 4 mục `_inbox.md`.
- Đã commit và push trên branch `20261203_ver`.

## Kiểm tra đã chạy
- `--all` sau mỗi lượt: 1352 trang, 0 vấn đề.
- `--quotes` trên trang được review: 0 lệch; `--style` trang đã sửa: sạch.
- `--graph`: 0 trang, 0 link mới hoặc mất; 19 link vừa gắn loại, 5 đổi loại.
