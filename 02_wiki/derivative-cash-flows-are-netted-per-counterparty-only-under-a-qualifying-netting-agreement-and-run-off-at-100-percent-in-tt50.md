---
title: derivative-cash-flows-are-netted-per-counterparty-only-under-a-qualifying-netting-agreement-and-run-off-at-100-percent-in-tt50
type: concept
tags: [vietnam, tt50, lcr, derivatives, netting, cash-outflows]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
part_of: [total-expected-cash-outflows]
contrasts: [collateral-valuation-changes-add-a-20-percent-outflow-on-non-level-1-margin-collateral-in-tt50]
analogous: [net-derivative-inflows-run-in-at-100-percent-after-deducting-collateral-outflows-in-tt50, tt50-nsfr-measures-derivative-liabilities-and-assets-at-replacement-cost-and-nets-variation-margin, net-derivative-cash-outflows-receive-a-100-percent-factor-in-the-lcr]
related: [derivative-options-are-assumed-exercised-when-in-the-money-and-deliverable-assets-at-lowest-liquidity-value-in-tt50, level-1-assets, level-2a-assets, level-2b-assets, collateral-position-management, tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]
---

Dòng tiền ra ròng từ hợp đồng phái sinh trong LCR của TT50 áp hệ số rút tiền 100% (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.2, d.1663). Biểu mẫu ghi dòng này ở mục 6 với cùng hệ số (tt50_2026_sbv, Phụ lục I, Phần B, mục VII, d.1850). Điều quyết định giá trị đưa vào là cách bù trừ.

Ngân hàng tính dòng vào và dòng ra theo thỏa thuận phù hợp với pháp luật. Các dòng chỉ được bù trừ trên cơ sở ròng theo từng đối tác khi có thỏa thuận bù trừ hai bên đủ điều kiện (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.1a, d.1651–1653). Nhu cầu thanh khoản phát sinh từ việc tăng yêu cầu tài sản bảo đảm do giá thị trường biến động hoặc giá trị tài sản bảo đảm đã ký quỹ giảm không đưa vào phép tính này, vì có điều khoản riêng (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.1a(ii), d.1655), xem [[collateral-valuation-changes-add-a-20-percent-outflow-on-non-level-1-margin-collateral-in-tt50]].

Có hai trường hợp đặc biệt (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.1b–c, d.1657–1659):

- khi tính LCR quy VNĐ, với một giao dịch phái sinh ngoại hối của một khách hàng mà hai bên thanh toán cho nhau toàn bộ nghĩa vụ trong cùng một ngày, ngân hàng được bù trừ ngay cả khi không có thỏa thuận bù trừ hai bên đủ điều kiện;
- khi khoản thanh toán của giao dịch được thế chấp bằng HQLA đủ tiêu chuẩn và ngân hàng có quyền thế chấp lại tài sản đó để huy động tiền mặt, dòng ra là phần còn lại sau khi trừ tiền mặt nhận về, hoặc trừ giá trị HQLA đã nhân hệ số thanh khoản.

Giao dịch phái sinh không thuộc các trường hợp trên tính dòng ra theo từng giao dịch (tt50_2026_sbv, Phụ lục I, Phần B, mục IV khoản 1.1d, d.1661). Các giả định về quyền chọn và tài sản giao nhận nằm ở [[derivative-options-are-assumed-exercised-when-in-the-money-and-deliverable-assets-at-lowest-liquidity-value-in-tt50]]. Phần HQLA dùng làm tài sản bảo đảm theo cấp nằm ở [[level-1-assets]], [[level-2a-assets]] và [[level-2b-assets]], còn yêu cầu quản lý trạng thái tài sản bảo đảm khi dùng phái sinh nằm ở [[collateral-position-management]]. Dòng này cộng vào [[total-expected-cash-outflows|tổng dòng ra dự kiến]].

Quy tắc tương ứng của chuẩn Basel ở trang [[net-derivative-cash-outflows-receive-a-100-percent-factor-in-the-lcr]] có cùng hệ số 100% và cùng điều kiện bù trừ theo đối tác (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.49, d.1046). Ngoại lệ ngoại hối của Basel rộng hơn: nó áp cho mọi phái sinh ngoại hối có trao đổi đủ gốc cùng lúc hoặc trong cùng ngày (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.49, d.1046), trong khi TT50 giới hạn ở phép tính LCR quy VNĐ và giao dịch của từng khách hàng. Với thanh toán được bảo đảm bằng HQLA, Basel đòi ngân hàng có quyền pháp lý và năng lực vận hành để dùng lại tài sản trong giao dịch huy động tiền mới ngay khi nhận (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.50, d.1060). TT50 chỉ đòi quyền thế chấp lại để huy động tiền mặt và trừ HQLA theo giá trị đã nhân hệ số thanh khoản. Các khác biệt về phái sinh và tài sản bảo đảm giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-derivative-and-collateral-outflows-but-omits-the-substitution-rule-and-narrows-the-netting-exceptions]].

Phía dòng vào cũng dùng hệ số 100% cho dòng ròng, sau khi trừ nghĩa vụ bảo đảm bổ sung bằng HQLA, xem [[net-derivative-inflows-run-in-at-100-percent-after-deducting-collateral-outflows-in-tt50]].

Phía NSFR cũng tính phái sinh ròng khi có thỏa thuận bù trừ hai bên đủ điều kiện, xem [[tt50-nsfr-measures-derivative-liabilities-and-assets-at-replacement-cost-and-nets-variation-margin]].
