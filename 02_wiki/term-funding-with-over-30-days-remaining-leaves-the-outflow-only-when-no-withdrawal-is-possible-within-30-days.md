---
title: term-funding-with-over-30-days-remaining-leaves-the-outflow-only-when-no-withdrawal-is-possible-within-30-days
type: concept
tags: [vietnam, tt50, lcr, cash-outflows, term-deposits, early-withdrawal]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
governs: [total-expected-cash-outflows]
related: [tt50-counts-30-day-outflows-and-puts-overdue-and-undated-obligations-in-the-next-day-bucket, stable-retail-deposits-run-off-at-5-percent-and-less-stable-and-foreign-currency-at-10-percent-in-tt50, tt50-copies-basel-deposit-and-wholesale-run-off-rates-but-drops-the-national-discounts-and-quantifies-the-qualitative-tests]
analogous: [retail-term-deposits-beyond-30-days-leave-lcr-outflows-unless-withdrawable-without-penalty, unsecured-wholesale-funding]
---

Với nguồn vốn huy động của khách hàng còn kỳ hạn trên 30 ngày tại thời điểm tính LCR, TT50 chia thành hai nhóm: nhóm không tính vào dòng ra và nhóm phải tính (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 4, d.1404). Phần nguồn vốn phải tính vào dòng ra được ghi ở mốc "Ngày tiếp theo" (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 2, d.1400), xem thêm [[tt50-counts-30-day-outflows-and-puts-overdue-and-undated-obligations-in-the-next-day-bucket]].

Nhóm không tính vào dòng ra gồm bốn trường hợp (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 4a, d.1406–1414):

- khách hàng không có quyền rút trước hạn theo thỏa thuận trong hơn 30 ngày, kể cả khi tài sản tài chính của khách hàng đang bị ràng buộc;
- khách có quyền rút trước hạn nhưng thời gian báo trước theo thỏa thuận dài hơn 30 ngày, và khách chưa báo, hoặc đã báo nhưng thời gian còn lại đến lúc rút dự kiến vẫn dài hơn 30 ngày;
- khoản tiền gửi bán lẻ bằng VNĐ, kể cả tiền gửi bán buôn xử lý như bán lẻ, mà khi rút trước hạn khách chỉ hưởng lãi tối đa bằng lãi tiền gửi không kỳ hạn thấp nhất của ngân hàng theo đối tượng khách hàng và không hưởng lợi ích nào khác;
- nguồn vốn bán buôn mà khách chỉ có quyền rút trước hạn khi ngân hàng vi phạm nghĩa vụ theo thỏa thuận, và khách chưa báo hoặc thời gian còn lại đến lúc rút vẫn dài hơn 30 ngày. Tiền gửi bán buôn xử lý như bán lẻ không thuộc trường hợp này.

Nhóm phải tính vào dòng ra gồm bốn trường hợp (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 4b, d.1416–1424):

- khách có quyền rút trong 30 ngày tiếp theo theo thỏa thuận, trừ ba trường hợp loại trừ ở nhóm trên;
- không có thông tin hoặc không đủ điều kiện để phân loại nguồn vốn vào nhóm không tính;
- ngân hàng có quyền mua lại hoặc thanh toán trước hạn và đã thông báo, với thời gian còn lại đến lúc thanh toán dự kiến trong 30 ngày;
- ngân hàng vi phạm việc thanh toán sớm theo kết luận thanh tra, kiểm tra. Khi đó toàn bộ số tiền phải thanh toán sớm còn lại tính vào dòng ra của ngày tiếp theo.

Quy tắc này khiến kỳ hạn hợp đồng dài hơn 30 ngày chưa đủ để loại một khoản huy động khỏi [[total-expected-cash-outflows|tổng dòng ra dự kiến]]. Điều quyết định là khách có thể rút trong 30 ngày hay không, và ngân hàng có đủ thông tin để chứng minh điều đó hay không. Quy tắc tương ứng của chuẩn Basel cho tiền gửi có kỳ hạn bán lẻ nằm ở trang [[retail-term-deposits-beyond-30-days-leave-lcr-outflows-unless-withdrawable-without-penalty]], còn cho vốn bán buôn ở trang [[unsecured-wholesale-funding]]. Đây là nhận xét suy từ cấu trúc hai nhóm, nguồn không nói thẳng. Hệ số rút tiền áp cho các khoản phải tính nằm ở [[stable-retail-deposits-run-off-at-5-percent-and-less-stable-and-foreign-currency-at-10-percent-in-tt50]] và các trang liên quan.

So với chuẩn Basel có ba khác biệt. Basel chỉ loại tiền gửi có kỳ hạn bán lẻ khi rút trước hạn chịu khoản phạt lớn hơn hẳn phần lãi bị mất (basel_lcr, LCR40, Cash outflows – Retail deposit run-off, 40.16, d.871), còn TT50 chỉ đòi khách mất lãi xuống mức lãi không kỳ hạn thấp nhất. Suy từ hai quy tắc, nguồn không nói thẳng: phép thử của TT50 cho loại trừ dễ hơn. Basel coi cả nhóm tiền gửi là không kỳ hạn nếu ngân hàng cho rút mà không áp khoản phạt (basel_lcr, LCR40, Cash outflows – Retail deposit run-off, 40.17, d.875). Khoản 4 của TT50 không có quy tắc này; trường hợp gần nhất là ngân hàng vi phạm việc thanh toán sớm theo kết luận thanh tra, kiểm tra (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 4b(iv), d.1422). Với quyền mua lại do ngân hàng nắm, Basel đòi tính tới yếu tố uy tín và giả định khoản vốn được trả trước khi thị trường kỳ vọng như vậy (basel_lcr, LCR40, Cash outflows – unsecured wholesale funding run-off, 40.20, d.883). TT50 chỉ tính khi ngân hàng đã thông báo mua lại với thời gian còn lại trong 30 ngày (tt50_2026_sbv, Phụ lục I, Phần B, mục I khoản 4b(iii), d.1420). Các khác biệt hệ số dòng ra của tiền gửi và vốn bán buôn giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-deposit-and-wholesale-run-off-rates-but-drops-the-national-discounts-and-quantifies-the-qualitative-tests]].
