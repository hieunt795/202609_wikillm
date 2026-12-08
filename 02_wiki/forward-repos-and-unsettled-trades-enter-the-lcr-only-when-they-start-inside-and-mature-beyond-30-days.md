---
title: forward-repos-and-unsettled-trades-enter-the-lcr-only-when-they-start-inside-and-mature-beyond-30-days
type: concept
tags: [lcr, basel-iii, liquidity-regulation, cash-outflows, repo, forward-transactions]
sources: [basel_lcr]
status: draft
last_updated: 2026-10-12
reviewed: 2026-10-13
reviewed_by: model
part_of: [other-contractual-cash-outflows-receive-a-100-percent-factor-while-operating-costs-are-excluded]
governed_by: [secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral]
related: [collateral-swaps-are-treated-as-repo-or-reverse-repo-in-the-lcr, hqla-operational-requirements, secured-funding, repurchase-agreement, reverse-repurchase-agreement]
---

Với giao dịch kỳ hạn như [[repurchase-agreement|repo]] kỳ hạn, LCR chỉ tính những giao dịch bắt đầu trong 30 ngày và đáo hạn sau 30 ngày. Ba nhóm không tác động tới LCR và được bỏ qua (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257): repo kỳ hạn, [[reverse-repurchase-agreement|repo đảo chiều]] kỳ hạn và hoán đổi tài sản bảo đảm kỳ hạn bắt đầu và đáo hạn trong 30 ngày; các giao dịch đó khi bắt đầu trước và đáo hạn sau 30 ngày; và mọi giao dịch bán, mua kỳ hạn HQLA. Quy định này nằm trong câu hỏi thường gặp của trang [[other-contractual-cash-outflows-receive-a-100-percent-factor-while-operating-costs-are-excluded]].

Với giao dịch bắt đầu trong 30 ngày và đáo hạn sau đó (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257):
1. dòng tiền ra từ repo đảo chiều kỳ hạn có nghĩa vụ ràng buộc phải nhận được tính là dòng ra khác, và bù với giá thị trường của tài sản bảo đảm nhận về sau khi trừ haircut LCR của tài sản đó (15% với Level 2A, 25% với RMBS Level 2B, 50% với Level 2B khác);
2. dòng tiền vào từ repo kỳ hạn là dòng vào theo hợp đồng khác, bù với giá thị trường của tài sản bảo đảm giao đi sau khi trừ haircut;
3. với hoán đổi tài sản bảo đảm kỳ hạn, số ròng giữa giá thị trường của tài sản giao đi và nhận về, sau haircut, là dòng ra khác hoặc dòng vào khác tùy bên nào lớn hơn.

Giao dịch bắt đầu trước và đáo hạn trong 30 ngày được xử lý như repo, repo đảo chiều và hoán đổi tài sản bảo đảm thông thường (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257), tức theo tỷ lệ ở trang [[secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral]] và quy tắc ở trang [[collateral-swaps-are-treated-as-repo-or-reverse-repo-in-the-lcr]]. Trong các giao dịch đó, repo thuộc khối [[secured-funding|tài trợ có bảo đảm]] của dòng ra.

Giao dịch đã thực hiện nhưng chưa quyết toán theo cùng cách. Lệnh bán và mua HQLA chưa quyết toán được bỏ qua; dòng tiền từ lệnh bán và mua tài sản không phải HQLA đã thực hiện mà chưa quyết toán vào ngày báo cáo tính vào dòng vào khác và dòng ra khác (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257). Quy định áp cho cả giao dịch "open" lẫn "failed" nếu dự kiến quyết toán trong 30 ngày, bất kể cách ghi nhận trên bảng cân đối (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ2, d.1261–1263). HQLA ngân hàng giữ vào ngày đầu của kỳ 30 ngày vẫn được tính vào kho dù đã bán hoặc repo kỳ hạn (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257). Dòng HQLA ra hoặc vào trong các giao dịch này chỉ được xét nếu tài sản thuộc hoặc sẽ thuộc kho HQLA của ngân hàng; tài sản loại HQLA bị loại khỏi kho vì [[hqla-operational-requirements|yêu cầu vận hành]] được xử lý như tài sản không phải HQLA (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.74 FAQ1, d.1239–1257). Chuẩn mực lặp lại nguyên văn các câu trả lời này ở phần dòng vào theo hợp đồng khác (basel_lcr, LCR40, Cash inflows – other cash inflows, 40.93 FAQ1–FAQ2, d.1390–1414).
