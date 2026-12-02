# Handoff — reset wiki trên nhánh 20261202_V2, chỉ giữ bộ operation

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Chọn nguồn đầu tiên cho `/ingest` trên wiki trống; lượt đầu phải đăng ký nguồn vào `03_state/_sources_manifest.md`.
- Push nhánh `20261202_V2` khi người dùng yêu cầu.

## Kết quả
- Tạo nhánh `20261202_V2` từ `main` (`ec7d863`); xoá toàn bộ trang wiki, `03_state/`, `Claude outputs/` (ngoài git, mất hẳn), handoff cũ, log/decisions/inbox; tạo lại 6 file khung. Commit `131cee9`.
- Lượt `schema`: bỏ tham chiếu wiki cũ ở `00_schema.md`, `CLAUDE.md`, `rules/wiki-pages.md`, `docs/luong-van-hanh.html`; xoá evals query/research/review-node và normalize-source tt50/tt83; sửa ingest eval 3.
- Lượt `schema` và handoff này được commit cùng nhau ngay sau khi ghi handoff; chưa push.

## Kiểm tra đã chạy
- `--all`: 0 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--verify-sources`: 0 file trong bản kê, 236 file chưa kê (exit 2, đúng kỳ vọng).
- `--session-start`, `--coverage`: exit 0; `wiki_graph.read_index` chạy được trên `index.md` khung.
- `--graph`, `--lint`: chưa chạy.
