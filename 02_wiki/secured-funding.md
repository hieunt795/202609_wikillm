---
title: secured-funding
type: concept
tags: [lcr, basel-iii, liquidity-regulation, cash-outflows, secured-funding, repo]
sources: [basel_lcr]
status: draft
last_updated: 2026-10-12
reviewed: 2026-10-13
reviewed_by: model
part_of: [total-expected-cash-outflows]
has_part: [the-lcr-scenario-assumes-only-hqla-backed-or-public-counterparty-secured-funding-rolls-over, secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral, collateral-swaps-are-treated-as-repo-or-reverse-repo-in-the-lcr, customer-short-positions-are-treated-as-secured-funding-because-the-customer-controls-them]
contrasts: [unsecured-wholesale-funding]
related: [repurchase-agreement, short-selling]
governed_by: [run-off-rate]
analogous: [secured-lending-inflow-rates-mirror-secured-funding-run-off-rates-by-collateral-level]
---

Tài trợ có bảo đảm (secured funding), theo định nghĩa của LCR, là các khoản nợ và nghĩa vụ chung được bảo đảm bằng quyền pháp lý đối với tài sản được chỉ định riêng của bên vay khi phá sản, mất khả năng thanh toán, thanh lý hoặc xử lý (basel_lcr, LCR40, Secured funding run-off, 40.45, d.1005). Định nghĩa này là mặt đối của [[unsecured-wholesale-funding|vốn bán buôn không có bảo đảm]], nơi không có quyền nào như vậy. Trừ khi đối tác là ngân hàng trung ương, tài trợ có bảo đảm không gồm các giao dịch bảo đảm bằng tài sản không giao dịch được trên thị trường tài chính, như bất động sản, nhà xưởng và thiết bị (basel_lcr, LCR40, Secured funding run-off, 40.45, d.1005).

Đây là khối thứ ba của [[total-expected-cash-outflows|tổng dòng ra dự kiến]]. Dạng giao dịch chính là [[repurchase-agreement|hợp đồng mua lại (repo)]], repo đảo chiều và các giao dịch tài trợ chứng khoán khác (basel_lcr, LCR40, Secured funding run-off, 40.46, d.1007). Ba trang ghi cách LCR xử lý khối này: giả định của kịch bản về việc giao dịch nào còn quay vòng được, ở trang [[the-lcr-scenario-assumes-only-hqla-backed-or-public-counterparty-secured-funding-rolls-over]]; bảng [[run-off-rate|tỷ lệ run-off]] theo tài sản bảo đảm, ở trang [[secured-funding-run-off-rates-mirror-the-lcr-haircut-of-the-pledged-collateral]]; và hai dạng giao dịch được quy về tài trợ có bảo đảm, là hoán đổi tài sản bảo đảm ở trang [[collateral-swaps-are-treated-as-repo-or-reverse-repo-in-the-lcr]] và vị thế [[short-selling|bán khống]] của khách hàng ở trang [[customer-short-positions-are-treated-as-secured-funding-because-the-customer-controls-them]]. Vế dòng vào có bảng đối xứng cho các giao dịch cho vay có bảo đảm, ở trang [[secured-lending-inflow-rates-mirror-secured-funding-run-off-rates-by-collateral-level]].
