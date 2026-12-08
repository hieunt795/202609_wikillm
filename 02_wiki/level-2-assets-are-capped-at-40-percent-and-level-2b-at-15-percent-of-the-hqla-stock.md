---
title: level-2-assets-are-capped-at-40-percent-and-level-2b-at-15-percent-of-the-hqla-stock
type: concept
tags: [lcr, basel-iii, liquidity-regulation, hqla]
sources: [basel_lcr, tt50_2026_sbv]
status: draft
last_updated: 2026-12-08
reviewed: 2026-11-14
reviewed_by: model
contrasts: [option-3-additional-level-2a-assets-beyond-the-40-percent-cap-take-a-minimum-20-percent-haircut]
governs: [high-quality-liquid-assets-hqla, level-2b-assets, level-2a-assets]
driven_by: [level-1-assets, adjusted-hqla-amounts-unwind-secured-transactions-maturing-within-30-days]
related: [liquidity-regulation-and-central-bank-operations-arbitrage, tt50-nsfr-uses-the-lcr-definitions-and-the-capital-regime-the-bank-already-applies]
has_part: [an-unused-facility-secured-by-level-1-assets-at-the-sbv-counts-as-level-1-hqla, foreign-bank-branches-may-count-parent-bank-committed-lines-as-hqla-up-to-50-and-40-percent-caps]
---

Kho [[high-quality-liquid-assets-hqla|HQLA]] nhận [[level-1-assets|Level 1]] không giới hạn, nhưng Level 2 chỉ được chiếm tối đa 40% kho và riêng [[level-2b-assets|Level 2B]] tối đa 15% kho, trong đó trần 15% nằm bên trong trần 40% (basel_lcr, LCR30, Definition of HQLA, 30.31, d.259) (basel_lcr, LCR30, Definition of HQLA, 30.33, d.263).

Tài sản được xếp cấp theo những gì ngân hàng đang giữ vào ngày đầu của giai đoạn căng thẳng, không phụ thuộc kỳ hạn còn lại (basel_lcr, LCR30, Definition of HQLA, 30.31, d.259). Hai trần được tính sau khi áp haircut và sau khi dùng [[adjusted-hqla-amounts-unwind-secured-transactions-maturing-within-30-days|số điều chỉnh của từng cấp]], tức số đã tháo ngược các giao dịch có bảo đảm đáo hạn trong 30 ngày (basel_lcr, LCR30, Definition of HQLA, 30.34, d.265). Riêng trần 15% phải tính cả phần HQLA nằm trong các giao dịch tài trợ có bảo đảm, cho vay có bảo đảm và hoán đổi tài sản bảo đảm đáo hạn trong 30 ngày (basel_lcr, LCR30, Definition of HQLA, 30.36, d.273). Cơ quan giám sát có thể đặt thêm yêu cầu xét riêng quy mô Level 2 và Level 2B theo số chưa điều chỉnh khi tính hai trần (basel_lcr, LCR30, Definition of HQLA, 30.35 chú thích 7, d.271).

Chuẩn mực quy đổi hai trần thành tỷ lệ so với các cấp khác. Level 2 điều chỉnh tối đa bằng hai phần ba Level 1 điều chỉnh, vì 40/60 = 2/3 (basel_lcr, LCR30, Definition of HQLA, 30.35, d.269). Level 2B điều chỉnh tối đa bằng 15/85 lần tổng Level 1 và [[level-2a-assets|Level 2A]] điều chỉnh. Khi trần 40% đã ràng buộc, mức tối đa của Level 2B là một phần tư Level 1 điều chỉnh (basel_lcr, LCR30, Definition of HQLA, 30.36, d.273).

Ký hiệu $L_1$, $L_{2A}$, $L_{2B}$ là giá trị sau haircut và $\hat{L}_1$, $\hat{L}_{2A}$, $\hat{L}_{2B}$ là số điều chỉnh. Hai khoản điều chỉnh trần là (basel_lcr, LCR30, Definition of HQLA, 30.39, d.281–287):

$$A_{15} = \max\left(\hat{L}_{2B} - \frac{15}{85}\left(\hat{L}_1 + \hat{L}_{2A}\right),\ \hat{L}_{2B} - \frac{15}{60}\hat{L}_1,\ 0\right)$$

$$A_{40} = \max\left(\hat{L}_{2A} + \hat{L}_{2B} - A_{15} - \frac{2}{3}\hat{L}_1,\ 0\right)$$

$$\text{Kho HQLA} = L_1 + L_{2A} + L_{2B} - A_{15} - A_{40}$$

