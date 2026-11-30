---
title: economic-value-at-risk-evar
type: concept
tags: [basel, irrbb, evar, value-at-risk, economic-value]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
contrasts: [economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows, repricing-gap-analysis-allocates-cash-flows-into-time-bands-by-next-reset-date]
related: [irrbb-stress-testing-uses-severe-plausible-scenarios-and-reverse-stress-tests]
---

Giá trị kinh tế chịu rủi ro (economic value at risk, EVaR) là mức giảm tối đa kỳ vọng của giá trị thị trường có thể xảy ra trong điều kiện thị trường bình thường, trong một chân trời hay kỳ nắm giữ cho trước và ở một độ tin cậy cho trước (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, 98.60, d.1260). Khi áp cho sổ ngân hàng, thay đổi giá trị thị trường của sổ, tức của vốn chủ sở hữu, được tính trên một tập kịch bản đường cong lợi suất, và chân trời thường khớp với mô hình kinh tế của sổ ngân hàng. Lời này nằm trong phần SRP98 hiện hành.

SRP98 xếp EVaR là một trong ba kỹ thuật đo thay đổi giá trị kinh tế phổ biến nhất, cùng PV01 dựa trên [[repricing-gap-analysis-allocates-cash-flows-into-time-bands-by-next-reset-date|phân tích khe hở]] và [[economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows|EVE]] (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, 98.52, d.1230–1236). Ba kỹ thuật khác nhau về độ phức tạp và khả năng bắt các loại độ nhạy lãi suất: rủi ro chênh lệch song song và phi song song, rủi ro đường cong, rủi ro cơ sở và rủi ro quyền chọn. Vì vậy dùng nhiều thước đo độ nhạy giá trị kinh tế cho hiểu biết tổng thể tốt hơn về rủi ro trong sổ ngân hàng (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, 98.53, d.1238).

Cách tiếp cận VaR chuẩn có ba kỹ thuật: mô phỏng lịch sử, phương sai–hiệp phương sai và mô phỏng Monte Carlo (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, 98.60, d.1260). Với kỹ thuật phương sai–hiệp phương sai, lãi suất các kỳ hạn được dẫn xuất từ quan sát lịch sử về thay đổi, và một ma trận phương sai–hiệp phương sai được dựng để tính tương quan giữa các cú sốc ở các kỳ hạn (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, chú thích 11, d.1262).

Theo SRP98, EVaR bắt được mọi loại độ nhạy lãi suất như EVE, nhưng có giới hạn (basel_irrbb_cd2026, SRP98, Quantifying IRRBB: economic value, 98.61, d.1266). EVaR được thiết kế cho điều kiện thị trường bình thường và không đánh giá đủ rủi ro đuôi. VaR lịch sử và VaR phương sai–hiệp phương sai là phương pháp nhìn về quá khứ, dễ bỏ sót biến cố đuôi mang rủi ro lớn. Mô phỏng Monte Carlo đòi hỏi nhiều về công nghệ và năng lực tính toán. Phần rủi ro đuôi mà EVaR bỏ sót thuộc phạm vi [[irrbb-stress-testing-uses-severe-plausible-scenarios-and-reverse-stress-tests|stress test IRRBB]], vốn dùng kịch bản nặng và reverse stress test.
