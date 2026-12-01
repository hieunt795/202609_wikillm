---
title: compulsory-reserves-count-in-the-one-week-buffer-but-only-excess-reserves-in-the-one-month-buffer
type: concept
tags: [liquidity-risk-management, liquidity-buffer, reserve-requirements, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-buffer-core-is-cash-and-assets-both-central-bank-eligible-and-liquid-in-private-markets]
governed_by: [required-reserves, reserve-requirement-system-specifications-and-averaging]
related: [two-tier-liquidity-buffer-sets-total-size-by-the-one-month-need-and-composition-by-the-one-week-need]
---

CEBS cho tính tiền gửi tại ngân hàng trung ương vào [[liquidity-buffer-core-is-cash-and-assets-both-central-bank-eligible-and-liquid-in-private-markets|lõi đệm thanh khoản]] theo loại chế độ dự trữ và theo tầng thời gian (cebs_liquidity_buffers, §3, đoạn 58, d.202). Đặc thù facility của từng ngân hàng trung ương cần được xét tới (take account of): có nơi dùng chế độ dự trữ tự nguyện, có nơi dùng [[required-reserves|dự trữ bắt buộc]] tối thiểu (cebs_liquidity_buffers, §3, đoạn 58, d.202). Với chế độ dự trữ tự nguyện, toàn bộ dự trữ tại ngân hàng trung ương được tính vào đệm (cebs_liquidity_buffers, §3, đoạn 59, d.204).

Với dự trữ bắt buộc, ngân hàng xét dự trữ dùng được trong khoảng thời gian nào. Trong tầng ngắn, tối thiểu một tuần, toàn bộ tiền gửi qua đêm tại ngân hàng trung ương, kể cả phần dự trữ bắt buộc, được tính vào đệm. Trong tầng dài, tối thiểu một tháng, chỉ phần tiền vượt mức dự trữ bắt buộc được tính (cebs_liquidity_buffers, §3, đoạn 60, d.208). Hai tầng này là hai tầng của [[two-tier-liquidity-buffer-sets-total-size-by-the-one-month-need-and-composition-by-the-one-week-need|đệm hai tầng]]. Lý do suy từ đoạn nguồn: dùng dự trữ bắt buộc trong vài ngày có thể bù lại trước khi kỳ duy trì kết thúc, còn dùng nó cả tháng thì ngân hàng vi phạm yêu cầu; suy luận này là của trang.

Dùng dự trữ bắt buộc trong tầng ngắn kèm điều kiện: ngân hàng lập sẵn kế hoạch hành động để đưa dự trữ về đúng mức (regularise the reserve requirements), và đặt điểm kích hoạt chính thức cho kế hoạch đó (cebs_liquidity_buffers, §3, đoạn 60, d.208). Thời điểm kích hoạt tùy cơ chế [[reserve-requirement-system-specifications-and-averaging|bình quân hoá dự trữ]]. Không có cơ chế bình quân thì kế hoạch dùng khi đã vi phạm yêu cầu dự trữ. Có cơ chế bình quân thì kế hoạch dùng sớm hơn, ngay khi rủi ro vi phạm bắt đầu xuất hiện (cebs_liquidity_buffers, §3, đoạn 60, d.208).
