---
title: interest-rate-basis-risk-arises-from-imperfect-correlation-between-benchmarks
type: concept
tags: [irrbb, alm, basis-risk, benchmarks]
sources: [tata_bank_alm, tt83_2025_sbv, basel_srp31, basel_irrbb_cd2026]
status: stable
last_updated: 2026-11-30
reviewed: 2026-10-12
reviewed_by: model
part_of: [interest-rate-risk-in-the-banking-book-irrbb]
governed_by: [circular-83-2025-tt-nhnn-internal-control-systems-of-banks]
driven_by: [bank-loan-rates-combine-a-funding-or-reference-rate-with-a-credit-margin]
contrasts: [interest-rate-gap-risk-stems-from-repricing-timing-mismatches]
related: [interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options]
---

Rủi ro cơ sở lãi suất (Interest Rate Basis Risk) là cấu phần thứ hai trong khuôn khổ đo lường [[interest-rate-risk-in-the-banking-book-irrbb]], phát sinh khi các vị thế tài sản và nợ trên bảng cân đối của ngân hàng có kỳ hạn tương đồng nhưng được neo vào các chỉ số tham chiếu lãi suất khác nhau (tata_bank_alm, Ch.1, Types of Interest Rate Risk, d.623; tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.659). Theo định nghĩa của Cơ quan Giám sát Ngân hàng Châu Âu (EBA), basis risk xuất phát từ thay đổi tương đối giữa các mức lãi suất, do sự tương quan không hoàn hảo (imperfect correlation) trong biên độ điều chỉnh lãi suất giữa các công cụ nhạy cảm lãi suất có đặc tính kỳ hạn tương tự (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.668). Chương SRP31 của Ủy ban Basel dùng cùng ranh giới: rủi ro cơ sở là tác động của thay đổi tương đối giữa các lãi suất lên công cụ có kỳ hạn tương tự nhưng được định giá theo các chỉ số lãi suất khác nhau (basel_srp31, SRP31, 31.2, d.19).

Trong thực tiễn ngân hàng, các chỉ số tham chiếu thường được áp dụng bao gồm lãi suất thị trường liên ngân hàng (như EURIBOR hay LIBOR trước đây), lãi suất hoán đổi qua đêm (Overnight Index Swap — OIS), lãi suất phi rủi ro (Risk-Free Rates — RFR) và lãi suất tái cấp vốn qua đêm hay hợp đồng mua lại Repo (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.660–664). Basis risk xuất hiện khi các chỉ số này thay đổi không cùng mức (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.668).

Ví dụ định lượng của Fidelio Tata minh họa rõ nét cơ chế này: một tài sản và một khoản nợ có cùng thời điểm định giá lại vào tháng 6, nhưng tài sản hưởng lãi suất theo 6-month EURIBOR còn nợ chịu chi phí theo 1-month EURIBOR (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.674–681). Nếu trong tháng 5 lãi suất 1-month EURIBOR tăng 200 điểm cơ bản (từ 4% lên 6%) trong khi 6-month EURIBOR chỉ tăng 100 điểm cơ bản (từ 4% lên 5%), thì bước sang tháng 6, ngân hàng phải trả chi phí vốn 6% nhưng chỉ thu về lợi suất tài sản 5% (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.676–681). Ngân hàng phải chịu mức thâm hụt biên lợi nhuận lãi thuần ngay cả khi không hề có sự lệch pha về thời gian như trong [[interest-rate-gap-risk-stems-from-repricing-timing-mismatches]].

Theo yêu cầu của EBA, các tổ chức tín dụng phải kiểm kê các nhóm công cụ theo từng chỉ số lãi suất, đồng thời rà soát mức độ hiệu quả của các công cụ phái sinh phòng hộ nhằm phát hiện các rủi ro phát sinh từ chênh lệch cơ sở, độ lồi (*convexity*) và độ trễ phản ứng giữa các thị trường mà các mô hình khe hở tái định giá truyền thống thường bỏ sót (tata_bank_alm, Ch.1, Interest Rate Basis Risk, d.670). Khung khe hở tái định giá chuẩn không tính basis risk và cũng không tính thay đổi thời điểm thanh toán thuộc [[interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options]]; cả hai được đưa vào bằng giả định riêng (tata_bank_alm, Ch.2, Repricing Gap Analysis, d.941).

[[circular-83-2025-tt-nhnn-internal-control-systems-of-banks|Thông tư 83/2025/TT-NHNN]] định nghĩa rủi ro cơ sở là rủi ro phát sinh khi tài sản và nợ phải trả có cùng kỳ hạn, kể cả khoản mục ngoại bảng, được định giá lại theo các lãi suất khác nhau (tt83_2025_sbv, Điều 3, khoản 22, điểm b, d.113). Điều kiện "cùng kỳ hạn" tách rủi ro cơ sở khỏi rủi ro chênh lệch, đúng như ví dụ của Tata: hai vế cùng định giá lại vào tháng 6 nhưng neo vào hai kỳ hạn EURIBOR khác nhau. TT83 xếp rủi ro cơ sở là một trong ba cấu phần của rủi ro lãi suất trên sổ ngân hàng (tt83_2025_sbv, Điều 3, khoản 22, d.109).

Chương SRP98 hiện hành của Basel thêm ba chi tiết. Ví dụ của SRP98 là tài sản định giá theo LIBOR được tài trợ bằng nợ định giá theo lãi suất trái phiếu Kho bạc Mỹ; rủi ro đến từ tương quan không hoàn hảo trong việc điều chỉnh lãi suất thu và trả của các công cụ có đặc tính thay đổi lãi suất giống nhau (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.15, d.1030). Cùng đoạn đó loại thay đổi biên tín dụng riêng ra khỏi định nghĩa IRRBB, nên biên tín dụng của người vay đổi không tính là rủi ro cơ sở. Một dạng rủi ro cơ sở nằm ngay trong cách định giá khoản vay: quan hệ giữa lãi suất vốn nội bộ của ngân hàng và lãi suất tham chiếu thị trường có thể không ổn định theo thời gian, theo trang [[bank-loan-rates-combine-a-funding-or-reference-rate-with-a-credit-margin]] (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.8, d.1004). Lệch đồng tiền, khi rủi ro lãi suất cộng thêm vào rủi ro tỷ giá thông thường, cũng thuộc một định nghĩa rộng hơn của rủi ro cơ sở (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.16, d.1042).
