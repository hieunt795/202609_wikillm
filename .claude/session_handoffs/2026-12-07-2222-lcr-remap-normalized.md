# Handoff — ingest lại basel_lcr theo file `_normalized` (LCR10 đến LCR31, LCR30.1–30.28)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`.
- `/ingest LCR30.29` (Diversification), rồi 30.30+ (Definition of HQLA, Level 1/2A/2B, Shari'ah).
- Sau LCR30: rà LCR40 cụm A/B, LCR90, LCR99 còn chú thích số dòng `LCR.md` cũ không (`grep -rn "basel_lcr, LCR40" 02_wiki`).
- Commit toàn bộ thay đổi chưa commit (gồm cả lượt LCR20 phiên 2026-12-06).

## Blocker
- `tt50-and-basel-hqla-operational-requirements-…`: Basel 30.18 và TT50 Đ20 khoản 2d dùng câu chữ ngược chiều; xác nhận TT50 cố ý hay lỗi soạn.
- Hook: đề xuất loại heading và `<!-- p.N -->` khỏi mẫu số `--coverage`; `--size <trang>` không bắt đoạn > 250 từ. Chờ duyệt sửa hook theo batch.
- +các mục A của `_open_items.md` (hai ⚠️ Conflict LCR cần bis.org, câu minh hoạ ngoài nguồn).

## Kết quả
- 64 file sửa + 1 trang mới (`hqla-market-related-characteristics-…`, tách từ `hqla-eligibility-…`); manifest LCR cập nhật (1.540 dòng, SHA mới). Chưa commit.
- LCR10 72%, LCR20 93%, LCR30 81%, LCR31 84%, đều 0 mục chưa phủ.

## Kiểm tra đã chạy
- `--all` (22:21): 1.272 trang, 0 vấn đề, 0 mồ côi.
- `--graph` (22:21): +1 trang, +17/−1 link so với HEAD; LINK MẤT `hqla-eligibility → microscopic-versus` là chủ ý (chuyển sang trang mới).
- `--size` toàn wiki: các trang sửa trong phiên không vượt trần. `--verify-sources`: chưa chạy phiên này.
