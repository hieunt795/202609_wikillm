---
title: basel-standardised-term-deposit-redemption-rates-scale-by-1-2-or-0-8-and-fall-in-the-overnight-bucket
type: concept
tags: [basel, irrbb, standardised-framework, term-deposits, early-redemption, behavioral-modeling]
sources: [basel_srp31]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
driven_by: [basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups]
analogous: [tt83-retail-term-deposit-early-redemption-rates-scale-by-1-2-or-0-8-and-fall-in-the-overnight-bucket]
contrasts: [basel-standardised-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario]
related: [basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility, retail-term-deposits-beyond-30-days-leave-lcr-outflows-unless-withdrawable-without-penalty]
---

Trong [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]], tỷ lệ rút trước hạn (term deposit redemption ratio, TDRR) của tiền gửi có kỳ hạn dưới mỗi kịch bản sốc bằng tỷ lệ cơ sở nhân hệ số 1,2 hoặc 0,8, chặn trên ở 1, và phần dự kiến rút trước được xếp vào khung qua đêm (basel_srp31, SRP31, 31.124–31.126, d.597–616). Tiền gửi có kỳ hạn khoá lãi suất cố định cho một kỳ hạn và thường được phòng ngừa rủi ro theo kỳ hạn đó, nhưng người gửi có thể rút trước, vì vậy loại tiền gửi này thuộc [[basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups|nhóm không chuẩn hoá được]] (basel_srp31, SRP31, 31.122, d.586) (basel_srp31, SRP31, 31.106, d.515).

Ngân hàng chỉ được coi tiền gửi có kỳ hạn là nợ lãi suất cố định và xếp dòng tiền tới ngày đáo hạn hợp đồng nếu chứng minh với cơ quan giám sát một trong hai điều (basel_srp31, SRP31, 31.122, d.586–589). Điều thứ nhất là người gửi không có quyền pháp lý rút tiền. Điều thứ hai là rút trước bị phạt đủ lớn để ít nhất bù phần lãi mất từ ngày rút tới ngày đáo hạn và chi phí kinh tế của việc phá hợp đồng. Trên thực tế phí phạt thường tính theo công thức đơn giản, như một tỷ lệ của lãi dồn tích, vì vậy chênh lệch giữa phí phạt và chi phí kinh tế thật có thể tạo lãi lỗ (basel_srp31, SRP31, 31.122 chú thích 18, d.591). Không đạt cả hai điều thì người gửi giữ quyền rút và tiền gửi chịu rủi ro rút trước hạn (basel_srp31, SRP31, 31.123, d.595). Nếu tiền gửi như vậy là của khách hàng bán buôn, ngân hàng phải giả định khách hàng luôn rút theo cách bất lợi nhất cho ngân hàng, tức xếp tiền gửi vào [[basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility|quyền chọn lãi suất tự động]].

Ngân hàng xác định, hoặc cơ quan giám sát quy định, tỷ lệ rút trước cơ sở $TDRR_{o,c}^{p}$ cho mỗi danh mục đồng nhất $p$ bằng đồng tiền $c$ (basel_srp31, SRP31, 31.124, d.597). TDRR dưới kịch bản $i$ và dòng tiền rút trước ở khung qua đêm ($k = 1$) là (basel_srp31, SRP31, 31.125–31.126, d.599–616):

$$TDRR_{i,c}^{p} = \min(1, u_i \cdot TDRR_{o,c}^{p})$$

$$CF_{i,c}^{p}(1) = TD_{0,c}^{p} \cdot TDRR_{i,c}^{p}$$

trong đó $TD_{0,c}^{p}$ là số dư tiền gửi có kỳ hạn của danh mục $p$; nguồn viết chỉ số dưới của tỷ lệ cơ sở bằng chữ "o" và của số dư bằng số "0". Hệ số $u_i$ bằng 1,2 ở các kịch bản tăng song song, phẳng và tăng lãi suất ngắn, bằng 0,8 ở các kịch bản giảm song song, dốc và giảm lãi suất ngắn (basel_srp31, SRP31, Table 6, d.603–612). So với hệ số của [[basel-standardised-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario|tỷ lệ trả trước khoản vay]], bốn kịch bản song song và ngắn hạn đảo chiều, còn kịch bản dốc và phẳng giữ cùng hệ số.

TT83 dùng cùng công thức và hệ số ở trang [[tt83-retail-term-deposit-early-redemption-rates-scale-by-1-2-or-0-8-and-fall-in-the-overnight-bucket]]. LCR xét cùng loại tiền gửi theo tiêu chí khác, khả năng rút trong 30 ngày, ở trang [[retail-term-deposits-beyond-30-days-leave-lcr-outflows-unless-withdrawable-without-penalty]].
