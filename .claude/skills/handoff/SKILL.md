---
name: handoff
description: Tạo handoff cuối phiên trong .claude/session_handoffs/ (≤ 4000 byte) và cập nhật danh sách việc mở _open_items.md. Chỉ chạy khi người dùng gọi /handoff.
disable-model-invocation: true
---

# Handoff — ghi trạng thái cuối phiên

Luật gốc: `.claude/rules/session-handoff.md`. Skill này chỉ là quy trình thực thi; handoff không thay `log.md`, state, manifest hay `decisions.md`.

Mục đích: cho phiên sau biết bắt đầu từ đâu và việc gì đang chờ người dùng quyết. Việc đã làm nằm ở `log.md` và git, không kể lại trong handoff.

**Phiên không đổi repo hoặc trạng thái vận hành thì không tạo handoff.** Báo lại người dùng và dừng.

## Quy trình

**1. Gom dữ kiện của phiên** — không dựa vào trí nhớ hội thoại:

```bash
git status --short
git diff --stat
python .claude/hooks/validate_wiki_page.py --now
```

Đọc các mục `log.md` ghi trong phiên này (cuối file), handoff mới nhất và `.claude/session_handoffs/_open_items.md`.

**2. Cập nhật `_open_items.md`** — file sống duy nhất giữ việc còn mở, sửa tại chỗ (ngoại lệ có chủ ý của luật "không sửa handoff cũ": đây không phải handoff). Tên bắt đầu bằng `_` nên hook SessionStart không nhầm với handoff.

- Mỗi mục một dòng: `- <trang hoặc việc> | <câu hỏi hoặc việc cần làm> | <nguồn:dòng nếu có>`.
- Phiên này làm xong thì xoá dòng; có việc mới hoặc blocker mới thì thêm dòng.
- Không ghi lập luận ở đây: phân tích nằm ở trang wiki hoặc `decisions.md`.

**3. Ghi đúng một file mới** `.claude/session_handoffs/YYYY-MM-DD-HHmm-<short-slug>.md`, giờ lấy từ `--now`. Không sửa, không ghi đè handoff cũ. Khung:

```markdown
# Handoff — <việc chính của phiên>

## Bước tiếp theo
## Blocker
## Kết quả
## Kiểm tra đã chạy
```

- *Bước tiếp theo*: tối đa 5 dòng; dòng đầu luôn là "Đọc `.claude/session_handoffs/_open_items.md`" (hook không tự nạp file này).
- *Blocker*: chỉ mục chờ người dùng quyết hoặc chờ nguồn, mỗi mục một dòng, tối đa 10 mục; còn nữa thì ghi "+N mục, xem `_open_items.md`". Không có blocker thì bỏ mục.
- *Kết quả*: tối đa 3 dòng, nêu rõ đã commit hay chưa.
- *Kiểm tra đã chạy*: lệnh kèm kết quả đếm được (ví dụ `--all`: 790 trang, 0 lỗi); lệnh chưa chạy thì ghi là chưa chạy.

**4. Kiểm cỡ.** Chạy `wc -c` trên handoff vừa viết. Quá 4000 byte thì rút *Kết quả* và *Kiểm tra đã chạy* trước, không bỏ *Blocker*; vẫn quá thì hỏi người dùng. Hook SessionStart chỉ nạp được 8000 byte, handoff dài hơn sẽ bị cắt mất phần việc mở.

**5. Không ghi `log.md`.** Handoff không phải operation (§12).

## Sai lầm thường gặp

- Chép lại nguyên văn việc tồn từ handoff trước → việc tồn nằm ở `_open_items.md`, handoff không chép.
- Chép transcript, output dài hoặc cả diff vào handoff → handoff chỉ giữ kết luận.
- Ghi lập luận của quyết định vào handoff hoặc `_open_items.md` → lý do nằm ở `decisions.md`.
- Ghi "đã kiểm" cho lệnh chạy ở phiên trước → chỉ ghi lệnh chạy trong phiên này.
