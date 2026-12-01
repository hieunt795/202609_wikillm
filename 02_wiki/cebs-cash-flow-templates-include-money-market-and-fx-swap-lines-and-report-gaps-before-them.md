---
title: cebs-cash-flow-templates-include-money-market-and-fx-swap-lines-and-report-gaps-before-them
type: concept
tags: [liquidity-risk-management, cash-flow-projection, reporting-template, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-cash-flow-projections-cover-inflows-outflows-and-counterbalancing-capacity-by-maturity-bucket]
has_part: [counterbalancing-capacity-template-splits-liquid-assets-by-rating-with-average-haircuts]
related: [liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands, cumulative-net-funding-gap, unsecured-wholesale-funding, contingent-liquidity-demand-is-projected-from-commitments-and-trigger-events-even-without-historical-draws]
---

Annex 1 của CEBS đưa hai bảng mẫu cho [[liquidity-cash-flow-projections-cover-inflows-outflows-and-counterbalancing-capacity-by-maturity-bucket|bộ dự phóng dòng tiền]]. Bảng mẫu sáu tháng gồm cả cho vay trên thị trường tiền tệ và giao dịch hoán đổi ngoại tệ (FX swap), để khoảng thiếu hụt ròng ngắn hạn không âm trong kịch bản kinh doanh bình thường. Để phục vụ giám sát, bảng mẫu trình bày thêm khoảng thiếu hụt ròng và năng lực đối ứng cộng dồn trước hai loại giao dịch đó (cebs_liquidity_buffers, Annex 1, đoạn 6, d.289). Cách đọc của trang: số sau hai loại giao dịch cho thấy kế hoạch điều tiết của ngân hàng, còn số trước chúng cho thấy khoảng thiếu gốc mà ngân hàng phải bù bằng thị trường tiền tệ và thị trường swap.

Bảng mẫu ba tháng chỉ nêu khung (cebs_liquidity_buffers, Annex 1, đoạn 5, Bảng 1, d.272–287). Cột là loại dòng tiền, hạng mục hoặc nguồn, và năm nhóm kỳ hạn. Hàng là ba khối dòng vào, dòng ra và năng lực đối ứng thanh khoản. Mỗi khối có dòng tổng; khối dòng ra có thêm khoảng thiếu hụt ròng và khoảng thiếu hụt cộng dồn; khối năng lực đối ứng có thêm dòng cộng dồn.

Bảng mẫu sáu tháng chi tiết hơn (cebs_liquidity_buffers, Annex 1, Bảng 2, d.293–347). Số liệu tính theo dòng tiền dự phóng. Riêng nhóm 6–12 tháng có thể dùng dòng tiền theo hợp đồng hoặc theo kế hoạch, vì dự phóng càng xa càng kém tin cậy (cebs_liquidity_buffers, Annex 1, đoạn 6, d.289). Đơn vị là triệu EUR, với sheet riêng cho USD, CHF, GBP, YEN, còn các đồng tiền khác quy đổi sang EUR; bảng lập ở cấp hợp nhất hoặc cấp hợp nhất bộ phận (sub-consolidated) (cebs_liquidity_buffers, Annex 1, Bảng 2, d.296, chú thích \*, d.349).

Khối dòng vào có 14 dòng (cebs_liquidity_buffers, Annex 1, Bảng 2, d.298–312): khoản cho vay liên ngân hàng đến hạn; phát hành đã chốt (fixed issuances) và phát hành dự kiến (expected issuances), mỗi loại tách ngắn hạn (CP, CD, FRN) và dài hạn (trái phiếu); tiền gửi liên ngân hàng không bảo đảm và có bảo đảm (repo) dự kiến nhận; tiền gửi bán buôn và bán lẻ dự kiến nhận; khoản vay khách hàng phi ngân hàng đến hạn; dòng vào từ FX swap mới và FX swap đáo hạn; tài sản đáo hạn trong danh mục; khoản khác như reverse repo. Nhiều dòng ghi kèm "ước tính thận trọng" (conservative estimate).

Khối dòng ra có 18 dòng (cebs_liquidity_buffers, Annex 1, Bảng 2, d.313–331). Nhóm vốn bán buôn (wholesale funding) gồm cả phần có bảo đảm như repo; phần không bảo đảm ứng với [[unsecured-wholesale-funding|vốn bán buôn không bảo đảm]]. Nhóm này gồm vốn đấu thầu (tender) của ngân hàng trung ương đến hạn, nợ liên ngân hàng, repo, giấy tờ ngắn hạn và dài hạn đến hạn (kể cả coupon), và khoản cho tổ chức tín dụng vay theo kế hoạch trên thị trường tiền tệ. Tiếp theo là dòng ra của tiền gửi bán buôn, tiền gửi bán lẻ và tiền gửi theo mô hình (expected/modelled), khoản cho vay mới, hỗ trợ thanh khoản cho công ty con và chi nhánh, FX swap mới và đáo hạn, và khoản đầu tư tài chính. Rút hạn mức tín dụng cam kết được tách cho khách hàng phi ngân hàng và cho ngân hàng, ghi "không căng thẳng" (no stress) (cebs_liquidity_buffers, Annex 1, Bảng 2, d.328–329); phần căng thẳng của nhu cầu này thuộc trang [[contingent-liquidity-demand-is-projected-from-commitments-and-trigger-events-even-without-historical-draws]].

Sau hai khối là dòng 3.0 khoảng thiếu hụt ròng và dòng 4.0 khoảng thiếu hụt cộng dồn, ở trang [[cumulative-net-funding-gap]]. Khối năng lực đối ứng (5.0–6.0) nằm ở trang [[counterbalancing-capacity-template-splits-liquid-assets-by-rating-with-average-haircuts]]. Năm cột kỳ hạn của bảng khác sáu nhóm quy định ở đoạn 1, như trang [[liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands]] ghi. Mã dòng trong bảng gốc bị lặp (1.6, 1.7, 2.2, 2.3, 2.6, 2.7 mỗi mã xuất hiện hai lần). Vì vậy các dòng ở đây được dẫn theo tên chứ không theo mã.
