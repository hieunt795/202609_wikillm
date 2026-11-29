---
title: unencumbered-assets
type: concept
tags: [lcr, basel-iii, liquidity-regulation, hqla, collateral]
sources: [basel_lcr]
status: draft
last_updated: 2026-10-10
part_of: [hqla-operational-requirements]
governs: [high-quality-liquid-assets-hqla]
contrasts: [asset-encumbrance-and-subordination-of-unsecured-creditors]
analogous: [collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties]
related: [total-expected-cash-outflows, available-unencumbered-assets-metric]
---

Tài sản không bị ràng buộc (unencumbered assets) là tài sản không chịu hạn chế pháp lý, quy định, hợp đồng hay hạn chế nào khác đối với khả năng ngân hàng thanh lý, bán, chuyển nhượng hoặc chuyển giao nó (basel_lcr, LCR30, Operational requirements, 30.16, d.166).

Mọi tài sản trong kho [[high-quality-liquid-assets-hqla|HQLA]] đều phải không bị ràng buộc; đây là yêu cầu đầu tiên trong [[hqla-operational-requirements|các yêu cầu vận hành]]. Tài sản trong kho không được cầm cố, dù công khai hay ngầm định, để bảo đảm hoặc tăng cường tín dụng cho giao dịch nào. Nó cũng không được dành sẵn để trả chi phí hoạt động như tiền thuê và lương (basel_lcr, LCR30, Operational requirements, 30.16, d.166).

Chuẩn mực nêu các trường hợp ở vùng ranh giới:

1. Tài sản nhận về qua reverse repo và giao dịch tài trợ chứng khoán được tính nếu đang giữ tại ngân hàng, chưa bị tái thế chấp và ngân hàng có quyền dùng theo luật và hợp đồng (basel_lcr, LCR30, Operational requirements, 30.16, d.166).

2. Tài sản đủ chuẩn đã đặt trước, ký gửi hoặc cầm cố tại ngân hàng trung ương hay tổ chức công (PSE) nhưng chưa dùng để vay thì được tính (basel_lcr, LCR30, Operational requirements, 30.16, d.166).

3. Khi nhiều loại tài sản nằm chung một rổ bảo đảm và không gán chứng khoán cụ thể cho giao dịch nào, ngân hàng được giả định tài sản bị ràng buộc theo thứ tự giá trị thanh khoản tăng dần: tài sản không đủ chuẩn HQLA trước, rồi Level 2B, Level 2A, cuối cùng là Level 1 (basel_lcr, LCR30, Operational requirements, 30.16 chú thích 3, d.167).

4. Tài sản đủ chuẩn nằm trong một rổ bảo đảm nhận về được tính nếu bán riêng được. Phần tài sản bảo đảm đã nộp cho đối tác bù trừ trung tâm mà cuối ngày chưa dùng cũng được tính. Tài sản trong rổ dùng để bảo đảm giao dịch phái sinh thì không được coi là sẵn có (basel_lcr, LCR30, Operational requirements, 30.16 FAQ, d.171–177).

5. Tài sản nhận kèm quyền tái thế chấp không được tính, cả tài sản lẫn thanh khoản tạo ra từ nó, nếu chủ sở hữu thụ hưởng có quyền rút lại trong 30 ngày căng thẳng (basel_lcr, LCR30, Operational requirements, 30.24, d.193–194).

6. Tài sản bảo đảm nhận từ giao dịch phái sinh, không bị tách riêng và được phép tái thế chấp, được tính nếu ngân hàng ghi một dòng tiền ra tương ứng trong [[total-expected-cash-outflows|tổng dòng ra dự kiến]] (basel_lcr, LCR30, Operational requirements, 30.25, d.196).

Trường hợp 5 và 6 nối khái niệm này với [[collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties|chuỗi tái thế chấp tài sản bảo đảm]]: cùng một chứng khoán chỉ là thanh khoản của bên giữ được nó khi căng thẳng. Trang [[asset-encumbrance-and-subordination-of-unsecured-creditors]] xét mặt còn lại của ràng buộc tài sản, tức tác động lên chủ nợ không có bảo đảm. Lượng tài sản không bị ràng buộc còn dùng được để vay được báo cáo cho cơ quan giám sát qua [[available-unencumbered-assets-metric|một chỉ tiêu riêng của SRP50]].
