---
title: basel-standardised-nmd-treatment-caps-core-deposits-at-90-70-and-50-percent-with-average-maturity-caps
type: concept
tags: [basel, irrbb, standardised-framework, non-maturity-deposits, core-deposits]
sources: [basel_srp31, basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
contrasts: [nmd-models-need-empirical-depositor-segmentation-beyond-standardised-caps]
driven_by: [basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups]
analogous: [tt83-core-non-maturity-deposits-are-capped-at-90-70-and-50-percent-of-each-segment]
related: [non-maturity-products-decouple-liquidity-profiles-from-interest-rate-profiles, irrbb-behavioural-optionality-in-four-retail-products-drives-key-modelling-assumptions, embedded-behavioral-options-alter-banking-book-cash-flows-subject-to-eba-five-year-cap]
---

Trong [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]], phần tiền gửi không kỳ hạn (NMD) được coi là lõi bị chặn ở 90%, 70% và 50% của ba nhóm tiền gửi, với kỳ hạn bình quân tối đa lần lượt 5 năm, 4,5 năm và 4 năm (basel_srp31, SRP31, Table 4, d.533–539). Ngân hàng làm ba việc: chia NMD theo tính chất tiền gửi và người gửi, xác định phần lõi và không lõi của mỗi nhóm trong giới hạn Table 4, rồi xếp dòng tiền của mỗi nhóm trong giới hạn kỳ hạn bình quân (basel_srp31, SRP31, 31.107, d.517). NMD thuộc [[basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups|nhóm không chuẩn hoá được]].

NMD chia thành bán lẻ và bán buôn (basel_srp31, SRP31, 31.108, d.519). Tiền gửi bán lẻ là tiền gửi của cá nhân; tiền gửi của khách hàng doanh nghiệp nhỏ được quản lý như bán lẻ cũng tính là bán lẻ nếu tổng nợ huy động từ một khách hàng đó dưới 1 triệu EUR. Tiền gửi bán lẻ nằm ở tài khoản giao dịch khi tài khoản có giao dịch đều đặn (như nhận lương định kỳ) hoặc không hưởng lãi; tiền gửi bán lẻ còn lại thuộc tài khoản phi giao dịch. Tiền gửi của pháp nhân, hộ kinh doanh cá thể hay công ty hợp danh là bán buôn. Cơ quan giám sát có thể duyệt một nhóm riêng cho tiền gửi không trả lãi (basel_srp31, SRP31, 31.108 chú thích 13, d.521).

Trong mỗi nhóm, ngân hàng dùng biến động số dư quan sát được trong 10 năm qua để tách phần ổn định, tức phần có khả năng cao không bị rút, khỏi phần không ổn định (basel_srp31, SRP31, 31.109, d.523). Tiền gửi lõi là phần của NMD ổn định khó bị định giá lại kể cả khi lãi suất thay đổi lớn; phần còn lại là NMD không lõi. Kết quả hai bước được cộng lại theo nhóm và chịu trần của Table 4 (basel_srp31, SRP31, 31.110, d.527):

| Nhóm | Trần tỷ trọng tiền gửi lõi | Trần kỳ hạn bình quân tiền gửi lõi |
|---|---|---|
| Bán lẻ, giao dịch | 90% | 5 năm |
| Bán lẻ, phi giao dịch | 70% | 4,5 năm |
| Bán buôn | 50% | 4 năm |

NMD không lõi được coi là tiền gửi qua đêm và xếp vào khung ngắn nhất (basel_srp31, SRP31, 31.111, d.529). Với tiền gửi lõi, ngân hàng tự xác định cách xếp dòng tiền của từng nhóm, miễn kỳ hạn bình quân không vượt trần (basel_srp31, SRP31, 31.112, d.531). Trang [[non-maturity-products-decouple-liquidity-profiles-from-interest-rate-profiles]] giải thích vì sao kỳ định giá lại của NMD khác kỳ hạn hợp đồng. Các chiều ảnh hưởng hành vi NMD mà mô hình nội bộ phải xét nằm ở trang [[irrbb-behavioural-optionality-in-four-retail-products-drives-key-modelling-assumptions]].

TT83 dùng cùng ba tỷ lệ và ba kỳ hạn trần ở trang [[tt83-core-non-maturity-deposits-are-capped-at-90-70-and-50-percent-of-each-segment]]; TT83 gọi nhóm bán buôn là tiền gửi của tổ chức và không nêu ngưỡng 1 triệu EUR cho doanh nghiệp nhỏ hay số năm dữ liệu. EBA chặn kỳ định giá lại bình quân của NMD ở 5 năm, theo trang [[embedded-behavioral-options-alter-banking-book-cash-flows-subject-to-eba-five-year-cap]].

Bản tham vấn Pillar 2 bổ sung của BCBS năm 2026 đề xuất rằng ngân hàng không chỉ dựa vào các trần này khi mô hình hoá NMD, vì trong một số điều kiện thị trường và hồ sơ rủi ro riêng, trần có thể chưa đủ thận trọng (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.49, d.1210). Yêu cầu đi kèm là [[nmd-models-need-empirical-depositor-segmentation-beyond-standardised-caps|phân khúc người gửi theo bằng chứng thực nghiệm]], rộng hơn ba nhóm của Table 4. Đề xuất chưa có hiệu lực.
