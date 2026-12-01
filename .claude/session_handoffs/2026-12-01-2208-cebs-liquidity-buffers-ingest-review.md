# Handoff — nạp và review trọn hướng dẫn đệm thanh khoản CEBS (cebs_liquidity_buffers)

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md`
- Quyết ⚠️ Conflict LCR40.51 FAQ2 (40.56) vs LCR40.52 FAQ6 (40.55) ở `downgrade-triggers-…`; người dùng chọn giữ để review sau.
- Review riêng `tt83-chapter-iii-…` (mục B `_open_items.md`).
- Chạy `/lint`: đã 6 lượt ingest CEBS và nhiều lượt review từ lần lint 2026-11-30.

## Blocker
- ⚠️ Conflict `downgrade-triggers-…`: FAQ2 d.980 ghi 40.56, FAQ6 d.1008–1010 ghi 40.55; trang chưa `reviewed`.
- +các mục khác, xem `_open_items.md` mục A.

## Kết quả
- Chuyển PDF CEBS (9/12/2009) sang md (bản trong `01_sources/basel/Liquidity/` do người dùng chép); đăng ký manifest; nạp trọn qua 6 lượt: 37 trang mới, 7 trang merge.
- Review hết 37 trang mới và 3/4 trang merge, cùng hub TT83 và 2 trang IRRBB. Quy ước mới (memory): không tự đổi thuật ngữ, chỗ dịch kèm nguyên văn tiếng Anh trong ngoặc.
- Đã commit và push: `5976bd8`, `9c0e5f1`, `2a685e4` lên `origin/main`.

## Kiểm tra đã chạy
- `--all`: 1.415 trang, 0 vấn đề, 0 mồ côi, 0 sót index.
- `--graph`: −0 link; 1 đổi loại `basel-irrbb-principles → risk-appetite` (has_part ⇒ related, chủ ý).
- `--style` trên mọi trang đã chạm khi review: 0 cụm cấm.
- `git status --short`: 0 dòng sau push.
- `--lint`, `--verify-sources`, `--coverage cebs_liquidity_buffers`: chưa chạy lại ở cuối phiên.
