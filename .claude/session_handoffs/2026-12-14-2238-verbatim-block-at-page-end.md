# Handoff — nguyên văn chuẩn mực tách khỏi thân bài (dạng [2026-12-14])

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- Ghi trang mẫu `collateral-position-management` theo dạng mới qua `/review-node` (bản nháp đã duyệt trong chat 2026-12-14: TT50 7a, 7b + bcbs144 Principle 9, dòng `---`, `quotes:`).
- Sửa hook kiểm `quotes:`, luật "khớp hai phía" và dòng `---` (`validate_wiki_page.py`).
- Ingest lại bcbs144 Principle 11–17 theo dạng mới; `MASTER_PROPOSAL.md` chỉ còn là mẫu chia chunk và gộp.

## Blocker
- Title `intragroup-liquidity-limits-…` và `funding-stickiness-…` chờ người dùng duyệt.
- `downgrade-triggers-…`: ⚠️ Conflict LCR 40.51/40.52/40.56 chờ quyết.
- `--verify-sources` exit 2 (SRP50 `_normalized` thiếu, ICAAP, EBA, ssm-ilaap): nguồn ECB/EBA chưa kê nên chưa áp luật nguyên văn.
- +20 mục, xem `_open_items.md`.

## Kết quả
- `00_schema.md` §1 thêm `quotes:`; §7 luật 4: thân bài viết lại, khối nguyên văn + "Dịch:" ở cuối trang sau `---`, bỏ "Ý nghĩa:"; `decisions.md` [2026-12-14]; đồng bộ `wiki-pages.md`, `review-node/SKILL.md`.
- `_open_items.md`: sửa 2 mục, thêm 2 mục (56 trang dạng cũ, hook); `MASTER_PROPOSAL.md` thêm ghi chú dạng trang đã bị thay (ngoài git).
- Đã commit và push trên branch `20261203_ver`, gồm cả `ingest/SKILL.md` và agent `ingest-chunk-drafter` có từ trước phiên.

## Kiểm tra đã chạy
- `--all`: 1352 trang, 0 vấn đề.
- `--quotes`, `--graph`: chưa chạy (phiên không ghi trang wiki).
