# Log

> Nhật ký append-only, mỗi operation đúng 1 mục. Định dạng và danh sách `<op>`: `00_schema.md` §12. Lấy 5 mục gần nhất: `grep "^## \[" log.md | tail -5`.
>
> Lý do các quyết định: `decisions.md`.

## [2026-12-03:00-08-44] schema | Dọn tham chiếu wiki cũ sau reset
- Bỏ câu legacy ở `00_schema.md` (§3, §7, §9, §10, §12), `rules/wiki-pages.md`, `CLAUDE.md` (log_questions.py), `docs/luong-van-hanh.html` (mục trạng thái 2026-10-10)
- Xoá evals query, research, review-node và normalize-source tt50/tt83; sửa ingest eval 3 cho nguồn chưa kê
- `--all`: 0 trang, 0 vấn đề
