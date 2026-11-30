---
title: basel-standardised-delta-eve-is-the-largest-sum-of-material-currency-losses-across-six-shocks
type: concept
tags: [basel, irrbb, standardised-framework, delta-eve, discounting, currency-aggregation]
sources: [basel_srp31]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
driven_by: [basel-standardised-framework-slots-notional-repricing-cash-flows-into-19-time-buckets-or-their-midpoints, basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility, basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]
related: [economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows, basel-outlier-test-compares-maximum-delta-eve-under-six-shocks-with-15-percent-of-tier-1-capital]
analogous: [tt83-delta-eve-is-the-largest-sum-of-currency-level-eve-losses-across-six-shock-scenarios, tt83-irrbb-is-measured-quarterly-by-an-independent-unit-and-per-currency-above-a-5-percent-share]
---

Bước cuối của [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]] lấy, trong [[basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes|sáu kịch bản sốc chuẩn]], tổng mức giảm [[economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows|giá trị kinh tế của vốn chủ sở hữu]] lớn nhất trên các đồng tiền bị lỗ (basel_srp31, SRP31, 31.129, d.659–661). ΔEVE chỉ tính cho đồng tiền có phơi nhiễm trọng yếu, tức chiếm trên 5% tài sản hoặc nợ trên sổ ngân hàng (basel_srp31, SRP31, 31.129, d.638).

Dưới mỗi kịch bản $i$, ngân hàng [[basel-standardised-framework-slots-notional-repricing-cash-flows-into-19-time-buckets-or-their-midpoints|xếp dòng tiền vào khung kỳ hạn]] và bù trừ dòng dương với dòng âm trong cùng khung thành một vị thế ròng $CF_{i,c}(k)$ (basel_srp31, SRP31, 31.129, d.642). Dòng tiền có thể khác nhau giữa các kịch bản, tuỳ cách xử lý tiền gửi không kỳ hạn, trả trước và quyền chọn hành vi (basel_srp31, SRP31, 31.129 chú thích 22, d.667). Vị thế ròng được chiết khấu bằng hệ số lãi kép liên tục theo lãi suất của kịch bản tại điểm giữa $t_k$ (basel_srp31, SRP31, 31.129, d.643–645). Lãi suất chiết khấu là lãi suất phi rủi ro, đại diện cho lãi suất zero-coupon phi rủi ro như đường lãi suất hoán đổi có bảo đảm; ngân hàng chỉ được dùng lãi suất phi rủi ro cộng biên thương mại nếu dòng tiền đã gồm biên thương mại (basel_srp31, SRP31, 31.129 chú thích 23, d.669):

$$DF_{i,c}(t_k) = \exp(-R_{i,c}(t_k) \cdot t_k)$$

$$EVE_{i,c}^{nao} = \sum_{k=1}^{K} CF_{i,c}(k) \cdot DF_{i,c}(t_k)$$

Chỉ số $nao$ nghĩa là chưa gồm vị thế quyền chọn tự động; khi xếp vào điểm giữa thì thay $CF_{i,c}(k)$ bằng $CF_{i,c}(t_k)$ (basel_srp31, SRP31, 31.129, d.647–651). ΔEVE của đồng tiền $c$ dưới kịch bản $i$ là EVE theo cấu trúc kỳ hạn hiện hành trừ EVE theo kịch bản, cộng [[basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility|phụ phí quyền chọn tự động]] $KAO_{i,c}$ (basel_srp31, SRP31, 31.129, d.653–657):

$$\Delta EVE_{i,c} = \sum_{k=1}^{K} CF_{0,c}(k) \cdot DF_{0,c}(t_k) - \sum_{k=1}^{K} CF_{i,c}(k) \cdot DF_{i,c}(t_k) + KAO_{i,c}$$

$\Delta EVE_{i,c} > 0$ là lỗ. Mỗi kịch bản chỉ cộng các đồng tiền có lỗ, đồng tiền có lãi giá trị không bù cho đồng tiền lỗ, và số đo là mức lớn nhất qua sáu kịch bản (basel_srp31, SRP31, 31.129, d.659–661):

$$\text{Standardised EVE risk measure} = \max_{i \in \{1,2,\ldots,6\}} \left\{ \max\left(0; \sum_{c: \Delta EVE_{i,c} > 0} \Delta EVE_{i,c} \right) \right\}$$

Cơ quan giám sát quốc gia được quy định cách cộng gộp đồng tiền khác nếu chứng minh được cách đó vẫn khớp khẩu vị IRRBB của nước mình (basel_srp31, SRP31, 31.129 chú thích 24, d.671). ΔEVE này là số đo mà [[basel-outlier-test-compares-maximum-delta-eve-under-six-shocks-with-15-percent-of-tier-1-capital|phép thử ngoại lệ]] có thể so với 15% vốn cấp 1. TT83 dùng cùng công thức ở trang [[tt83-delta-eve-is-the-largest-sum-of-currency-level-eve-losses-across-six-shock-scenarios]], và cùng ngưỡng đồng tiền 5% ở trang [[tt83-irrbb-is-measured-quarterly-by-an-independent-unit-and-per-currency-above-a-5-percent-share]].
