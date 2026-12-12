# Handoff — bcbs144 Principle 10: review, tách trang, danh sách nguyên văn

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- Hỏi người dùng commit và push thay đổi phiên 2026-12-12 lên `20261203_ver` (14 mục trong `git status`; file trang nghĩa vụ tiềm tàng đã stage do `git mv`).
- Người dùng đang soát bcbs144 theo từng Principle: hỏi Principle tiếp theo cần review, hoặc ingest Introduction (d.1–42).
- Trang có danh sách nguyên văn: theo `decisions.md` [2026-12-12], review không đối chiếu phần "Ý nghĩa:".

## Blocker
- Commit, push: người dùng chưa trả lời.
- Memory `name-the-principle-and-its-document`: 6 lần "Nguyên tắc N" trên 5 trang, 57 lần "Principle N" trơn, có áp cho LCR31 ALA không.
- Phạm vi "Ý nghĩa:" (một câu hay đến hết đoạn); có áp quy ước cho nguyên tắc khác không.
- `liquidity-risk-tolerance`: thêm link Principle 14 hay không.
- `bcbs144` chú thích 5, 8: ghi `bỏ qua:` hay không.
- +các mục A khác, xem `_open_items.md`.

## Kết quả
- Principle 10: review 9 trang (sửa claim đoạn 94–106), thêm ý 1 đoạn 94, tách trang kịch bản, 5 trang mới chép nguyên văn 4 cú sốc (đoạn 99) và 17 giả định (đoạn 103) kèm dịch và "Ý nghĩa:"; đổi tên 1 trang (log 2026-12-12 21-42 → 22-10).
- `decisions.md` thêm quy ước nguyên văn + "Ý nghĩa:"; `_inbox.md` thêm 1 mục (đã xử lý, chờ lint xoá).
- Chưa commit.

## Kiểm tra đã chạy
- `--all`: 1.322 trang, 0 vấn đề, 0 mồ côi, 0 sót index; `--relations`: 0 cặp lệch.
- `--graph`: 6 trang mới trong phiên; link so với HEAD +50, −5 link (đều chuyển sang trang con, có chủ đích), 2 đổi loại.
- `--coverage bcbs144`: Principle 10 phủ 100%, Introduction chưa; `--size`, `--style`: 0 cờ trên các trang Principle 10.
