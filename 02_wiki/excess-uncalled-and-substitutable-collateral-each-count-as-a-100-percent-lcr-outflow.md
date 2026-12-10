---
title: excess-uncalled-and-substitutable-collateral-each-count-as-a-100-percent-lcr-outflow
type: concept
tags: [lcr, basel-iii, liquidity-regulation, cash-outflows, collateral]
sources: [basel_lcr]
status: draft
last_updated: 2026-12-09
reviewed: 2026-10-13
reviewed_by: model
part_of: [total-expected-cash-outflows]
analogous: [delivery-obligations-assume-the-cheapest-to-deliver-asset-on-both-inflow-and-outflow-sides, excess-non-segregated-collateral-and-uncalled-contractual-margin-add-100-percent-to-tt50-lcr-outflows]
related: [high-quality-liquid-assets-hqla, hqla-operational-requirements, haircut, downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade, non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on, unencumbered-assets]
---

Ba tình huống về tài sản bảo đảm mỗi tình huống tạo một dòng ra 100% trong khối yêu cầu bổ sung của [[total-expected-cash-outflows|tổng dòng ra dự kiến]]. Tình huống thứ nhất là tài sản bảo đảm thừa: 100% tài sản bảo đảm không tách biệt mà đối tác có quyền theo hợp đồng đòi lại bất cứ lúc nào, vì nó vượt yêu cầu tài sản bảo đảm hiện tại của đối tác (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.53, d.1102). Quy tắc áp khi tài sản đó [[unencumbered-assets|chưa bị ràng buộc]] và đang nằm trong kho [[high-quality-liquid-assets-hqla|HQLA]], hoặc khi việc đối tác đòi lại sẽ buộc ngân hàng tìm thêm nguồn (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.53, d.1102).

Tình huống thứ hai là tài sản bảo đảm đến hạn mà chưa bị gọi: 100% tài sản phải nộp theo hợp đồng nhưng đối tác chưa yêu cầu nộp (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.54, d.1110).

Tình huống thứ ba là quyền thay thế: khi hợp đồng cho phép đối tác thay tài sản bảo đảm bằng tài sản không phải HQLA mà không cần ngân hàng đồng ý, dòng ra là 100% số HQLA không tách biệt có thể bị thay (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55, d.1116). Nếu HQLA bị thay bằng HQLA khác có giá trị thanh khoản thấp hơn, dòng ra đo bằng chênh lệch giữa [[haircut]] LCR của tài sản đang giữ và của tài sản thay thế; nếu tài sản thay thế có thể thuộc nhiều mức giá trị thanh khoản, dòng ra đo theo loại thấp nhất (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55, d.1116), cùng logic với trang [[delivery-obligations-assume-the-cheapest-to-deliver-asset-on-both-inflow-and-outflow-sides]]. HQLA đang giữ, chưa bị ràng buộc nhưng đã bị loại khỏi kho vì các [[hqla-operational-requirements|yêu cầu vận hành]], được loại khỏi dòng ra này (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55, d.1116).

Ba câu hỏi thường gặp bổ sung cho quy tắc thay thế. Hệ số 100% tính trên giá thị trường của tài sản nhận về sau khi áp haircut LCR tương ứng, nên dòng ra không vượt giá trị thanh khoản của tài sản đó (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55 FAQ3, d.1128–1130). Rủi ro thay thế tài sản bảo đảm ở giao dịch cho vay có bảo đảm còn kỳ hạn trên 30 ngày được coi là dòng ra tiềm tàng theo quy tắc này; chiều ngược lại, quyền của ngân hàng được thay HQLA bằng tài sản kém hơn, là dòng vào tiềm tàng và không được tính (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55 FAQ1, d.1120–1122). Câu hỏi thường gặp về phạm vi được lặp lại dưới cả ba đoạn 40.53, 40.54 và 40.55: các quy định này áp chung cho phái sinh OTC và trên sàn, có bù trừ tập trung hay không, còn tài sản Level 1 trong tài khoản tách biệt do đối tác bù trừ trung tâm giữ đứng tên ngân hàng được xử lý theo yêu cầu 20% ở đoạn 40.52 (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.53 FAQ1, d.1106–1108; basel_lcr, LCR40, Cash outflows – Additional requirements, 40.54 FAQ1, d.1112–1114; basel_lcr, LCR40, Cash outflows – Additional requirements, 40.55 FAQ2, d.1124–1126). Hai quy tắc khác về tài sản bảo đảm trong cùng khối là điều khoản hạ xếp hạng, ở trang [[downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade]], và yêu cầu cộng 20% cho tài sản đã nộp không phải Level 1, ở trang [[non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on]].

Quy định tương ứng của TT50 nằm ở trang [[excess-non-segregated-collateral-and-uncalled-contractual-margin-add-100-percent-to-tt50-lcr-outflows]].
