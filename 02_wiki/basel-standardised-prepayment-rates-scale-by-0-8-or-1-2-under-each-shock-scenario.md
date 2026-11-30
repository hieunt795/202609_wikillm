---
title: basel-standardised-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario
type: concept
tags: [basel, irrbb, standardised-framework, prepayment, behavioral-modeling]
sources: [basel_srp31]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
driven_by: [basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups, basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]
analogous: [tt83-retail-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario]
contrasts: [basel-standardised-term-deposit-redemption-rates-scale-by-1-2-or-0-8-and-fall-in-the-overnight-bucket]
related: [mortgage-prepayments-combine-demographic-attrition-economic-refinancing-and-burn-out-effects]
---

Trong [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]], tỷ lệ trả trước có điều kiện (conditional prepayment rate, CPR) của khoản vay lãi suất cố định dưới mỗi kịch bản sốc bằng CPR cơ sở nhân hệ số 0,8 hoặc 1,2, chặn trên ở 1 (basel_srp31, SRP31, 31.119, d.559–572). Khoản vay có rủi ro trả trước thuộc [[basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups|nhóm không chuẩn hoá được]], cùng tiền gửi có kỳ hạn có rủi ro rút trước hạn; ở cả hai, khách hàng bán lẻ có quyền làm đổi thời điểm dòng tiền của ngân hàng, và việc dùng quyền chịu tác động của lãi suất (basel_srp31, SRP31, 31.114, d.545).

Khung ước tính quyền chọn này theo hai bước (basel_srp31, SRP31, 31.115–31.116, d.547–553). Bước đầu ước tính mức trả trước và rút trước hạn cơ sở theo cấu trúc kỳ hạn lãi suất hiện hành; tham số cơ sở do ngân hàng xác định và cơ quan giám sát duyệt, hoặc do cơ quan giám sát quy định (basel_srp31, SRP31, 31.115 chú thích 15, d.551). Bước sau nhân tham số cơ sở với hệ số theo kịch bản. Khoản trả trước mà người vay không phải chịu chi phí kinh tế gọi là trả trước không bù đắp (uncompensated); sản phẩm vay không bao giờ thu phí trả trước, hoặc chỉ thu khi vượt một ngưỡng, phải dùng khung này để xếp dòng tiền (basel_srp31, SRP31, 31.117, d.555).

Với mỗi danh mục $p$ gồm các khoản vay đồng nhất bằng đồng tiền $c$, ngân hàng xác định hoặc cơ quan giám sát quy định CPR cơ sở $CPR_{0,c}^{p}$ (basel_srp31, SRP31, 31.118, d.557). CPR cơ sở có thể thay đổi theo vòng đời khoản vay, tức theo từng khung $k$ (basel_srp31, SRP31, 31.119 chú thích 16, d.576). CPR dưới kịch bản $i$ là:

$$CPR_{i,c}^{p} = \min(1, \gamma_i \times CPR_{0,c}^{p})$$

Hệ số $\gamma_i$ theo [[basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes|sáu kịch bản sốc chuẩn]] bằng 0,8 ở các kịch bản tăng song song, dốc và tăng lãi suất ngắn, và bằng 1,2 ở các kịch bản giảm song song, phẳng và giảm lãi suất ngắn (basel_srp31, SRP31, Table 5, d.563–572). Hệ số phản ánh kỳ vọng rằng người vay trả trước nhiều hơn khi lãi suất giảm và ít hơn khi lãi suất tăng (basel_srp31, SRP31, 31.120, d.578); trang [[mortgage-prepayments-combine-demographic-attrition-economic-refinancing-and-burn-out-effects]] tách động cơ tái cấp vốn đứng sau kỳ vọng đó.

Dòng tiền của danh mục ở khung $k$ bằng khoản trả lãi và gốc theo lịch $CF_{i,c}^{s}(k)$ cộng phần trả trước tính trên dư nợ gốc còn lại ở khung trước $N_{i,c}^{p}(k-1)$; $i = 0$ là trường hợp cơ sở, $i = 1$ tới 6 là sáu kịch bản (basel_srp31, SRP31, 31.121, d.580–582):

$$CF_{i,c}^{p}(k) = CF_{i,c}^{s}(k) + CPR_{i,c}^{p} \cdot N_{i,c}^{p}(k-1)$$

Công thức giả định không có hạn mức trả trước hằng năm; nếu ngân hàng có hạn mức cho khoản trả trước không bù đắp thì áp hạn mức đó (basel_srp31, SRP31, 31.121 chú thích 17, d.584). TT83 dùng cùng công thức và hệ số ở trang [[tt83-retail-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario]]. Hệ số của [[basel-standardised-term-deposit-redemption-rates-scale-by-1-2-or-0-8-and-fall-in-the-overnight-bucket|tỷ lệ rút trước hạn tiền gửi]] đảo chiều ở bốn kịch bản song song và ngắn hạn.
