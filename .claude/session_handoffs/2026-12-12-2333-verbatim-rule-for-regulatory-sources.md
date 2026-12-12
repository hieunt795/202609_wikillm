# Handoff — luật chép nguyên văn cho văn bản quy định, chuẩn mực

## Bước tiếp theo

1. Đọc `.claude/session_handoffs/_open_items.md`.
2. Ingest lại bcbs144 Principle 1–9, 11–17 theo mẫu Principle 10 (nguyên văn + "Dịch:" + "Ý nghĩa:"), ≤ 15 trang mỗi lượt; chép bằng script, `--quotes` sạch.
3. Trang cũ của nguồn chuẩn mực (LCR, SRP50, TT50, TT83, VBHN04): đổi sang nguyên văn khi review hoặc ingest lại; `--quotes` liệt kê 27 ứng viên trên 20 trang.
4. `/lint`: kê lại `01_sources/` theo `--verify-sources`; guideline EBA/ECB khi kê thì ghi `chuẩn mực (en)` ở cột Loại văn bản.

## Blocker

- `--verify-sources` exit 2: SRP50 `_normalized`, ICAAP PDF đổi chỗ; EBA Liquidity Buffers, ssm-ilaap lệch byte; nhiều file mới chưa kê. Người dùng xác nhận trước khi kê lại.
- `basel_srp50` chưa có state file nên `--quotes` chưa kiểm được; tạo khi ingest lại SRP50.
- +các mục cũ, xem `_open_items.md`.

## Kết quả

- Luật theo loại văn bản (§7 luật 4, §10, `decisions.md` [2026-12-12], đóng mục treo [2026-10-12]): Basel, EBA/ECB, NHNN chép nguyên văn kèm giải thích; tiếng Việt kèm thuật ngữ tiếng Anh; bảng chép dòng cần dùng; trang cũ đổi dần.
- Bản kê thêm cột Loại văn bản (6 nguồn chuẩn mực); `--quotes` đọc cột này, kiểm cả tiếng Việt và dòng bảng HTML, hook chặn trang từ 2026-12-12. `CLAUDE.md`, `README.md` cập nhật theo `/init`.
- Đã commit và push.

## Kiểm tra đã chạy

- `--all`: 1326 trang, 0 vấn đề.
- `--quotes`: 154 trích đoạn trên 64 trang; 0 lệch ở trang mới, 27 ứng viên trang cũ nguồn chuẩn mực, 10 ứng viên nguồn khác.
- Phép thử dòng bảng VBHN04: trích đúng khớp, đổi "cuối kỳ" thành "đầu kỳ" bị bắt.
- `--verify-sources`: exit 2 (xem Blocker).