Công thức kho HQLA lấy từ đoạn 30.38 (basel_lcr, LCR30, Definition of HQLA, 30.38, d.277–279). Hai khoản $A_{15}$ và $A_{40}$ lấy từ đoạn 30.39 và khớp với lời văn của 30.35 và 30.36: số hạng $\frac{15}{60}\hat{L}_1$ trong $A_{15}$ chính là mức một phần tư Level 1 khi trần 40% ràng buộc (basel_lcr, LCR30, Definition of HQLA, 30.39, d.281–287).

Trần 40% được tính sau khi đã cắt Level 2B theo trần 15%, vì vậy $A_{15}$ xuất hiện trong $A_{40}$ (basel_lcr, LCR30, Definition of HQLA, 30.35, d.269). Minh hoạ bằng số tự đặt, không lấy từ nguồn và bỏ qua giao dịch cần tháo ngược: với $L_1 = 60$, $L_{2A} = 50$, $L_{2B} = 0$ thì $A_{40} = 50 - 40 = 10$ và kho HQLA là 100, trong đó Level 2 chiếm đúng 40%.

Hai trần này buộc ngân hàng giữ ít nhất 60% kho bằng Level 1. Ngoại lệ là đồng tiền thiếu Level 1: theo [[option-3-additional-level-2a-assets-beyond-the-40-percent-cap-take-a-minimum-20-percent-haircut|Option 3 của các phương án thanh khoản thay thế]], cơ quan giám sát có thể cho tính phần Level 2A vượt trần 40%, với haircut tối thiểu 20% (basel_lcr, LCR31, Option 3 – Additional use of Level 2 assets with a higher haircut, 31.17, d.534). Trang [[liquidity-regulation-and-central-bank-operations-arbitrage]] ghi lại cách ngân hàng tạo thêm Level 1 bằng tiền gửi tại ngân hàng trung ương.

TT50 ghi công thức này đầy đủ trong Phụ lục I. Giá trị HQLA đủ điều kiện bằng Level 1 cộng Level 2A cộng Level 2B cộng hạn mức, trừ KĐC15% và KĐC40%, trong đó KĐC là ký hiệu của số điều chỉnh của TT50 (tt50_2026_sbv, Phụ lục I, Phần A, mục I khoản 1, d.1141). Với $\hat{L}$ là số điều chỉnh, hai khoản trừ là:

$$KDC_{15\%} = \max\left(\hat{L}_{2B} - \frac{15}{85}\left(\hat{L}_1 + \hat{L}_{2A}\right),\ \hat{L}_{2B} - \frac{15}{60}\hat{L}_1,\ 0\right)$$

$$KDC_{40\%} = \max\left(\hat{L}_{2A} + \hat{L}_{2B} - KDC_{15\%} - \frac{2}{3}\hat{L}_1,\ 0\right)$$

(tt50_2026_sbv, Phụ lục I, Phần A, mục I khoản 2–3, d.1143–1145). Hai khoản trừ có cùng cấu trúc với $A_{15}$ và $A_{40}$ của Basel; khác biệt của TT50 nằm ở phần hạn mức cộng vào kho. Hạn mức trong công thức gồm [[an-unused-facility-secured-by-level-1-assets-at-the-sbv-counts-as-level-1-hqla|hạn mức tại Ngân hàng Nhà nước]] và [[foreign-bank-branches-may-count-parent-bank-committed-lines-as-hqla-up-to-50-and-40-percent-caps|hạn mức cam kết của ngân hàng mẹ]] (tt50_2026_sbv, Phụ lục I, Phần A, mục I khoản 4–5, d.1185–1187).

Số dư đầu vào của biểu mẫu tính xác định theo giá thị trường hoặc theo mô hình dùng dữ liệu thị trường. Với giấy tờ có giá giao dịch với Ngân hàng Nhà nước, số dư là giá trị giao dịch thấp nhất theo quy định của Ngân hàng Nhà nước (tt50_2026_sbv, Phụ lục I, Phần A, mục V, d.1390). Khoản 6 mục I dẫn nguyên tắc ở điểm b khoản 5 Điều 22 khi tính LCR (tt50_2026_sbv, Phụ lục I, Phần A, mục I khoản 6, d.1213). Điểm b khoản 5 Điều 22 yêu cầu dùng cấu phần vốn, loại khoản phải đòi bất động sản, hệ số rủi ro và xếp hạng tín nhiệm độc lập theo chế độ tỷ lệ an toàn vốn ngân hàng đang áp dụng, tức Thông tư 41/2016 hoặc phương pháp tiêu chuẩn của Thông tư 14/2025 (tt50_2026_sbv, Điều 22 khoản 5b, d.755–759); hai thông tư đó chưa có trong wiki, cần ingest thêm, xem [[tt50-nsfr-uses-the-lcr-definitions-and-the-capital-regime-the-bank-already-applies]].
