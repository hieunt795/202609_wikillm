---
title: basel-short-rate-shock-decays-exponentially-with-tenor-and-rotation-shocks-combine-short-and-long-shocks
type: concept
tags: [basel, irrbb, interest-rate-shocks, yield-curve, formula]
sources: [basel_srp31, basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
part_of: [basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]
analogous: [tt83-six-shock-scenarios-combine-parallel-short-and-long-shocks-with-a-4-year-exponential-decay]
related: [interest-rate-gap-risk-stems-from-repricing-timing-mismatches, current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]
---

SRP31 biến ba tham số cú sốc của mỗi đồng tiền $c$ ở [[basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes|Table 2]] thành mức thay đổi lãi suất phi rủi ro tức thời tại điểm giữa $t_k$ của từng khung kỳ hạn (basel_srp31, SRP31, 31.91, d.411–431). Cú sốc song song cộng hoặc trừ cùng một mức ở mọi khung. Cú sốc ngắn hạn lớn nhất ở kỳ hạn ngắn nhất và tắt dần về 0 ở kỳ hạn dài nhất, qua hệ số định dạng $S_{short}$ với $x = 4$. Cú sốc dài hạn lớn nhất ở kỳ hạn dài nhất, với hệ số $S_{long}$ là phần bù của $S_{short}$, và chỉ dùng trong hai kịch bản xoay:

$$\Delta R_{parallel,c}\left(t_k\right) = \pm\overline{R}_{parallel,c}$$

$$\Delta R_{short,c}\left(t_k\right) = \pm\overline{R}_{short,c} \cdot S_{short}\left(t_k\right) = \pm\overline{R}_{short,c} \cdot e^{\frac{-t_k}{x}}$$

$$\Delta R_{long,c}\left(t_k\right) = \pm\overline{R}_{long,c} \cdot S_{long}\left(t_k\right) = \pm\overline{R}_{long,c} \cdot \left(1 - e^{\frac{-t_k}{x}}\right), \qquad S_{long}\left(t_k\right) = 1 - S_{short}\left(t_k\right)$$

Hai kịch bản xoay cấu trúc kỳ hạn, dốc và phẳng, cộng cú sốc ngắn và dài theo trị tuyệt đối với các hệ số cố định (basel_srp31, SRP31, 31.91, d.427–431). Nguồn viết chỉ số dưới của kịch bản dốc là "steepner":

$$\Delta R_{steepener,c}\left(t_k\right) = -0.65 \cdot \left|\Delta R_{short,c}\left(t_k\right)\right| + 0.9 \cdot \left|\Delta R_{long,c}\left(t_k\right)\right|$$

$$\Delta R_{flattener,c}\left(t_k\right) = +0.8 \cdot \left|\Delta R_{short,c}\left(t_k\right)\right| - 0.6 \cdot \left|\Delta R_{long,c}\left(t_k\right)\right|$$

Tham số $x$ ở mẫu số quyết định tốc độ tắt dần; nó bằng 4 cho phần lớn đồng tiền, trừ khi cơ quan giám sát quốc gia quyết khác (basel_srp31, SRP31, 31.91 chú thích 8, d.433). $t_k$ là điểm giữa của khung thứ $k$, $t_K$ là điểm giữa của khung cuối $K$; khung chuẩn hoá có 19 khung, nhưng cách tính dùng được cho số khung bất kỳ. Ví dụ của SRP31 với $K = 19$, $t_K = 25$ năm và khung $k = 10$ có $t_k = 3{,}5$ năm cho $S_{short} = e^{-3{,}5/4} = 0{,}417$; cú sốc ngắn +100 bp làm lãi suất ở kỳ hạn đó tăng 41,7 bp (basel_srp31, SRP31, 31.92, d.437). Với cú sốc ngắn và dài cùng 100 bp như đồng yên Nhật, kịch bản dốc cho $-0{,}65 \times 100 \times 0{,}417 + 0{,}9 \times 100 \times (1 - 0{,}417) = +25{,}4$ bp, kịch bản phẳng cho $+0{,}8 \times 100 \times 0{,}417 - 0{,}6 \times 100 \times (1 - 0{,}417) = -1{,}6$ bp tại cùng điểm (basel_srp31, SRP31, 31.92, d.438–439).

Công thức và hệ số trùng với công thức TT83 ở trang [[tt83-six-shock-scenarios-combine-parallel-short-and-long-shocks-with-a-4-year-exponential-decay]], kể cả $x = 4$. Hai kịch bản song song đo [[interest-rate-gap-risk-stems-from-repricing-timing-mismatches|rủi ro chênh lệch]] song song, bốn kịch bản còn lại đo phần phi song song.

SRP31 hiện hành giữ nguyên công thức, các hệ số −0,65, 0,9, +0,8, −0,6, giá trị $x = 4$ và ba ví dụ 41,7 bp, +25,4 bp, −1,6 bp; chỉ ký hiệu đổi: tham số Table 2 viết là $\bar{S}_{shocktype,c}$, mức sốc là $\Delta S$, hệ số định dạng là $\alpha_{short}$ và $\alpha_{long} = 1 - \alpha_{short}$ (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, 31.95–31.96, d.652–682). Ví dụ với đồng yên vẫn đúng vì JPY giữ 100/100/100 bp trong bảng hiện hành. Thay số khác của bảng hiện hành thì kết quả đổi theo; ví dụ tính minh hoạ: EUR có cú sốc ngắn hạn 350 bp, nên tại $t_k = 3{,}5$ năm cú sốc ngắn tăng là $350 	imes 0{,}417 \approx 146$ bp, so với $250 	imes 0{,}417 \approx 104$ bp theo bảng năm 2019 ở trang [[current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]].
