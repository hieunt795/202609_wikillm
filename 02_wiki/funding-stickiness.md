---
title: funding-stickiness
type: concept
tags: [liquidity-risk-management, bcbs, deposits, wholesale-funding]
sources: [basel_bcbs144, cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-measurement-projects-cash-flows-over-intraday-short-medium-and-long-horizons-under-normal-and-stress-conditions]
driven_by: [deposit-insurance]
related: [unsecured-wholesale-funding, lcr-retail-deposits-split-into-stable-and-less-stable-portions-with-run-off-floors, run-off-rate, cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition]
---

Độ bám của nguồn vốn (stickiness) là xu hướng một nguồn vốn không rút đi nhanh khi ngân hàng gặp căng thẳng (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186). Bộ Sound Principles yêu cầu ngân hàng đánh giá độ bám khi ước lượng dòng tiền phía nợ (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186), một mảng của [[liquidity-measurement-projects-cash-flows-over-intraday-short-medium-and-long-horizons-under-normal-and-stress-conditions|khung dự phóng dòng tiền]].

Với nhà cung cấp vốn bán buôn lớn, có bảo đảm lẫn không bảo đảm, ngân hàng đánh giá xác suất các hạn mức được tái tục và khả năng các nhà cung cấp hành xử giống nhau khi căng thẳng. Vì vậy ngân hàng xét cả khả năng vốn có bảo đảm và không bảo đảm cùng cạn (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186). Vốn có bảo đảm kỳ hạn qua đêm không được giả định tự động tái tục. Ngân hàng cũng đánh giá hạn mức dự phòng có kỳ hạn sẵn có và điều kiện dùng được chúng (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186). Phần không bảo đảm của nhóm này được mô tả ở trang [[unsecured-wholesale-funding]].

Với tiền gửi bán lẻ, văn bản nêu bốn yếu tố ảnh hưởng độ bám: quy mô món gửi, độ nhạy với lãi suất, vị trí địa lý của người gửi, và kênh gửi (trực tiếp, internet hay qua môi giới) (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186). Chế độ [[deposit-insurance|bảo hiểm tiền gửi]] khác nhau giữa các nước cũng tác động đáng kể. Khi căng thẳng, mức bảo hiểm, tốc độ chi trả thực tế hoặc theo cảm nhận của người gửi, và cách khu vực pháp lý xử lý ngân hàng có vấn đề đều ảnh hưởng hành vi người gửi tiền bán lẻ (basel_bcbs144, Principle 5, mục a, đoạn 30, d.186).

Chuẩn mực LCR sau này lượng hóa độ bám bằng [[run-off-rate|tỷ lệ chảy ra]], ví dụ chia [[lcr-retail-deposits-split-into-stable-and-less-stable-portions-with-run-off-floors|tiền gửi bán lẻ thành phần ổn định và kém ổn định]] theo chính các yếu tố như bảo hiểm tiền gửi; mối nối này là nhận xét của trang.

Hướng dẫn về đệm thanh khoản của CEBS năm 2009 áp ý này vào thiết kế kịch bản, theo nhận xét của trang. Trong [[cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition|cả ba loại kịch bản định cỡ đệm]], vốn bán buôn được chia thành ba nhóm: định chế tài chính, doanh nghiệp phi tài chính lớn, và doanh nghiệp nhỏ và vừa, kể cả công ty đứng tên một cá nhân. Tốc độ người gửi rút vốn tùy độ bền quan hệ của họ với ngân hàng (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 43, d.152).
