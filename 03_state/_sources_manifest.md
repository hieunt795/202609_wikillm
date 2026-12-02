---
type: sources-manifest
last_updated: 2026-12-02
---

Xuất xứ và checksum của các nguồn trong `01_sources/`.

`01_sources/` **không được commit** (xem `.gitignore`): đó là tài liệu của bên thứ ba, kho này chỉ phát hành phần wiki do dự án tự viết. File này ghi đủ thông tin để đối chiếu mọi chú thích vị trí (`00_schema.md` §7.5) và bản đồ chunk trong `03_state/`.

**Chuyển đổi PDF → `.md` nằm ngoài dự án.** Người dùng chạy luồng riêng rồi đặt file `.md` vào `01_sources/`; dự án không chuyển đổi, không ghi công cụ chuyển đổi.

**Giới hạn tái lập.** Chú thích vị trí trỏ tới số dòng của **file `.md` do luồng chuyển đổi bên ngoài tạo ra**, không phải file nhà xuất bản phát hành. OCR lại từ PDF gốc sẽ cho file khác hash và khác số dòng. Vì vậy:
- Hash của file `.md` chỉ xác nhận *đúng bản đang dùng* — đối chiếu được khi có chính file `.md` này.
- Hash của file PDF (khi có) là thứ duy nhất đối chiếu được với bản tự tải, và chỉ khi trùng đúng bản phát hành.

## Source id

`source id` là khoá dùng trong trường `sources:` của trang wiki, trong chú thích §7.5 và làm tên file `03_state/<source id>.md` (§10). Nó tách khỏi tên thư mục vì `01_sources/` không được đổi tên (§3). Dùng snake_case.

| Source id | Thư mục trong `01_sources/` | Phân loại | State file |
|---|---|---|---|
