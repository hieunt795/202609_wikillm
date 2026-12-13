# Handoff — bcbs144 Principle 1–9 chép nguyên văn (ingest có điều phối, 5 lượt)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- `/review-node` các trang bcbs144 Principle 1–9 (26 trang mới, 26 trang sửa, chưa `reviewed`), theo cụm Principle.
- Ingest lại Principle 11–17 cùng mẫu điều phối: `Claude outputs/ingest_proposals/MASTER_PROPOSAL.md` (chunk song song → master → duyệt → áp theo lượt ≤ 15 trang).
- Lint: `--verify-sources` vẫn exit 2 vì lệch nguồn cũ (không thuộc bcbs144).

## Blocker
- `--verify-sources` exit 2: THIẾU `basel/ICAAP-…pdf`, SRP50 `_normalized`; LỆCH byte EBA Liquidity Buffers, ssm-ilaap; 31 file chưa kê. Người dùng xác nhận rồi kê lại ở lint.
- +20 mục chờ quyết ở `_open_items.md` mục A.

## Kết quả
- 75 ID trong MASTER_PROPOSAL áp đủ qua 5 lượt (log 2026-12-13 21-10 → 21-16): 26 trang mới, 26 trang sửa, `index.md`; `03_state/bcbs144.md` ghi `bỏ qua:` chú thích 5, 8.
- Độ phủ không tăng (Principle 1–9 đã phủ); đổi dạng diễn giải sang nguyên văn + Dịch + Ý nghĩa, bỏ khoảng 75 chỗ lệch nguồn.
- Đã commit và push trên branch `20261203_ver`.

## Kiểm tra đã chạy
- `--all`: 1352 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--quotes` từng trang chạm tới: 0 lệch; `--lint`: quotes 0 lệch ở trang mới của nguồn chuẩn mực, relations 0 lệch.
- `--coverage bcbs144`: phủ 9, chưa 1 (Introduction), miễn 1.
- `--graph` (so HEAD): +26 trang, link mất đều là link dời sang trang mới.
