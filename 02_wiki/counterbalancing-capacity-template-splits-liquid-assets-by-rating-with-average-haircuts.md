---
title: counterbalancing-capacity-template-splits-liquid-assets-by-rating-with-average-haircuts
type: concept
tags: [liquidity-risk-management, cash-flow-projection, reporting-template, collateral, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [counterbalancing-capacity, cebs-cash-flow-templates-include-money-market-and-fx-swap-lines-and-report-gaps-before-them]
related: [haircut, unencumbered-assets, compulsory-reserves-count-in-the-one-week-buffer-but-only-excess-reserves-in-the-one-month-buffer, cumulative-net-funding-gap, central-bank-eligibility-of-buffer-assets-excludes-emergency-facilities-and-requires-tested-haircuts]
---

[[cebs-cash-flow-templates-include-money-market-and-fx-swap-lines-and-report-gaps-before-them|Bảng mẫu sáu tháng của CEBS]] chia [[counterbalancing-capacity|năng lực đối ứng thanh khoản]] thành năm khối, trong đó tài sản thanh khoản trên thị trường được tách theo hạng tín nhiệm, mỗi hạng kèm [[haircut]] bình quân tính bằng phần trăm (cebs_liquidity_buffers, Annex 1, Bảng 2, d.334–345). Năm khối là:

1. 5.1: tài sản dùng cho đấu thầu của ngân hàng trung ương hoặc tài sản bảo đảm chưa bị cầm cố (tender/unencumbered collateral) (cebs_liquidity_buffers, Annex 1, Bảng 2, d.335).
2. 5.2: tài sản thanh khoản là chứng khoán bán được trên thị trường, trừ phần đã nộp làm tài sản bảo đảm tại ngân hàng trung ương. Khối này gồm tiền mặt và dự trữ dư tại ngân hàng trung ương, rồi chứng khoán hạng AAA, AA, A, BBB và loại khác, mỗi hạng một dòng kèm haircut bình quân (cebs_liquidity_buffers, Annex 1, Bảng 2, d.336–342).
3. 5.3: tài sản khác dùng được làm tài sản bảo đảm, như khoản phải thu tín dụng (credit claims) và tài sản kém thanh khoản khác (cebs_liquidity_buffers, Annex 1, Bảng 2, d.343).
4. 5.4: hạn mức tín dụng cam kết rút được (callable, committed credit lines) (cebs_liquidity_buffers, Annex 1, Bảng 2, d.344).
5. 5.5: hỗ trợ thanh khoản từ công ty mẹ theo cam kết ràng buộc (binding commitment), chỉ áp khi bảng lập ở cấp hợp nhất bộ phận (sub-consolidated) (cebs_liquidity_buffers, Annex 1, Bảng 2, d.345, chú thích \*\*\*\*, d.352).

Dòng tài sản thanh khoản ghi lượng thanh khoản tạo được trong từng nhóm kỳ hạn ở điều kiện thị trường hiện tại, qua repo hoặc bán (cebs_liquidity_buffers, Annex 1, Bảng 2, chú thích \*\*\*, d.351). Dòng 5.0 không cộng dồn: nếu toàn bộ năng lực đối ứng thanh lý được trong tuần đầu, các nhóm sau ghi 0 (cebs_liquidity_buffers, Annex 1, Bảng 2, chú thích \*\*, d.350). Phần cộng dồn nằm ở dòng 6.0, đặt đối diện [[cumulative-net-funding-gap|khoảng thiếu hụt cộng dồn]], với ô ghi chú "Self-assessment" (cebs_liquidity_buffers, Annex 1, Bảng 2, d.346).

Ba điểm của bảng khớp với các quy tắc ở thân văn bản; nhận xét này là của trang. Khối 5.2 loại phần đã nộp ở ngân hàng trung ương. Vì vậy một tài sản không bị đếm hai lần ở 5.1 và 5.2, đúng tinh thần [[unencumbered-assets|tài sản không bị ràng buộc]]. Dòng tiền mặt chỉ ghi dự trữ dư, khớp quy tắc chỉ tính phần vượt dự trữ bắt buộc ở tầng một tháng, ở trang [[compulsory-reserves-count-in-the-one-week-buffer-but-only-excess-reserves-in-the-one-month-buffer]]. Haircut theo hạng là chỗ ngân hàng đưa vào ước tính lượng vốn thực vay được, như trang [[central-bank-eligibility-of-buffer-assets-excludes-emergency-facilities-and-requires-tested-haircuts]] yêu cầu.
