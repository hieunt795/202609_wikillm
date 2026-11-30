---
title: basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility
type: concept
tags: [basel, irrbb, standardised-framework, automatic-options, caps-floors, kao]
sources: [basel_srp31]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
driven_by: [basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups]
drives: [basel-standardised-delta-eve-is-the-largest-sum-of-material-currency-losses-across-six-shocks]
related: [interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options, tt83-delta-eve-is-the-largest-sum-of-currency-level-eve-losses-across-six-shock-scenarios]
---

Trong [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]], phụ phí cho quyền chọn lãi suất tự động $KAO_{i,c}$ là thay đổi giá trị của các quyền chọn ngân hàng đã bán, dưới mỗi kịch bản sốc và với biến động hàm ý tăng tương đối 25%, trừ đi thay đổi giá trị của các quyền chọn đã mua được tính vào (basel_srp31, SRP31, 31.127, d.618–630). Phụ phí áp cho quyền chọn tự động tường minh lẫn quyền chọn gắn trong sản phẩm, tức các vị thế thuộc [[basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups|nhóm khó chuẩn hoá]] và thuộc nhánh tự động của [[interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options|rủi ro quyền chọn lãi suất]]. Quyền chọn tự động quan trọng nhất trên sổ ngân hàng là trần và sàn, thường gắn trong sản phẩm ngân hàng; quyền chọn hoán đổi (swaption), như quyền trả trước trong sản phẩm không phải bán lẻ, cũng có thể tính vào, vì đối tác tài chính chuyên nghiệp gần như chắc chắn thực hiện quyền khi có lợi (basel_srp31, SRP31, 31.127 chú thích 19, d.632). Quyền chọn hành vi của khách hàng bán buôn làm đổi dòng tiền cũng được coi là quyền chọn tự động gắn trong sản phẩm.

Với mỗi quyền chọn đã bán $o$ bằng đồng tiền $c$, thay đổi giá trị $\Delta FVAO_{i,c}^{o}$ bằng giá trị của quyền chọn đối với người nắm giữ dưới đường lợi suất của kịch bản $i$ cộng biến động hàm ý tăng 25%, trừ giá trị đối với người nắm giữ theo đường lợi suất ở ngày định giá (basel_srp31, SRP31, 31.127, d.622–626). Phương pháp ước tính giá trị phải được cơ quan giám sát duyệt (basel_srp31, SRP31, 31.127 chú thích 20, d.634). Với mỗi quyền chọn đã mua $q$, ngân hàng tính $\Delta FVAO_{i,c}^{q}$ tương tự (basel_srp31, SRP31, 31.127, d.627). Với $n_c$ quyền chọn đã bán và $m_c$ quyền chọn đã mua (basel_srp31, SRP31, 31.127, d.628–630):

$$KAO_{i,c} = \sum_{o=1}^{n_c} \Delta FVAO_{i,c}^{o} - \sum_{q=1}^{m_c} \Delta FVAO_{i,c}^{q}$$

Ngân hàng chọn tính mọi quyền chọn đã mua, hoặc chỉ những quyền chọn đã mua dùng để phòng ngừa quyền chọn đã bán (basel_srp31, SRP31, 31.127, d.618). Nếu chọn cách thứ hai, ngân hàng cộng vào $KAO_{i,c}$ mọi thay đổi giá trị thị trường của các quyền chọn đã mua còn lại đã phản ánh trong vốn của tỷ lệ vốn tương ứng, như CET1, vốn cấp 1 bổ sung hay tổng vốn (basel_srp31, SRP31, 31.128, d.636). $KAO_{i,c}$ được cộng vào ΔEVE của đồng tiền $c$ ở [[basel-standardised-delta-eve-is-the-largest-sum-of-material-currency-losses-across-six-shocks|bước tổng hợp]]. TT83 có cùng ký hiệu $KAO_{i,c}$ nhưng để ngân hàng tự đo, không cho công thức, theo trang [[tt83-delta-eve-is-the-largest-sum-of-currency-level-eve-losses-across-six-shock-scenarios]].
