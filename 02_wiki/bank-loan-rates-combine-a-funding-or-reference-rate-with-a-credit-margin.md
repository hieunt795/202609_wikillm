---
title: bank-loan-rates-combine-a-funding-or-reference-rate-with-a-credit-margin
type: concept
tags: [basel, irrbb, loan-pricing, ftp, basis-risk, commercial-margin]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
part_of: [interest-rates-decompose-into-five-components-split-between-irrbb-and-csrbb]
drives: [interest-rate-basis-risk-arises-from-imperfect-correlation-between-benchmarks]
related: [funds-transfer-pricing-ftp-allocates-margins-and-centralizes-balance-sheet-risks, basel-standardised-framework-slots-notional-repricing-cash-flows-into-19-time-buckets-or-their-midpoints]
---

Theo SRP98 của Basel Framework, lãi suất của khoản cho vay thuần thường chỉ có hai thành phần: lãi suất vốn, hoặc lãi suất tham chiếu cộng biên vốn; và biên tín dụng, còn gọi là biên thương mại (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.8, d.1002–1006). Đây là dạng thực tế của [[interest-rates-decompose-into-five-components-split-between-irrbb-and-csrbb|năm thành phần lý thuyết của lãi suất]], vốn dễ nhận ra ở trái phiếu hơn ở khoản vay. Lời này nằm trong phần SRP98 hiện hành.

Thành phần thứ nhất có hai dạng (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.8, d.1004). Lãi suất vốn là chi phí vốn nội bộ bình quân để tài trợ khoản vay, thể hiện trong giá điều chuyển vốn nội bộ ([[funds-transfer-pricing-ftp-allocates-margins-and-centralizes-balance-sheet-risks|FTP]]) ở các ngân hàng lớn và phức tạp hơn. Lãi suất tham chiếu là một chuẩn do bên ngoài đặt, như LIBOR hay lãi suất quỹ liên bang Mỹ, mà ngân hàng có thể cộng hoặc trừ một biên vốn để ra chi phí vốn trọn gói của mình. Cả lãi suất vốn lẫn lãi suất tham chiếu đều chứa chênh lệch thanh khoản và chênh lệch kỳ hạn, có thể cả một phần chênh lệch tín dụng thị trường. Quan hệ giữa lãi suất vốn của ngân hàng và lãi suất tham chiếu thị trường có thể không ổn định theo thời gian, và độ lệch này là một ví dụ của [[interest-rate-basis-risk-arises-from-imperfect-correlation-between-benchmarks|rủi ro cơ sở]].

Thành phần thứ hai, biên tín dụng, có thể là một khoản cộng thêm cụ thể, ví dụ LIBOR + 3%, trong đó 3% có thể gồm cả một phần biên vốn; hoặc được gộp sẵn trong một lãi suất do ngân hàng tự quản (administered rate), loại lãi suất do ngân hàng đặt và hoàn toàn kiểm soát (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.8, d.1006). Theo ranh giới của SRP98, thay đổi của lãi suất tham chiếu và biên vốn thuộc IRRBB (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.10, d.1010), còn thay đổi biên tín dụng riêng bị loại khỏi định nghĩa IRRBB (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.15, d.1030). Khung chuẩn hoá của SRP31 xử lý biên thương mại theo cách riêng khi xếp dòng tiền vào khung kỳ hạn, ở trang [[basel-standardised-framework-slots-notional-repricing-cash-flows-into-19-time-buckets-or-their-midpoints]].
