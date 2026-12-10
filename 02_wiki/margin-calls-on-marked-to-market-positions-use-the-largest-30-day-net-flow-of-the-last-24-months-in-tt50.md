---
title: margin-calls-on-marked-to-market-positions-use-the-largest-30-day-net-flow-of-the-last-24-months-in-tt50
type: concept
tags: [vietnam, tt50, lcr, cash-outflows, margin, mark-to-market]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
contrasts: [collateral-valuation-changes-add-a-20-percent-outflow-on-non-level-1-margin-collateral-in-tt50]
related: [derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50, tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]
analogous: [market-valuation-changes-on-derivatives-enter-the-lcr-through-a-24-month-look-back]
---

Với giao dịch phải thế chấp (collateralisation) cho chênh lệch khi định giá lại theo thị trường hoặc theo mô hình dữ liệu thị trường, TT50 xác định dòng ra bổ sung theo hai trường hợp (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.5a–b, d.1709–1711). Biểu mẫu ghi dòng này ở mục 4.5 với hệ số 100% (tt50_2026_sbv, Phụ lục I, Phần B, mục VII, d.1831).

Không có thỏa thuận bù trừ hai bên đủ điều kiện: ngân hàng cộng toàn bộ 100% giá trị nghĩa vụ phải thanh toán khi định giá lại (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.5b(i), d.1713).

Có thỏa thuận bù trừ hai bên đủ điều kiện: ngân hàng được tính theo giá trị ròng giữa nghĩa vụ phải thanh toán và tài sản được nhận. Trên cơ sở dòng ra thuần và dòng vào thuần đã thực hiện ở cấp danh mục đầu tư (portfolio-level), ngân hàng xác định giá trị tuyệt đối của dòng ký quỹ ròng lớn nhất trong 30 ngày đã phát sinh trong 24 tháng liền kề trước đó, và cộng toàn bộ giá trị này vào dòng ra (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.5b(ii), d.1715–1721).

Ngân hàng tính ở cấp danh mục khi xác định LCR, nhưng phải theo dõi và quản lý dòng ký quỹ ròng ở cấp đối tác theo quy định nội bộ (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.5b(iii), d.1723). Cách dùng dữ liệu lịch sử 24 tháng này là một trường hợp ngân hàng ước lượng dòng ra từ kinh nghiệm thực tế thay vì hệ số cố định. Đó là nhận xét suy từ cấu trúc, nguồn không nói thẳng.

Khác với [[collateral-valuation-changes-add-a-20-percent-outflow-on-non-level-1-margin-collateral-in-tt50|khoản 20% cho khả năng giá trị tài sản bảo đảm đổi]], khoản này đo dòng ký quỹ do bản thân giao dịch được định giá lại theo thị trường (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 2.2 và 2.5, d.1681, d.1707). Quy tắc bù trừ hai bên đủ điều kiện được mô tả ở [[derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50]].

Chuẩn Basel ở trang [[market-valuation-changes-on-derivatives-enter-the-lcr-through-a-24-month-look-back]] dùng cách nhìn lại 24 tháng cho mọi giao dịch thuộc phạm vi, chỉ bù dòng vào với dòng ra trong cùng một thỏa thuận bù trừ tổng thể, và cho cơ quan giám sát điều chỉnh cách xử lý (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.56, d.1132). TT50 tách làm hai trường hợp theo việc có thỏa thuận bù trừ hai bên đủ điều kiện hay không. Về cấp đối tác, Basel chỉ khuyến khích ban điều hành xem dòng ra tiềm năng theo từng đối tác (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.56 FAQ1, d.1134–1136), còn TT50 buộc ngân hàng theo dõi theo quy định nội bộ. Basel đưa cả khoản thanh toán của phái sinh settled-to-market vào phạm vi (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.56 FAQ2, d.1140–1142); TT50 không đề cập loại phái sinh này. Các khác biệt về phái sinh và tài sản bảo đảm giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]].
