---
title: collateral-valuation-changes-add-a-20-percent-outflow-on-non-level-1-margin-collateral-in-tt50
type: concept
tags: [vietnam, tt50, lcr, cash-outflows, collateral, margin]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
contrasts: [margin-calls-on-marked-to-market-positions-use-the-largest-30-day-net-flow-of-the-last-24-months-in-tt50, non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on]
related: [level-2a-assets, level-2b-assets, derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50, tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]
---

TT50 cộng thêm 20% giá trị tài sản bảo đảm vào dòng tiền ra cho giao dịch phải ký quỹ khi ngân hàng dùng tài sản tài chính không phải HQLA cấp 1 làm tài sản bảo đảm. Mức 20% đo khả năng giá trị tài sản bảo đảm thay đổi và buộc ngân hàng nộp thêm (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2, d.1683–1685). Biểu mẫu ghi dòng này ở mục 4.1 với hệ số 20% (tt50_2026_sbv, Phụ lục I, Phần B, mục VII, d.1827).

Phạm vi áp dụng là các giao dịch yêu cầu ký quỹ do giá trị tài sản bảo đảm đổi theo giá thị trường (mark-to-market) hoặc theo mô hình dữ liệu thị trường (mark-to-model) (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2a, d.1683). Ngân hàng tính 20% giá trị của tất cả tài sản bảo đảm đó, sau khi trừ giá trị tài sản bảo đảm nhận từ đối tác, với điều kiện tài sản nhận về không bị ràng buộc hoặc không phát sinh từ việc đối tác thực hiện quyền thế chấp lại; văn bản nối hai điều kiện bằng chữ "hoặc" (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2b, d.1685). Đoạn tương ứng của Basel, ở trang [[non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on|yêu cầu cộng 20% HQLA của LCR]], chỉ đặt một điều kiện: tài sản nhận về không bị hạn chế dùng lại hoặc tái thế chấp (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.52, d.1074).

Giá trị tài sản bảo đảm bằng giá trị danh nghĩa nhân hệ số thanh khoản. Với HQLA cấp 2, hệ số là hệ số của cấp đó ở phần A của phụ lục, xem [[level-2a-assets]] và [[level-2b-assets]]. Với tài sản tài chính khác, hệ số là 25% (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2b(i), d.1687–1693). Basel tính mức 20% trên số danh nghĩa phải nộp sau các haircut áp cho loại tài sản đó và không nêu con số cho tài sản không phải HQLA (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.52, d.1074). Suy từ quy tắc, nguồn không nói thẳng: với tài sản không phải HQLA, khoản cộng thêm theo TT50 bằng 20% nhân 25%, tức 5% giá trị danh nghĩa.

Khi tài sản bảo đảm nằm trong tài khoản ký quỹ riêng biệt (segregated margin account), ngân hàng chỉ bù trừ được dòng ra liên quan đến các khoản thanh toán được phép bù trừ trong cùng tài khoản đó, và không bù trừ theo hình thức nào khác, như bù trừ dòng tài sản bảo đảm giữa các đối tác (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2b(ii), d.1695). Basel siết thêm hai điểm mà TT50 không nói tới: cấm bù giữa các đối tác kể cả khi tài sản bảo đảm giống hệt nhau (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.52 FAQ3, d.1086–1088), và không cho bên nộp ròng trừ đi tài sản không phải cấp 1 chưa bị ràng buộc (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.52 FAQ4, d.1090–1092). Các khác biệt về phái sinh và tài sản bảo đảm giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]].

Tài sản cấp 1 không chịu mức 20% này theo cách phạm vi được viết. Mức 20% đo khả năng thay đổi giá trị của chính tài sản bảo đảm đã ký quỹ. Khoản ở [[margin-calls-on-marked-to-market-positions-use-the-largest-30-day-net-flow-of-the-last-24-months-in-tt50]] đo dòng ký quỹ do bản thân giao dịch được định giá lại theo thị trường (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2 và 2.5, d.1681, d.1707). Việc dùng tài sản bảo đảm là HQLA cho phái sinh còn xuất hiện ở [[derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50]].
