---
title: derivative-options-are-assumed-exercised-when-in-the-money-and-deliverable-assets-at-lowest-liquidity-value-in-tt50
type: concept
tags: [vietnam, tt50, lcr, derivatives, options, cheapest-to-deliver]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
contrasts: [credit-support-annex-discounting-incorporates-cheapest-to-deliver-collateral-optionality]
related: [derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50, level-1-assets, level-2a-assets, level-2b-assets, tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]
analogous: [options-exercisable-within-30-days-are-assumed-exercised-when-in-the-money-in-the-lcr, delivery-obligations-assume-the-cheapest-to-deliver-asset-on-both-inflow-and-outflow-sides]
---

TT50 đặt hai giả định cho giao dịch phái sinh trong phép tính dòng tiền của LCR. Giả định thứ nhất về quyền chọn: các quyền chọn có thể thực hiện trong 30 ngày tiếp theo, kể cả quyền chọn có ngày đáo hạn dài hơn 30 ngày nhưng được thực hiện sớm hơn, phải được giả định là sẽ thực hiện khi quyền chọn đang có lợi cho người mua (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.3, d.1665). Chuẩn Basel đặt cùng giả định, ở trang [[options-exercisable-within-30-days-are-assumed-exercised-when-in-the-money-in-the-lcr]] (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.49, d.1046), và nêu rõ dòng vào từ quyền chọn có lãi mà ngân hàng nắm là ngoại lệ của nguyên tắc loại dòng vào tiềm tàng và dòng vào không có ngày cụ thể (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.49 FAQ1, d.1052–1054). TT50 đặt giả định này trong Phần B về dòng ra; Phần C về dòng vào không nhắc tới quyền chọn.

Giả định thứ hai về tài sản giao nhận: với giao dịch có nghĩa vụ giao nhận tài sản tài chính mà có thể chọn nhiều loại tài sản, ngân hàng giả định tài sản có giá trị thanh khoản thấp nhất (cheapest to deliver) sẽ được dùng để thanh toán. Hệ số thanh khoản áp theo cấp HQLA của tài sản đó, hoặc 25% với tài sản tài chính không phải HQLA (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.4, d.1667).

Quy tắc về tài sản giao nhận áp đối xứng cho dòng vào và dòng ra: bên có nghĩa vụ thanh toán được giả định giao tài sản có giá trị thanh khoản thấp nhất. Ngoại lệ là khi các bên thỏa thuận phải giao một tài sản cụ thể (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.4, d.1669). Nếu thỏa thuận cho phép cả thanh toán bằng tài sản lẫn bằng tiền mặt, ngân hàng có thể giả định quyền chọn được thanh toán bằng tiền mặt; đây là cho phép, không phải bắt buộc (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.4, d.1671). Với tài sản giao nhận, Basel định giá theo haircut như thể tài sản đó là tài sản bảo đảm trong giao dịch có bảo đảm hoặc hoán đổi tài sản bảo đảm (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.49 FAQ2, d.1056–1058), còn TT50 dùng hệ số thanh khoản của cấp HQLA hoặc 25% cho tài sản không phải HQLA. Quy tắc cheapest to deliver của Basel nằm ở trang [[delivery-obligations-assume-the-cheapest-to-deliver-asset-on-both-inflow-and-outflow-sides]]. Các khác biệt về phái sinh và tài sản bảo đảm giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]].

Khái niệm cheapest to deliver cũng xuất hiện ở khía cạnh định giá, xem [[credit-support-annex-discounting-incorporates-cheapest-to-deliver-collateral-optionality]]; ở đây nó được dùng cho giả định thanh khoản, không phải giá. Giao dịch phái sinh áp các giả định này có dòng ròng tính ở [[derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50]]. Hệ số thanh khoản theo cấp HQLA nằm ở [[level-1-assets]], [[level-2a-assets]] và [[level-2b-assets]].
