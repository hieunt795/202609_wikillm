---
title: reverse-repo-and-secured-lending-inflows-run-in-at-0-to-100-percent-by-collateral-tier-in-tt50
type: concept
tags: [vietnam, tt50, lcr, cash-inflows, reverse-repo, margin-loans]
sources: [tt50_2026_sbv, basel_lcr]
status: draft
last_updated: 2026-12-10
reviewed: 2026-11-14
reviewed_by: model
part_of: [total-expected-cash-inflows]
analogous: [secured-wholesale-funding-runs-off-at-0-to-100-percent-depending-on-the-collateral, secured-lending-inflow-rates-mirror-secured-funding-run-off-rates-by-collateral-level]
related: [level-1-assets, level-2a-assets, level-2b-assets, adjusted-hqla-amounts-unwind-secured-transactions-maturing-within-30-days, tt50-copies-basel-inflow-rates-but-quantifies-the-performing-test-and-drops-the-short-cover-and-open-maturity-rules, banks-must-be-able-to-return-collateral-regardless-of-lcr-rollover-assumptions]
contrasts: [collateral-re-used-to-cover-short-positions-earns-no-inflow-and-triggers-no-outflow]
---

Dòng vào từ cấp tín dụng có bảo đảm bằng tài sản tài chính và từ giao dịch mua lại đảo ngược (reverse repo) có hệ số thu tiền từ 0% đến 100% theo loại tài sản bảo đảm trong LCR của TT50. Phạm vi gồm các giao dịch còn hạn đến 30 ngày; với cấp tín dụng có bảo đảm, ngân hàng phải có quyền thế chấp lại và chủ sở hữu tài sản không có quyền rút tài sản trong 30 ngày (tt50_2026_sbv, Phụ lục I, Phần C, mục II khoản 1.1, d.1880). Giao dịch cho phép khách hàng hoàn trả sau 30 ngày không tính vào dòng vào (tt50_2026_sbv, Phụ lục I, Phần C, mục II khoản 1.2, d.1882).

| Tài sản bảo đảm hoặc được sử dụng trong giao dịch | Hệ số thu tiền |
|---|---|
| HQLA cấp 1 | 0% |
| HQLA cấp 2A | 15% |
| HQLA cấp 2B: RMBS đủ điều kiện | 25% |
| HQLA cấp 2B: tài sản khác | 50% |
| Khoản cho vay ký quỹ | 50% |
| Tài sản tài chính khác, không thuộc HQLA | 100% |

Bảng trên theo (tt50_2026_sbv, Phụ lục I, Phần C, mục II khoản 2–4, d.1884–1905). Khoản cho vay ký quỹ (margin loan), tức khoản cấp cho khách hàng để thực hiện vị thế giao dịch có đòn bẩy, được coi là một dạng cấp tín dụng có bảo đảm bằng tài sản tài chính (tt50_2026_sbv, Phụ lục I, Phần C, mục II khoản 3, d.1892). Phân tầng cấp 1, 2A, 2B theo [[level-1-assets]], [[level-2a-assets]] và [[level-2b-assets]].

Hệ số tăng theo độ kém thanh khoản của tài sản bảo đảm; cách đọc này suy từ bảng, nguồn không giải thích. Tử số của LCR điều chỉnh cùng loại giao dịch ở [[adjusted-hqla-amounts-unwind-secured-transactions-maturing-within-30-days]]; vì vậy một giao dịch xuất hiện ở cả hai vế; ý này suy từ cấu trúc. Phía dòng ra của giao dịch có bảo đảm nằm ở [[secured-wholesale-funding-runs-off-at-0-to-100-percent-depending-on-the-collateral]], và dòng vào cộng vào [[total-expected-cash-inflows|tổng dòng vào dự kiến]].

Sáu hệ số trùng cột hệ số thứ nhất của bảng 40.79 trong chuẩn Basel, ở trang [[secured-lending-inflow-rates-mirror-secured-funding-run-off-rates-by-collateral-level]] (basel_lcr, LCR40, Cash inflows – secured lending, including reverse repos and securities borrowing, 40.79, d.1302–1309). TT50 không có cột hệ số thứ hai, nơi tài sản nhận về được dùng lại để phủ vị thế bán khống chịu 0% ở mọi cấp, ở trang [[collateral-re-used-to-cover-short-positions-earns-no-inflow-and-triggers-no-outflow]] (basel_lcr, LCR40, Cash inflows – secured lending, including reverse repos and securities borrowing, 40.79, d.1299). TT50 cũng không có nguyên tắc ở trang [[banks-must-be-able-to-return-collateral-regardless-of-lcr-rollover-assumptions]], theo đó ngân hàng vẫn trả lại được tài sản bảo đảm khi đối tác không quay vòng giao dịch (basel_lcr, LCR40, Cash inflows – secured lending, including reverse repos and securities borrowing, 40.81, d.1324). Với cho vay ký quỹ, Basel chỉ giới hạn ở 50% khoản bảo đảm bằng tài sản ngoài HQLA (basel_lcr, LCR40, Cash inflows – secured lending, including reverse repos and securities borrowing, 40.78, d.1291); TT50 áp 50% cho mọi khoản cho vay ký quỹ, không kèm điều kiện về tài sản bảo đảm. Điều kiện hoàn trả sau 30 ngày ở khoản 1.2 tương ứng với câu trả lời của Basel cho khoản cho vay ký quỹ có kỳ hạn (basel_lcr, LCR40, Cash inflows – secured lending, including reverse repos and securities borrowing, 40.78 FAQ1, d.1293–1295); TT50 áp điều kiện đó cho mọi giao dịch trong mục. Các khác biệt về dòng vào giữa hai văn bản được tổng hợp ở [[tt50-copies-basel-inflow-rates-but-quantifies-the-performing-test-and-drops-the-short-cover-and-open-maturity-rules]].
