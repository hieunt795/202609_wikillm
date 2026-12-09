---
title: unencumbered-assets
type: concept
tags: [lcr, basel-iii, liquidity-regulation, hqla, collateral]
sources: [basel_lcr]
status: draft
last_updated: 2026-12-07
part_of: [hqla-operational-requirements]
governs: [high-quality-liquid-assets-hqla]
contrasts: [asset-encumbrance-and-subordination-of-unsecured-creditors]
analogous: [collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties]
related: [total-expected-cash-outflows, available-unencumbered-assets-metric, secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral]
---

Tài sản không bị ràng buộc (unencumbered assets) là tài sản không chịu hạn chế pháp lý, quy định, hợp đồng hay hạn chế nào khác đối với khả năng ngân hàng thanh lý, bán, chuyển nhượng hoặc chuyển giao nó (basel_lcr, LCR30, Operational requirements, 30.16, d.207).

Mọi tài sản trong kho [[high-quality-liquid-assets-hqla|HQLA]] đều phải không bị ràng buộc; đây là yêu cầu đầu tiên trong [[hqla-operational-requirements|các yêu cầu vận hành]]. Tài sản trong kho không được cầm cố, dù công khai hay ngầm định, để bảo đảm hoặc tăng cường tín dụng cho giao dịch nào. Nó cũng không được dành sẵn để trả chi phí hoạt động như tiền thuê và lương (basel_lcr, LCR30, Operational requirements, 30.16, d.207).

Chuẩn mực nêu các trường hợp ở vùng ranh giới:

1. Tài sản nhận về qua reverse repo và giao dịch tài trợ chứng khoán được tính nếu đang giữ tại ngân hàng, chưa bị tái thế chấp và ngân hàng có quyền dùng theo luật và hợp đồng (basel_lcr, LCR30, Operational requirements, 30.16, d.207).

2. Tài sản đủ chuẩn đã đặt trước, ký gửi hoặc cầm cố tại ngân hàng trung ương hay tổ chức công (PSE) nhưng chưa dùng để vay thì được tính (basel_lcr, LCR30, Operational requirements, 30.16, d.207).

3. Khi nhiều loại tài sản nằm chung một rổ bảo đảm và không gán chứng khoán cụ thể cho giao dịch nào, ngân hàng được giả định tài sản bị ràng buộc theo thứ tự giá trị thanh khoản tăng dần: tài sản không đủ chuẩn HQLA trước, rồi Level 2B, Level 2A, cuối cùng là Level 1; dòng ra LCR dùng cùng thứ tự gán cho giao dịch tài trợ có bảo đảm, ở trang [[secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral]]. Giả định này vẫn phải tuân theo yêu cầu của ngân hàng trung ương hoặc PSE, chẳng hạn về mức tập trung hay đa dạng hoá (basel_lcr, LCR30, Operational requirements, 30.16 chú thích 5, d.209).

4. Tài sản đủ chuẩn nằm trong một rổ bảo đảm nhận về được tính, sau haircut tương ứng, trong phạm vi bán riêng được (basel_lcr, LCR30, Operational requirements, 30.16 FAQ1, d.211–213). Phần tài sản đủ chuẩn đã nộp vào rổ bảo đảm ở đối tác bù trừ trung tâm mà cuối ngày chưa dùng cũng được tính sau haircut; không xác định được tài sản nào chưa dùng thì áp thứ tự giả định ở trường hợp 3. Tài sản trong rổ dùng để bảo đảm giao dịch phái sinh thì không được coi là sẵn có (basel_lcr, LCR30, Operational requirements, 30.16 FAQ2, d.215–217).

5. Tài sản nhận kèm quyền tái thế chấp không được tính, cả tài sản lẫn thanh khoản tạo ra từ nó, nếu chủ sở hữu thụ hưởng có quyền rút lại trong 30 ngày căng thẳng (basel_lcr, LCR30, Operational requirements, 30.24, d.237). Nếu việc rút lại theo hợp đồng làm ngân hàng rơi vào vị thế bán khống, ví dụ vì ngân hàng đã dùng tài sản đó trong giao dịch tài trợ chứng khoán kỳ hạn dài hơn, thì xử lý theo LCR40.79 (basel_lcr, LCR30, Operational requirements, 30.24 chú thích 6, d.239).

6. Tài sản bảo đảm nhận từ giao dịch phái sinh, không bị tách riêng và được phép tái thế chấp, được tính nếu ngân hàng ghi một dòng tiền ra tương ứng trong [[total-expected-cash-outflows|tổng dòng ra dự kiến]] (basel_lcr, LCR30, Operational requirements, 30.25, d.241).

Trường hợp 5 và 6 nối khái niệm này với [[collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties|chuỗi tái thế chấp tài sản bảo đảm]]: cùng một chứng khoán chỉ là thanh khoản của bên giữ được nó khi căng thẳng. Trang [[asset-encumbrance-and-subordination-of-unsecured-creditors]] xét mặt còn lại của ràng buộc tài sản, tức tác động lên chủ nợ không có bảo đảm. Lượng tài sản không bị ràng buộc còn dùng được để vay được báo cáo cho cơ quan giám sát qua [[available-unencumbered-assets-metric|một chỉ tiêu riêng của SRP50]].
