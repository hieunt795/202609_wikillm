# Handoff — chuyển đổi và nạp trọn Basel SRP31 (IRRBB)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Commit thay đổi của phiên này (43 mục trong `git status`, gồm handoff và `_open_items.md`; chưa commit).
- Quyết ⚠️ Conflict IDR dài hạn 300 bp (SRP31) vs 350 bp (TT83).
- Chạy `/lint`: đã nhiều lượt ingest từ lần lint gần nhất, cộng 4 lượt `basel_srp31`.
- `/review-node` cho 26 trang mới `basel_srp31` và 14 trang merge.

## Blocker
- ⚠️ Conflict IDR (`basel-six-interest-rate-shock-scenarios-…`): `basel_srp31` d.401 vs `tt83_2025_sbv` d.2687.
- +các mục khác, xem `_open_items.md` mục A.

## Kết quả
- Chưa commit. PDF SRP31 chuyển sang `.md` (báo cáo `Claude outputs/doi-chieu-2026-11-30-basel-framework-SRP31.md`); người dùng chép vào `01_sources/basel/IRRBB/`; đăng ký `basel_srp31` (nguồn ngắn, 671 dòng).
- Nạp trọn 31.1–31.129 trong 4 lượt: 26 trang mới (nhóm index "Nguyên tắc IRRBB của Basel (SRP31)"), merge 14 trang có sẵn. Tham số Table 3–6 khớp TT83; ba khác biệt phạm vi (KAO, quyền chọn bán buôn, ngưỡng 1 triệu EUR và 10 năm dữ liệu) ghi trên trang.
- Chi tiết từng lượt ở 4 mục 2026-11-30 trong `log.md`.

## Kiểm tra đã chạy
- `--all`: 1.345 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--verify-sources`: 214 file trong bản kê, 0 lệch/thiếu, 11 file chưa kê.
- `--graph` sau mỗi lượt: tổng +26 trang, +465 link, 0 link mất, 0 đổi loại.
- `--size`, `--style` trên trang đã chạm: 0 trang vượt ngưỡng, 0 cảnh báo sau sửa.
- `audit.py` trên bản chuẩn hóa: `[THÊM]` 0, `[SỬA]` 0, `[XEM]` 2; so chuỗi từ với `BaselFramework.md` khớp 0,9898.
- `--lint`, `--relations` toàn wiki: chưa chạy.
