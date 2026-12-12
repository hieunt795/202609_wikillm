# Handoff — bcbs144 Principle 10 nguyên văn, review 8 trang, lệnh --quotes

## Bước tiếp theo

1. Đọc `.claude/session_handoffs/_open_items.md`.
2. Ingest lại bcbs144 Principle 1–9, 11–17 theo dạng nguyên văn + "Dịch:" + "Ý nghĩa:" (mẫu Principle 10), ≤ 15 trang mỗi lượt; chép nguyên văn bằng script, `--quotes` phải sạch.
3. `/review-node` các trang vừa ingest, 5 trang mỗi lượt: `--quotes <trang>` thay cho đối chiếu nguyên văn bằng tay.
4. `/lint`: kê lại `01_sources/` theo `--verify-sources`, xử lý 10 ứng viên `--quotes` ở nguồn khác.

## Blocker

- `--verify-sources`: SRP50 `_normalized` và ICAAP PDF đổi chỗ, hai file lệch byte, nhiều file mới chưa kê: người dùng xác nhận trước khi kê lại.
- 10 ứng viên `--quotes` ở nguồn ngoài bcbs144: sửa cho khớp nguồn hay bỏ ngoặc kép.
- +các mục cũ, xem `_open_items.md`.

## Kết quả

- Principle 10: 8 trang chép nguyên văn từng đoạn 94–109, review đạt cả 8; sửa 4 câu dịch; đổi title trang giả định và trang mục Scenarios and assumptions. Commit `59901bd`.
- §7 luật 4, `wiki-pages.md`, skill `review-node`, `ingest`: thêm ngoại lệ chép nguyên văn bcbs144; `validate_wiki_page.py` thêm `--quotes`, hook và `--all` chặn nguyên văn bcbs144 lệch nguồn.
- Đã commit cùng thay đổi quy tắc của phiên khác (`CLAUDE.md`, `close-session`, `normalize-source`, `decisions.md`, `.gitignore`).

## Kiểm tra đã chạy

- `--all`: 1326 trang, 0 vấn đề.
- `--quotes`: 38/38 trích đoạn bcbs144 trên 13 trang khớp; 3 phép thử âm (thêm chữ, cắt câu, đổi dấu nháy) đều bị bắt; 10 ứng viên ở nguồn khác.
- `--lint`: `--verify-sources` exit 2 (xem Blocker), các lệnh khác exit 0.
- `--graph`: 7121 link, đổi tên hai trang không làm mất link.
