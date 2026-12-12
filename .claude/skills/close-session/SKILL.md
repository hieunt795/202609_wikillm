---
name: close-session
description: Đóng phiên — handoff, kiểm wiki, commit (tiếng Việt), push. Chỉ chạy khi người dùng gọi /close-session hoặc yêu cầu "handoff + commit/push".
disable-model-invocation: true
---

# Close-session — handoff, kiểm, commit, push

1. **Handoff.** Đọc `.claude/skills/handoff/SKILL.md` và làm bước 1–5: cập nhật `_open_items.md`, ghi một file handoff mới. Ghi "đã commit" vào *Kết quả* trước bước 3.
2. **Kiểm.** `python .claude/hooks/validate_wiki_page.py --all`. Còn bất kỳ vấn đề nào thì dừng, báo người dùng, không commit.
3. **Commit.** `git status --short` trước; có file ngoài phiên hoặc file bí mật thì hỏi. Rồi `git add -A` và commit message tiếng Việt, giữ prefix Conventional Commits (`feat(wiki): …`), tóm tắt các trang đã tạo, merge và review; cuối message thêm dòng `Co-Authored-By`.
4. **Push.** `git push`, rồi báo commit hash và branch.
