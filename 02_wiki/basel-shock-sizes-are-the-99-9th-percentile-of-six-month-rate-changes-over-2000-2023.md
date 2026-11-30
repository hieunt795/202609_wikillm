---
title: basel-shock-sizes-are-the-99-9th-percentile-of-six-month-rate-changes-over-2000-2023
type: concept
tags: [basel, irrbb, interest-rate-shocks, calibration, formula]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
drives: [basel-shock-sizes-are-floored-at-100-bp-capped-at-400-500-300-bp-and-rounded-to-25-bp, basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]
contrasts: [tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent]
related: [current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies, irrbb-stress-testing-uses-severe-plausible-scenarios-and-reverse-stress-tests]
---

Theo chương SRP98 hiện hành của Basel Framework, cỡ cú sốc song song, ngắn hạn và dài hạn của mỗi đồng tiền là phân vị 99,9 của giá trị tuyệt đối mức thay đổi lãi suất trong 6 tháng, tính trên chuỗi lãi suất hằng ngày từ 3/1/2000 đến 29/12/2023 (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.67–98.70, d.1282–1308). Kết quả này là đầu vào của [[basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes|sáu kịch bản sốc chuẩn]]: SRP31 dùng sáu kịch bản cho rủi ro chênh lệch song song và phi song song trên EVE, và hai kịch bản cho NII (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.66, d.1280). Lời này nằm trong phần không đánh dấu sửa đổi của bản tham vấn năm 2026, tức là lời đang có hiệu lực.

Quy trình có sáu bước; bốn bước đầu tính cỡ cú sốc thô. Bước 1 lập chuỗi lãi suất hằng ngày $R_{k,c}$ của đồng tiền $c$ ở chín kỳ hạn $k$ = 3 tháng, 6 tháng, 1, 2, 5, 7, 10, 15 và 20 năm (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.67, d.1282). Bước 2 tính mức thay đổi trên cửa sổ trượt $h$ = 6 tháng, tức 125 ngày (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.68, d.1286–1288):

$$\Delta R_{k,c}(t) = R_{k,c}(t) - R_{k,c}(t-h)$$

Bước 3 lấy bình quân mức thay đổi trên các kỳ hạn thuộc từng kịch bản $i$, với $N_i$ là số kỳ hạn (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.69, d.1290–1302):

$$\Delta R_{i,c}(t) = \frac{1}{N_i}\sum_{k}\Delta R_{k,c}(t)$$

Kịch bản song song dùng cả chín kỳ hạn, kịch bản ngắn hạn dùng 3 tháng, 6 tháng và 1 năm, kịch bản dài hạn dùng 10, 15 và 20 năm. Bước 4 lấy phân vị 99,9 của giá trị tuyệt đối chuỗi bình quân đó trong giai đoạn 2000–2023 (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.70, d.1306–1308):

$$S_{i,c} = P_{99.9}\left(\left|\Delta R_{i,c}(t)\right|\right)$$

Vì lấy giá trị tuyệt đối, cùng một con số dùng cho cả chiều tăng và chiều giảm. Hai bước còn lại chặn và làm tròn $S_{i,c}$, ở trang [[basel-shock-sizes-are-floored-at-100-bp-capped-at-400-500-300-bp-and-rounded-to-25-bp]]. Dù lấy ở phân vị 99,9, cú sốc chuẩn vẫn được SRP31 xếp riêng khỏi kịch bản căng thẳng lịch sử và giả định, loại mà SRP31 mô tả là thường nặng hơn kịch bản sốc (basel_irrbb_cd2026, SRP31, Principle 4, 31.30, d.284); phần đó nằm ở trang [[irrbb-stress-testing-uses-severe-plausible-scenarios-and-reverse-stress-tests|stress test IRRBB]].

Cách tính này khác cách mà [[tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent|TT83 cho ngân hàng Việt Nam tự tính]]: TT83 lấy lãi suất bình quân 16 năm ở cùng chín kỳ hạn rồi nhân 60%, 85% hoặc 40%, tức đo theo mức lãi suất chứ không theo biến động của nó. Hai cách dùng cùng chín kỳ hạn và cùng sàn, trần. Bảng cỡ cú sốc của hai giai đoạn hiệu chỉnh được đặt cạnh nhau ở trang [[current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]].
