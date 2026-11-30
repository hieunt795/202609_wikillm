---
title: irrbb-model-validation-assesses-shock-floors-discount-curves-option-scenarios-overlays-and-recalibration-needs
type: concept
tags: [basel, irrbb, model-risk, model-validation, pillar-2]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
part_of: [basel-irrbb-additional-pillar-2-guidance-consultation-2026, irrbb-models-are-validated-independently-before-use-and-reviewed-by-internal-audit]
governs: [model-risk]
related: [maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb, interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options, irrbb-backtesting-targets-material-behavioural-models-and-uses-challenger-models, irrbb-supervisory-information-covers-modelling-stress-testing-controls-embedded-losses-and-earnings]
---

Bản tham vấn [[basel-irrbb-additional-pillar-2-guidance-consultation-2026|Pillar 2 bổ sung về IRRBB của BCBS năm 2026]] đề xuất sáu điểm mà hoạt động kiểm định mô hình IRRBB có thể đánh giá, đặt trong mục mới "Validation activities" của SRP98 (basel_irrbb_cd2026, SRP98, Validation activities, 98.75, d.1328–1340). Sáu điểm này cụ thể hoá khung kiểm định ba phần đã có ở trang [[irrbb-models-are-validated-independently-before-use-and-reviewed-by-internal-audit]], và nhắm vào những chỗ ngân hàng tự chọn tham số hoặc tự điều chỉnh đầu ra mô hình. Đề xuất chưa có hiệu lực.

Hai điểm đầu là lý do của các lựa chọn kỹ thuật. Điểm thứ nhất là lý do áp sàn cho cú sốc lãi suất, vì sàn hạn chế tác động của kịch bản lãi suất giảm và của lãi suất âm; sàn tuyến tính mà quy định EU dùng cho phép thử ngoại lệ là một ví dụ, ở trang [[maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb]]. Điểm thứ hai là lý do chọn đường cong lợi suất để chiết khấu.

Hai điểm tiếp theo là độ đủ của kịch bản và giả định. Điểm thứ ba là kịch bản có đủ bất lợi để làm lộ [[interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options|rủi ro quyền chọn]] có thể nằm trong danh mục và gây bất lợi cho ngân hàng dưới một số kịch bản lãi suất không. Điểm thứ tư là lý do thay đổi giả định mô hình, ví dụ khi hành vi khách hàng thay đổi.

Hai điểm cuối là phần can thiệp vào đầu ra mô hình. Điểm thứ năm là việc dùng quyết định của ban điều hành và các điều chỉnh chồng lên giả định mô hình (overlay). Điểm thứ sáu là nhu cầu hiệu chỉnh lại hoặc xây lại khi kết quả backtest cho thấy khả năng dự báo của mô hình suy giảm đáng kể. Nếu mô hình chạy kém vì hoàn cảnh ngoại lệ, đề xuất cho phép ngân hàng xử lý phần [[model-risk|rủi ro mô hình]] tăng thêm bằng ghi đè (override), overlay hoặc kiểm soát bù trừ, cho tới khi mô hình được sửa hoặc hoàn cảnh ngoại lệ chấm dứt (basel_irrbb_cd2026, SRP98, Validation activities, 98.75, d.1340). Cách backtest để phát hiện mức suy giảm này nằm ở trang [[irrbb-backtesting-targets-material-behavioural-models-and-uses-challenger-models]].

Bản tham vấn cũng sửa đoạn 31.61 của Principle 6 theo cùng hướng (basel_irrbb_cd2026, SRP31, Principle 6, 31.61, d.440). Câu cũ, rằng đầu vào và giả định lấy từ mô hình con hoặc nhà cung cấp phải nằm trong quy trình kiểm định, bị đề xuất xoá. Câu thay thế nêu rằng quy trình kiểm định xét lý do của mọi thay đổi giả định, việc dùng giả định trong các quyết định quản lý then chốt, và yêu cầu hiệu chỉnh lại khi mô hình chạy kém. Overlay và quyết định hiệu chỉnh cũng là thông tin báo lên trên: báo cáo cho hội đồng quản trị nêu việc dùng overlay, quyết định hiệu chỉnh mô hình trọng yếu cùng lý do kinh tế, giới hạn của phép tính IRRBB và biện pháp khắc phục, và các báo cáo này thuộc nhóm "thực hành mô hình" của [[irrbb-supervisory-information-covers-modelling-stress-testing-controls-embedded-losses-and-earnings|thông tin giám sát]] (basel_irrbb_cd2026, SRP98, Supervisory assessment of IRRBB, 98.77 Bảng 12, d.1364).
