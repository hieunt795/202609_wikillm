# Handoff — chuyển PDF nguồn ALM sang md, chuẩn hoá md của IMF và Tata

## Bước tiếp theo
- Đọc `.claude/session_handoffs/_open_items.md` (mục C, 7 dòng mới về đợt chuyển PDF→md).
- Cập nhật bản kê: 3 LECH, các đường THIẾU/CHUA KE do người dùng chép và dời file trong `01_sources/alm/` (chạy `--verify-sources` trước).
- Chép nốt bản sửa chú thích BẢNG từ `Claude outputs/fix-bang-2026-12-07/` (NSFR, SRP50) nếu chưa chép.
- `/review-node` các trang Tata rơi vào dòng sửa nội dung (danh sách trong `Claude outputs/doi-chieu-2026-12-06-tata-bank-alm.md`).

## Blocker
- Chọn giữ bản md nào khi trùng: `intraday-ECB-…_normalized.md` và `ECB-ssm…_normalized.md`; bản EBA Buffers cũ (04/12) trong `Claude outputs/`.
- IMF: có OCR lại thành bản riêng (lệch dòng, cần bản đồ dòng) hay giữ bản chuẩn hoá ký hiệu hiện tại.
- Tata: dựng lại 6 bảng hỏng (lệch dòng) hay để BÁO.

## Kết quả
- `Claude outputs/` (ngoài git): bản `_normalized.md` và báo cáo `doi-chieu-2026-12-06-*.md` cho 15 nguồn PDF ALM; bản chuẩn hoá giữ số dòng của `imf_macro_accounting` (6.066 dòng, 315 dòng đổi ký hiệu) và `tata_bank_alm` (3.346 dòng, 328 dòng đổi, 81 là sửa nội dung theo PDF đã duyệt); 5 bản sửa chú thích `BẢNG … kết thúc` (GFM đọc thành hàng bảng) không lệch dòng.
- Quy ước mới: chú thích BẢNG chỉ đặt dòng `bắt đầu` kèm dải `d.X–Y`; không đặt `kết thúc` sát dưới bảng.
- Phiên này không sửa file trong git; 11 file `M` (7 trang LCR, `basel_lcr.md`, snapshot, manifest, `log.md`) là của lượt ingest LCR20 phiên khác, chưa commit.

## Kiểm tra đã chạy
- Mỗi nguồn: so token theo thứ tự với PDF (thân bài, footnote khớp; chênh lệch có giải thích trong báo cáo), `pandoc -f gfm` 0 `<pre>`, `audit.py --md` 0 THÊM/0 BÁO.
- 5 bản sửa BẢNG: hàng rác 21 → 0, số dòng bằng gốc, chữ-số toàn văn không đổi.
- `--verify-sources` (21:38): 236 file kê, 3 LECH + 5 THIẾU, 35 CHUA KE. `--all`, `--graph`: chưa chạy (không ghi trang wiki).
