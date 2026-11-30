---
title: credit-spread-risk-in-the-banking-book-csrbb
type: concept
tags: [csrbb, irrbb, credit-spread, banking-regulation, alm]
sources: [tata_bank_alm, basel_srp31, basel_irrbb_cd2026]
status: stable
last_updated: 2026-11-30
reviewed: 2026-10-12
reviewed_by: model
driven_by: [credit-spread]
governed_by: [interest-rates-decompose-into-five-components-split-between-irrbb-and-csrbb]
governed_by: [basel-irrbb-principles]
contrasts: [interest-rate-risk-in-the-banking-book-irrbb, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital]
---

Rủi ro chênh lệch tín dụng trên Sổ ngân hàng (Credit Spread Risk arising from the Banking Book — CSRBB), còn được gọi là rủi ro chênh lệch tín dụng từ các hoạt động phi kinh doanh, đo tác động thêm của thay đổi chênh lệch tín dụng, ngoài phần [[interest-rate-risk-in-the-banking-book-irrbb]] đã đo (tata_bank_alm, Ch.1, Types of Interest Rate Risk, d.628; tata_bank_alm, Ch.1, Credit Spread Risk, d.697). Theo định nghĩa chính thức của EBA, CSRBB là rủi ro chịu sự chi phối bởi các biến động trong giá thị trường đối với rủi ro tín dụng, rủi ro thanh khoản và các đặc tính định giá khác của các công cụ tài chính có rủi ro tín dụng thuộc sổ phi kinh doanh, vốn không được bao quát bởi khuôn khổ IRRBB hay các thước đo rủi ro tín dụng vỡ nợ dự kiến và rủi ro nhảy bậc vỡ nợ (jump-to-default risk) (tata_bank_alm, Ch.1, Credit Spread Risk, d.699).

Chương SRP31 của Ủy ban Basel định nghĩa CSRBB rộng hơn: mọi rủi ro chênh lệch của tài sản và nợ có rủi ro tín dụng mà IRRBB và rủi ro tín dụng dự kiến hay rủi ro nhảy bậc vỡ nợ không giải thích được (basel_srp31, SRP31, 31.3, d.22). SRP31 không xếp CSRBB vào ba cấu phần của IRRBB mà coi nó là rủi ro liên quan, và Principle 1 trong [[basel-irrbb-principles|12 nguyên tắc về IRRBB]] yêu cầu ngân hàng theo dõi và đánh giá CSRBB trong khung quản lý rủi ro lãi suất (basel_srp31, SRP31, 31.3, d.22) (basel_srp31, SRP31, 31.9, d.55).

Điểm khác biệt căn bản giữa IRRBB và CSRBB nằm ở nhân tố kích hoạt biến động: trong khi các mô phỏng kịch bản IRRBB tập trung vào sự dịch chuyển của đường cong lợi suất chuẩn phi rủi ro (risk-free yield curves) bỏ qua các phần bù thanh khoản và rủi ro cụ thể của từng thực thể, thì CSRBB lượng hóa tác động khi biên độ [[credit-spread]] và phần bù thanh khoản thị trường nới rộng ra trên các tài sản và khoản nợ của ngân hàng (tata_bank_alm, Ch.1, Liquidity Risk, d.707).

Fidelio Tata dẫn ra một trường hợp minh họa rõ nét về sự độc lập của CSRBB: một ngân hàng cấu trúc lịch quyền chọn mua lại (call schedule) của các tài sản có thể mua lại hoàn toàn trùng khớp với lịch hoàn trả của các khoản nợ có thể mua lại (tata_bank_alm, Ch.1, Credit Spread Risk, d.701). Khi chất lượng tín dụng của ngân hàng xấu đi, nhà đầu tư thực hiện quyền đòi nợ trước hạn dù lãi suất chung không đổi (tata_bank_alm, Ch.1, Credit Spread Risk, d.701). Ngân hàng khi đó phải huy động lại với chi phí cao hơn, vì thị trường đang tính chênh lệch tín dụng cao hơn (tata_bank_alm, Ch.1, Credit Spread Risk, d.701).

Chương SRP98 hiện hành của Basel nói rõ CSRBB do đâu mà ra: thị trường thay đổi nhìn nhận về chất lượng tín dụng của các nhóm công cụ có rủi ro tín dụng, hoặc vì mức vỡ nợ dự kiến đổi, hoặc vì thanh khoản thị trường đổi; thay đổi trong nhìn nhận tín dụng có thể khuếch đại rủi ro vốn đã có từ đường cong lợi suất (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.13, d.1020). Theo [[interest-rates-decompose-into-five-components-split-between-irrbb-and-csrbb|cách chia lãi suất thành năm thành phần]], CSRBB phủ chênh lệch thanh khoản thị trường và chênh lệch tín dụng chung của thị trường, còn chênh lệch tín dụng riêng của từng người vay nằm ngoài cả IRRBB lẫn CSRBB (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.10, d.1010). SRP98 và SRP31 tập trung chủ yếu vào IRRBB, còn CSRBB là rủi ro liên quan cần được theo dõi và đánh giá (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.14, d.1022).

Hướng dẫn EBA/GL/2022/14 đặt một khung quy định cho việc đánh giá và theo dõi CSRBB, bên cạnh khung đo IRRBB nội bộ mà [[supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital]] thuộc về (tata_bank_alm, Ch.5, 5.1.3 European Banking Authority (EBA), d.2871).
