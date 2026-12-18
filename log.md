# Log

> Nhật ký append-only, mỗi operation đúng 1 mục. Định dạng và danh sách `<op>`: `00_schema.md` §12. Lấy 5 mục gần nhất: `grep "^## \[" log.md | tail -5`.
>
> Lý do các quyết định: `decisions.md`. Mục có giờ `00-00-00` là mục cũ không lưu giờ. Bản log đầy đủ trước khi rút gọn: `git show e2adb7a:log.md`.

## [2026-09-12:00-00-00] ingest | imf_macro_accounting Ch.2 cụm A — đại lượng hạch toán quốc gia
- 14 trang mới: khung SNA, value added, GDP (3 trang), GNI, GNDI, absorption, tiết kiệm quốc gia, 3 đồng nhất thức đối ngoại
- 6 stub: current-account-balance, depreciation, final-consumption, gross-investment, inflation, mps-material-product-system
- Còn lại: Ch.2 cụm B–G

## [2026-09-12:00-00-00] ingest | imf_macro_accounting Ch.2 cụm B + C — đo lường chuyển đổi, lạm phát
- Nâng 2 stub lên draft: mps-material-product-system, inflation
- 8 trang mới: 3 trang đo lường chuyển đổi, 5 trang lạm phát (lõi, quán tính, phân loại, cú sốc giá, Laspeyres/Paasche)
- Còn lại: Ch.2 cụm D–G

## [2026-09-12:00-00-00] ingest | imf_macro_accounting Ch.2 cụm D + E — lao động, chính sách giá và thu nhập
- 10 trang mới: real-wages, trần tăng lương, unemployment-rate, nairu, types-of-unemployment, price-liberalization, hội tụ giá, incomes-policy, 2 trang kiểm soát lương
- Còn lại: Ch.2 cụm F–G

## [2026-09-12:00-00-00] ingest | imf_macro_accounting Ch.2 cụm F + G — case Ba Lan, khung SNA chi tiết
- 12 trang mới: 6 case Ba Lan 1989–94, 6 trang khung SNA; system-of-national-accounts-sna thành hub
- Ch.2 xong 7/7 cụm; còn 4 stub

## [2026-09-12:00-00-00] ingest | imf_macro_accounting Ch.2 — bồi đắp, gỡ 4 stub
- 4 stub lên draft bằng vật liệu sẵn có trong Ch.2: final-consumption, gross-investment, depreciation, current-account-balance
- 1 trang mới: leakages-equal-injections-in-the-circular-flow; thêm backlink cho 9 trang
- Wiki: 51 trang, 0 stub, 0 link chết, 0 trang mồ côi

## [2026-09-14:00-00-00] schema | batch 7 issue audit
- Thêm: index §Sources, bản đồ chunk nguồn dài (§10), chú thích vị trí (§7.5), ngưỡng nguồn dài, `_inbox.md` (§11), tiêu chí lint *Nhiễu OCR*, trường `reviewed:` tuỳ chọn
- Nợ: 51 trang chưa có chú thích §7.5, không backfill

## [2026-09-14:00-00-00] schema | đính chính — trạng thái ingest chuyển sang 03_state/
- Hoàn nguyên ngoại lệ vừa khoét vào luật `01_sources/` bất biến; tạo `03_state/imf_macro_accounting.md`

## [2026-09-14:00-00-00] lint | 51 trang — audit Karpathy + Evergreen
- 4 lỗi: lệnh grep backlink sai; alias `[[a|b]]` chưa định nghĩa; 0/51 trang có chú thích §7.5; 16/37 tag chỉ dùng 1 lần
- 3 khoảng trống: chưa query lần nào; mọi trang kẹt ở `draft`; chưa có git
- Sạch: 0 link chết, 0 mồ côi, 0 heading, 51/51 title đúng quy ước, 0 lỗi OCR

## [2026-09-14:00-00-00] repo | publish — commit đầu cho github.com/hieunt795/202609_wikillm
- Không commit `01_sources/` (bản quyền IMF); bù bằng `03_state/_sources_manifest.md` (SHA-256), thêm `README.md`, `.gitignore`
- Người dùng tự push từ máy

## [2026-09-15:19-10-02] repo | rollback về e2adb7a (51 trang)
- Hoàn tác `34751e1` (ingest Ch.1 + Ch.3, 117 trang, cùng hook/skill mới); bản đó giữ ở tag `ch3-snapshot`
- 17 mục log của nhánh đó: `git show ch3-snapshot:log.md`

## [2026-09-15:19-17-18] lint | 51 trang — audit Karpathy + Evergreen trên e848dc1
- 8 lỗi tài liệu/công cụ (A1–A8), 6 vấn đề cơ chế (B1–B6)
- Báo cáo: `Claude outputs/audit-2026-09-15-e848dc1.md` (không commit)

## [2026-09-15:19-40-23] schema | batch xử lý audit e848dc1
- Hook lấy lại từ `ch3-snapshot` (`--all`, link chết, mồ côi); lint sửa lệnh grep, thêm 3 tiêu chí; thêm skill `promote`; ingest thêm bước 0 duyệt ý chính
- Schema: alias §6, ngôn ngữ title §3, không có trang tóm tắt nguồn §2, phân vai vòng đời §9, định dạng log §12; sửa 5 tham chiếu chết và ví dụ lỗi thời
- Log viết lại theo §12; thêm `decisions.md`; README, `.gitignore` (`Claude outputs/`)

## [2026-09-15:19-40-23] ingest | 5 stub từ nợ stub của audit
- Tạo: cpi, exchange-rate, hyperinflation, indexation, subsidies; chèn 17 link từ 14 trang cũ (không nâng `last_updated`)
- Bỏ `fiscal-deficit`: chỉ 1 trang nhắc thâm hụt ngân sách (ghi ở `_inbox.md`)
- Wiki: 56 trang (51 draft + 5 stub); `--all` sạch

## [2026-09-15:20-04-31] schema | cho phép model tự review
- Thêm cặp `reviewed` + `reviewed_by: user|model` (§1, §9); hook kiểm cặp trường; skill mới `/review`; op `review` vào §12
- Lý do: `decisions.md` mục "Cho phép model tự review trang"

## [2026-09-15:20-04-31] review | 5 trang hub
- Đạt, chỉ thêm chú thích: gndi
- Đã sửa claim theo nguồn: gdp (khấu hao làm GDP đánh giá cao *sản lượng*, không phải *năng lực tăng thêm*); production-income-… (bỏ "tín hiệu chất lượng thống kê" nguồn không nói, thêm sai số dồn vào thặng dư); the-saving-investment-gap-… (lý do tách khu vực viết lại theo nguồn); system-of-national-accounts-sna (bỏ "trong nước", "không gắn một trường phái")
- 5/5 trang có chú thích §7.5, `reviewed_by: model`; `--all` sạch

## [2026-09-15:20-17-49] schema | chuẩn bị ingest Ch.3
- Phục hồi §2 *ưu tiên lý luận trước tường thuật*; bản đồ chunk chia Ch.3 thành cụm A–E, bối cảnh Ba Lan và Exercises/phụ lục đánh bỏ qua
- Lý do: `decisions.md` mục "Ch.3 chỉ ingest phần lý luận"

## [2026-09-15:20-17-49] ingest | imf_macro_accounting Ch.3 cụm A — khung kế toán tài khoá GFS
- 11 trang mới: government-finance-statistics-gfs (hub), general-government, conventional-fiscal-deficit, cơ sở tiền mặt, nợ đọng, thu, viện trợ, cho vay ròng, tái cấp vốn ngân hàng, tư nhân hoá, quỹ ngoài ngân sách/đối ứng
- Nối sang Ch.2: 4 link mới từ trang cũ (không nâng last_updated); mục inbox stub fiscal-deficit đóng vì đã có conventional-fiscal-deficit
- Còn lại: Ch.3 cụm B–E

## [2026-09-15:20-23-39] ingest | imf_macro_accounting Ch.3 cụm B — thước đo và tài trợ thâm hụt
- 13 trang mới: 6 trang thước đo (S−I chính phủ, chọn thước đo, PSBR, cán cân thường xuyên, primary, operational), 5 trang tài trợ (hub + 4 kênh), seigniorage, trần thuế lạm phát
- 3 stub: central-bank, reserve-money, crowding-out; cập nhật payments-arrears-… (nợ đọng là tài trợ cưỡng ép)
- Còn lại: Ch.3 cụm C–E

## [2026-09-15:20-27-59] ingest | imf_macro_accounting Ch.3 cụm C — nợ công và tính bền vững
- 9 trang mới: fiscal-sustainability (hub), động học nợ, hai chế độ r−g, ổn định nợ, khả năng thanh toán, 3 chỉ số bền vững, nợ cao, Ricardian equivalence, nợ đọng chi tiêu
- 1 stub: real-interest-rate; thêm link từ 4 trang cụm B
- Còn lại: Ch.3 cụm D–E

## [2026-09-15:20-31-38] ingest | imf_macro_accounting Ch.3 cụm D — phân tích thu
- 6 trang mới: tăng thu chắp vá, tax-elasticity, độ nổi, độ trễ thu khi lạm phát cao, nỗ lực thuế, tanzi-diagnostic-test
- Nối sang cụm A–B (thu, thâm hụt, tài trợ nước ngoài, cán cân thường xuyên)
- Còn lại: Ch.3 cụm E

## [2026-09-15:20-36-05] ingest | imf_macro_accounting Ch.3 cụm E — phân tích chi; Ch.3 phần lý luận xong
- 12 trang mới (khung chi, 3 vấn đề chi, vai trò nhà nước, lương, bảo dưỡng, tiêu chí trợ cấp, đầu tư công, lưới an sinh, bán tài khoá, phong toả chi, tác động vĩ mô, vòng chi–lạm phát–thu); nâng stub subsidies; 1 stub public-goods
- Ch.3 tổng cộng 51 trang mới + 5 stub; 39/201 cạnh đi ra ngoài khối Ch.3 (bản snapshot: 29/386)
- Còn lại: Ch.1, Ch.4, Ch.5, Ch.6; Modern Money Mechanics

## [2026-09-15:23-44-16] review | 5 trang
- Đạt sau khi sửa: gross-national-saving, absorption, current-account-balance, the-private-sector-resource-gap-must-be-financed-by-other-sectors, inflation
- Claim sai/không có nguồn: tiết kiệm Ba Lan sụt "không phải do tiêu xài" (d.1206 nói có); đánh đổi mức sống/năng lực tương lai; tách khu vực là "cách duy nhất" chẩn đoán CAB; giá tương đối là "tín hiệu" CSTT không nên xử lý
- Giữ lại: không; ghi `_inbox.md` mâu thuẫn trong nguồn về tiết kiệm Ba Lan 1992 cho lượt cụm F

## [2026-09-15:23-49-06] review | 5 trang
- Đạt nguyên trạng (chỉ thêm chú thích): a-one-time-price-shock-becomes-inflation-only-if-monetary-policy-accommodates-it, current-account-deficit-means-absorption-exceeds-national-income
- Đạt sau khi sửa: gni (GDP đo theo "lãnh thổ" → nguồn nói theo cư trú; bỏ ý nợ/lao động nước ngoài làm lệch chẩn đoán); depreciation (bỏ ý sai lệch so sánh quốc tế; tách lý do dùng số gộp cho GDP và cho tiết kiệm); final-consumption (bỏ ý "không thể chọn riêng một vế")
- Giữ lại: không

## [2026-09-15:23-52-17] review | 5 trang
- Đạt sau khi sửa: gross-investment (bỏ "nén đầu tư khác bản chất nén tiêu dùng"), incomes-policy (thêm giả định tỷ trọng lương/GDP không đổi; bỏ "chỉ mua thời gian"), institutional-sectors-in-the-sna (sửa quan hệ nhân quả ROW), types-of-inflation (bỏ "mỗi nguyên nhân một công cụ"; "hầu hết" → "thường")
- Sửa bổ sung inflation (lượt trước bỏ sót câu "phân loại để chọn công cụ" không có nguồn)
- Giữ lại: measured-gdp-covers-only-what-markets-price — title không khớp nội dung, ghi `_inbox.md`

## [2026-09-15:23-56-40] review | 6 trang
- Đổi tên measured-gdp-covers-only-what-markets-price → measured-gdp-is-an-imperfect-gauge-of-output-and-welfare (người dùng chốt; 5 link + index cập nhật; mục inbox đóng), sửa câu mở đầu và "phải ước lượng" → "vẫn tính nhưng đo không chính xác"; đạt
- Đạt nguyên trạng: polands-output-collapse-1990-91-came-from-three-distinct-causes. Đạt sau khi sửa: a-real-output-index-… ("không phải chuyện thống kê thuần tuý"), gdp-deflator (bỏ "quan trọng nhất"; thêm điều kiện "trực tiếp, ngắn hạn" cho giá nhập khẩu), inertial-inflation-… (bỏ "thắt cầu phải trả giá bằng sản lượng"; "lập luận chính" → "lý do đầu tiên"), laspeyres-and-paasche-… (bỏ "không nên đọc con số đơn lẻ như sự thật")
- Giữ lại: không

## [2026-09-16:00-12-21] ingest | imf_macro_accounting Ch.2 cụm A1 (viết lại) — SNA, khu vực, đại lượng hạch toán
- Viết mới từ nguồn 12 trang (giữ title): SNA, value-added, final-consumption, gross-investment, depreciation, absorption, gdp, ba cách đo GDP, leakages, gni, gndi, gross-national-saving; 1 trang mới: macroeconomic-analysis-divides-the-economy-into-five-main-sectors
- 2 stub: macroeconomic-sectors, net-exports; bản đồ chunk: tách A1/A2, chuyển d.1011–1017 sang cụm C, B–G về `[ ]`
- Còn lại Ch.2: A2, B–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-18-49] ingest | imf_macro_accounting Ch.2 cụm A2 (viết lại) — đồng nhất thức đối ngoại, GDP thực, giới hạn đo GDP
- Viết mới từ nguồn 6 trang (giữ title): GNDI − A = CAB, S − I = CAB, khoảng chênh khu vực tư (nối macroeconomic-sectors), real-gdp, gdp-deflator (chưa gồm phần so với CPI), measured-gdp-…
- current-account-balance hạ draft → stub, chờ Ch.4 (decisions.md)
- Còn lại Ch.2: B–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-24-22] ingest | imf_macro_accounting Ch.2 cụm B (viết lại) — đo lường trong kinh tế chuyển đổi, MPS
- Viết mới từ nguồn 4 trang (giữ title): mps-material-product-system, transition-statistics-…, a-real-output-index-…, to-what-extent-was-polands-output-decline-1990-91-overstated
- 2 trang mới: mps-counts-only-output-of-the-material-sphere, converting-mps-net-material-product-to-gdp-requires-four-adjustments
- Còn lại Ch.2: C–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-28-45] ingest | imf_macro_accounting Ch.2 cụm C (viết lại) — lạm phát và chỉ số giá
- Viết mới từ nguồn 6 trang (giữ title): inflation, lạm phát lõi, cú tăng giá một lần, types-of-inflation, lạm phát quán tính, Laspeyres/Paasche
- Nâng cpi stub → draft; 1 trang cầu nối mới cpi-and-the-gdp-deflator-differ-…; cập nhật gdp-deflator trỏ sang trang cầu nối
- Còn lại Ch.2: D–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-31-56] ingest | imf_macro_accounting Ch.2 cụm D (viết lại) — lương thực, thất nghiệp
- Viết mới từ nguồn 5 trang (giữ title): real-wages, real-wage-growth-is-bounded-by-productivity-growth, unemployment-rate, nairu, types-of-unemployment
- 2 trang mới: discouraged-workers-make-the-unemployment-rate-understate-joblessness, full-employment-does-not-mean-zero-unemployment
- Còn lại Ch.2: E–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-35-38] ingest | imf_macro_accounting Ch.2 cụm E (viết lại) — chính sách giá và thu nhập
- Viết mới từ nguồn 5 trang (giữ title): price-liberalization, price-convergence-… (gộp tỷ giá thực d.1146), incomes-policy, designing-wage-controls-…, wage-controls-lose-effectiveness-… (thêm d.1224)
- 1 trang mới: open-trade-and-a-convertible-currency-…; 1 stub: soft-budget-constraint; nối lại trang case giá Ba Lan (tránh mồ côi)
- Còn lại Ch.2: F–G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-40-41] ingest | imf_macro_accounting Ch.2 cụm F (viết lại) — case Ba Lan 1989–94
- Viết mới từ nguồn 6 trang case (giữ title); 1 trang mới: polish-real-wages-stabilized-but-lagged-productivity-gains
- ⚠️ Conflict trên polish-national-saving-…: tiết kiệm 1992 (d.1206 so với d.1204 + Table 2.3 d.1407); đóng mục inbox tương ứng
- Còn lại Ch.2: G (bản gốc ở tag ch2-snapshot)

## [2026-09-16:00-46-02] ingest | imf_macro_accounting Ch.2 cụm G (viết lại) — khung SNA chi tiết; Ch.2 viết lại xong
- Viết mới từ nguồn 6 trang (giữ title); 2 trang mới: sna-transactions-are-goods-and-services-distributive-or-financial, polands-1992-sna-accounts-… (⚠️ Conflict d.1609 so với Table 2.3)
- Ch.2 viết lại xong 8/8 cụm; không còn trang thiếu chú thích §7.5 → đóng mục nợ trong inbox
- Còn lại: Ch.1, Ch.4, Ch.5, Ch.6; Modern Money Mechanics

## [2026-09-16:00-50-57] lint | 125 trang
- Bước 0 sạch; 2 Conflict (người dùng hoãn), 4 khái niệm chưa có trang, 1 cặp nghi trùng, 3 vi phạm title, 11 nợ stub; 0 OCR, stale, Atomic, mồ côi
- 101 trang đủ điều kiện stable (55 Ch.2, 46 Ch.3), chưa trang nào qua review; 2 mục inbox đề xuất xoá
- Báo cáo: Claude outputs/lint-2026-09-16.md

## [2026-09-16:00-58-12] schema | xử lý lint 2026-09-16 (phần không phải ingest)
- §8 luật 1: title phủ định hợp lệ (người dùng chốt, decisions.md); lint bỏ tiêu chí title phủ định; giữ nguyên 2 title phủ định
- Viết lại câu stub macroeconomic-sectors (tập trung tương tác); chèn 5 link (lưới an sinh ×2, soft-budget-constraint ×3), không nâng last_updated
- Inbox: xoá 2 mục; ghi chú conflict Ch.1 chuyển vào dòng Ch.1 của 03_state

## [2026-09-16:01-08-46] ingest | imf_macro_accounting — khái niệm từ lint 2026-09-16 (đa chương)
- 4 trang mới: balance-of-payments, state-owned-enterprises, aggregate-demand, nominal-anchor; nâng 6 stub lên draft: indexation, exchange-rate, crowding-out, real-interest-rate, public-goods, hyperinflation
- Vật liệu Ch.2–Ch.3, cộng trích lẻ có ghi rõ chương từ Ch.1, Ch.4, Ch.5, Ch.6 (ghi dải dòng vào 03_state); chèn 12 link tới trang mới (không nâng last_updated)
- Còn lại: Ch.1, Ch.4, Ch.5, Ch.6 (ingest trọn chương); Modern Money Mechanics; stub chờ: central-bank, reserve-money, net-exports, current-account-balance, macroeconomic-sectors, soft-budget-constraint

## [2026-09-16:08-17-02] ingest | imf_macro_accounting Ch.4 cụm A — khung khái niệm BOP
- 8 trang mới (double-entry, transfers, net-errors-and-omissions, flow-vs-stock, valuation, unit-of-account, NIIP, BPM5) + merge 3 trang (balance-of-payments, residency-in-the-sna, sna-accrual-double-entry)
- Ch.4 (158 KB) tự vượt ngưỡng nguồn dài, chia 6 cụm A–F trong `03_state/imf_macro_accounting.md`; cụm A xong
- Còn lại: cụm B (phân loại chuẩn BOP, d.3551–3648) → E (dự trữ), cụm F (case Ba Lan) tuỳ tình trạng minh chứng

## [2026-09-16:08-25-54] ingest | imf_macro_accounting Ch.4 cụm B — phân loại chuẩn BOP
- current-account-balance nâng stub→draft; 7 trang mới (tiêu chí phân loại, gộp/ròng, 4 nhóm tài khoản tài chính, dự trữ là flow không phải stock, giao dịch IMF, tài trợ ngoại lệ, chất lượng dữ liệu kinh tế chuyển đổi)
- Merge: balance-of-payments, balance-of-payments-manual-fifth-edition, transition-statistics-understate-private-sector-growth
- Còn lại Ch.4: cụm C (phân tích vị thế đối ngoại, d.3649–3829) → F (case Ba Lan)

## [2026-09-16:08-34-02] ingest | imf_macro_accounting Ch.4 cụm C — phân tích vị thế đối ngoại
- 12 trang mới: đường chia trên/dưới vạch, trade-balance, overall-balance, CAB=ΔFI+ΔRES, học thuyết Lawson, CA theo chế độ tỷ giá, solvency/sustainability vãng lai, cơ cấu thương mại, chiến lược hướng ngoại, trade bias (ERP), assessing-exchange-rate
- Merge: exchange-rate, current-account-deficit-means-absorption-exceeds-national-income
- Bỏ qua d.3816–3829 (Services/Income/Transfers chi tiết, ít giá trị mới) và bảng Ba Lan 4.3/4.4 (§2). Còn lại Ch.4: cụm D (nợ nước ngoài, FDI, d.3830–3938) → F

## [2026-09-16:08-36-45] schema | công thức trình bày bằng $$...$$, không lẫn văn xuôi
- 00_schema.md §7 luật 4: thêm quy ước đồng nhất thức/công thức dùng khối $$...$$ hoặc $...$, người dùng chốt
- Sửa 3 trang vừa ghi trong lượt Ch.4 cụm C: current-account-balance-equals-the-change-in-net-foreign-assets, trade-bias-is-measured-by-..., current-account-deficit-means-absorption-exceeds-national-income
- Ghi nợ vào _inbox.md: các trang công thức cũ (Ch.2/Ch.3) ghi trước quy ước này chưa được sửa

## [2026-09-16:08-47-16] ingest | imf_macro_accounting Ch.4 cụm D — tài khoản vốn/tài chính và nợ nước ngoài
- 8 trang mới: nguồn tài trợ CAB=FDI+NFB+ΔRES, chuỗi lựa chọn chính sách tài trợ thâm hụt, định nghĩa nợ gộp, phương trình động thái nợ (D_t=D_{t-1}+B_t-A_t), 3 tỷ số gánh nặng nợ, bền vững nợ nước ngoài (Box 4.9), FDI không tạo nợ (Box 4.10), động lực vốn chính phủ vs tư nhân
- Merge: functional-categories-of-the-financial-account, external-deficit-financing-is-limited-by-reserves-and-creditworthiness
- Còn lại Ch.4: cụm E (dự trữ và tài trợ, d.3939–4032) → cụm F (case Ba Lan, tuỳ minh chứng)

## [2026-09-16:08-52-23] ingest | imf_macro_accounting Ch.4 cụm E — dự trữ và tài trợ
- 6 trang mới: NFA hệ thống ngân hàng, dùng dự trữ tài trợ thâm hụt tạm thời, 4 rủi ro luồng vốn vào lớn (Box 4.11), dự trữ đủ phụ thuộc độ tin cậy chính sách (case Ba Lan 1991), công thức dự trữ/nhập khẩu, chỉ báo tổn thương tài chính sau Mexico 1994
- Merge: overall-balance-of-payments (định nghĩa đường chia trên/dưới vạch + cách tiếp cận tiền tệ), exceptional-financing-in-the-balance-of-payments (lý do xếp dưới vạch)
- Ch.4 cụm A–E xong. Còn cụm F (case Ba Lan BOP + tỷ giá zloty, d.4033–4076) — chỉ ingest nếu concept A–E còn thiếu minh chứng (§2)

## [2026-09-16:08-57-54] ingest | imf_macro_accounting Ch.4 cụm F — bỏ qua
- Bỏ qua case Ba Lan (BOP, tỷ giá zloty, d.4033–4076): tường thuật, concept A–E đã đủ minh chứng thực tế (case Ba Lan 1991 dự trữ, dữ liệu chuyển đổi), theo §2 ưu tiên lý luận trước tường thuật — người dùng chốt
- Ch.4 coi như xong toàn bộ (cụm A–E ingest, cụm F bỏ qua có ghi chú); index.md và 03_state cập nhật khớp

## [2026-09-16:08-57-54] schema | rà soát công thức/đồng nhất thức toàn wiki theo chuẩn $$...$$
- Sửa định dạng (không đổi nội dung/last_updated) cho 13 trang Ch.2–Ch.3 ghi trước quy ước: absorption, depreciation, gdp, gdp-deflator, gndi, gni, gross-national-saving, real-gdp, production-income-and-expenditure-approaches-yield-the-same-gdp, real-wage-growth-is-bounded-by-productivity-growth, the-saving-investment-gap-equals-the-current-account-balance, public-debt-dynamics-depend-on-the-primary-balance-seigniorage-and-the-interest-growth-gap, the-private-sector-resource-gap-must-be-financed-by-other-sectors, government-saving-investment-gap-approximates-the-overall-fiscal-deficit
- Sửa 1 trang Ch.4 (current-account-monitoring-depends-on-the-exchange-rate-regime)
- Xoá mục nợ tương ứng trong _inbox.md (đã xử lý xong). Hook --all sạch: 169 trang, 0 lỗi, 0 mồ côi

## [2026-09-16:09-16-27] review | Phân biệt đồng tiền định giá / đồng nội tệ trong cụm trang tỷ giá
Sửa 4 trang (unit-of-account-in-the-balance-of-payments, exchange-rate, current-account-monitoring-depends-on-the-exchange-rate-regime, overall-balance-of-payments) để nêu rõ CAB/ΔFI/ΔRES tính theo đồng tiền định giá (đơn vị BOP), không phải đồng nội tệ.
Quy ước ký hiệu $ (Box 5.8, Ch.5) chưa ingest nên chưa đưa vào; chỉ dựa trên d.3508 (Ch.4, đã ingest).

## [2026-09-16:09-26-16] ingest | Trích lẻ từ cụm F (Ch.4) và Ch.1: tốc độ trượt crawling peg, 5 bài học tỷ giá
1 trang mới: the-rate-of-crawl-under-a-crawling-peg-can-be-set-passively-or-actively (d.4067–4070).
Bổ sung bài học 2, 3, 5 (d.514–534, Ch.1) vào exchange-rate; cập nhật index.md và 03_state.

## [2026-09-16:09-39-53] ingest | Ch.5 — đọc toàn chương, tổ chức lại kế hoạch viết theo 4 trục
Đọc bài bản toàn Ch.5 (trừ Exercises). Thay bảng chunk tuần tự A–G bằng 4 batch viết theo chủ đề (W1 cấu trúc/đối tượng, W2 cân đối, W3 cơ chế, W4 đặc thù chuyển đổi + IMF).
Chưa ghi trang nào; 03_state/imf_macro_accounting.md ghi chi tiết dải dòng đã đọc và nội dung từng batch.

## [2026-09-16:09-48-03] ingest | imf_macro_accounting Ch.5 batch W1 — cấu trúc hệ thống tiền tệ
6 trang mới (3 tầng IFS, ngân hàng nhận tiền gửi, quy ước tồn kho/cơ sở tiền mặt, quy đổi tỷ giá cuối kỳ, hợp nhất khác tổng hợp, chức năng tiền, thang đo M1–L) + merge central-bank.
Stub mới: nonbank-financial-institutions, valuation-adjustments-...-of-stocks (link-forward cho W2). Còn W2, W3, W4.

## [2026-09-16:09-53-07] ingest | imf_macro_accounting Ch.5 batch W2 — đồng nhất thức tiền tệ và tỷ giá
7 trang mới (M2=NFA+NDC+OIN_b, liên kết khảo sát tiền tệ–BOP ΔNFA=CAB+ΔFI=-ΔRES, số nhân tiền, lý thuyết số lượng, cầu tiền, lý thuyết cầu tài sản, valuation adjustments Eₜ/VAd) + merge reserve-money + bổ sung real-interest-rate.
Cross-link ngược vào exchange-rate và current-account-monitoring-depends-on-the-exchange-rate-regime, đóng vòng đồng tiền định giá/nội tệ. Còn W3, W4.

## [2026-09-16:09-58-25] ingest | imf_macro_accounting Ch.5 batch W3 — cơ chế vận hành chính sách tiền tệ
7 trang mới: 5 công cụ điều tiết tiền cơ sở, kiểm soát không hoàn toàn, tỷ giá cố định/thả nổi và tự chủ tiền tệ, tiệt trùng + hội đồng tiền tệ, di chuyển vốn hoàn hảo, đô la hoá, đổi mới tài chính.
Cross-link vào real-interest-rate, monetizing-the-deficit-creates-high-powered-money-and-inflation. Còn W4.

## [2026-09-16:10-03-55] ingest | imf_macro_accounting Ch.5 batch W4 — kinh tế chuyển đổi + kỹ thuật IMF, hoàn tất Ch.5
7 trang mới: vòng quay tiền nhảy bậc, thiếu cạnh tranh ngân hàng/thị trường tài chính, nợ đọng liên doanh nghiệp, chính sách tiền tệ lệ thuộc ngân sách, quota/tranche/RPF, NPF=RPF-UFC=Q-H, case số liệu 4 bảng cân đối.
Case Ba Lan F2 (d.5136-5177) bỏ qua theo §2 (đã duyệt cùng batch). Ch.5 hoàn tất cả 4 batch W1-W4 (27 trang mới + 3 merge/bổ sung).

## [2026-09-16:10-19-43] ingest | imf_macro_accounting Ch.6 — flow of funds, hoàn tất chương
Đọc toàn chương (d.5588–5790), phần lớn nội dung ghép 7 cột bảng flow of funds vào các đồng nhất thức đã ingest ở Ch.2/3/4/5.
6 trang mới (cấu trúc ma trận, quy ước ghi sổ, bảng phân giải cột, phương pháp luận, twin deficits, cơ chế truyền dẫn thâm hụt) + 7 cross-link vào trang cũ. Exercises/bảng số liệu Ba Lan bỏ qua theo §2.

## [2026-09-16:10-30-48] ingest | imf_macro_accounting Ch.5 review — cấu trúc bảng cân đối thô
Đọc lại toàn bộ mục liên quan bảng cân đối trong Ch.5 và các trang wiki Ch.5/Ch.6 đã tạo.
3 trang mới: bảng cân đối thô Box 5.1 (nhà chức trách tiền tệ), Box 5.5 (DMB), quy ước ròng/gộp bất đối xứng giữa tín dụng chính phủ và DMB. Ch.6 không có nội dung bảng cân đối (chương flow, không phải stock).

## [2026-09-16:10-33-36] ingest | imf_macro_accounting rà soát toàn bộ Box Ch.5+Ch.6
Kiểm kê đầy đủ Box 5.1–5.10 và Box 6.1–6.4: tất cả đã có trong wiki, trừ Box 5.6/5.7 không trích xuất được từ nguồn (mất bảng khi OCR, không phải lỗ hổng ingest).
1 bổ sung: chi tiết dấu ở Box 6.3 (khoản vay nước ngoài ghi +200/-200 hai phía) vào trang cấu trúc ma trận flow of funds.

## [2026-09-16:10-40-29] ingest | imf_macro_accounting rà soát toàn bộ Table Ch.5+Ch.6
Table 5.1–5.7 và Table 6.2–6.6 (số liệu Ba Lan/Transitia) nằm trong Exercises đã bỏ qua theo §2; phần số liệu Table 6.6 bị lỗi OCR nặng nên không trích số.
1 trang mới từ chú thích Table 6.6 (rõ, không lỗi): cách dung hoà số liệu GFS/NIPA/BOP/tiền tệ khi dựng bảng flow of funds thật, minh chứng cụ thể cho quy ước chọn nguồn đã có.

## [2026-09-16:11-05-53] ingest | imf_macro_accounting Ch.5 bổ sung Box 5.2/5.6 + công thức 5.3–5.5
Tạo 2 trang mới: `the-analytical-monetary-authorities-balance-sheet-groups-items-into-nfa-nda-and-rm` (Box 5.2), `the-analytical-deposit-money-bank-balance-sheet-separates-required-from-excess-reserves` (Box 5.6). Cập nhật `reserve-money` (công thức 5.3, 5.4), `money-supply-equals-net-foreign-assets-plus-net-domestic-assets` (công thức 5.5 + 2 công thức tăng trưởng M2 không đánh số), cùng 3 trang liên quan (link ngược).
Đính chính ghi chú review trước đó về Box 5.6 (OCR không phải lỗ hổng thật) trong `03_state/imf_macro_accounting.md`. Box 5.7 xác nhận không có bảng T-account riêng trong nguồn.

## [2026-09-16:14-06-43] schema | thành phần có tên kinh tế riêng phải có trang wiki riêng (§5 amendment)
Người dùng chốt qua Box 2.1: mọi thành phần trong đồng nhất thức/bảng cân đối/box có tên kinh tế thật phải tách trang riêng, áp dụng hồi tố toàn wiki. Chi tiết: `00_schema.md` §5, `decisions.md`.
Batch 1 (Ch.2, Box 2.1): 11 trang mới + nâng `net-exports` stub→draft + link ngược 6 trang liên quan (gni, gndi, depreciation, final-consumption, production-income-expenditure). Ch.3–Ch.6 còn nợ, sẽ làm ở các lượt sau.

## [2026-09-16:07-21-14] ingest | backfill §5 Ch.3 — thành phần có tên kinh tế riêng (Batch 2)
Áp chính sách §5 (2026-09-16) hồi tố cho Ch.3 (tài khoá/GFS). 8 trang mới: `inflation-tax`, `pure-seigniorage` (phân rã seigniorage Box 3.1); `current-fiscal-deficit` (định nghĩa noun-phrase); `primary-gap`, `medium-term-tax-gap` (Box 3.4); `wages-and-salaries-expenditure`, `government-goods-and-services-expenditure`, `government-capital-expenditure` (4 hạng mục chi tiêu công). Cập nhật link ngược 5 trang liên quan + `index.md` + `03_state/imf_macro_accounting.md`. Quyết định phạm vi (không tách trang): 8 chỉ số Tanzi (Box 3.5), 3 thành phần lưới an sinh (Box 3.6), 3 loại bán tài khoá (Box 3.7) — liệt kê định tính, giữ nguyên trong trang đã có; $NFB_g$/$\Delta NDC_g$/$NB$, $S_g$/$I_g$ — đã có trang cơ chế tương ứng hoặc là ứng dụng khái niệm chung, không tạo trùng lặp. Hook `validate_wiki_page.py --all`: 230 trang, 0 vấn đề, 0 mồ côi.

## [2026-09-16:07-36-16] ingest | backfill §5 Ch.4 — thành phần có tên kinh tế riêng (Batch 3)
Áp chính sách §5 (2026-09-16) hồi tố cho Ch.4 (BOP), đọc lại Box 4.3 (bảng phân loại chuẩn, trước đây coi là "số liệu thô" và bỏ qua — thực ra là bảng cấu trúc có tên hạng mục). 7 trang mới: `goods-in-the-balance-of-payments`, `services-in-the-balance-of-payments`, `income-in-the-balance-of-payments` (tài khoản vãng lai); `capital-account-in-the-balance-of-payments`; `direct-investment`, `portfolio-investment`, `other-investment` (tài khoản tài chính). Cập nhật link ngược 5 trang + `index.md` + `03_state/imf_macro_accounting.md`. Quyết định phạm vi (không tách trang): 4 kỹ thuật exceptional financing (Box 4.4) và các khoản mục con của reserve assets — liệt kê định tính trong trang hub đã có. Hook `validate_wiki_page.py --all`: 237 trang, 0 vấn đề, 0 mồ côi.

## [2026-09-16:07-42-59] ingest | backfill §5 Ch.5 — thành phần có tên kinh tế riêng (Batch 4)
Rà lại bảng cân đối MA/DMB (Box 5.1/5.2/5.5/5.6) và công thức số nhân tiền để tìm khoản mục có tên kinh tế riêng + đủ nội dung phân tích tách trang. 3 trang mới: `required-reserves`, `excess-reserves` (dòng "Dự trữ" trên bảng phân tích DMB, số hạng r/r_d/r_t/r_e trong công thức số nhân tiền); `quasi-money` (QM, số hạng TD trong M2). Cập nhật link ngược 7 trang + `index.md` + `03_state`. Quyết định phạm vi: các khoản mục chi tiết còn lại của Box 5.1/5.2/5.5/5.6 (vàng, SDR, tín phiếu, tiền gửi theo công cụ...) không có elaboration riêng trong nguồn ngoài việc được nêu tên — giữ nguyên liệt kê trong 4 trang bảng cân đối đã có, không tách trang, cùng logic đã áp cho Box 3.5–3.7 (Ch.3) và reserve-assets sub-items (Ch.4). Ch.5 xong; Ch.6 (flow of funds) là chương cuối còn lại. Hook `validate_wiki_page.py --all`: 240 trang, 0 vấn đề, 0 mồ côi.

## [2026-09-16:07-44-33] review | backfill §5 Ch.6 — rà soát, không tạo trang mới (Batch 5, hoàn tất kế hoạch)
Đọc lại toàn bộ cấu trúc bảng flow of funds (7 cột, Box 6.1–6.4, Table 6.1) theo chính sách §5 (thành phần có tên kinh tế riêng phải có trang riêng). Kết luận: không có khoản mục mới cần tách trang — Ch.6 chỉ xếp lại các đồng nhất thức đã ingest từ Ch.2–5 vào một ma trận cột-khu vực, không tự tạo khoản mục mới; "twin deficits" (Box 6.1) đã có trang từ trước. Ghi rõ vào `03_state/imf_macro_accounting.md` để phân biệt "đã rà soát, không có gì" với "chưa rà soát". **Kế hoạch backfill §5 hoàn tất cho toàn bộ phạm vi đã ingest (Ch.2–Ch.6):** tổng cộng 5 batch, 26 trang mới (Ch.2: 11 + nâng 1 stub→draft, Ch.3: 8, Ch.4: 7, Ch.5: 3, Ch.6: 0).

## [2026-09-16:22-14-49] lint | 240 trang
- Bước 0 sạch; Conflict 2 (hoãn); Atomic 1 (exchange-rate); title 3; nợ stub 3/3; khái niệm chưa có trang 9; 4 cặp SNA–BOP thiếu link; OCR/mồ côi/link chết/inbox 0
- Đủ điều kiện stable: 188 trang (0 đã review); 46 trang draft backlink < 2
- Báo cáo: Claude outputs/lint-2026-09-16-240.md

## [2026-09-16:22-21-29] schema | xử lý lint 240 trang — đổi tên 4 trang
- analyzing-changes-in-the-structure-of-trade → trade-data-by-commodity-and-partner-separates-structural-from-temporary-trade-shocks; assessing-the-appropriateness-of-the-exchange-rate → exchange-rate-appropriateness-is-judged-by-four-indicator-groups-none-sufficient-alone
- macroeconomic-sectors → sectoral-interactions; the-1993-sna-added-balance-sheets-and-fuller-income-accounts → the-1993-sna-revised-the-1968-system-in-five-ways
- 11 link + index cập nhật, không nâng last_updated; --all sạch

## [2026-09-16:22-23-41] promote | 188 trang lên stable
- Danh sách "Đủ điều kiện stable" của lint 240 trang, người dùng duyệt và chọn bỏ qua /review; Ch.2 71 · Ch.3 60 · Ch.4 27 · Ch.5 26 · Ch.6 4 (chi tiết: Claude outputs/lint-2026-09-16-240.md §9)
- Loại: 0 (kiểm lại điều kiện ngay trước khi ghi; the-1993-sna-… theo tên mới)
- --all sạch trước và sau; không đổi last_updated, không đặt reviewed

## [2026-09-16:22-31-41] ingest | imf_macro_accounting — xử lý lint 240 trang, lượt A (đa chương)
- 5 trang mới: case tỷ giá Ba Lan (tách từ exchange-rate), real-exchange-rate, monetary-policy, fiscal-policy, international-monetary-fund-imf; nâng 3 stub lên draft: sectoral-interactions, soft-budget-constraint, nonbank-financial-institutions; exchange-rate bỏ đoạn Ba Lan
- Chèn 7 link từ trang cũ tới trang mới (không nâng last_updated); index + 03_state + decisions cập nhật; --all sạch (245 trang)
- Còn lại: lượt B (thành phần tiền tệ Ch.5), C (dự trữ/IMF/tài trợ đặc biệt), D (Box 3.5–3.7)

## [2026-09-16:22-35-56] ingest | imf_macro_accounting Ch.5 — xử lý lint 240 trang, lượt B (thành phần tiền tệ §5)
- 10 trang mới: currency-in-circulation, demand-deposits, narrow-money-m1, net-domestic-assets, net-domestic-credit, net-credit-to-government, credit-to-the-private-sector, claims-on-deposit-money-banks, other-items-net, foreign-currency-deposits
- Chèn 16 link từ trang cũ (không nâng last_updated); index + 03_state cập nhật; --all sạch (255 trang)
- Còn lại: lượt C (dự trữ/IMF/tài trợ đặc biệt), lượt D (Box 3.5–3.7)

## [2026-09-16:22-39-53] ingest | imf_macro_accounting Ch.4–5 — xử lý lint 240 trang, lượt C (dự trữ, IMF, tài trợ đặc biệt §5)
- 11 trang mới: foreign-exchange-reserve-assets, monetary-gold, special-drawing-rights-sdr, reserve-position-in-the-imf, use-of-imf-credit, government-deposits, treasury-bills, debt-rescheduling, arrears-on-external-debt-servicing, debt-forgiveness, debt-equity-swaps
- Chèn 16 link từ trang cũ (không nâng last_updated); index + 03_state cập nhật; --all sạch (266 trang)
- Còn lại: lượt D (Box 3.5 Tanzi, 3.6 lưới an sinh, 3.7 bán tài khoá)

## [2026-09-16:22-44-45] ingest | imf_macro_accounting Ch.3 — xử lý lint 240 trang, lượt D (Box 3.5–3.7 §5)
- 14 trang mới: 8 chỉ số Tanzi; targeted-commodity-subsidies-and-cash-compensation, social-security-arrangements, unemployment-benefits-and-public-works; exchange-rate-subsidies, credit-subsidies, exchange-rate-guarantees-and-other-contingent-liabilities
- Chèn 15 link từ trang cũ (không nâng last_updated); trích lẻ d.2551, d.2590–2596 từ chunk bối cảnh Ba Lan; index + 03_state cập nhật; --all sạch (280 trang)
- Còn lại: lượt E (hình thức trợ cấp)

## [2026-09-16:22-46-15] ingest | imf_macro_accounting Ch.3 — xử lý lint 240 trang, lượt E (hình thức trợ cấp §5)
- 6 trang mới: cash-grant-subsidies, tax-subsidies, in-kind-subsidies, procurement-subsidies, regulatory-subsidies, implicit-subsidies; tanzi-erosion-index thêm ví dụ thuế doanh thu Ba Lan (d.2571–2573)
- Chèn 9 link từ trang cũ (không nâng last_updated); index + 03_state cập nhật; --all sạch (286 trang)
- Kế hoạch tách trang thành phần §5 không ngoại lệ hoàn tất

## [2026-09-16:22-50-46] lint | 286 trang
- Bước 0 sạch; Conflict 2 (hoãn); Atomic 1 (case tỷ giá Ba Lan); trùng lặp một phần 1 (subsidies/implicit-subsidies); khái niệm chưa có trang 4; title/stub/OCR/inbox/mồ côi/link chết 0
- Đủ điều kiện stable: 53 trang (0 đã review); 41 trang draft backlink < 2
- Báo cáo: Claude outputs/lint-2026-09-16-286.md

## [2026-09-16:22-55-15] ingest | imf_macro_accounting — xử lý lint 286 trang (tách trang, bỏ trùng)
- Tách 5 bài học chính sách khỏi case tỷ giá Ba Lan thành polands-exchange-rate-experience-yields-five-policy-lessons (Ch.1 d.514–534); exchange-rate cập nhật link
- subsidies: rút đoạn trợ cấp ngầm còn 1 câu + link implicit-subsidies; stable → draft, last_updated 2026-09-16
- index cập nhật; --all sạch (287 trang)

## [2026-09-16:22-55-16] promote | 53 trang lên stable
- Danh sách "Đủ điều kiện stable" của lint 286 trang; người dùng duyệt, bỏ qua /review (38 trang mới từ lượt A–E)
- Loại: 0; --all sạch trước và sau; hiện 240 stable / 47 draft

## [2026-09-16:22-58-04] ingest | imf_macro_accounting Ch.2/4/5 — xử lý lint 286 trang, 5 khái niệm mới
- 5 trang mới: exchange-rate-regimes, devaluation, foreign-exchange-intervention, open-market-operations, discount-window
- Chèn 13 link từ trang cũ (không nâng last_updated); index + 03_state cập nhật; --all sạch (292 trang)
- Công cụ trực tiếp thứ 4, 5 đã có trang (monetizing-the-deficit-…, required-reserves)

## [2026-09-16:23-00-01] lint | 292 trang
- Bước 0 sạch; Conflict 2 (hoãn); khái niệm chưa có trang 3; Atomic/title/trùng lặp/stub/OCR/inbox/mồ côi/link chết 0
- Đủ điều kiện stable: 12 trang (0 đã review); 38 trang draft backlink < 2
- Báo cáo: Claude outputs/lint-2026-09-16-292.md

## [2026-09-16:23-01-21] promote | 12 trang lên stable
- Danh sách "Đủ điều kiện stable" của lint 292 trang; người dùng duyệt, bỏ qua /review
- Loại: 0; --all sạch trước và sau; hiện 252 stable / 40 draft

## [2026-09-16:23-04-25] ingest | imf_macro_accounting Ch.3–6 — xử lý lint 292 trang, 3 khái niệm mới
- 3 trang mới: capital-flight, financial-programming, currency-board
- Chèn 9 link từ trang cũ (không nâng last_updated); index + 03_state cập nhật; --all sạch (295 trang)

## [2026-09-17:18-07-56] repo | reset main về 38d3381 (bản cuối ngày 2026-09-16)
- Bỏ khỏi local 9 commit ngày 2026-09-17 (6287ec9 → b1ba033: audit skill, ingest Bindseil + Capitalism and Freedom, trường school); vẫn còn trong reflog
- Wiki về 295 trang, 03_state còn 2 file; origin/main (9c7daaa) chưa đổi — local behind 6

## [2026-09-17:19-08-08] schema | batch audit v2 (cấu trúc + skill)
- Skill review → review-node (sửa YAML); ingest/lint/promote/query sửa theo B2–B13, áp writing-style; agents.md gộp vào CLAUDE.md; schema 30 → 21 KB, lý do dời sang decisions.md
- Hook thêm --backlinks/--ocr/--stub-debt/--inbox-debt/--verify-sources/--now, nguồn dài đọc từ bản kê; bản kê + index §Sources đủ 10 nguồn; 03_state/fixed_income_during.md
- 01_sources: file OCR IMF khôi phục CRLF (khớp SHA), _source_note.md chuyển ra và xoá (người dùng duyệt); --all sạch 295 trang, --verify-sources 0 lệch

## [2026-09-17:19-08-08] repo | commit batch audit v2
- Đính chính mục repo trước: origin/main đã được force-push về 812200a, không còn 9c7daaa; các commit ngày 2026-09-17 chỉ còn trong reflog cục bộ
- Commit cục bộ, chưa push

## [2026-09-17:19-23-19] schema | evals vòng 1 cho query và review-node
- Thêm .claude/skills/{query,review-node}/evals/evals.json (5 prompt, assertion kiểm được bằng script); chạy trên bản sao, wiki thật không đổi
- Pass rate bản mới 100% so với bản cũ 92%; kết quả: Claude outputs/eval-review-query-review-node-iter1.html
- Hook: không in traceback khi pipe bị đóng sớm (--backlinks | head)

## [2026-09-17:19-37-25] review | 1 trang
- Đã sửa: reserve-money (stable → draft, reviewed_by: model), áp bản đối chiếu của eval vòng 1 sau khi kiểm lại nguồn d.4584–4675
- Claim sai: "ghi gộp" gắn nhầm CPS* (thuộc CDMB*); CPS* thiếu phạm vi (d.4614); "bốn" → năm khoản mục (5.1); phép phân rã 5.3–5.4 bị gán cho financial programming (bỏ link); chú thích định nghĩa RM d.4593–4609 → d.4618
- Giữ lại: không; _inbox thêm 1 mục cho chú thích sai ở central-bank

## [2026-09-17:23-52-03] schema | tối ưu description query + review-node
- review-node: thêm bước ghi _inbox khi trang khác mắc cùng lỗi; description viết lại theo ý định "check trang với nguồn" (trigger 15/20 → 19/20 trên bộ 20 câu, 3 lượt/câu)
- query: description thêm ý "tìm, liệt kê các trang về một khái niệm" (19/20 → 20/20)
- Bộ câu test ở máy cloud, chưa lưu vào repo

## [2026-09-18:23-02-43] schema | thêm công cụ ghi câu hỏi theo yêu cầu
- Chính thức hoá `.claude/tools/log_questions.py`: chạy thủ công, phân loại bằng rule cục bộ, deduplicate và append JSONL
- Dữ liệu mặc định: `.claude/local/question-logger/questions.jsonl`; không gọi LLM

## [2026-09-18:23-13-37] schema | mở rộng question logger ra toàn dự án
- Không truyền `--input`: quét toàn bộ Codex session có `cwd` hoặc workspace root thuộc repo hiện tại; vẫn giữ chế độ một file
- Lần chạy đầu toàn dự án: 22 chat, 157 prompt; lần chạy lại ghi thêm 0 record

## [2026-09-21:18-48-48] ingest | bindseil_monetary_policy Introduction + Ch.1–2
- Tạo 7 trang mới (separation-principle, operational-target, monetary-policy-instruments-three-tools, central-bank-financial-accounts-model, relative-vs-absolute-intermediation, collateral-constraint, autonomous-factors, liquidity-deficit-banking-system); merge Bindseil vào 3 trang stable (monetary-policy, open-market-operations, discount-window → draft)
- Dựng 03_state/bindseil_monetary_policy.md với bản đồ chunk đầy đủ (17 chunk)
- Còn lại: Ch.3–18 (chi tiết ở state file)

## [2026-09-21:18-53-09] ingest | bindseil_monetary_policy Ch.3
- 2 trang mới: overnight-rate-is-the-natural-operational-target-of-monetary-policy, reserve-position-doctrine-rise-and-fall-at-the-fed
- Merge Ch.3 §3.1 taxonomy (explicit/implicit, quantity/rate, one/many) vào operational-target-of-monetary-policy
- Còn lại: Ch.4–18

## [2026-09-21:18-57-27] ingest | bindseil_monetary_policy Ch.4
- 3 trang mới: three-techniques-to-control-short-term-interest-rates (hub), one-directional-standing-facility-monetary-policy, interest-rate-corridor-symmetric-approach
- Còn lại: Ch.5–18

## [2026-09-21:19-01-55] ingest | bindseil_monetary_policy Ch.5
- 1 trang mới: martingale-property-of-overnight-rates-and-reserve-averaging
- Link từ three-techniques-to-control-short-term-interest-rates sang trang martingale
- Còn lại: Ch.6–18

## [2026-09-21:19-05-18] ingest | bindseil_monetary_policy Ch.6
- 3 trang mới: standing-facilities-in-monetary-policy-operations, optimal-width-of-the-interest-rate-corridor, taralac-facility-target-rate-limited-access
- Cập nhật cross-links tại: discount-window, monetary-policy-instruments-three-tools, interest-rate-corridor-symmetric-approach, three-techniques-to-control-short-term-interest-rates
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.7–18

## [2026-09-21:19-07-06] ingest | bindseil_monetary_policy Ch.7
- 3 trang mới: outright-vs-credit-open-market-operations, tender-procedures-for-credit-open-market-operations, liquidity-absorbing-open-market-operations
- Làm giàu trang open-market-operations với góc nhìn lịch sử và phân loại của Bindseil Ch.7
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.8–18

## [2026-09-21:19-09-02] ingest | bindseil_monetary_policy Ch.8
- 2 trang mới: functions-of-reserve-requirements-in-monetary-policy, reserve-requirement-system-specifications-and-averaging
- Làm giàu trang required-reserves (chuyển sang draft, thêm nguồn bindseil, giải cấu trúc số nhân tiền tệ và phân tích chi phí tín dụng/hạn chế collateral)
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.9–18

## [2026-09-21:19-11-06] ingest | bindseil_monetary_policy Ch.9
- 3 trang mới: central-bank-collateral-framework-design-and-risk-control, market-impact-of-collateral-framework-and-leverage-constraints, collateral-pool-segregation-and-double-adverse-selection
- Làm giàu trang collateral-constraint-on-central-bank-credit với công thức CVPH, hàm haircut luỹ thừa và lý do khan hiếm tài sản thế chấp tất yếu
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.10–18

## [2026-09-21:19-12-48] ingest | bindseil_monetary_policy Ch.10
- 2 trang mới: optimal-monetary-policy-operations-frameworks-in-normal-times (hub), comparative-central-bank-operational-frameworks-normal-times
- Kết nối separation-principle-of-monetary-policy với khuôn khổ tối ưu trong thời bình
- Hoàn thành toàn bộ Phần I (Part I: Monetary Policy Operations in Normal Times, Ch.1–10) của Bindseil
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.11–18 (Phần II: Khủng hoảng thanh khoản và người cho vay cuối cùng)

## [2026-09-21:19-37-00] ingest | bindseil_monetary_policy Ch.11
- 3 trang mới: mechanics-of-liquidity-crises-and-feedback-loops, bank-runs-investor-strikes-and-multiple-equilibria, monetary-policy-transmission-breakdown-and-zero-lower-bound
- Bổ sung đứt gãy truyền dẫn, quy tắc Wicksell mở rộng R = i + j + k và ma trận mục tiêu đa chiều (I*, Q*) vào separation-principle-of-monetary-policy và operational-target-of-monetary-policy; bổ sung stigma và nghịch lý minh bạch vào discount-window
- Mở đầu Phần II (Part II: Monetary Policy Operations in Times of Crisis and the LOLR); wiki đạt 325 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.12–18

## [2026-09-21:19-39-00] ingest | bindseil_monetary_policy Ch.12
- 4 trang mới: collateral-scarcity-and-effective-term-funding-costs, effective-corridor-asymmetry-and-stigma-in-overnight-rates, asset-encumbrance-and-subordination-of-unsecured-creditors, securities-lending-programmes-and-central-bank-collateral-swaps
- Bổ sung phân tích phá vỡ tính đối xứng do rủi ro cạn kiệt collateral và stigma vào interest-rate-corridor-symmetric-approach; bổ sung các kênh tác động Ch.12 vào collateral-constraint-on-central-bank-credit
- Wiki đạt 329 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.13–18

## [2026-09-21:19-41-00] ingest | bindseil_monetary_policy Ch.13
- 4 trang mới: narrowing-interest-rate-corridor-and-absolute-central-bank-intermediation, fixed-rate-full-allotment-and-maturity-lengthening-in-crisis, seven-channels-of-central-bank-asset-purchase-programmes, dangers-of-ultra-accommodating-monetary-policy-and-the-wicksellian-counter-defense
- Bổ sung vai trò thu hẹp hành lang trong khủng hoảng vào optimal-width-of-the-interest-rate-corridor; bổ sung trung gian tuyệt đối và hình thái bảng cân đối vào relative-vs-absolute-central-bank-intermediation; bổ sung chuyển đổi OMOs khủng hoảng vào open-market-operations
- Wiki đạt 333 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.14–18

## [2026-09-21:19-44-00] ingest | bindseil_monetary_policy Ch.14
- 3 trang mới: lender-of-last-resort-foundations-and-bagehot-principles, central-bank-inertia-and-active-crisis-lolr-measures, emergency-liquidity-assistance-framework-and-constructive-ambiguity
- Bổ sung phân định standing facility vs ELA vào standing-facilities-in-monetary-policy-operations; bổ sung các kênh LOLR và ELA vào discount-window
- Wiki đạt 336 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.15–18

## [2026-09-21:19-46-00] ingest | bindseil_monetary_policy Ch.15
- 3 trang mới: central-bank-risk-taking-and-liquidity-support-trade-off, endogenous-risk-and-upward-sloping-haircut-loss-curve, bindseil-jablecki-risk-endogeneity-and-two-errors-model
- Làm giàu trang central-bank-collateral-framework-design-and-risk-control với cơ chế tính nội sinh của rủi ro và hàm mục tiêu hai sai lầm
- Wiki đạt 339 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.16–18

## [2026-09-21:19-49-00] ingest | bindseil_monetary_policy Ch.16
- 3 trang mới: lender-of-last-resort-moral-hazard-and-liquidity-externalities, liquidity-regulation-and-central-bank-operations-arbitrage, surcharges-for-over-proportional-reliance-on-the-central-bank
- Bổ sung rủi ro đạo đức và quy định thanh khoản vào lender-of-last-resort-foundations-and-bagehot-principles; bổ sung kinh doanh chênh lệch pháp lý LCR vào relative-vs-absolute-central-bank-intermediation
- Wiki đạt 342 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.17–18

## [2026-09-21:19-52-00] ingest | bindseil_monetary_policy Ch.17
- 3 trang mới: international-lender-of-last-resort-and-dual-liquidity-crises, central-bank-fx-swap-lines-and-cross-border-liquidity, target2-balances-and-balance-of-payments-mechanics
- Làm giàu trang international-monetary-fund-imf với vai trò định chế neo giữ ILOLR hóa giải rủi ro đạo đức và rủi ro tín dụng đối ngoại
- Wiki đạt 345 trang, 0 lỗi, 0 mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md
- Còn lại: Ch.18 (kết thúc nguồn sách)

## [2026-09-21:19-54-00] ingest | bindseil_monetary_policy Ch.18 (Hoàn tất toàn bộ nguồn sách)
- 2 trang mới: optimal-monetary-policy-operations-frameworks-in-crisis-times (hub tổng hợp toàn bộ Phần II Khủng hoảng), exit-strategies-from-non-conventional-monetary-policy
- Làm giàu trang optimal-monetary-policy-operations-frameworks-in-normal-times và liquidity-absorbing-open-market-operations
- Hoàn tất 100% việc tiếp nhận toàn bộ cuốn sách Ulrich Bindseil (2014, 4.474 dòng, 18 chương)
- Toàn bộ wiki đạt 347 trang, 0 trang lỗi, 0 trang mồ côi
- Cập nhật index.md và state file bindseil_monetary_policy.md

## [2026-09-21:20-18-50] ingest | cargill_central_bank_policy Ch.1 — The Financial and Monetary Regime
- 9 trang mới: financial-and-monetary-regime, real-and-financial-sectors-interact-..., potential-gdp-..., gdp-gap-..., natural-rate-of-unemployment-..., u6-unemployment-rate-..., okuns-law-..., a-well-functioning-financial-..., government-policy-failure-...; cập nhật liên kết 6 trang cũ
- Khởi dựng 03_state/cargill_central_bank_policy.md (17 chương); cập nhật _sources_manifest.md và index.md §Sources; wiki đạt 356 trang, 0 lỗi, 0 mồ côi
- Còn lại: Ch.2–17

## [2026-09-21:20-26-30] ingest | cargill_central_bank_policy Ch.2 — Basic Concepts Regarding Money
- 8 trang mới: money-is-a-market-innovation-..., money-is-the-only-one-hundred-percent-liquid-asset, credit-cards-are-liabilities-..., consumer-price-index-has-four-sources-of-upward-bias, cpi-upward-bias-expands-government-deficits-..., monetary-standards-evolved-..., modern-monetary-system-functions-as-an-inverted-pyramid, money-is-non-neutral-...
- Cập nhật 5 trang: money-serves-as-a-medium-..., the-quantity-theory-..., cpi, narrow-money-m1, quasi-money; cập nhật state file và index.md; wiki đạt 364 trang, 0 lỗi, 0 mồ côi; còn lại Ch.3–17

## [2026-09-21:20-32-59] ingest | cargill_central_bank_policy Ch.3 — The Financial System and Flow of Funds
- 6 trang mới: flow-of-funds-fundamental-equation-..., economic-sectors-are-classified-..., financial-system-transfers-funds-..., direct-financial-markets-fail-small-participants-..., financial-markets-are-divided-into-money-markets-..., financial-institutions-operate-as-balanced-budget-...
- Cập nhật 4 trang: deposit-money-banks, nonbank-financial-institutions, the-flow-of-funds-table-is-a-zero-sum-..., financial-and-monetary-regime; cập nhật state file và index.md; wiki đạt 370 trang, 0 lỗi, 0 mồ côi; còn lại Ch.4–17

## [2026-09-21:20-41-30] ingest | cargill_central_bank_policy Ch.4 — Interest Rates in the Financial System
- 6 trang mới: interest-rate-connects-the-present-..., interest-rates-in-indirect-finance-..., interest-rate-ceilings-distort-credit-..., yield-to-maturity-equates-present-value-..., discount-yield-understates-the-true-return-..., interest-rate-risk-increases-with-maturity-...
- Cập nhật 4 trang: real-and-financial-sectors-interact-..., financial-system-transfers-funds-..., government-policy-failure-..., financial-markets-are-divided-into-money-markets-...; cập nhật state file và index.md; wiki đạt 376 trang, 0 lỗi, 0 mồ côi; còn lại Ch.5–17

## [2026-09-21:20-47-47] ingest | cargill_central_bank_policy Ch.5 — The Level of Interest Rates
- 7 trang mới: loanable-funds-framework-..., interest-rates-move-procyclically-..., debt-monetization-creates-conflict-..., fisher-effect-shifts-nominal-..., expected-inflation-is-measured-..., negative-interest-rates-distort-..., monetary-expansion-lowers-interest-rates-...
- Cập nhật 5 trang: real-interest-rate, crowding-out, monetizing-the-deficit-..., real-and-financial-sectors-interact-..., monetary-policy-transmission-breakdown-...; cập nhật state file và index.md; wiki đạt 383 trang, 0 lỗi, 0 mồ côi; còn lại Ch.6–17

## [2026-09-21:20-54-13] ingest | cargill_central_bank_policy Ch.6 — The Structure of Interest Rates
- 8 trang mới: interest-rate-structure-is-determined-..., default-risk-premium-widens-..., liquidity-premium-compensates-..., tax-exemption-lowers-municipal-..., pure-expectations-hypothesis-..., liquidity-premium-hypothesis-..., segmented-markets-hypothesis-..., yield-curve-functions-as-a-rorschach-...
- Cập nhật 5 trang: loanable-funds-framework-..., interest-rate-risk-increases-..., financial-markets-are-divided-into-money-markets-..., fisher-effect-shifts-nominal-..., interest-rates-move-procyclically-...; cập nhật state file và index.md; wiki đạt 391 trang, 0 lỗi, 0 mồ côi; còn lại Ch.7–17

## [2026-09-21:21-04-47] ingest | cargill_central_bank_policy Ch.7–9 — International Dimensions, Role of Government, Regulation & Supervision
- 13 trang mới: statement-of-international-transactions-..., exchange-rate-determination-balances-..., real-interest-rate-increases-appreciate-..., internal-external-balance-links-..., greshams-law-and-uniform-coinage-..., government-safety-net-solves-..., government-credit-allocation-subsidies-..., public-choice-theory-explains-..., supervision-differs-from-regulation-..., prompt-corrective-action-establishes-..., risk-based-capital-requirements-aim-..., supervisory-stress-testing-provides-..., macroprudential-regulation-bridges-...
- Cập nhật 5 trang: central-bank, government-policy-failure-..., financial-and-monetary-regime, lender-of-last-resort-foundations-..., exchange-rate-regimes; cập nhật state file và index.md; wiki đạt 404 trang, 0 lỗi, 0 mồ côi; còn lại Ch.10–17

## [2026-09-21:22-53-06] lint | 404 trang
- 0 lỗi schema/mồ côi/link chết, 2 conflict tồn đọng, 0 nợ stub, 0 nợ inbox, 11 khái niệm đề xuất tạo stub
- 120 trang draft đủ điều kiện lên stable (outlink >= 1, backlink >= 2, không conflict)
- Báo cáo chi tiết: Claude outputs/lint-2026-09-21-404.md

## [2026-09-21:23-03-55] ingest | tạo 11 stub từ kết quả lint 404 trang
- Tạo 11 stub concept: money-supply, foreign-exchange-reserves, repurchase-agreement, moral-hazard, yield-curve, deflation, sterilization, non-performing-loans, currency-swap, quantitative-easing, credit-spread
- Cập nhật liên kết từ 14 trang liên quan và bổ sung vào index.md; wiki đạt 415 trang, 0 lỗi, 0 mồ côi

## [2026-09-22:21-07-15] ingest | cargill_central_bank_policy Ch.10 — A Short History of the U.S. Financial and Monetary Regime in Transition
- 4 trang mới: regulatory-market-dialectic-drives-financial-regime-evolution, dual-banking-system-emerged-as-a-market-innovation-around-taxation, savings-and-loan-collapse-manifested-interest-rate-risk-and-disintermediation, us-financial-deregulation-eliminated-great-depression-era-competitive-barriers; cập nhật 3 trang
- Cập nhật 03_state/cargill_central_bank_policy.md và 02_wiki/index.md; wiki đạt 419 trang, 0 lỗi, 0 mồ côi
- Còn lại: Ch.11–17 (cargill_central_bank_policy)

## [2026-09-22:21-21-03] ingest | cargill_central_bank_policy Ch.11 — The Five Steps and Step 1: Institutional Design
- 5 trang mới: five-step-framework-structures-central-bank-policy-analysis, central-banks-are-necessarily-public-institutions-despite-private-ownership-fictions, de-jure-central-bank-independence-diverges-from-de-facto-policy-autonomy, central-bank-transparency-anchors-public-expectations-across-five-dimensions, institutional-structure-of-the-federal-reserve-concentrates-power-in-the-board-and-fomc
- Cập nhật 3 trang: central-bank, debt-monetization-creates-conflict-between-fiscal-deficits-and-central-bank-independence, public-choice-theory-explains-regulatory-capture-and-monetary-politicization
- Cập nhật 03_state/cargill_central_bank_policy.md và 02_wiki/index.md; wiki đạt 424 trang, 0 lỗi, 0 mồ côi; còn lại Ch.12–17

## [2026-09-22:21-25-51] ingest | cargill_central_bank_policy Ch.12 — Central Banks, Base Money and the Money Supply
- 5 trang mới: central-banks-create-base-money-out-of-thin-air-through-open-market-operations, money-supply-expansion-stops-when-absorbing-factors-exhaust-high-powered-money, currency-deposit-ratio-reflects-opportunity-costs-and-underground-economy-incentives, central-bank-controls-the-monetary-base-but-cannot-predictably-control-the-money-supply, money-multiplier-collapsed-post-2008-due-to-interest-on-excess-reserves-and-bank-risk-aversion
- Cập nhật 3 trang: the-money-multiplier-links-reserve-money-to-the-money-supply, modern-monetary-system-functions-as-an-inverted-pyramid, autonomous-factors-of-central-bank-balance-sheet
- Cập nhật 03_state/cargill_central_bank_policy.md và 02_wiki/index.md; wiki đạt 429 trang, 0 lỗi, 0 mồ côi; còn lại Ch.13–17

## [2026-09-22:21-31-49] ingest | cargill_central_bank_policy Ch.13 — Tools of Monetary Policy and Policy Instruments
- 4 trang mới: selective-credit-controls-decayed-due-to-fungibility-and-regulatory-circumvention, forward-guidance-evolved-from-moral-suasion-as-conditional-transparent-commitment, central-banks-cannot-simultaneously-target-money-supply-and-interest-rates, interest-rate-targeting-dominates-monetary-aggregates-due-to-measurement-and-control-limits
- Cập nhật 4 trang: open-market-operations, loanable-funds-framework-determines-equilibrium-interest-rate-and-bond-price, central-bank-transparency-anchors-public-expectations-across-five-dimensions, us-financial-deregulation-eliminated-great-depression-era-competitive-barriers
## [2026-09-22:21-38-52] ingest | cargill_central_bank_policy Ch.14 — Step 4: The Central Bank Model of the Economy
- 4 trang mới: macroeconomic-models-provide-road-map-for-central-bank-policy-transmission, natural-rate-hypothesis-invalidates-the-permanent-phillips-curve-tradeoff, aggregate-supply-and-demand-framework-synthesizes-short-run-nonneutrality-and-long-run-neutrality, macroeconomic-schools-diverge-on-market-stability-and-rules-versus-discretion
- Cập nhật 3 trang cũ: natural-rate-of-unemployment-equals-frictional-plus-structural-unemployment, money-is-non-neutral-in-the-short-run-but-neutral-in-the-long-run, potential-gdp-measures-productive-capacity-at-full-employment; cập nhật state file và index.md
- Wiki đạt 437 trang, 0 lỗi, 0 mồ côi; còn lại: Ch.15–17 (cargill_central_bank_policy)

## [2026-09-22:21-46-41] ingest | cargill_central_bank_policy Ch.15 — Step 5: Final Policy Targets
- 4 trang mới: price-stability-is-defined-by-low-and-stable-inflation-rather-than-zero-percent, monetary-policy-lags-can-render-countercyclical-stabilization-destabilizing, inflation-targeting-framework-anchors-expectations-through-transparent-commitment, federal-reserve-dual-mandate-creates-inflation-bias-and-time-inconsistency
- Cập nhật 3 trang cũ: central-bank, consumer-price-index-has-four-sources-of-upward-bias, five-step-framework-structures-central-bank-policy-analysis; cập nhật state file và index.md
- Wiki đạt 441 trang, 0 lỗi, 0 mồ côi; còn lại: Ch.16–17 (cargill_central_bank_policy)

## [2026-09-22:21-59-35] ingest | cargill_central_bank_policy Ch.16–17 (Hoàn tất 100% nguồn sách)
- 10 trang mới: Ch.16 (monetary-policy-tactics-..., taylor-rule-..., lucas-critique-..., time-inconsistency-..., constrained-discretion-...) và Ch.17 (great-depression-monetary-contraction-..., accord-of-nineteen-fifty-one-..., great-inflation-originated-..., great-moderation-benefited-..., great-recession-stemmed-...)
- Cập nhật 6 trang liên quan: open-market-operations, macroeconomic-schools-..., five-step-framework-..., government-policy-failure-..., government-safety-net-..., de-jure-central-bank-independence-...; cập nhật 03_state/cargill_central_bank_policy.md (17/17 chương - 100%) và 02_wiki/index.md
- Hook kiểm định validate_wiki_page.py --all: 451 trang quét, 0 lỗi, 0 mồ côi. Hoàn tất toàn bộ nguồn cargill_central_bank_policy!

## [2026-09-22:22-06-04] lint | 451 trang
- 0 lỗi schema/mồ côi/link chết, 2 conflict tồn đọng, 11 nợ stub, 0 nợ inbox, 9 khái niệm đề xuất tạo stub
- 147 trang draft đủ điều kiện lên stable (outlink >= 1, backlink >= 2, không conflict)
- Báo cáo chi tiết: Claude outputs/lint-2026-09-22-451.md

## [2026-09-22:22-12-31] promote | 147 trang lên stable
- Nâng 147 trang draft đủ điều kiện (outlink >= 1, backlink >= 2, không conflict) theo danh sách người dùng duyệt từ lint 451 trang lên stable
- 52 trang draft còn lại giữ nguyên (50 trang backlink = 1, 2 trang đang gắn nhãn ⚠️ Conflict); không đổi last_updated, không chạm thân bài
- Wiki hiện đạt: 388 stable, 52 draft, 11 stub; hook validate_wiki_page.py --all sạch (451 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-22:22-20-45] ingest | tạo 9 stub từ kết quả lint 451 trang & triage inbox
- Tạo 9 stub concept: nominal-interest-rate, interbank-market, financial-intermediation, deposit-insurance, liquidity-risk, adverse-selection, asset-bubble, asymmetric-information, reverse-repurchase-agreement
- Triage _inbox.md: sửa trích dẫn d.4584 trong central-bank và làm sạch inbox; cập nhật liên kết từ 10 trang liên quan và bổ sung vào index.md
- Wiki đạt 460 trang (388 stable, 52 draft, 20 stub); hook validate_wiki_page.py --all quét 460 trang, 0 lỗi, 0 mồ côi

## [2026-09-22:22-42-24] lint | 460 trang
- 0 lỗi schema/mồ côi/link chết, 2 conflict tồn đọng, 0 nợ stub (20 stub hiện hành), 0 nợ inbox (0 mục tồn)
- 0 trang draft đủ điều kiện lên stable (toàn bộ 147 trang trước đó đã promote; 50 trang backlink = 1, 2 trang conflict)
- Báo cáo chi tiết: Claude outputs/lint-2026-09-22-460.md

## [2026-09-22:23-04-38] ingest | clippings Cụm 1 ALM và Bảng cân đối ngân hàng VN
- 7 trang mới: alm-balance-sheet-balancing-progresses-through-four-operational-dimensions, cash-flow-balancing-resolves-immediate-payment-obligations-against-excess-reserve-opportunity-cost, maturity-balancing-manages-liquidity-duration-to-mitigate-rollover-and-repricing-risks, behavioral-modeling-of-tt1-liabilities-distorts-when-banks-actively-intervene-on-pricing-and-sales, vietnams-banking-system-exhibits-structural-dichotomy-between-tt1-and-tt2, multiple-balance-sheet-mismatches-compound-banking-systemic-risk, tt1-deposit-rate-stickiness-prevents-interbank-liquidity-from-lowering-lending-rates
- Cập nhật 3 trang liên quan: interbank-market, liquidity-risk, deposit-money-banks; đăng ký source id clippings vào 03_state/_sources_manifest.md (82 file) và tạo 03_state/clippings.md, cập nhật 02_wiki/index.md
- Phần còn lại: Cụm 1 (các bài SBV/vàng còn lại) và Cụm 2–6 (chi tiết ở 03_state/clippings.md); hook validate_wiki_page.py --all quét 467 trang, 0 lỗi, 0 mồ côi

## [2026-09-22:23-13-05] ingest | clippings Cụm 1 Đợt 2 (Hoàn tất 100% Cụm 1 ALM & Ngân hàng VN)
- 6 trang mới: active-spot-foreign-exchange-intervention-injects-primary-liquidity-directly-into-banking-system, central-bank-interest-rate-corridor-requires-separate-facilities-for-interbank-and-credit-markets, central-banks-prioritize-public-policy-mandates-over-accounting-profitability, domestic-gold-pricing-diverges-from-international-benchmarks-due-to-structural-liquidity-constraints, banks-fundamentally-rely-on-short-term-liabilities-to-finance-long-term-capital-formation, treasury-deposits-at-commercial-banks-provide-temporary-liquidity-without-easing-structural-funding-gaps
- Cập nhật 4 trang liên quan: financial-intermediation, sterilization, central-banks-are-necessarily-public-institutions-despite-private-ownership-fictions, multiple-balance-sheet-mismatches-compound-banking-systemic-risk; cập nhật 03_state/clippings.md (100% Cụm 1 hoàn tất) và 02_wiki/index.md
- Phần còn lại: Cụm 2–6 (chi tiết ở state file); hook validate_wiki_page.py --all: 473 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:09-28-36] ingest | clippings Cụm 2 Điều hành Fed, Repo & Nợ công Kho bạc (Hoàn tất 100%)
- 8 trang mới: treasury-repo-market-operates-through-three-distinct-client-segments, repo-rate-spikes-transmit-to-federal-funds-rate-via-fhlb-arbitrage, quantitative-tightening-differs-from-quantitative-easing-through-balance-sheet-asymmetry, persistent-fiscal-deficits-operate-as-a-monetary-force-expanding-private-balance-sheets, bank-absorption-of-sovereign-debt-is-governed-by-a-regulatory-triangle, sovereign-debt-absorption-requires-dealer-intermediation-capacity-beyond-investor-demand, treasury-buybacks-function-as-debt-management-rather-than-monetary-yield-curve-control, central-banks-face-policy-reaction-traps-when-energy-supply-shocks-elevate-headline-inflation
- Nâng 3 stub lên draft: repurchase-agreement, reverse-repurchase-agreement, quantitative-easing; cập nhật liên kết 5 trang cũ: risk-based-capital-requirements-..., supervisory-stress-testing-..., interbank-market, core-inflation-..., expected-inflation-...; cập nhật 03_state/clippings.md (100% Cụm 2) và index.md
- Phần còn lại: Cụm 3–6 (chi tiết ở 03_state/clippings.md); hook validate_wiki_page.py --all: 481 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:09-37-29] ingest | clippings Cụm 3 Lạm phát phi tuyến & Vĩ mô toàn cầu (Hoàn tất 100%)
- 4 trang mới: supply-chain-disruptions-propagate-nonlinearly-through-input-output-cascades, producer-price-stage-differential-signals-systemic-supply-chain-inflation-cascades, sovereign-bond-term-premia-rise-from-fiscal-burdens-independently-of-inflation-expectations, global-risk-appetite-reallocates-across-sectors-under-surging-sovereign-yields
- Cập nhật 2 chiều 5 trang: core-inflation-strips-out-one-time-price-level-jumps, central-banks-face-policy-reaction-traps-when-energy-supply-shocks-elevate-headline-inflation, expected-inflation-is-measured-through-surveys-econometric-models-and-tips-spreads, sovereign-debt-absorption-requires-dealer-intermediation-capacity-beyond-investor-demand, cpi; cập nhật 03_state/clippings.md (100% Cụm 3) và index.md
- Phần còn lại: Cụm 4–6 (chi tiết ở 03_state/clippings.md); hook validate_wiki_page.py --all: 485 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:09-41-47] ingest | clippings Cụm 4 Thị trường ngoại hối châu Á, Tỷ giá & Carry Trade (Hoàn tất 100%)
- 5 trang mới: industrial-overcapacity-drives-transition-from-supply-funding-to-productive-buyer-funding, conditional-cny-carry-trade-finances-global-real-absorption-without-capital-account-liberalization, japan-net-international-creditor-position-anchors-global-jpy-carry-trade, sovereign-fx-intervention-integrates-fima-repo-facility-to-prevent-treasury-market-dislocation, commodity-import-energy-shocks-transmit-directly-into-offshore-dollar-funding-stresses
- Cập nhật 2 chiều 4 trang: repurchase-agreement, quantitative-easing, sovereign-debt-absorption-requires-dealer-intermediation-capacity-beyond-investor-demand, exchange-rate; cập nhật 03_state/clippings.md (100% Cụm 4) và index.md
- Phần còn lại: Cụm 5–6 (chi tiết ở 03_state/clippings.md); hook validate_wiki_page.py --all: 490 trang quét, 0 lỗi, 0 mồ côi
## [2026-09-23:09-49-03] ingest | clippings Cụm 5 Hàm phản ứng NHTW, Forward Guidance & Định giá thị trường (Hoàn tất 100%)
- 5 trang mới: reaction-function-guidance-replaces-calendar-path-with-conditional-market-pricing, asymmetric-monetary-reaction-functions-generate-ratchet-effects-on-real-rates, absence-of-policy-roadmaps-anchors-markets-to-high-frequency-data-noise, financial-market-duration-repricing-executes-monetary-tightening-on-central-banks-behalf, persistent-policy-rate-holds-compound-sovereign-bond-duration-and-refinancing-risks
- Cập nhật 2 chiều 5 trang: forward-guidance-evolved-from-moral-suasion-as-conditional-transparent-commitment, taylor-rule-formalizes-systematic-feedback-and-the-taylor-principle, real-interest-rate, central-banks-face-policy-reaction-traps-when-energy-supply-shocks-elevate-headline-inflation, sovereign-debt-absorption-requires-dealer-intermediation-capacity-beyond-investor-demand; cập nhật 03_state/clippings.md (100% Cụm 5) và index.md
- Phần còn lại: Cụm 6 (chi tiết ở 03_state/clippings.md); hook validate_wiki_page.py --all: 495 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:09-59-10] ingest | clippings Cụm 6 Phương pháp luận, Tín dụng tư nhân & Nợ công (Hoàn tất 100% clippings)
- 6 trang mới: top-down-macro-analysis-fails-without-bottom-up-microstructure-and-capital-allocation, private-credit-selective-defaults-obscure-systemic-banking-fragility, sovereign-debt-refinancing-dependency-constrains-monetary-policy-horizons, offshore-foreign-currency-debt-pricing-diverges-from-domestic-benchmarks, endogenous-systemic-liquidity-circulation-distorts-accounting-equations-via-balance-sheet-resonance, technological-automation-shifts-scarcity-from-commodity-production-to-relational-sectors
- Nâng 2 stub lên draft: financial-intermediation, liquidity-risk; cập nhật 2 chiều 4 trang: sovereign-bond-term-premia-..., vietnams-banking-system-..., alm-balance-sheet-..., measured-gdp-...; cập nhật 03_state/clippings.md (100% Cụm 6) và index.md
- Hoàn tất 100% toàn bộ nguồn clippings (82 file, 6 cụm, 33 trang wiki mới, 5 stub nâng cấp); hook validate_wiki_page.py --all: 501 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:10-18-30] ingest | fixed_income_during Ch.1–2 (Mở đầu & Tiền tệ, tín dụng)
- 8 trang mới: fixed-income-instruments, securities-differ-from-bilateral-contracts-..., modern-credit-markets-shift-lenders-..., statutory-welfare-entitlements-..., four-key-attributes-distinguish-cash-..., seigniorage-and-transaction-costs-create-a-price-band-..., lex-monetae-grants-sovereign-currency-authority-..., fiat-money-removes-the-commodity-reserve-straightjacket-...; 1 stub mới: dollarization
- Cập nhật 5 trang liên quan: money-serves-as-a-medium-of-exchange-..., seigniorage, monetary-standards-evolved-from-commodity-money-to-fiat-credit-money, trade-balance, social-safety-nets-...; cập nhật 03_state/fixed_income_during.md (Ch.1–2 [x]) và 02_wiki/index.md
- Phần còn lại: Ch.3–39 (chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 510 trang quét, 0 lỗi, 0 mồ côi
## [2026-09-23:11-04-53] ingest | fixed_income_during Ch.3–6 (Giai đoạn 1 của Part One)
- 6 trang mới: commercial-banks-create-inside-money-by-extending-credit, multilateral-netting-minimizes-interbank-settlement-flows-and-credit-exposures, commercial-bills-and-cheques-represent-claims-on-money-rather-than-money-itself, bill-discounting-and-rediscounting-provide-dual-recourse-liquidity-to-the-banking-system, narrow-banking-mandates-one-hundred-percent-reserve-backing-eliminating-private-credit-money, price-level-targeting-commits-to-offset-past-inflation-deviations-unlike-inflation-targeting
- Cập nhật 2 chiều 4 trang: central-bank, discount-window, inflation-targeting-framework-anchors-expectations-through-transparent-commitment, bill-discounting-and-rediscounting-provide-dual-recourse-liquidity-to-the-banking-system; cập nhật 03_state/fixed_income_during.md (Ch.3–6 [x]) và 02_wiki/index.md
## [2026-09-23:11-38-36] ingest | fixed_income_during Ch.7–9 (Hoàn tất 100% Part One: Preliminaries)
- 6 trang mới: delphic-versus-odyssean-forward-guidance-delineates-forecast-contingency-from-unconditional-commitment, large-scale-asset-purchases-expand-inside-money-and-lengthen-commercial-bank-balance-sheets, helicopter-money-materializes-through-sovereign-debt-rollover-and-seigniorage-remittance, index-tracking-asset-purchases-distort-free-float-liquidity-due-to-forced-holders, prolonged-volatility-suppression-breeds-liquidity-fragility-and-var-shocks, central-bank-output-legitimacy-cannot-substitute-for-input-legitimacy-under-treaty-constraints
- Cập nhật 2 chiều 6 trang: outright-vs-credit-open-market-operations, forward-guidance-evolved-from-moral-suasion-..., central-bank-collateral-framework-design-and-risk-control, securities-lending-programmes-and-central-bank-collateral-swaps, negative-interest-rates-distort-financial-intermediation-..., quantitative-easing, central-bank; cập nhật 03_state/fixed_income_during.md (Ch.7–9 [x]) và index.md
- Hoàn tất 100% Part One (Ch.1–9); phần còn lại: Part Two — Cash Instruments (Ch.10–22, chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 522 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:13-33-43] ingest | fixed_income_during Ch.10–12 (Part Two: Cash Instruments, Giao dịch & Bù trừ trung tâm)
- 9 trang mới: book-entry-securities-centralize-ownership-via-global-notes-and-csds, schuldschein-avoids-mark-to-market-accounting-through-transfer-restrictions, fixed-income-price-discovery-transmits-hierarchically-from-liquid-benchmarks-to-illiquid-securities, competitive-dealer-inquiries-incur-information-leakage-and-winners-curse, delivery-versus-payment-eliminates-herstatt-risk-through-intermediary-settlement-cycles, securities-settlement-fails-are-disciplined-by-fails-charges-and-cured-through-repo-or-buy-ins, central-counterparties-transform-bilateral-counterparty-risk-into-liquidity-and-concentration-risk, ccp-waterfall-protects-clearing-houses-through-margining-default-funds-and-mandatory-bidding, xva-adjustments-reconcile-unmargined-otc-derivatives-with-cleared-market-prices
- Cập nhật 2 chiều 2 trang: securities-differ-from-bilateral-contracts-by-transferability-without-counterparty-consent, multilateral-netting-minimizes-interbank-settlement-flows-and-credit-exposures; cập nhật 03_state/fixed_income_during.md (Ch.10–12 [x]) và 02_wiki/index.md
- Phần còn lại: Part Two tiếp theo (Ch.13–22) và Part Three–Eight (chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 531 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:13-47-15] ingest | fixed_income_during Ch.13–14 (Part Two: Thị trường tiền tệ & Thị trường Repo)
- 8 trang mới: commercial-paper-and-short-term-instruments-compete-as-near-money, overnight-risk-free-rates-replace-ibor-benchmarks-through-transaction-volume, lagged-compounded-overnight-rates-lack-term-risk-premia-and-delay-policy-transmission, futures-convexity-adjustment-arises-from-daily-variation-margining-cash-flows, general-collateral-and-specials-repo-separate-cash-driven-from-collateral-driven-financing, repo-haircuts-manage-liquidation-volatility-but-generate-asymmetric-wrong-way-risk, collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties, tri-party-repo-centralizes-collateral-administration-and-economizes-on-cash-transfers
- Cập nhật 2 chiều 3 trang: repurchase-agreement, securities-lending-programmes-and-central-bank-collateral-swaps, xva-adjustments-reconcile-unmargined-otc-derivatives-with-cleared-market-prices; cập nhật 03_state/fixed_income_during.md (Ch.13–14 [x]) và 02_wiki/index.md
- Phần còn lại: Part Two tiếp theo (Ch.15–22) và Part Three–Eight (chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 539 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:14-01-33] ingest | fixed_income_during Ch.15–17 (Part Two: Định giá trái phiếu, Rủi ro lãi suất & FRN)
- 12 trang mới: turn-premium-reflects-year-end-balance-sheet-constraints-rather-than-policy-rate-expectations, joint-and-several-sovereign-liability-creates-moral-hazard-prohibited-by-eu-no-bailout-clause, dutch-and-american-auctions-differentiate-dealer-bidding-incentives-through-the-winners-curse, clean-and-dirty-bond-prices-separate-market-valuation-from-accrued-interest-settlement, yield-to-maturity-assumes-a-flat-term-structure-and-uniform-reinvestment-rates, modified-duration-and-pvbp-measure-investor-interest-rate-risk-across-differing-capital-bases, bond-convexity-exhibits-non-monotonic-maturity-scaling-at-ultra-long-horizons, bond-carry-measures-net-income-after-repo-financing-and-defines-forward-pricing, floating-rate-notes-reset-to-par-at-coupon-dates-when-quoted-margin-equals-credit-spread, rfr-compounded-in-arrears-notes-require-observation-lags-and-synthetic-term-rates-to-quote-accrued-interest, discount-margin-evaluates-frn-spreads-through-isolated-flat-resets-or-curve-asset-swaps, constant-maturity-floaters-fail-par-reset-due-to-coupon-and-discount-tenor-mismatch
- Cập nhật 2 chiều 6 trang: fixed-income-instruments, yield-to-maturity-equates-present-value-of-cash-flows-to-asset-price, general-collateral-and-specials-repo-separate-cash-driven-from-collateral-driven-financing, overnight-risk-free-rates-replace-ibor-benchmarks-through-transaction-volume, competitive-dealer-inquiries-incur-information-leakage-and-winners-curse, central-bank-output-legitimacy-cannot-substitute-for-input-legitimacy-under-treaty-constraints; cập nhật 03_state/fixed_income_during.md (Ch.15–17 [x]) và 02_wiki/index.md
- Phần còn lại: Part Two tiếp theo (Ch.18–22) và Part Three–Eight (chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 551 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:14-18-31] ingest | fixed_income_during Ch.18–20 (Part Two: Thanh khoản thị trường, Mô hình đường cong & Phân tích cấu trúc kỳ hạn)
- 12 trang mới: microscopic-versus-macroscopic-market-liquidity-separates-trade-breadth-from-balance-sheet-depth, clobs-and-otc-market-making-differentiate-search-costs-from-information-leakage, spline-spread-dispersion-measures-indirect-arbitrage-capacity-without-trading-bias, on-the-run-liquidity-premium-diminishes-when-price-discovery-concentrates-in-bond-futures, yield-curve-representations-bridge-discount-factors-zero-rates-and-par-yields, bootstrapping-and-reverse-bootstrapping-isolate-zero-rates-and-replicate-cash-flow-profiles, parametric-spline-models-trade-off-exact-repricing-against-forward-rate-smoothness, composite-spline-models-prevent-sub-sovereign-curve-crossings-through-spread-decomposition, dv01-weighted-price-fitting-accelerates-yield-curve-optimization-over-nonlinear-yield-searches, parallel-yield-curve-shifts-reflect-shifts-in-equilibrium-neutral-rates-and-central-bank-commitments, convexity-bias-compresses-long-term-yields-and-inverts-the-ultra-long-end, institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity
- Cập nhật 2 chiều 4 trang: fixed-income-price-discovery-transmits-hierarchically-from-liquid-benchmarks-to-illiquid-securities, bond-convexity-exhibits-non-monotonic-maturity-scaling-at-ultra-long-horizons, modified-duration-and-pvbp-measure-investor-interest-rate-risk-across-differing-capital-bases, financial-market-duration-repricing-executes-monetary-tightening-on-central-banks-behalf; cập nhật 03_state/fixed_income_during.md (Ch.18–20 [x]) và 02_wiki/index.md
- Phần còn lại: Part Two tiếp theo (Ch.21–22) và Part Three–Eight (chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 563 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:14-30-50] ingest | fixed_income_during Ch.21–22 (Hoàn tất 100% Part Two: Carry, Roll-Down & Chênh lệch đường cong lợi suất)
- 7 trang mới: upward-sloping-yield-curves-mandate-forward-rates-to-exceed-zero-rates-and-par-yields, holding-period-return-combines-carry-and-roll-down-quantified-by-break-even-yield-buffers, z-spreads-isolate-cash-flow-relative-value-across-full-zero-discount-curves, par-swap-spreads-reflect-benchmark-liquidity-and-exhibit-issuance-driven-jump-discontinuities, par-par-and-proceeds-asset-swaps-differentiate-upfront-capital-commitments-and-terminal-credit-risks, interpolated-i-spreads-trade-off-execution-liquidity-against-curve-hedging-precision, ted-spreads-measure-interbank-credit-risk-by-shifting-the-entire-underlying-discount-curve
- Cập nhật 2 chiều 4 trang: bond-carry-measures-net-income-after-repo-financing-and-defines-forward-pricing, yield-curve-representations-bridge-discount-factors-zero-rates-and-par-yields, spline-spread-dispersion-measures-indirect-arbitrage-capacity-without-trading-bias, discount-margin-evaluates-frn-spreads-through-isolated-flat-resets-or-curve-asset-swaps; cập nhật 03_state/fixed_income_during.md (100% Part Two xong) và 02_wiki/index.md
- Hoàn tất 100% Part Two (Ch.10–22); phần còn lại: Part Three–Eight (Ch.23–39, chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 570 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:14-40-07] ingest | fixed_income_during Ch.23 (Hoàn tất 100% Part Three: Trái phiếu liên kết lạm phát & Định giá TIPS)
- 7 trang mới: capital-indexed-tips-structure-operates-as-a-synthetic-foreign-currency-investment, sovereign-inflation-linked-issuance-hedges-tax-creep-and-extracts-the-inflation-risk-premium, cpi-rebasing-and-ex-tobacco-conventions-prevent-index-distortions-in-inflation-linked-debt, inflation-seasonality-distorts-clean-prices-and-breakeven-rates-absent-cyclical-filtering, breakeven-inflation-rates-incorporate-hedging-horizons-and-short-term-carry-noise, real-short-rates-and-inflation-forecasts-determine-the-arbitrage-free-carry-of-inflation-linked-bonds, comprehensive-inflation-models-stack-seasonally-adjusted-inflation-dynamics-onto-nominal-discount-curves
- Cập nhật 2 chiều 5 trang: expected-inflation-is-measured-through-surveys-econometric-models-and-tips-spreads, composite-spline-models-prevent-sub-sovereign-curve-crossings-through-spread-decomposition, z-spreads-isolate-cash-flow-relative-value-across-full-zero-discount-curves, bond-carry-measures-net-income-after-repo-financing-and-defines-forward-pricing, cpi; cập nhật 03_state/fixed_income_during.md (100% Part Three xong) và 02_wiki/index.md
- Hoàn tất 100% Part Three (Ch.23); phần còn lại: Part Four–Eight (Ch.24–39, chi tiết ở 03_state/fixed_income_during.md); hook validate_wiki_page.py --all: 577 trang quét, 0 lỗi, 0 mồ côi

## [2026-09-23:14-52-10] ingest | fixed_income_during Ch.24 (Part Four: Rủi ro tín dụng, Thứ bậc nợ & Xếp hạng tín nhiệm)
- 7 trang mới: default-insolvency-and-bankruptcy-differentiate-covenant-breaches-cash-shortfalls-and-terminal-liquidation, debt-acceleration-and-cross-default-clauses-prevent-time-subordination-in-multi-creditor-structures, statutory-subordination-and-bail-in-frameworks-mandate-loss-absorption-for-systemic-bank-creditors, sovereign-debt-operates-as-a-repeat-game-devoid-of-judicial-liquidation-and-enforceable-seniority, collective-action-clauses-resolve-creditor-coordination-failures-and-neutralize-hold-out-vultures, credit-ratings-represent-ordinal-ranking-scales-distorted-by-the-issuer-pays-conflict-and-curse-of-the-commons, rating-migration-matrices-resolve-the-maturity-paradox-and-reveal-corporate-versus-sovereign-risk-divergence
- Cập nhật 2 chiều 5 trang: private-credit-selective-defaults-obscure-systemic-banking-fragility, joint-and-several-sovereign-liability-creates-moral-hazard-prohibited-by-eu-no-bailout-clause, market-impact-of-collateral-framework-and-leverage-constraints, par-par-and-proceeds-asset-swaps-differentiate-upfront-capital-commitments-and-terminal-credit-risks, ted-spreads-measure-interbank-credit-risk-by-shifting-the-entire-underlying-discount-curve; cập nhật 03_state/fixed_income_during.md (Ch.24 [x]) và 02_wiki/index.md
- Phần còn lại: Part Four tiếp theo (Ch.25–27: Covered Bonds, ABS, RMBS) và Part Five–Eight (Ch.28–39, chi tiết ở 03_state/fixed_income_during.md)

## [2026-09-23:15-02-15] ingest | fixed_income_during Ch.25–27 (Hoàn tất 100% Part Four: Covered Bonds, ABS & RMBS)
- 8 trang mới: covered-bonds-combine-on-balance-sheet-dual-recourse-with-insolvency-ring-fencing, overcollateralization-optimizes-covered-bond-spreads-against-unsecured-asset-encumbrance, danish-balance-principle-links-mortgage-origination-to-bond-pricing-through-delivery-and-prepayment-options, asset-backed-securitization-achieves-bankruptcy-remoteness-via-true-sale-and-non-recourse-spvs, tranching-mechanics-partition-collateral-losses-into-equity-mezzanine-and-senior-option-profiles, mortgage-prepayments-combine-demographic-attrition-economic-refinancing-and-burn-out-effects, rmbs-negative-convexity-arises-from-embedded-borrower-prepayment-options-and-wal-extension, tba-market-mechanics-and-dollar-rolls-manage-mortgage-origination-uncertainty
- Cập nhật 2 chiều 5 trang: statutory-subordination-and-bail-in-frameworks-mandate-loss-absorption-for-systemic-bank-creditors, debt-acceleration-and-cross-default-clauses-prevent-time-subordination-in-multi-creditor-structures, bond-convexity-exhibits-non-monotonic-maturity-scaling-at-ultra-long-horizons, institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity, market-impact-of-collateral-framework-and-leverage-constraints; cập nhật 03_state/fixed_income_during.md (100% Part Four xong) và 02_wiki/index.md
- Hoàn tất 100% Part Four (Ch.24–27); phần còn lại: Part Five–Eight (Ch.28–39, chi tiết ở 03_state/fixed_income_during.md)

## [2026-09-23:15-08-30] ingest | fixed_income_during Ch.28 (Part Five: Hợp đồng tương lai trái phiếu chính phủ & Kinh doanh chênh lệch giá Basis)
- 9 trang mới: physical-delivery-bond-futures-deter-market-manipulation-through-post-settlement-inventory-exposure, bond-futures-market-microstructure-differentiates-clearing-netting-and-cftc-trader-categories, conversion-factors-induce-duration-dependent-cheapest-to-deliver-biases-around-notional-coupons, bond-futures-basis-and-implied-repo-rate-quantify-arbitrage-free-cash-and-carry-relationships, quality-delivery-options-embed-negative-convexity-and-convexity-drag-in-bond-futures, futures-rolls-maintain-interest-rate-hedges-via-pvbp-neutral-roll-ratios-below-parity, futures-delivery-windows-confer-timing-options-governed-by-carry-sign-and-repo-fails-risk, futures-squeezes-and-repo-scarcity-invert-net-basis-into-negative-territory, cash-settled-bond-futures-and-exchange-for-physical-substitute-delivery-with-swap-or-yield-baskets
- Cập nhật 2 chiều 5 trang: on-the-run-liquidity-premium-diminishes-when-price-discovery-concentrates-in-bond-futures, general-collateral-and-specials-repo-separate-cash-driven-from-collateral-driven-financing, repo-rate-spikes-transmit-to-federal-funds-rate-via-fhlb-arbitrage, futures-convexity-adjustment-arises-from-daily-variation-margining-cash-flows, clean-and-dirty-bond-prices-separate-market-valuation-from-accrued-interest-settlement; cập nhật 03_state/fixed_income_during.md (Ch.28 [x]) và 02_wiki/index.md
- Phần còn lại: Part Five tiếp theo (Ch.29: Swaps) và Part Six–Eight (Ch.30–39, chi tiết ở 03_state/fixed_income_during.md)

## [2026-09-23:15-16-45] ingest | fixed_income_during Ch.29 (Hoàn tất 100% Part Five: Hợp đồng hoán đổi lãi suất, Nén giao dịch & Vi cấu trúc Swaps)
- 3 trang mới: plain-vanilla-interest-rate-swaps-trade-pure-risk-and-resolve-preferred-habitat-friction, swap-rate-term-structures-diverge-from-bank-bond-yields-due-to-panel-survivorship-bias, multilateral-trade-compression-and-re-couponing-deflate-gross-notional-and-margin-drag
- Cập nhật 2 chiều 4 trang: institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity, par-swap-spreads-reflect-benchmark-liquidity-and-exhibit-issuance-driven-jump-discontinuities, par-par-and-proceeds-asset-swaps-differentiate-upfront-capital-commitments-and-terminal-credit-risks, xva-adjustments-reconcile-unmargined-otc-derivatives-with-cleared-market-prices; cập nhật 03_state/fixed_income_during.md (100% Part Five xong: Ch.28–29) và 02_wiki/index.md
- Hoàn tất 100% Part Five (Ch.28–29); phần còn lại: Part Six–Eight (Ch.30–39, chi tiết ở 03_state/fixed_income_during.md)

## [2026-09-23:15-30-00] ingest | fixed_income_during Ch.30–32 (Hoàn tất 100% Part Six: Giao dịch đường cong & Giá trị tương đối trái phiếu)
- 8 trang mới: fixed-income-trade-governance-balances-probabilistic-stop-loss-and-epistemological-consistency, statistical-arbitrage-in-fixed-income-forfeits-initial-trend-movements-against-fundamental-dislocations, curve-trading-hierarchies-systematically-immunize-lower-order-risk-dimensions, steepeners-and-flatteners-neutralize-duration-via-pvbp-weighting-amid-structural-kinks, butterfly-and-condor-trades-exploit-curve-curvature-and-differing-market-quoting-conventions, yield-curve-pca-factors-link-curvature-convexity-to-implied-rate-volatility, bond-relative-value-metrics-select-reference-curves-aligned-with-instrument-hedging-practices, bond-relative-value-strategies-combine-directional-spreads-with-multi-contract-futures-hedging
- Cập nhật 2 chiều 5 trang: spline-spread-dispersion-measures-indirect-arbitrage-capacity-without-trading-bias, institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity, bond-futures-basis-and-implied-repo-rate-quantify-arbitrage-free-cash-and-carry-relationships, par-swap-spreads-reflect-benchmark-liquidity-and-exhibit-issuance-driven-jump-discontinuities, interpolated-i-spreads-trade-off-execution-liquidity-against-curve-hedging-precision; cập nhật 03_state/fixed_income_during.md (100% Part Six xong: Ch.30–32) và 02_wiki/index.md
- Hoàn tất 100% Part Six (Ch.30–32); phần còn lại: Part Seven (Ch.33–38: Portfolio Management) và Part Eight (Ch.39: Global Markets)

## [2026-09-23:15-36-00] ingest | fixed_income_during Ch.33–38 (Hoàn tất 100% Part Seven: Quản trị rủi ro danh mục, Phòng hộ & Tái cân bằng)
- 12 trang mới: pca-generalised-regression-resolves-bidirectional-noise-asymmetry-in-fixed-income, pca-eigenvalue-herfindahl-index-measures-yield-curve-complexity-and-hedging-breadth, bond-index-construction-balances-ex-ante-replicability-and-liquidity-frictions, cross-market-settlement-conventions-induce-repo-funding-mismatches-in-global-indices, risk-neutral-portfolios-face-duration-aging-convexity-and-cross-gamma-instability, long-only-fixed-income-portfolios-cannot-achieve-complete-risk-neutrality, partial-index-replication-optimizes-tracking-error-against-cash-drag-and-turnover-costs, yield-curve-model-hedges-immunize-state-variable-sensitivities-via-linear-systems, mean-variance-optimisation-fails-in-fixed-income-due-to-finite-maturity-and-covariance-instability, dimension-reduction-via-asset-classes-and-pca-stabilizes-mean-variance-matrix-inversion, portfolio-rebalancing-strategies-embed-implicit-assumptions-on-asset-return-autocorrelation, multi-currency-portfolio-rebalancing-distorts-asset-allocation-under-exchange-rate-shocks
- Cập nhật 2 chiều 5 trang: modified-duration-and-pvbp-measure-investor-interest-rate-risk-across-differing-capital-bases, bond-convexity-exhibits-non-monotonic-maturity-scaling-at-ultra-long-horizons, curve-trading-hierarchies-systematically-immunize-lower-order-risk-dimensions, statistical-arbitrage-in-fixed-income-forfeits-initial-trend-movements-against-fundamental-dislocations, institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity; cập nhật 03_state/fixed_income_during.md (100% Part Seven xong: Ch.33–38) và 02_wiki/index.md
- Hoàn tất 100% Part Seven (Ch.33–38); phần còn lại: Part Eight (Ch.39: Selected Global Bond Markets)

## [2026-09-23:15-42-00] ingest | fixed_income_during Ch.39 (Hoàn tất 100% Part Eight & Hoàn thành toàn bộ sách nguồn Alexander Düring)
- 6 trang mới: euro-area-sovereign-debt-integration-relied-on-redenomination-and-reconventioning, sovereign-debt-maturity-trade-offs-balance-rate-volatility-against-refinancing-stability, sovereign-exchange-auctions-and-liquidity-facilities-mitigate-redemption-profile-clumping, sovereign-floating-rate-debt-matches-retail-banking-assets-amid-benchmark-transitions, funded-pension-systems-anchor-ultra-long-sovereign-yield-curves-the-uk-gilt-case, treasury-bill-maturity-clustering-functions-as-a-barometer-for-government-shutdown-risks
- Cập nhật 2 chiều 5 trang: clean-and-dirty-bond-prices-separate-market-valuation-from-accrued-interest-settlement, floating-rate-notes-reset-to-par-at-coupon-dates-when-quoted-margin-equals-credit-spread, institutional-preferred-habitats-and-solvency-regulations-induce-structural-short-convexity, sovereign-debt-refinancing-dependency-constrains-monetary-policy-horizons, turn-premium-reflects-year-end-balance-sheet-constraints-rather-than-policy-rate-expectations; cập nhật 03_state/fixed_income_during.md (42/42 file - 100% hoàn thành) và 02_wiki/index.md
- Hoàn tất 100% toàn bộ nguồn sách Alexander Düring (Fixed Income Trading and Risk Management, 39 chương, 7.300 dòng nguồn, 8 phần)

## [2026-09-23:16-06-36] query | quan hệ giữa các sector macro (phân tích netting private sector)
- 1 trang analysis mới: the-imf-private-sector-column-nets-household-surplus-against-enterprise-deficit — bảng 7-cột IMF gộp hộ gia đình/doanh nghiệp vào 1 cột trong khi ma trận 5-cột Cargill tách riêng, có thể che dòng vốn nội bộ
- Backlink từ the-private-sector-resource-gap-must-be-financed-by-other-sectors (không nâng last_updated); index.md cập nhật; --all sạch (631 trang)

## [2026-09-23:16-12-41] schema | query lượt đắt luôn gọi --backlinks cho trang cốt lõi
- query/SKILL.md bước 3: thêm gọi `validate_wiki_page.py --backlinks <trang>` cho mỗi trang trực tiếp liên quan, không chỉ đi outlink; triage bằng tên file như lượt rẻ
- Lý do: backlink 2 chiều chỉ đảm bảo từ lượt ingest tạo/sửa trang, không đảm bảo trang cũ; decisions.md ghi chi tiết

## [2026-09-23:16-26-24] schema | query — 3 kỷ luật mượn từ deep-research
- query/SKILL.md: bước 3 cap 1 vòng mở rộng outlink/backlinks; bước 2 hỏi làm rõ khi thuật ngữ Việt→Anh mơ hồ; bước 5 dedup `grep type: analysis` trước khi tạo trang mới
- Lý do: đối chiếu kiến trúc thật của anthropic-skills:deep-research; không mượn fan-out subagent vì đụng luật cấm auto-spawn; decisions.md ghi chi tiết

## [2026-09-23:18-03-30] ingest | imf_macro_accounting Ch.5 backfill F1 — tách trang gộp, 4/7 khó khăn kinh tế chuyển đổi
- Đọc lại "Monetary Analysis in Transition Economies: Some Special Issues" (d.5100–5132): 4/7 khó khăn đã có nhưng gộp chung 1 trang vi phạm §5 Atomic. Xoá trang gộp, tách 4 trang mới + stub `monobank` + nâng `non-performing-loans` stub→draft
- Sửa backlink ở 9 trang liên quan (3 trang trỏ tới trang cũ + 6 trang bổ sung link ngược); index.md mục lục Ch.5 cập nhật
- `--all` sạch (635 trang, 0 vấn đề, 0 mồ côi); Ch.1 vẫn là phần duy nhất chưa ingest của nguồn này

## [2026-09-23:18-17-07] lint | 635 trang
- Lỗi: 2 Conflict tồn đọng (không đổi), 15 nợ stub (16 stub, `monobank` chưa tính), 24 báo giả OCR, 0 stale, 0 vi phạm Atomic/title, 0 mồ côi/link chết
- 153 trang draft đủ điều kiện `stable` (backlink ≥ 2, hết Conflict); báo cáo: `Claude outputs/lint-2026-09-23-635.md`

## [2026-09-23:18-28-44] lint | 635 trang — mở rộng mục 3 và mục 5 theo yêu cầu
- Mục 3 quét toàn bộ 635 trang (không chỉ cụm mới nhất): thêm 14 khái niệm ứng viên (Fed, ECB, ALM, ZLB, PVBP, MMF, ABS, LCR, primary dealer, term premium, bid-ask spread, RWA, NIM, open interest, TAF, LDR)
- Mục 5 đối chiếu có cấu trúc 635 title (42 cặp trùng ≥4 từ khoá, đọc 9 cặp nghi ngờ nhất) — 0 trùng lặp thật; tự phát hiện và sửa lỗi regex (`\|` sai cú pháp) từng báo nhầm 2 trang đã tồn tại là thiếu
- Báo cáo cập nhật cùng file `Claude outputs/lint-2026-09-23-635.md`

## [2026-09-23:18-42-34] promote | 153 trang lên stable
- Nâng 153 trang draft đủ điều kiện (outlink >= 1, backlink >= 2, không conflict) theo danh sách người dùng duyệt từ lint 635 trang lên stable
- 87 trang draft còn lại giữ nguyên (85 trang backlink = 1, 2 trang đang gắn nhãn ⚠️ Conflict); không đổi last_updated, không chạm thân bài
- Wiki hiện đạt: 532 stable, 87 draft, 16 stub; hook validate_wiki_page.py --all sạch (635 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-23:18-47-03] review | 5 trang
- Đạt đối chiếu nguồn gốc: central-bank (sửa dải dòng Ch.15 d.4514–4537 → d.4682–4713 về dual mandate/time inconsistency), deposit-money-banks, gdp, conventional-fiscal-deficit, subsidies
- Cả 5 trang đều gắn reviewed: 2026-09-23 và reviewed_by: model; không đổi last_updated do claim không đổi
- Giữ lại: không; validate_wiki_page.py --all sạch (635 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-23:19-16-02] ingest | tata_bank_alm Ch.1 — Introduction
- 9 trang mới: interest-rate-risk-in-the-banking-book-irrbb (hub), economic-value-and-earnings-perspectives-complement-each-other-in-alm, 3 cấu phần IRRBB (gap-risk, basis-risk, option-risk), credit-spread-risk-in-the-banking-book-csrbb, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital, banks-predominantly-hedge-duration-mismatches-on-balance-sheet-rather-than-via-derivatives, key-rate-duration-isolates-interest-rate-sensitivity-to-non-parallel-yield-curve-shifts; cập nhật 2 trang (alm-balance-sheet-balancing-..., modified-duration-and-pvbp-...)
- Khởi tạo 03_state/tata_bank_alm.md (bản đồ chunk Ch.1–6), cập nhật _sources_manifest.md và 02_wiki/index.md; 0 stub mới, 0 mồ côi, 0 link chết
- Còn lại: Ch.2–6 (chi tiết theo chunk ở state file)

## [2026-09-23:19-24-00] ingest | tata_bank_alm Ch.2 cụm A — Economic Value & Earnings Measures
- 9 trang mới: economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows, repricing-gap-analysis-allocates-cash-flows-into-time-bands-by-next-reset-date, duration-gap-analysis-quantifies-balance-sheet-mismatch-scaled-by-asset-base, net-interest-income-forecast-serves-as-baseline-for-prospective-alm-simulations, balance-sheet-evolution-assumptions-differentiate-run-off-static-and-dynamic-views, interest-rate-projection-approaches-contrast-forward-rates-with-unchanged-yield-curves, earning-gap-analysis-estimates-short-term-nii-sensitivity-via-periodic-impact-weights, receiver-interest-rate-swaps-stabilize-falling-rate-nii-while-magnifying-eve-duration-risk, monitoring-market-value-changes-outside-nii-horizon-prevents-deferred-interest-rate-losses; cập nhật 3 trang (economic-value-and-earnings-perspectives-complement-each-other-in-alm, interest-rate-gap-risk-stems-from-repricing-timing-mismatches, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.2 cụm A xong) và 02_wiki/index.md; tổng 654 trang wiki, 0 mồ côi, 0 link chết
- Còn lại: Ch.2 cụm B–C; Ch.3–6 (chi tiết theo chunk ở state file)

## [2026-09-23:19-30-00] ingest | tata_bank_alm Ch.2 cụm B — Funds Transfer Pricing (FTP)
- 7 trang mới: funds-transfer-pricing-ftp-allocates-margins-and-centralizes-balance-sheet-risks (hub), matched-maturity-ftp-isolates-business-margins-and-structural-treasury-contributions, funds-transfer-pricing-curve-decomposes-into-pure-interest-rate-and-liquidity-spreads, ftp-business-steering-functions-as-a-political-tool-for-balance-sheet-allocation, regulatory-lcr-and-nsfr-constraints-impose-marginal-funding-costs-on-ftp, funds-transfer-pricing-contrasts-with-derivatives-funding-value-adjustments, contingency-liquidity-and-embedded-optionality-require-specialized-ftp-add-ons; cập nhật 3 trang (xva-adjustments-reconcile-unmargined-otc-derivatives-with-cleared-market-prices, liquidity-risk, alm-balance-sheet-balancing-progresses-through-four-operational-dimensions)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.2 cụm B xong) và 02_wiki/index.md; tổng 661 trang wiki, 0 mồ côi, 0 link chết
## [2026-09-23:19-38-00] ingest | tata_bank_alm Ch.2 cụm C — Non-maturity Products & Replicating Model
- 7 trang mới: non-maturity-products-decouple-liquidity-profiles-from-interest-rate-profiles, embedded-behavioral-options-alter-banking-book-cash-flows-subject-to-eba-five-year-cap, replicating-portfolios-model-non-maturity-deposits-via-vintage-run-off-tranches, rolling-portfolios-smooth-deposit-margins-through-moving-average-market-rates, replicating-portfolio-calibration-optimizes-margin-sharpe-ratios-across-key-rates, dynamic-replication-hedges-deposit-volume-fluctuations-at-prevailing-market-rates, sticky-deposit-rates-and-unstable-deposit-betas-challenge-replication-models; cập nhật 3 trang (interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options, behavioral-modeling-of-tt1-liabilities-distorts-when-banks-actively-intervene-on-pricing-and-sales, funds-transfer-pricing-ftp-allocates-margins-and-centralizes-balance-sheet-risks)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.2 cụm C xong) và 02_wiki/index.md; tổng 667 trang wiki, 0 mồ côi, 0 link chết
- Còn lại: Ch.3–6 (chi tiết theo chunk ở state file)
## [2026-09-23:19-37-46] schema | /research — sửa theo audit + eval 3 case
- Viết lại research/SKILL.md (1 cổng duyệt gộp, schema theo nhánh, đọc theo mục, nguồn nhiều file, nhánh Conflict/inbox); đồng bộ CLAUDE.md, query description, rules/project-records.md
- Sửa grep tag YAML nhiều dòng ở research + query (60/661 trang bị bỏ sót)
- Eval dry-run 3 case × 2 bản: 9/9 cả hai; repo không bị ghi; chi tiết ở decisions.md

## [2026-09-23:19-48-00] ingest | tata_bank_alm Ch.3 — Bank ALM in Practice
- 7 trang mới: bank-specific-alm-tailors-balance-sheet-governance-to-business-models-and-regional-habitats, net-interest-income-planning-integrates-volume-run-off-and-margin-beta-across-horizons, behavioral-alm-models-customer-irrbb-optionality-and-asymmetric-interbank-competition, holistic-alm-elevates-balance-sheet-strategy-from-tactical-compliance-to-technological-advantage, zero-lower-bound-interest-rate-floors-distort-banking-book-margins-under-nirp, coupon-floors-and-indicator-floors-induce-asymmetric-nii-exposures-in-negative-rates, rapid-rate-tightening-exposes-duration-gaps-and-asymmetric-prepayment-speeds; cập nhật 3 trang (alm-balance-sheet-balancing-progresses-through-four-operational-dimensions, net-interest-income-forecast-serves-as-baseline-for-prospective-alm-simulations, interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.3 xong) và 02_wiki/index.md; tổng 674 trang wiki, 0 mồ côi, 0 link chết
- Còn lại: Ch.4–6 (chi tiết theo chunk ở state file)

## [2026-09-23:20-00-00] ingest | tata_bank_alm Ch.4 — Case Study: The Collapse of Silicon Valley Bank
- 6 trang mới: silicon-valley-bank-collapse-epitomizes-unhedged-duration-mismatches-and-uninsured-deposit-runs (case), held-to-maturity-gaap-accounting-masks-unrealized-economic-value-losses-in-banking-books, unhedged-interest-rate-swap-unwinding-magnifies-balance-sheet-vulnerability-for-short-term-pnl, svb-three-year-duration-gap-breached-supervisory-outlier-thresholds-absent-deposit-modeling-manipulation, regulatory-arbitrage-via-deposit-duration-assumptions-distorts-supervisory-irrbb-compliance, supervisory-and-governance-failures-in-interest-rate-risk-management-lessons-from-svb; cập nhật 3 trang (duration-gap-analysis-quantifies-balance-sheet-mismatch-scaled-by-asset-base, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital, economic-value-of-equity-eve-measures-net-present-value-of-banking-book-cash-flows)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.4 xong) và 02_wiki/index.md; tổng 680 trang wiki, 0 mồ côi, 0 link chết
- Còn lại: Ch.5–6 (chi tiết theo chunk ở state file)

## [2026-09-23:20-10-00] ingest | tata_bank_alm Ch.5 — Update on Regulatory and Supervisory Changes to IRRBB
- 6 trang mới: multitiered-irrbb-regulatory-framework-spans-bcbs-crd-crr-and-eba-technical-standards, eba-standardized-approach-for-irrbb-harmonizes-eve-and-nii-measurement, simplified-standardized-approach-provides-conservative-irrbb-metrics-for-small-banks, maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb, simultaneous-compliance-problem-constrains-fixed-rate-allocation-under-dual-sot-limits, supervisory-irrbb-reporting-mandates-five-standardized-templates-under-eu-2024-855; cập nhật 5 trang cũ (supervisory-outlier-test-..., monitoring-market-value-changes-..., economic-value-and-earnings-..., interest-rate-risk-in-the-banking-book-irrbb, zero-lower-bound-interest-rate-floors-...)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.5 xong) và 02_wiki/index.md; tổng 686 trang wiki, 0 mồ côi, 0 link chết, mọi trang mới đều >= 2 backlinks
- Còn lại: Ch.6 — The Future of ALM (d.3109–3269)

## [2026-09-23:20-16-00] ingest | tata_bank_alm Ch.6 — The Future of ALM
- 6 trang mới: fintech-disruption-accelerates-deposit-disintermediation-and-shortens-behavioral-maturities, tokenized-deposits-and-smart-contracts-enable-automated-interest-rate-arbitrage, deep-alm-and-advanced-analytics-enable-real-time-customer-level-balance-sheet-steering, model-governance-for-ai-in-alm-balances-predictive-power-against-black-box-opacity, climate-risk-transmission-channels-impact-bank-balance-sheets-and-ftp-pricing, granular-customer-segmentation-enhances-behavioral-modeling-of-banking-book-optionality; cập nhật 5 trang cũ (funds-transfer-pricing-..., contingency-liquidity-..., non-maturity-products-..., behavioral-alm-models-..., holistic-alm-elevates-...)
- Cập nhật 03_state/tata_bank_alm.md (đánh dấu Ch.6 và toàn bộ nguồn xong 100%) và 02_wiki/index.md; tổng 692 trang wiki, 0 mồ côi, 0 link chết, mọi trang mới đều >= 2 backlinks
- Nguồn tata_bank_alm hoàn tất toàn diện 6/6 chương

## [2026-09-23:20-28-32] lint | 692 trang
- 0 lỗi hook validate_wiki_page.py --all; 0 mồ côi; 182/182 file nguồn khớp; 16 nợ stub; 2 conflict cũ tồn đọng
- 60 trang draft đủ điều kiện stable (outlink >= 1, backlink >= 2, không conflict); 86 trang draft giữ nguyên
- Báo cáo: Claude outputs/lint-2026-09-23-692.md

## [2026-09-23:20-32-11] promote | 60 trang lên stable
- Nâng 60 trang draft đủ điều kiện (outlink >= 1, backlink >= 2, không conflict) theo danh sách người dùng duyệt từ lint 692 trang lên stable
- 86 trang draft còn lại giữ nguyên (84 trang backlink = 1, 2 trang đang gắn nhãn ⚠️ Conflict); không đổi last_updated, không chạm thân bài
- Wiki hiện đạt: 590 stable, 86 draft, 16 stub; hook validate_wiki_page.py --all sạch (692 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-23:21-28-24] research | bảng cân đối của MAs (money authorities)
- Cluster 10 trang; enrich 5 trang
- 8 claim mới ở 5 trang, 5 liên kết, 1 analysis; hook sạch 693 trang
- Báo cáo: Claude outputs/research-2026-09-23-monetary-authorities-balance-sheet.md

## [2026-09-23:21-50-00] lint | audit thuật ngữ sterilization và writing-style
- Xóa bỏ triệt để thuật ngữ dịch sai "tiệt trùng (sterilization)" ở 8 trang wiki, 1 state file và index.md, chuẩn hóa thành "nghiệp vụ trung hòa (sterilization)" / "can thiệp trung hòa"
- Quét và chuẩn hóa văn phong theo project skill writing-style trên toàn bộ wiki: sửa 8 trang vi phạm B2 (từ ngữ cực đoan/bạo lực), 9 trang vi phạm H1 ("đóng vai trò là" -> "là"), 5 trang vi phạm E4 & B1 (ẩn dụ "bốc hơi" & cụm "dẫn đến hệ quả là"), 5 trang vi phạm I4 (filler "nhìn chung")
- Không nâng last_updated theo §7.5; hook validate_wiki_page.py --all sạch 0 lỗi; 0 match cho "tiệt trùng" và các cụm từ cấm
- Báo cáo: Claude outputs/audit-2026-09-23-thuat-ngu-writing-style.md

## [2026-09-24:11-26-00] ingest | choudhry_analysing_yield_curve Ch.1 — The Yield Curve
- 7 trang mới: coupon-bias-induces-relative-yield-distortions-along-ytm-curves, par-yield-curve-derives-required-coupons-for-at-par-debt-issuance, implied-forward-rates-function-as-hedge-rates-rather-than-accurate-market-forecasts, local-expectations-hypothesis-resolves-jensens-inequality-under-risk-neutrality, humped-yield-curves-reflect-peaked-interest-rate-expectations-or-maturity-habitat-imbalances, cubic-splines-preserve-forward-rate-smoothness-via-first-and-second-derivative-continuity, collateralized-clearing-and-hedging-demand-drive-interest-rate-swaps-below-sovereign-yields
- Nâng 1 stub: yield-curve; cập nhật 6 trang liên quan: pure-expectations-hypothesis-..., liquidity-premium-hypothesis-..., yield-to-maturity-assumes-..., yield-curve-representations-..., institutional-preferred-habitats-..., swap-rate-term-structures-...; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 701 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.2–13 (choudhry_analysing_yield_curve)

## [2026-09-24:11-55-00] ingest | choudhry_analysing_yield_curve Ch.2 — A Further Look at Spot and Forward Rates
- 4 trang mới: instantaneous-forward-curves-lead-spot-curve-inflections-and-peak-earlier, arbitrage-free-bond-prices-evolve-as-martingales-under-risk-neutral-measures, mcculloch-spline-fitting-estimates-continuous-discount-functions-from-incomplete-and-noisy-coupon-bonds, term-structure-modeling-bifurcates-into-short-rate-diffusion-and-forward-rate-hjm-frameworks
- Cập nhật 4 trang: upward-sloping-yield-curves-..., bootstrapping-and-reverse-bootstrapping-..., yield-to-maturity-assumes-..., yield-curve-representations-...; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 705 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.3–13 (choudhry_analysing_yield_curve)

## [2026-09-24:13-10-00] ingest | choudhry_analysing_yield_curve Ch.3 — Interest Rate Modelling I: Primer on Basic Concepts
- 4 trang mới: ornstein-uhlenbeck-mean-reversion-prevents-infinite-drift-in-short-rate-diffusion, itos-lemma-transforms-short-rate-stochastic-dynamics-into-bond-pricing-pdes, one-factor-term-structure-models-force-perfect-yield-correlation-across-maturities, markov-property-reduces-contingent-claim-valuation-to-single-state-pdes
- Cập nhật 3 trang: parallel-yield-curve-shifts-..., term-structure-modeling-bifurcates-..., key-rate-duration-isolates-...; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 709 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.4–13 (choudhry_analysing_yield_curve)

## [2026-09-24:13-18-00] ingest | choudhry_analysing_yield_curve Ch.4 — Interest Rate Modelling II: The Dynamic of Asset Prices
- 4 trang mới: geometric-brownian-motion-ensures-strictly-positive-asset-prices-via-multiplicative-increments, itos-lemma-derives-the-lognormal-asset-price-distribution-via-convexity-drag-correction, bond-price-diffusion-derives-duration-scaling-and-quadratic-convexity-drift-from-yield-dynamics, pull-to-par-effect-forces-bond-price-volatility-to-decay-deterministically-to-zero-at-maturity
- Cập nhật 2 trang: arbitrage-free-bond-prices-evolve-as-martingales-under-risk-neutral-measures, convexity-bias-compresses-long-term-yields-and-inverts-the-ultra-long-end; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 713 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.5–13 (choudhry_analysing_yield_curve)

## [2026-09-24:13-28-00] ingest | choudhry_analysing_yield_curve Ch.5 — Interest Rate Models I
- 5 trang mới: equilibrium-models-generate-term-structures-from-macro-assumptions-while-arbitrage-free-models-calibrate-to-market-prices, vasicek-model-incorporates-mean-reversion-into-gaussian-dynamics-but-permits-negative-interest-rates, cox-ingersoll-ross-model-scales-volatility-by-the-square-root-of-rates-to-preclude-negative-yields, hull-white-model-extends-vasicek-via-time-dependent-drift-to-match-the-initial-yield-curve, black-derman-toy-model-imposes-lognormal-short-rate-dynamics-on-arbitrage-free-binomial-trees
- Cập nhật 3 trang: term-structure-modeling-bifurcates-..., one-factor-term-structure-models-force-..., ornstein-uhlenbeck-mean-reversion-prevents-...; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 718 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.6–13 (choudhry_analysing_yield_curve)

## [2026-09-24:13-36-00] ingest | choudhry_analysing_yield_curve Ch.6 — Interest Rate Models II
- 5 trang mới: heath-jarrow-morton-framework-locks-forward-rate-drift-strictly-to-volatility-structures, libor-market-models-bridge-hjm-to-observable-discrete-forward-rates-and-black-76-swaption-pricing, jump-diffusion-interest-rate-models-capture-abrupt-policy-rate-shocks-via-poisson-processes, relative-value-trading-mandates-equilibrium-models-while-derivative-market-making-requires-arbitrage-free-models, multi-factor-term-structure-models-are-demanded-by-cross-rate-correlation-and-volatility-smiles
- Cập nhật 3 trang: term-structure-modeling-bifurcates-..., one-factor-term-structure-models-force-..., statistical-arbitrage-in-fixed-income-...; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 723 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.7–13 (choudhry_analysing_yield_curve)

## [2026-09-24:13-44-00] ingest | choudhry_analysing_yield_curve Ch.7 — The Index-Linked Bond Yield Curve
- 3 trang mới: real-yield-curves-reflect-real-cost-of-capital-and-fluctuate-with-economic-growth, implied-forward-inflation-curves-isolate-marginal-inflation-expectations-via-fisher-identity, indexation-lags-require-iterative-consistency-procedures-in-real-term-structure-estimation
- Cập nhật 3 trang: real-interest-rate, breakeven-inflation-rates-incorporate-hedging-horizons-and-short-term-carry-noise, expected-inflation-is-measured-through-surveys-econometric-models-and-tips-spreads; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 726 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.8–13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-00-00] ingest | choudhry_analysing_yield_curve Ch.8 — Yield Curve Analytics in the Post-2008 Era
- 4 trang mới: dual-curve-discounting-separates-rate-projection-from-collateralized-cash-flow-discounting, credit-support-annex-discounting-incorporates-cheapest-to-deliver-collateral-optionality, derivatives-funding-valuation-adjustments-apply-bank-internal-cost-of-funds-directly-to-expected-exposure, cross-currency-basis-and-quanto-adjustments-align-internal-funding-curves-across-currencies
- Cập nhật 3 trang: plain-vanilla-interest-rate-swaps-trade-pure-risk-and-resolve-preferred-habitat-friction, liquidity-premium-compensates-for-secondary-market-depth-and-transaction-costs, multilateral-trade-compression-and-re-couponing-deflate-gross-notional-and-margin-drag; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 730 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.9–13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-04-00] ingest | choudhry_analysing_yield_curve Ch.9 — Negative Interest Rate Analytics
- 2 trang mới: discount-factor-functions-exhibit-asymmetric-convexity-and-exceed-unity-in-negative-interest-rates, negative-yield-to-maturity-implies-bond-market-prices-exceed-nominal-aggregate-cash-flows
- Cập nhật 2 trang: yield-to-maturity-equates-present-value-of-cash-flows-to-asset-price, negative-interest-rates-distort-financial-intermediation-and-test-the-zero-lower-bound; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 732 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.10–13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-08-00] ingest | choudhry_analysing_yield_curve Ch.10 — Estimating and Fitting the Yield Curve I
- 3 trang mới: nelson-siegel-and-svensson-models-fit-parsimonious-forward-curves-with-asymptotic-long-rate-stability, b-splines-and-regression-splines-transform-piecewise-polynomial-curve-fitting-into-linear-least-squares, forward-rate-oscillation-reveals-magnified-fitting-errors-and-disqualifies-linear-interpolation
- Cập nhật 3 trang: cubic-splines-preserve-forward-rate-smoothness-via-first-and-second-derivative-continuity, parametric-spline-models-trade-off-exact-repricing-against-forward-rate-smoothness, mcculloch-spline-fitting-estimates-continuous-discount-functions-from-incomplete-and-noisy-coupon-bonds; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 735 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.11–13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-18-00] ingest | choudhry_analysing_yield_curve Ch.11 — Estimating and Fitting the Yield Curve II
- 3 trang mới: variable-roughness-penalty-splines-balance-short-end-flexibility-and-long-end-smoothness, anderson-sleath-model-weights-fitting-errors-by-inverse-modified-duration, exponential-splines-linearize-discount-functions-via-asymptotic-maturity-transforms
- Cập nhật 3 trang: parametric-spline-models-trade-off-exact-repricing-against-forward-rate-smoothness, nelson-siegel-and-svensson-models-fit-parsimonious-forward-curves-with-asymptotic-long-rate-stability, mcculloch-spline-fitting-estimates-continuous-discount-functions-from-incomplete-and-noisy-coupon-bonds; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 738 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.12–13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-26-00] ingest | choudhry_analysing_yield_curve Ch.12 — Yield Curves and Relative Value
- 3 trang mới: excess-yield-spreads-isolate-local-relative-value-across-coupon-and-liquidity-dimensions, bpv-weighted-yield-spread-trading-immunizes-first-order-directional-risk-under-strict-stop-loss-governance, repo-specialness-and-financing-costs-dictate-the-break-even-hurdle-of-curve-spread-trades
- Cập nhật 3 trang: coupon-bias-induces-relative-yield-distortions-along-ytm-curves, steepeners-and-flatteners-neutralize-duration-via-pvbp-weighting-amid-structural-kinks, general-collateral-and-specials-repo-separate-cash-driven-from-collateral-driven-financing; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Tổng 741 trang wiki, 0 lỗi, 0 mồ côi; còn lại: Ch.13 (choudhry_analysing_yield_curve)

## [2026-09-24:14-31-00] ingest | choudhry_analysing_yield_curve Ch.13 — Identifying Relative Value in the US Treasury Market
- 3 trang mới: ancillary-yield-curves-expand-benchmark-definitions-via-strict-irr-admissibility, geometric-programming-optimizes-continuous-discount-curves-under-bounded-uncertainty, ancillary-anchored-butterfly-trades-isolate-relative-value-in-hyper-liquid-treasury-markets
- Cập nhật 3 trang: butterfly-and-condor-trades-exploit-curve-curvature-and-differing-market-quoting-conventions, dv01-weighted-price-fitting-accelerates-yield-curve-optimization-over-nonlinear-yield-searches, repo-specialness-and-financing-costs-dictate-the-break-even-hurdle-of-curve-spread-trades; cập nhật 03_state/choudhry_analysing_yield_curve.md và index.md
- Nguồn choudhry_analysing_yield_curve hoàn tất 100% (Ch.1–13 xong; Appendix & Index bỏ qua theo §2); tổng 744 trang wiki, 0 lỗi, 0 mồ côi

## [2026-09-24:15-28-46] review | 5 trang
- Đạt đối chiếu nguồn gốc: exchange-rate (bổ sung clippings vào sources), monetizing-the-deficit-creates-high-powered-money-and-inflation, financial-and-monetary-regime, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital, current-account-balance (thêm chú thích §7.5 Ch.2 d.797–815)
- Cả 5 trang đều gắn reviewed: 2026-09-24 và reviewed_by: model; không đổi last_updated do claim không đổi; sửa 4 link chết tồn đọng ở Ch.10–11
- Giữ lại: không; validate_wiki_page.py --all sạch (744 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-24:15-41-26] review | 5 trang
- Đạt đối chiếu nguồn gốc: potential-gdp-measures-productive-capacity-at-full-employment, alm-balance-sheet-balancing-progresses-through-four-operational-dimensions, financial-system-transfers-funds-through-direct-and-indirect-channels, bank-runs-investor-strikes-and-multiple-equilibria, discount-window
- Cả 5 trang đều gắn reviewed: 2026-09-24 và reviewed_by: model; không đổi last_updated do claim không đổi
- Giữ lại: không; validate_wiki_page.py --all sạch (744 trang quét, 0 lỗi, 0 mồ côi)

## [2026-09-24:15-58-27] lint | 744 trang
- 0 lỗi hook validate_wiki_page.py --all; 0 mồ côi; 182/182 file nguồn khớp; 15 nợ stub; 2 conflict cũ tồn đọng
- 73 trang draft đủ điều kiện stable (outlink >= 1, backlink >= 2, không conflict); 84 trang draft giữ nguyên
- Báo cáo: Claude outputs/lint-2026-09-24-744.md

## [2026-09-24:16-10-00] schema | triage _inbox.md và chuẩn hóa chú thích During, Ch.28
- Cập nhật 03_state/_sources_manifest.md: cargill_central_bank_policy hoàn tất 100%
- Sửa dải dòng chú thích §7.5 Ch.28 (bond futures) ở 2 trang; ghi nhận chuẩn hóa định dạng chú thích During vào decisions.md
- Dọn sạch 3 mục trong _inbox.md (0 nợ inbox); validate_wiki_page.py --verify-sources và --all đạt 100%

## [2026-09-24:16-26-42] promote | 73 trang lên stable
- Nâng 73 trang draft đủ điều kiện (báo cáo lint-2026-09-24-744.md) lên stable; không đổi last_updated, không đụng thân bài
- 84 trang draft giữ nguyên (82 trang backlink = 1, 2 trang conflict); 0 trang bị loại trong lượt
- validate_wiki_page.py --all sạch (744 trang quét, 0 lỗi, 0 mồ côi; hiện có 645 stable, 84 draft, 15 stub)

## [2026-09-24:21-40-00] ingest | imf_macro_accounting Ch.5 — overhaul Batch 1 (Cấu trúc + Đối tượng)
- Viết lại toàn diện 9 trang theo chuẩn schema/writing-style hiện tại: monetary-statistics-are-stock-data-recorded-on-a-cash-basis, foreign-currency-items-in-monetary-statistics-are-converted-at-the-end-period-exchange-rate, consolidation-of-monetary-authorities-and-dmb-accounts-eliminates-internal-claims-to-determine-broad-money, monetary-accounts-net-claims-on-government-but-keep-claims-on-deposit-money-banks-gross, the-typical-monetary-authorities-balance-sheet-itemizes-foreign-assets-and-shows-reserve-money-by-holder, the-analytical-monetary-authorities-balance-sheet-groups-items-into-nfa-nda-and-rm, the-analytical-deposit-money-bank-balance-sheet-separates-required-from-excess-reserves, narrow-money-m1, quasi-money.
- Sửa lỗi hook `--all` bằng cách gán `type` frontmatter và chèn thêm `[[wikilink]]` liên kết nội bộ.
- Cập nhật 03_state/imf_macro_accounting.md; validate_wiki_page.py --all đạt 100% (744 trang quét, 0 lỗi, 0 mồ côi).

## [2026-09-24:21-45-00] ingest | imf_macro_accounting Ch.5 — overhaul Batch 2 (Cân đối / Đồng nhất thức)
- Rà soát và cập nhật 8 trang thuộc nhóm phương trình/cân đối nền tảng: reserve-money, money-supply-equals-net-foreign-assets-plus-net-domestic-assets, change-in-net-foreign-assets-links-the-monetary-survey-to-the-balance-of-payments, the-money-multiplier-links-reserve-money-to-the-money-supply, the-quantity-theory-links-money-velocity-prices-and-output, demand-for-money-is-a-demand-for-real-balances-driven-by-income-and-opportunity-cost, real-interest-rate, valuation-adjustments-separate-transaction-flows-from-exchange-rate-revaluation-of-stocks.
- Sửa lỗi định dạng công thức toán học (`$$...$$` và `$ ... $`) trong một số file bị rớt lại từ đợt kiểm tra quy định format toán học.


## [2026-09-24:21-50-00] ingest | imf_macro_accounting Ch.5 — overhaul Batch 3 (Cơ chế)
- Rà soát và cập nhật 7 trang cơ chế điều hành chính sách tiền tệ: monetary-authorities-influence-reserve-money-through-five-direct-instruments, monetary-authorities-control-over-reserve-money-is-incomplete, sterilization-offsets-fx-intervention-but-only-temporarily, fixed-exchange-rates-make-the-money-supply-endogenous-while-floating-rates-restore-monetary-control, perfect-capital-mobility-with-a-fixed-exchange-rate-strips-monetary-policy-of-independence, currency-substitution-undermines-monetary-control, financial-innovation-blurs-the-boundary-of-money.
- Nâng cấp stub dollarization lên draft và liên kết bổ sung nguồn imf_macro_accounting.
- Cập nhật 03_state/imf_macro_accounting.md; validate_wiki_page.py --all tiếp tục đạt 100% sạch (744 trang quét).

## [2026-09-24:22-00-00] ingest | imf_macro_accounting Ch.5 — overhaul Batch 4 (Đặc thù chuyển đổi & Kỹ thuật IMF) — hoàn tất Ch.5
- Rà soát toàn bộ 13 trang thuộc cụm đặc thù kinh tế chuyển đổi (F1) và giao dịch IMF / Case 3 tầng IFS (Appendix): lack-of-bank-competition-in-transition-economies-forces-nonprice-credit-rationing, absence-of-money-and-financial-markets-precludes-open-market-operations-in-early-transition, old-fixed-rate-loans-and-weak-financial-discipline-complicate-interest-rate-liberalization, wide-deposit-lending-spread-in-transition-economies-reflects-four-cost-factors, interenterprise-arrears-substitute-for-bank-credit-when-budget-constraints-are-not-hardened, transition-economies-experience-large-discrete-jumps-in-money-velocity, high-government-financing-needs-subordinate-monetary-policy-to-fiscal-needs, imf-quota-and-credit-tranches-determine-a-members-reserve-position-in-the-fund, quota-payment-and-reserve-tranche-drawdowns-leave-net-foreign-assets-unchanged-while-credit-tranche-purchases-do-not, a-worked-example-shows-how-monetary-authorities-dmb-and-nbfi-balance-sheets-reconcile-into-the-financial-survey, hyperinflation, monobank, non-performing-loans.
- Bổ sung liên kết mạng từ the-quantity-theory-links-money-velocity-prices-and-output sang transition-economies-experience-large-discrete-jumps-in-money-velocity; nâng transition-economies-experience-large-discrete-jumps-in-money-velocity từ draft lên stable (đạt đủ backlink >= 2, 0 conflict).
- Cập nhật last_updated: 2026-09-24 và hoàn tất 100% đợt đại tu toàn diện 4 Batch của Chương 5 IMF Macroeconomic Accounting.
- Cập nhật 03_state/imf_macro_accounting.md; validate_wiki_page.py --all đạt 100% sạch (744 trang quét, 0 lỗi, 0 mồ côi).

## [2026-09-24:22-21-55] research | stock và flow — quan hệ động học
- Cluster 13 trang (người dùng duyệt vượt giới hạn 10); enrich 4 trang: 8 claim mới (IMF Ch.4, Cargill Ch.3), 6 link, 1 analysis mới; 3 trang stable → draft
- 4 mục _inbox chờ /review-node (d.3470, d.1149, diễn giải lãi ở debt-dynamics, link/locator monetary-statistics)
- Báo cáo: Claude outputs/research-2026-09-24-stock-flow.md

## [2026-09-24:22-27-12] review | 5 trang
- Sửa claim sai (đặt reviewed model): balance-of-payments-flows-differ-… (hai tồn kho là dự trữ và nợ nước ngoài, d.3470); flow-of-funds-fundamental-… ("tiết kiệm lũy kế" → tiết kiệm của kỳ; bỏ "hữu hình"); debt-dynamics-… (lý do vắng số hạng lãi, d.3875)
- monetary-statistics-… (bỏ GFS, link dời chỗ, locator); foreign-currency-items-… (bỏ gán tỷ giá bình quân cho BOP, thêm điều kiện OIN d.4873, bỏ câu tiền cơ sở); 2 trang stable → draft
- Không trang nào bị giữ lại; 1 mục _inbox mới: locator Box 5.8 lệch ở valuation-adjustments-… và trang analysis stock-flow

## [2026-09-24:22-31-00] review | 2 trang
- Sửa claim sai (đặt reviewed model): valuation-adjustments-… (thêm nhóm thay đổi khác d.4843, giả định minh hoạ d.4853, locator VAd d.4845–4871, OIN d.4873; bỏ "đầy đủ nhất trong nguồn"); stock-flow analysis (locator VAd, thêm d.2339 no-Ponzi, bỏ xếp lãi nhập gốc vào Other)
- valuation-adjustments-… stable → draft; không trang nào bị giữ lại; mục _inbox locator Box 5.8 đã xử lý, xoá

## [2026-09-24:22-33-34] research | NDA (Net Domestic Assets)
- Cluster 12 trang (10 core + 2 bổ sung theo người dùng); enrich 5 trang: 5 claim mới (IMF Ch.5), 5 link nội bộ; 5 trang stable → draft
- Làm rõ cơ chế trần NDA (NDA ceiling), vai trò kinh tế vĩ mô NCG/CPS, hàm phản ứng lạm phát, triệt tiêu nội bộ CDMB* và kỹ thuật tỷ giá cố định OIN
- Báo cáo: Claude outputs/research-2026-09-24-nda.md

## [2026-09-24:22-49-31] research | NDC (Net Domestic Credit)
- Cluster 13 trang (gỡ hạn mức theo yêu cầu người dùng); enrich 6 trang: 6 claim mới (IMF Ch.3, Ch.5; Cargill Ch.13), 6 link nội bộ; 5 trang stable → draft
- Làm rõ cơ chế hấp thụ nợ công qua dự trữ dư thừa, bóp méo phân bổ tín dụng, né tránh trần NDC qua nợ đọng liên doanh nghiệp và chuyển từ kiểm soát chọn lọc sang trần tổng lượng
- Báo cáo: Claude outputs/research-2026-09-24-ndc.md

## [2026-09-24:22-59-53] research | OINs (Other Items Net)
- Cluster 10 trang; enrich 5 trang: 8 claim mới (IMF Ch.5), 5 link nội bộ; 2 trang stable → draft
- Làm rõ cấu phần OIN* và OIN_d (vốn, quỹ, lãi/lỗ, SDR, float), dấu kế toán nợ/tài sản, cơ chế hấp thu tái định giá VAd và đối chiếu 3 tầng IFS
- Báo cáo: Claude outputs/research-2026-09-24-oins.md

## [2026-09-24:23-10-20] research | net-credit-to-government
- Cluster 14 trang (vượt trần 10 theo yêu cầu người dùng); enrich 4 trang: 6 claim mới (IMF Ch.3, Ch.5), 6 link; government-deposits stable → draft
- 5 mục _inbox.md chờ /review-node; case Ba Lan Ch.5 d.5147–5177 dừng vì chưa [x]
- Báo cáo: Claude outputs/research-2026-09-24-net-credit-to-government.md

## [2026-09-24:23-14-41] review | 5 trang
- Đạt sau sửa (reviewed_by: model): net-credit-to-government (đoạn 2 viết lại theo d.4835/d.2209, sửa chú thích d.5142, bổ sung chú thích), net-domestic-credit (đoạn 2 nói quá d.4837), government-borrowing-… (bỏ claim dự trữ dư thừa không có trong nguồn, sửa lý do link), high-government-financing-needs-… (bỏ đoạn 2 không có trong nguồn), fiscal-imbalance-… (dải dòng d.5769–5772 → d.5786–5788, bỏ "luôn nới lỏng")
- Giữ lại: không; 1 mục _inbox.md cho credit-to-the-private-sector (sai tên mục ở chú thích d.5142)

## [2026-09-24:23-25-04] research | thống nhất ký hiệu NCG
- Quy ước: $NCG^*$ cấp nhà chức trách tiền tệ, $NCG$ cấp hệ thống ngân hàng; $NDCG$ trong công thức M2 đổi thành $NCG$ (ghi chú ký hiệu gốc); giữ $\Delta NDC_g$ trong đồng nhất thức tài trợ khu vực, thêm câu nối
- 5 trang: net-credit-to-government (câu quy ước), net-domestic-credit, money-supply-… (stable → draft, bỏ câu rào đón về NDCG), government-borrowing-…, government-saving-investment-gap-… (chỉ thêm link)

## [2026-09-24:23-41-36] research | bảng cân đối nhà chức trách tiền tệ
- Cluster 17 trang (vượt trần 10 theo yêu cầu người dùng); enrich 4 trang: 7 claim mới (IMF, Bindseil, Cargill), 7 link, 1 analysis (neo chính sách quyết định NFA có là nhân tố tự định); typical, central-bank, autonomous-factors stable → draft
- 7 mục _inbox.md chờ /review-node
- Báo cáo: Claude outputs/research-2026-09-24-monetary-authorities-balance-sheet.md

## [2026-09-24:23-46-32] review | 5 trang
- Đã sửa, đặt reviewed_by: model: the-analytical-… (OIN* ngược chiều d.4624; "mỗi nguồn gốc ứng một công cụ" sai: dự trữ bắt buộc qua bên nợ), sterilization-capacity-… (đọc sai Bindseil, công thức Cargill không giải mã được trong md, d.5065–5070 → d.5060–5062), claims-on-DMB (ghép cặp hợp nhất sai), monetary-accounts-net-… (bỏ "khu vực tư gộp" và lý do tự thêm, bổ sung lý do 2 d.4612), consolidation-of-… (bỏ lý do tính trùng, sửa link M2)
- 3 trang stable → draft; 2 mục _inbox.md mới (locator sterilization-offsets; title/type 4 trang cho lint)

## [2026-09-24:23-51-01] review | 4 trang
- Đã sửa, đặt reviewed_by: model: the-typical-… (danh mục Box 5.1, bỏ "định chế phi tài chính"), credit-to-the-private-sector (bỏ "động lực chủ yếu của NDA", sửa d.4837 nói quá, bỏ mốc 1991–94, sửa tên mục d.5142), central-bank (Bank of Ireland không "tư nhân", HKMA không "ủy thác in", đoạn giám sát viết lại theo d.2600–2602, nhiệm vụ kép theo d.4690–4708, sửa 4 chú thích lệch dòng)
- Đạt, chỉ sửa chú thích: sterilization-offsets-… (d.5065–5070 → d.5062, d.5071–5083 → d.5082)

## [2026-09-25:09-18-05] ingest | imf_macro_accounting Ch.6 — viết lại (Flow of Funds)
- 4 trang mới: reading-the-flow-of-funds-by-rows-…, government-disposable-income, private-disposable-income, external-imbalance-is-diagnosed-…; viết lại 4 trang (sector-columns + Box 6.4, recording-conventions, a-real-flow-of-funds sửa claim chú thích 4, constraints); chỉ thêm link/locator 3 trang
- Không stub mới; --all sạch (750 trang, 0 vấn đề, 0 mồ côi)
- Ch.6 xong; phần còn lại của nguồn: Ch.1 (xem state file)

## [2026-09-25:09-25-37] review | 5 trang
- Đã sửa và đặt reviewed_by: model cho cả 5 trang. government-disposable-income: bỏ claim "C_g ở Ch.3 gồm chuyển nhượng và lãi" (d.2073 không nói) và câu "hai cách tính cho cùng một khoảng chênh". private-disposable-income: bỏ vế "gồm hộ gia đình lẫn doanh nghiệp". reading-by-rows: bỏ "phần lớn".
- external-imbalance: link CAB=ΔNFA gán sai phạm vi (đồng nhất thức bao cả ba nguồn tài trợ); bỏ "hay cả hai". sector-columns: sửa mâu thuẫn với d.5776 (bảng có chỉ ra khu vực mất cân đối), thêm locator d.5594, d.5673
- Còn chờ review từ lượt ingest Ch.6: a-real-flow-of-funds, recording-conventions, constraints

## [2026-09-25:09-38-21] ingest | imf_macro_accounting Ch.2 B1 (A1+A2, d.607–934) — đối chiếu lại
- 6 trang mới: gross-output, intermediate-consumption, net-investment, gross-domestic-saving, nominal-gdp, underground-economy
- Sửa claim, về draft: net-domestic-product, compensation-of-employees, real-gdp, gdp, net-exports, measured-gdp-…; thêm locator 7 trang
- Còn B2 (d.935–1058), B3 (d.1059–1241), B4 (d.1524–1650)

## [2026-09-25:09-43-19] ingest | imf_macro_accounting Ch.2 B2 (B+C, d.935–1058) — đối chiếu lại
- 10 trang mới: net-material-product, gross-material-product, laspeyres-price-index, paasche-price-index, wholesale-price-index, producer-price-index, sauerbeck-index, policy-induced-inflation, cost-push-inflation, demand-pull-inflation
- core-inflation-… về draft (2 câu không nguồn IMF → câu trỏ); 14 trang khác khớp nguồn; 2 mục mới ở _inbox
- Còn B3 (d.1059–1241), B4 (d.1524–1650)

## [2026-09-25:09-45-53] review | 5 trang
- Đạt: gdp (thêm locator d.656), gndi
- Sửa, về draft: reserve-money (bỏ diễn giải trọng số không có trong nguồn, d.4647–4651); reserve-assets-… (chú thích 5 ở d.3597 không phải d.3591; câu tách NFA hệ thống ngân hàng gán lý do sai → theo d.3975–3977); cpi (2 câu không nguồn → câu trỏ; locator Boskin d.932–936)
- Gỡ mục cpi khỏi _inbox (đã xử lý)

## [2026-09-25:09-48-40] review | 5 trang (ingest lại Ch.2, lượt 1/5)
- Đạt: real-gdp (tách câu nối chấm phẩy, không đổi claim), core-inflation-… (thêm locator Pricing Policies d.1134–1144 cho ý tự do hóa giá), measured-gdp-…, net-exports, laspeyres-price-index (thêm locator Paasche d.1015)
- Không có claim sai; còn 17 trang từ luồng ingest lại Ch.2 chờ review

## [2026-09-25:09-54-11] lint | 766 trang
- Máy: 0 lỗi trang, 0 mồ côi; 1 file nguồn chưa kê (Clippings/Term premia); 25 OCR đều báo giả. Tay: 2 conflict tồn, 5 vi phạm title/type, 1 cặp trùng (foreign-exchange-reserves), 14 nợ stub, 2 khái niệm chưa có trang (broad-money, velocity), 0 stale
- Inbox: 14/16 mục đề xuất xoá (đã xử lý ở review 24/9); 58 trang đủ điều kiện stable (28 đã review, 30 chưa)
- Báo cáo: Claude outputs/lint-2026-09-25-766.md

## [2026-09-25:10-02-03] schema | xử lý lint 2026-09-25 (766 trang)
- Title: 29 trang Title Case → đúng tên file; 5 trang Ch.5 analysis một nguồn → concept; đổi tên to-what-extent-…-1990-91-… → to-what-extent-was-polands-early-transition-output-decline-overstated (sửa 5 link + ví dụ §8 schema)
- Trang mới: broad-money (draft, Ch.5 d.4713–5144), velocity-of-money (stub); inbox xoá 16/16 mục đã xử lý; decisions.md + ingest/SKILL.md: ngoại lệ stale cho ingest lại dạng đối chiếu, quy ước title
- Không xử lý: foreign-exchange-reserves không phải trùng (nghĩa dự trữ quốc tế, rộng hơn cấu phần FX), giữ lại; 14 nợ stub chờ /research; 2 conflict chờ B3–B4; --all 768 trang sạch

## [2026-09-25:10-17-17] research | quasi-fiscal mechanics: 8 concept + 1 analysis
- Tạo: 9 trang mới (8 concept pages kênh mechanics + 1 analysis page tổng hợp); update quasi-fiscal-operations + index.md §quasi-fiscal-mechanics
- Validation: 777 trang, 0 lỗi, 0 mồ côi; analysis page đã có backlink từ quasi-fiscal-operations
- Phạm vi: tám kênh mechanics từ phát hành tiền cơ sở → bù trừ NFA-NDA; synthesis không nhét thêm claim mới từ nguồn


## [2026-09-25:10-21-45] research | macro-accounting mechanics: foundation page
- Tạo: 1 trang concept "macro-accounting-mechanics-explains-how-transactions-create-distortion-in-reported-deficits" (bridge note giữa quasi-fiscal-operations và 8 kênh chi tiết)
- Nội dung: Giải thích ba nguyên lý kế toán (kép, consolidation, nhân tiền) và cơ chế che giấu thâm hụt từ đó
- Update: quasi-fiscal-operations.md (thêm link) + index.md (thêm vào danh mục quasi-fiscal-mechanics)
- Validation: 778 trang, 0 lỗi, 0 mồ côi

## [2026-09-25:11-45-50] research | quasi-fiscal (công cụ QFO + hub)
- Cluster 8 trang; enrich 3 trang
- 6 claim mới ở 3 trang (quasi-fiscal-operations, credit-subsidies về draft), 4 link; 1 mục inbox (primary-liquidity lệch d.4653)
- Báo cáo: Claude outputs/research-2026-09-25-quasi-fiscal.md

## [2026-09-25:11-54-22] research | cơ chế trợ cấp tỷ giá
- Cluster 8 trang; enrich 4 trang
- 8 claim mới ở 4 trang (cả 4 stable → draft), 1 link; 1 mục inbox (unit-of-account câu không nguồn)
- Báo cáo: Claude outputs/research-2026-09-25-exchange-rate-subsidies.md

## [2026-09-25:12-37-19] review | 1 trang
- Đã sửa: unit-of-account-in-the-balance-of-payments (bỏ cảnh báo "đọc sai chiều" và câu hai bút toán lệch — không có trong d.3508/d.3510); reviewed_by: model
- Ghi inbox: exchange-rate dòng 13 mắc cùng claim không nguồn (d.3508)

## [2026-09-25:12-45-41] review | 4 trang
- Đã sửa: exchange-rate (bỏ cảnh báo d.3508 không nguồn; clippings chỉ nói Nhật, thêm d.22–24; stable → draft), primary-liquidity-injection (policy-controlled lệch d.4653; thuật ngữ không có trong nguồn; nhân tiền về d.4707), quasi-fiscal-operations (bỏ "không phải ý định lừa dối"; câu PSBR theo d.2107), analysis 8 kênh (thêm locator, bỏ seigniorage, bù trừ tự động, RM↑50; ví dụ r = 10% ghi là minh hoạ)
- Cả 4 trang reviewed_by: model; inbox thêm 4 trang thành phần có locator sai hoặc claim không nguồn

## [2026-09-25:12-55-41] research | chế độ tỷ giá
- Cluster 16 trang (vượt giới hạn 10 theo chỉ định người dùng); enrich 5 trang
- 7 claim mới ở 5 trang, 7 link; 3 trang stable → draft; enrich trang Ba Lan dừng vì Ch.1 [ ]; 2 mục inbox
- Báo cáo: Claude outputs/research-2026-09-25-exchange-rate-regimes.md

## [2026-09-25:12-59-16] lint | 16 trang (cluster chế độ tỷ giá)
- 0 lỗi máy/mồ côi/conflict/OCR; trùng lặp 2, khái niệm chưa có trang 2, Atomic 1, title 1, nợ stub 1; verify-sources: 1 file Clippings chưa kê
- 5 trang đủ điều kiện stable; triage 9 mục inbox (3 xoá, 6 gộp)
- Báo cáo: Claude outputs/lint-2026-09-25-16.md

## [2026-09-25:13-04-51] ingest | imf_macro_accounting + cargill_central_bank_policy — dọn nợ lint cluster tỷ giá
- sterilization stub → draft (IMF d.3969, d.5060–5062, d.5082; Cargill d.3979); 2 stub mới: managed-float, parallel-foreign-exchange-market
- 13 link chèn vào câu có sẵn (7 managed-float, 6 parallel-…; bỏ underground-economy vì "chợ đen" ở đó là kinh tế ngầm)
- Không đổi phần nguồn còn lại; state 2 nguồn + index §Sources đã cập nhật

## [2026-09-29:19-31-05] schema | Tổ chức lại `/research` theo pha Map → Deep read
- SKILL.md viết lại: map subcluster lưu file, deep read ≤ 15 / enrich ≤ 7, proposal mã mục ≤ 20
- `00_schema.md` §2, §3, §4, §9 và bảng operation trong `CLAUDE.md` cập nhật theo
- Lý do: decisions.md [2026-09-29]

## [2026-09-30:14-35-00] schema | Evergreen audit — Atomic + tag + luật 6
- Hook: thêm `--size` (trang > 1.000/250 từ), `--tags` (từ vựng), `--style` (luật 6 + văn phong)
- Schema: §4 ngưỡng mềm; §5 +dấu hiệu vượt ngưỡng; §6 tag vocabulary rule; §7 6 luật + luật 6 "người đọc là chủ wiki"
- Skill & CLAUDE.md: ingest (--tags b3, --size b4+phép thử b4, outlink b5, --size/--style b9), research (Pha 2 loại oversized, Pha 3 luật 6+--style), lint (bước 0 +3 lệnh, 12→15 tiêu chí), writing-style (+F4 profile wiki), CLAUDE.md +3 dòng công cụ

## [2026-10-10:14-27-16] schema | Viết lại `CLAUDE.md` quanh mục "Luồng vận hành"
- Gộp "Sáu operation" + "Trạng thái phiên" thành trình tự 8 bước + bảng 5 cột; bảng công cụ chia bắt buộc / theo nhu cầu
- Sửa quy tắc 4: research chờ duyệt ở Pha 3; quy tắc 1–6 giữ số. `--all`: 790 trang, 0 lỗi
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:14-37-36] schema | Chuyển "Luồng vận hành" sang `00_schema.md` §13
- Đính chính mục 14-27-16: trình tự 8 bước + bảng operation nằm ở schema §13; `CLAUDE.md` chỉ còn mục "Khởi động" 2 bước
- `query/SKILL.md`, `research/SKILL.md`: đọc riêng §13 khi chưa ghi trang; `README.md` bảng "Đọc từ đâu" sửa theo. `--all`: 790 trang, 0 lỗi
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:14-46-45] schema | Đơn giản hoá ký hiệu trong `CLAUDE.md`
- Chỉ còn `§N`; luật con viết "§7 luật 5"; bỏ `§7.5`, `§Sources`, mũi tên và ký hiệu toán trong câu; con trỏ file thành bảng
- Thêm: `01_sources/` + `Claude outputs/` ngoài git, exit 2 của hook, không có lệnh kiểm một trang. Không đổi luật; quy tắc 1–6 giữ số. `--all`: 790 trang, 0 lỗi

## [2026-10-10:14-51-56] schema | Chặn ghi `01_sources/` bằng permission; thêm skill `/handoff`
- `.claude/settings.json`: `permissions.deny` cho `Edit` và `Write` trên `/01_sources/**`; không chặn được lệnh shell, `--verify-sources` vẫn là lưới sau
- `.claude/skills/handoff/SKILL.md` (chỉ người dùng gọi): gom dữ kiện phiên, chép lại việc tồn còn mở thay vì trỏ handoff cũ. `--all`: 790 trang, 0 lỗi
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:14-55-07] schema | Hook `SessionStart`, subagent `source-verifier`, evals `research`, tắt plugin
- Hook: `--session-start` in handoff mới nhất, khai báo `SessionStart` (`startup|clear`) trong `.claude/settings.json`
- Thêm `.claude/agents/source-verifier.md` (chỉ đọc, chỉ khi người dùng gọi) và `research/evals/evals.json` (3 eval); `.claude/settings.local.json` tắt 5 plugin cho project. `--all`: 790 trang, 0 lỗi
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:15-18-11] schema | Mỗi quy tắc một chỗ ở; xoá §13, quy trình về skill
- `00_schema.md` còn §1–§12; bảng operation của §13 thành 3 dòng mở đầu ở 6 `SKILL.md`; `CLAUDE.md` 980 → 805 từ, bỏ "Nhắc nhanh" (chuyển `rules/wiki-pages.md`)
- Xoá `rules/project-records.md`; handoff thủ công; `§7.x` → `§7 luật x`; sửa docstring hook. `--all`: 790 trang, 0 lỗi
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:15-58-56] schema | Tối giản vận hành: bỏ promote, lint sửa mã đã duyệt, coverage tính trạng thái chunk
- `CLAUDE.md` 6 → 4 quy tắc; schema §9 còn `stub`/`draft`, §10 bỏ đánh dấu chunk bằng tay; viết lại skill `ingest` (5 bước, bảng merge) và `lint` (6 tiêu chí); xoá skill `promote`
- Hook: thêm `--lint`, `--guard-sources` (PreToolUse), bảng nợ đầu phiên, kiểm trang sót index; bỏ `--tags`, `--stub-debt`, `--inbox-debt`. `--all`: 790 trang, 0 lỗi, 4 mồ côi, 11 sót index; `--coverage`: 223 chunk (phu 112, do 75, chua 19, mien 17)
- Lý do: decisions.md [2026-10-10]

## [2026-10-10:16-03-24] schema | Dọn index theo cơ chế mới; viết lại sơ đồ luồng vận hành
- `02_wiki/index.md`: thay bảng Sources ghi tay bằng dòng trỏ tới `--coverage` và bản kê; thêm 11 trang sót (1 dòng cạnh trang đô la hoá, 3 nhóm Clippings mới)
- `.claude/docs/luong-van-hanh.html`: 5 operation, 4 quy tắc, sơ đồ hệ thống và luồng vận hành mới. `--all`: 790 trang, 0 lỗi, 4 mồ côi, 0 sót index

## [2026-10-10:16-12-31] lint | 790 trang
- K 2, C 0, O 4, S 16 stub + 16 thuật ngữ thiếu trang, L 3, G 37 file chưa kê + 94 chunk chưa phủ hết, I 10; `01_sources/` 0 file lệch
- Chưa sửa mã nào, chờ duyệt
- Báo cáo: `Claude outputs/lint-2026-10-10-790.md`

## [2026-10-10:16-20-53] lint | 797 trang — sửa các mã đã duyệt
- Đã sửa O1–O4, L1–L3, S2a–S2g (7 stub mới), G1 (37 file vào bản kê, 3 source id mới), I1–I3; mục lint liền trước ghi lượt báo cáo
- `--all`: 797 trang, 0 lỗi, 0 mồ côi, 0 sót index; `--verify-sources`: 219 file, 0 lệch, 0 chưa kê
- Còn chờ K1, K2, I4–I10, S1, S2h–S2n; báo cáo: `Claude outputs/lint-2026-10-10-790.md`

## [2026-10-10:16-26-13] review | 5 trang
- Đạt sau khi sửa (2): current-account-monitoring-depends-on-the-exchange-rate-regime (bỏ câu về quy đổi nội tệ, d.3508 không nói), currency-substitution-undermines-monetary-control (bỏ "lãi suất thực âm"; chú thích về d.5018, d.5020, d.5020–5022)
- Đã sửa, không đặt reviewed (3 trang quasi-fiscal): số nhân $m=1/r$ và ví dụ 100 → 1.000 thay bằng công thức 5.14 (d.4945–4951); OIN theo d.4616, $ theo d.4772–4780; hấp thụ theo d.803–809; cấu phần vãng lai theo d.3566
- Giữ lại: chuỗi quasi-fiscal → nhập khẩu → vãng lai và ý lỗ bị che trong OIN không có đoạn nguồn; ghi `_inbox.md`

## [2026-10-10:16-28-50] review | đổi type 3 trang quasi-fiscal sang analysis
- Người dùng duyệt: quasi-fiscal-spending-increases-imports-…, money-multiplier-cascade-…, quasi-fiscal-losses-hidden-… từ `concept` sang `analysis`; mỗi trang thêm một câu nêu nguồn chỉ bàn quasi-fiscal ở Box 3.7 (d.2491–2505)
- Chưa đặt `reviewed`; 5 trang cùng cụm chưa review, ghi `_inbox.md`

## [2026-10-10:16-32-06] review | 5 trang
- Đạt, giữ `reviewed` cũ (1): primary-liquidity-injection-when-quasi-fiscal-central-bank-lends
- Đã sửa, không đặt `reviewed` (4): leanness (bỏ ngưỡng ≥2 và câu "đi kèm thâm hụt thanh khoản", nguồn d.666, d.682 nói ngược); nfa-nda-offset (bù trừ một đổi một chỉ cho phần NDA vượt cầu tiền, d.4827–4833); quadruple-entry (bảng ví dụ sai quy ước dấu d.5673); monetary-survey-consolidation (chú thích về Box 5.5)
- Giữ lại: nhận định gắn quasi-fiscal ở 4 trang không có đoạn nguồn, một link sai đích; ghi `_inbox.md`

## [2026-10-10:16-33-57] review | đổi type 5 trang quasi-fiscal sang analysis, tách trang leanness
- Người dùng duyệt: 5 trang còn lại của cụm quasi-fiscal từ `concept` sang `analysis`; 3 trang dẫn IMF thêm câu nêu nguồn chỉ bàn quasi-fiscal ở Box 3.7
- Tách định nghĩa chỉ số khỏi balance-sheet-expansion-leanness-… thành trang concept leanness-indicator-of-the-central-bank-balance-sheet (claim và chú thích giữ nguyên, chỉ chuyển chỗ); thêm vào index
- Còn trong `_inbox.md`: link "trần NDA" sai đích

## [2026-10-10:16-40-27] review | 5 trang
- Hàng đợi mặc định (14 backlink mỗi trang), cả 5 đạt sau khi sửa và đã đặt `reviewed`: general-collateral-and-specials-repo-…, interest-rate-risk-in-the-banking-book-irrbb, liquidity-risk, loanable-funds-framework-…, open-market-operations
- Claim đã sửa: liquidity-risk dẫn Cargill d.720–740 (đoạn về Đức, Nhật) cho định nghĩa, đoạn PIK không có chú thích; repo có 3 phân khúc chứ không phải 2, phần Choudhry nói quá d.4926; IRRBB thêm "ngắn hạn/dài hạn", CRD IV, "tạo lập thị trường"; OMO gán cho Bindseil d.1373 ý về autonomous factors, "dưới 14 ngày"
- loanable-funds: sửa ba lý do chọn khung theo d.1624, bổ sung tên mục cho 7 chú thích

## [2026-10-10:16-47-18] review | 1 trang
- repo-specialness-and-financing-costs-dictate-the-break-even-hurdle-of-curve-spread-trades: đã sửa, không đặt `reviewed`
- Bỏ các claim không có trong nguồn (lãi suất repo âm, "biến lãi thành lỗ ròng", rủi ro đối tác của T-bill, quy ước 360 ngày, tập Ancillary "chuẩn hóa chi phí repo"); giữ phần Choudhry Ch.12 d.4922–4926, d.4824–4832 và Ch.13 d.5126, d.5349–5353; cơ chế special dẫn Düring Ch.14 d.24
- Giữ lại: trang chứa ba ý, title chỉ phủ ý đầu; cần tách, ghi `_inbox.md`

## [2026-10-10:21-09-21] ingest | basel_lcr LCR10 + LCR20
- Đăng ký nguồn `basel_lcr` (bản kê + `03_state/basel_lcr.md`, 9 chunk); 15 trang mới: liquidity-coverage-ratio-lcr, high-quality-liquid-assets-hqla, total-net-cash-outflows, kịch bản căng thẳng, stress test nội bộ, dùng HQLA khi căng thẳng, phản ứng giám sát, contingency-funding-plan, báo cáo, phạm vi hợp nhất, đầu tư không hợp nhất, theo dõi từng pháp nhân, home/host, hạn chế chuyển thanh khoản, đồng tiền
- Stub mới: principles-for-sound-liquidity-risk-management-and-supervision; backlink chèn vào liquidity-risk, liquidity-regulation-and-central-bank-operations-arbitrage, regulatory-lcr-and-nsfr-constraints-impose-marginal-funding-costs-on-ftp
- Còn lại: LCR30, LCR31, LCR40 cụm A và B, LCR90, LCR99 (`chua`); `--verify-sources` còn 18 lệch/thiếu và 10 file chưa kê ở `basel/` và `vietnam-regulator/`

## [2026-10-10:21-17-05] ingest | basel_lcr LCR30 + LCR40 mục định nghĩa
- 11 trang mới: level-1-assets, level-2a-assets, level-2b-assets, trần 40%/15% và công thức kho HQLA, số điều chỉnh, đặc tính HQLA, hqla-operational-requirements, unencumbered-assets, RCLF, total-expected-cash-outflows, total-expected-cash-inflows; merge vào high-quality-liquid-assets-hqla, total-net-cash-outflows, trang hạn chế chuyển thanh khoản, trang đồng tiền
- Stub mới: alternative-liquidity-approaches; ⚠️ Conflict trên level-2a-assets (Basel AA− và Bindseil AA); công thức 30.38 mất trong nguồn, dựng lại từ 30.35–30.39 và ghi rõ trên trang
- Còn lại: LCR30 các mục 30.26, 30.28, 30.29, 30.47 (chunk `do`); LCR40 cụm A còn 9 mục; LCR31, LCR40 cụm B, LCR90, LCR99 `chua`

## [2026-10-12:10-35-59] schema | Sắp lại `index.md` theo lĩnh vực và nhóm chủ đề
- 111 mục theo nguồn/chương thành 9 lĩnh vực, 62 nhóm; 828 dòng trang giữ nguyên nội dung, 25 trang chuyển nhóm riêng; `--all`: 826 trang, 0 vấn đề
- `_inbox.md` thêm 1 mục "wiki thiếu": 18 khái niệm ALM chưa có trang; lý do ở `decisions.md` [2026-10-12]

## [2026-10-12:11-33-38] schema | Quan hệ có loại ở frontmatter; lệnh đồ thị `--graph`, `--neighbors`, `--relations`, `--map`
- Sửa `00_schema.md` §1, §2, §3, §6, §7; hook thêm kiểm field quan hệ và `wiki_graph.py`; sửa skill ingest, review-node, lint, research, rule `wiki-pages`, `CLAUDE.md`
- Gắn loại 152 link trên 30 trang nhóm "Thanh khoản và nguồn vốn" (chỉ frontmatter); ảnh chụp đầu tiên `03_state/_graph_snapshot.tsv`: 826 trang, 4.030 link, 445 mạnh, 0 cặp lệch
- Còn lại: 3.878 link chưa có loại; lô B (skill query, bộ câu hỏi đo), lô C (tổng quan nhóm); lý do ở `decisions.md` [2026-10-12]

## [2026-10-12:11-46-10] schema | Skill `query` dùng `--neighbors`; evals thêm 6 câu, đo 15 lượt
- `query/SKILL.md` bước 3: láng giềng theo loại quan hệ thay cho outlink cộng `--backlinks`; nhánh câu hỏi cấu trúc và câu hỏi toàn cảnh
- Đo: 6 câu mới, skill mới 49/49 tiêu chí, skill cũ 48/49; bộ tiêu chí chưa phân biệt được hai bản; lý do và giới hạn ở `decisions.md` [2026-10-12]
- `_inbox.md` thêm 1 mục (lệch ngày TAF giữa hai trang); còn lại: lô C (tổng quan nhóm), viết lại tiêu chí evals cho khó hơn

## [2026-10-12:13-41-22] research | thanh khoản và nguồn vốn — tổng quan nhóm
- Deep: 12 trang trục của nhóm 32 trang, không enrich; 0 claim, 0 link, 0 conflict, 1 analysis (N1 đã duyệt): the-lcr-buffers-liquidity-risk-for-30-days-while-ratio-compliance-leaves-the-funding-mismatch-in-place
- `--graph`: +1 trang, +40 link (gắn `related`); độ mạnh nhóm "Chính sách tiền tệ trong khủng hoảng" ↔ "Thanh khoản và nguồn vốn" 29 → 35; chặn: basel_lcr LCR40, LCR31
- Báo cáo: Claude outputs/research-2026-10-12-liquidity-and-funding-overview.md

## [2026-10-12:13-46-26] research | IRRBB — tổng quan nhóm
- Deep: 16 trang của nhóm (đoạn đầu), không enrich; 0 claim, 0 link, 0 conflict, 1 analysis (N1 đã duyệt): irrbb-measurement-pairs-economic-value-and-earnings-views-over-gap-basis-and-option-risk
- `--graph`: cộng dồn với lượt trước chưa commit +2 trang, +62 link, không có dòng vượt ngưỡng mới; 14/16 trang của nhóm chưa review
- Báo cáo: Claude outputs/research-2026-10-12-irrbb-overview.md

## [2026-10-12:13-50-37] review | 5 trang nhóm IRRBB (lượt 1/3)
- Đã sửa và đặt reviewed cả 5: dự báo NII (bỏ "bắt buộc", sửa câu margin-beta), khe hở thời lượng (chú thích d.970 thành d.969, bỏ "mất cân đối trầm trọng"), EVE ("thường phân kỳ đáng kể" thành "có thể khác", bỏ "phi rủi ro"), gap risk (bỏ câu kỹ thuật phòng hộ không có nguồn), option risk (10 chỗ nói quá: "chắc chắn", "khổng lồ", động cơ của trần 5 năm)
- Gắn loại 35 link của 5 trang; `--graph`: không có dòng vượt ngưỡng; 0 cặp lệch
- Còn lại: 9 trang IRRBB chưa review; vài câu dẫn link ở cuối trang NII và EVE chưa truy tới dòng nguồn

## [2026-10-12:13-56-05] review | 9 trang nhóm IRRBB (lượt 2 và 3 gộp theo yêu cầu người dùng) + 3 câu của lượt 1
- Đã sửa và đặt reviewed cả 9: repricing gap, giả định bảng cân đối, earning gap, ΔMV ngoài chân trời NII, key rate duration, receiver swap, CSRBB, basis risk, giả định lãi suất; lỗi chung là tính từ mạnh, "bắt buộc", ví dụ và câu kết không có trong nguồn, 3 chú thích trỏ dòng trống
- Lượt 1: thêm nguồn cho câu SOT trên NII (d.1015) và bảng ví dụ khe hở thời lượng (d.896–904); bỏ "sốc song song và phi song song" ở trang EVE vì không tìm thấy trong nguồn
- Gắn loại 37 link; `--graph`: 3 link bỏ có chủ ý (giả định bảng cân đối → SOT, → EVE/earnings; CSRBB → liquidity-risk), 0 cặp lệch; cả 16 trang của nhóm đã review

## [2026-10-12:14-04-52] schema | miễn gắn loại quan hệ cho trang tổng quan nhóm; đổi title tổng quan thanh khoản
- §6 thêm luật miễn; `--relations` và bảng nợ không tính link đi ra từ trang tổng quan nhóm; skill research thêm một câu
- Đổi tên trang thành bank-liquidity-rules-pair-a-stressed-30-day-hqla-buffer-with-ratio-limits-on-funding-structure; bỏ field `related` trên hai trang tổng quan (60 link)
- `--all` 828 trang, 0 vấn đề; `--relations` 227/4.030, 0 cặp lệch; `--graph` báo 21 "ĐỔI LOẠI: related => (bỏ loại)" ở trang IRRBB và 40 "LINK MẤT" ở trang thanh khoản (đổi tên trang hiện ra như mất link)

## [2026-10-12:14-09-21] review | 5 trang nhóm Tiền gửi và mô hình hành vi (lượt 1/2)
- Đã sửa và đặt reviewed cả 5: non-maturity products, embedded behavioral options, replicating portfolios, rolling portfolios, replicating portfolio calibration
- Claim bỏ vì không có trong nguồn: Jarrow–Van Deventer "khởi xướng", "cấm bán khống", ví dụ EURIBOR 1M + swap 5Y/10Y, "đường biên Markowitz", các câu kết về tác động; duration 2,29 thay bằng 2,17 tính lại vì dòng công thức nguồn không giải mã được (d.1867, d.1871)
- Gắn loại 27 link; `--all` 828 trang, 0 vấn đề; `--graph` không báo link mất ở 5 trang này

## [2026-10-12:14-12-53] review | 5 trang nhóm Tiền gửi và mô hình hành vi (lượt 2/2)
- Đã sửa và đặt reviewed 4: dynamic replication, sticky deposit rates/deposit beta, behavioral modeling TT1, phân biệt TT1–TT2; trang TT1–TT2 viết lại gần hết vì 3 chú thích trỏ tới file không nói điều trang ghi (Chi phí vốn VND, DTTT thay thế TT22, LCR khi khủng hoảng)
- Giữ lại không đặt reviewed: tt1-deposit-rate-stickiness — claim đã sửa theo nguồn nhưng title nói "deposit rate stickiness" trong khi nguồn đặt điểm nghẽn ở hấp thụ tín dụng ngắn hạn; đã ghi `_inbox.md`
- Gắn loại 24 link; `--graph`: 3 link bỏ có chủ ý (TT1–TT2 → absence-of-money…, → endogenous-systemic-liquidity…; tt1-stickiness → multiple-balance-sheet-mismatches); `--all` 828 trang, 0 vấn đề

## [2026-10-12:14-14-53] research | Tiền gửi và mô hình hành vi — tổng quan nhóm (lô C, 3/6)
- Deep: 11 trang của nhóm, không enrich; 0 claim, 0 link, 0 conflict, 1 analysis (N1 đã duyệt): non-maturity-deposit-modelling-runs-from-behavioural-options-through-replicating-portfolios-to-unstable-deposit-betas
- Sổ sách: dòng đầu nhóm trong index.md, backlink cuối trang non-maturity products; `--all` 829 trang, 0 vấn đề; `--graph`: +1 trang, +17 link, liquidity-risk là điểm nối duy nhất giữa nhóm này và nhóm Thanh khoản
- Báo cáo: không xuất file riêng; nội dung proposal nằm trong hội thoại

## [2026-10-12:15-36-02] review | 4 trang nhóm Nền tảng ALM và bảng cân đối (lượt 1/4, nguồn Clippings)
- Đã sửa và đặt reviewed cả 4: cash-flow balancing, maturity balancing, banks rely on short-term liabilities, multiple balance-sheet mismatches
- Claim bỏ vì không có trong nguồn: "quy luật số lớn", "niềm tin sụp đổ" (trang lấy ngắn nuôi dài); mismatch tiền tệ qua FX swap và hệ quả lên giá vàng (trang multi-mismatch, bốn lớp sửa theo nguồn: thanh khoản, duration, định giá lại, giá)
- Gắn loại 17 link; `--graph`: 1 link bỏ có chủ ý (multi-mismatch → domestic-gold-pricing…); `--all` 829 trang, 0 vấn đề

## [2026-10-12:15-38-37] review | 5 trang nhóm Nền tảng ALM và bảng cân đối (lượt 2/4, nguồn Tata Ch.1–3)
- Đã sửa và đặt reviewed cả 5: economic value vs earnings, on-balance-sheet hedging, bank-specific ALM, NII planning, behavioral ALM
- Claim bỏ vì không có trong nguồn: "250 ngân hàng lớn nhất Hoa Kỳ", hai "rào cản" như nguyên nhân của phòng hộ nội bảng, "8 câu hỏi chiến lược", số hiệu EBA/GL/2022/14 §38, "nghịch lý miễn dịch kép" như tên gọi của nguồn
- Gắn loại 30 link; `--graph`: 1 link bỏ có chủ ý (economic value vs earnings → alm-balance-sheet-balancing…); `--all` 829 trang, 0 vấn đề

## [2026-10-12:15-40-40] review | 5 trang nhóm Nền tảng ALM và bảng cân đối (lượt 3/4, nguồn Tata Ch.3 và Ch.6)
- Đã sửa và đặt reviewed cả 5: holistic ALM, sàn 0% dưới NIRP, coupon/indicator floor, rapid rate tightening, FinTech
- Claim bỏ vì không có trong nguồn: lợi suất AFS/FVOCI ăn mòn Tier 1 và "sụp đổ dây chuyền" (rapid tightening); "frictionless account switching", "rút ngắn kỳ hạn hành vi, nâng deposit beta" (FinTech, cùng dòng "Xem thêm"); "cảnh báo bị phớt lờ"; "siêu lợi nhuận" (floor)
- Gắn loại 30 link; `--graph`: 1 link bỏ có chủ ý (FinTech → silicon-valley-bank-collapse…); `--all` 829 trang, 0 vấn đề

## [2026-10-12:15-41-56] review | 5 trang nhóm Nền tảng ALM và bảng cân đối (lượt 4/4, nguồn Tata Ch.6)
- Đã sửa và đặt reviewed cả 5: tokenized deposits, Deep ALM, model governance cho AI, climate risk, granular segmentation; bỏ bốn dòng "Xem thêm"
- Claim bỏ vì không có trong nguồn: "algorithmic deposit run", CASPs và crypto bonds; mô tả chi tiết Deep Hedging/Deep Treasury; diễn giải riêng cho từng yếu tố của Soulellis; "Climate FTP add-on" như cơ chế đã có (nguồn chỉ nói FTP lý tưởng nên phạt); tên "SupTech"
- Gắn loại 20 link; `--graph`: 1 link bỏ có chủ ý (Deep ALM → net-interest-income-planning…); cả 20 trang của nhóm đã review; `--all` 829 trang, 0 vấn đề

## [2026-10-12:15-43-25] research | Nền tảng ALM và bảng cân đối — tổng quan nhóm (lô C, 4/6)
- Deep: 20 trang của nhóm, không enrich; 0 claim, 0 link, 0 conflict, 1 analysis (N1 đã duyệt): alm-foundations-run-from-balance-sheet-balancing-through-eve-and-nii-measurement-to-bank-specific-and-technology-driven-practice
- Sổ sách: dòng đầu nhóm trong index.md, backlink cuối trang economic value vs earnings; `--all` 830 trang, 0 vấn đề; `--graph`: +1 trang, +25 link, không có thay đổi hạng vượt ngưỡng
- Báo cáo: không xuất file riêng; nội dung proposal nằm trong hội thoại

## [2026-10-12:15-45-50] review | 5 trang nhóm Quản trị, FTP và quy định giám sát (lượt 1/3)
- Đã sửa và đặt reviewed cả 5: FTP, matched maturity FTP, đường cong FTP hai thành phần, FTP điều hướng kinh doanh, chi phí LCR/NSFR trong FTP
- Claim bỏ vì không có trong nguồn: FTP "triệt tiêu cú sốc lãi suất ngắn hạn", "100% quy mô danh nghĩa", "khủng hoảng thiếu hụt khi thị trường đóng băng", Basel III/CRD như nguồn gốc nêu tên, "thưởng điểm khuyến khích vốn", Initial/Variation Margin, câu kết về hệ quả khi FTP không định giá quy định
- Gắn loại 27 link; không bỏ link nào; `--all` 830 trang, 0 vấn đề

## [2026-10-12:15-55-01] review | 4 trang nhóm Quản trị, FTP và quy định giám sát (lượt 2/3)
- Đã sửa và đặt reviewed cả 4: FTP so với FVA, phụ phí thanh khoản dự phòng và quyền chọn, khung quy định IRRBB nhiều tầng, EBA standardized approach
- Claim sửa hoặc bỏ: ΔEVE tính ngược chiều (nguồn: sốc trừ cơ sở); ủy quyền SA là Điều 98 theo nguồn, không phải 84(5); NCA "thanh tra, cưỡng chế", ITS, swaption/caps, Black-Scholes, số hiệu chỉ thị không có ở dòng trích, câu kết về SVB
- Gắn loại 20 link; bỏ 2 link không có nguồn trên trang khung quy định; `--all` 830 trang, 0 vấn đề, 0 cặp lệch

## [2026-10-12:15-56-36] review | 4 trang nhóm Quản trị, FTP và quy định giám sát (lượt 3/3)
- Đã sửa và đặt reviewed cả 4: S-SA, sàn lãi suất tuyến tính, bài toán tuân thủ đồng thời, năm mẫu báo cáo theo (EU) 2024/855
- Claim sửa hoặc bỏ: sàn tuyến tính gắn với SOT EVE chứ không phải SA; mục đích "ngăn lãi suất âm sâu phi thực tế"; NCA "tước quyền" S-SA; diễn giải bốn điểm đơn giản hóa của S-SA; "tài sản cố định càng dài thì tỷ trọng càng hẹp"; các câu kết không có nguồn
- Gắn loại 10 link; bỏ 9 link nằm trong câu không có nguồn; `--all` 830 trang, 0 vấn đề, 0 cặp lệch; nhóm này đã review đủ 13/13

## [2026-10-12:15-58-52] review | 5 trang nhóm Case: Silicon Valley Bank (lượt 1/2)
- Đã sửa và đặt reviewed cả 5: vụ sụp đổ SVB, kế toán HTM, gỡ hoán đổi lãi suất, duration gap 3 năm, arbitrage quy định qua giả định duration tiền gửi
- Claim sửa hoặc bỏ: startup "rút tiền để duy trì chi phí hoạt động" (nguồn nêu hai yếu tố lãi suất ngược chiều nhân quả), lan tin "qua mạng xã hội", "tỷ lệ an toàn vốn 5,7%" (nguồn: vốn chủ trên tổng tài sản), MBS 30 năm gán cho mục 4.1, các câu kết về nguyên nhân hàng đầu
- Gắn loại 23 link; bỏ 4 link nằm trong câu không có nguồn; `--all` 830 trang, 0 vấn đề, 0 cặp lệch

## [2026-10-12:15-59-19] review | 1 trang nhóm Case: Silicon Valley Bank (lượt 2/2)
- Đã sửa và đặt reviewed: bài học quản trị và giám sát từ SVB (bốn bài học theo mục 4.4 của nguồn)
- Claim sửa hoặc bỏ: "bay mù" gán cho cả bộ máy kiểm soát, "chế tài bắt buộc", bài học 3 về stress test tiền gửi không bảo hiểm, Drechsler "sức mạnh định giá tiền gửi", câu kết về tái hiệu chuẩn SOT
- Gắn loại 5 link; bỏ 2 link không có nguồn; `--all` 830 trang, 0 vấn đề; nhóm này đã review đủ 6/6

## [2026-10-12:16-01-52] research | Quản trị, FTP và quy định giám sát — deep read 13 trang, trang tổng quan nhóm
- Deep: đọc 13 trang đã review; 0 claim mới, 1 analysis (N1) đã duyệt: bank-steering-rules-run-from-internal-funds-transfer-pricing-to-eu-irrbb-measurement-outlier-tests-and-reporting
- Thêm dòng đầu nhóm trong index, 1 câu backlink trên trang FTP chính; `--all` 832 trang, 0 vấn đề
- Không xuất báo cáo riêng vào Claude outputs (lệch skill); proposal nằm trong hội thoại

## [2026-10-12:16-01-53] research | Case: Silicon Valley Bank — deep read 6 trang, trang tổng quan nhóm
- Deep: đọc 6 trang đã review; 0 claim mới, 1 analysis (N1) đã duyệt: the-svb-case-links-hidden-htm-losses-removed-hedges-and-a-three-year-duration-gap-to-governance-and-supervisory-failure
- Thêm dòng đầu nhóm trong index, 1 câu backlink trên trang SVB chính; `--graph`: trang tổng quan FTP là điểm nối duy nhất giữa hai nhóm, SOT vào top 25
- Không xuất báo cáo riêng vào Claude outputs (lệch skill); lô C đủ 6/6 trang tổng quan nhóm ngân hàng

## [2026-10-12:16-06-49] review | 3 trang dọn dẹp sau lô C
- Đã sửa và đặt reviewed cả 3: bốn bước cân đối ALM (trang trục), hành lang lãi suất SBV so với PBOC, định giá nợ ngoại tệ offshore
- Claim sửa hoặc bỏ: LDR và trần vốn ngắn hạn gán cho bài Cân tỷ lệ, "cân hành vi gắn với FTP", MLF là "trần hành lang bán lẻ", diễn giải năm cấu phần lợi suất offshore, Indonesia 5,7% (nguồn 5,6–5,9%), biên offshore "10–11%" (nguồn: VHM 10% lên 11%)
- Gắn loại 14 link; bỏ 5 link không có nguồn, thêm 2 link điều hướng để tránh mồ côi; `--all` 832 trang, 0 vấn đề

## [2026-10-12:16-08-11] lint | sổ sách index sau lô C
- Viết lại dòng mô tả `index.md` của 51 trang đã review trong lô C cho khớp nội dung hiện tại (không đổi nhóm, không đổi trang)
- Bỏ 2 dòng trùng: `real-interest-rate` (giữ ở nhóm đầu, gộp mô tả) và `yield-curve` (giữ dòng mô tả đầy đủ hơn)
- Không chạy `--lint` trọn bộ; `--all` 832 trang, 0 vấn đề

## [2026-10-12:16-10-02] review | 1 trang: thanh khoản nội sinh và cộng hưởng cân đối
- Đã sửa theo bốn file Clippings nhưng giữ lại, chưa đặt reviewed: trang chứa thêm ý tài sản cuối và dự trữ ngoại hối mà title không phủ; đã ghi `_inbox.md` đề nghị tách trang
- Claim sửa hoặc bỏ: "loại bỏ hoàn toàn căng thẳng thanh khoản" ở Mỹ, cơ chế ngược "đe dọa suy giảm dự trữ ngoại hối" (nguồn: TT2 cao để giữ tỷ giá, TT1 thấp), "giá tài sản cuối tăng vọt và phân kỳ khỏi chuẩn quốc tế", "tê liệt dư địa can thiệp"
- Gắn loại 5 link, thêm 2 link (trang TT1–TT2, trang hành lang lãi suất); `--all` 832 trang, 0 vấn đề

## [2026-10-12:16-11-31] lint | 832 trang
- Mục theo mã: K 3, C 0, O 0, S 4 (cùng 25 stub), L 3, R 0, G 5, I 9; `--verify-sources` exit 2 (18 lệch hoặc thiếu, 11 chưa kê)
- Chưa sửa mã nào, chờ người dùng duyệt
- Báo cáo: Claude outputs/lint-2026-10-12-832.md

## [2026-10-12:16-15-30] lint | 838 trang, sửa các mã đã duyệt
- Đã sửa: K1 (level-2a-assets theo AA− của Basel, bỏ dấu Conflict), S1–S4 (4 stub: NSFR, Basel III, maturity transformation, trading book, 8 link), L1 (3 trang nhóm thanh khoản link tới LCR), I5 (tách repo-specialness thành 3 trang, giữ nguyên claim)
- Chưa sửa: K2, K3 (cùng nguồn IMF, không có nguồn Basel để ưu tiên, chờ người dùng), L2, G1–G5, I1–I4, I6–I9
- Báo cáo: Claude outputs/lint-2026-10-12-832.md (đã thêm mục "Đã sửa"); `--all` 838 trang, 0 vấn đề, 0 cặp lệch

## [2026-10-12:16-22-14] lint | 839 trang, sửa đợt 2 các mã đã duyệt
- Đã sửa: K2, K3 (bỏ hai đoạn Conflict trên trang Ba Lan theo quyết định của người dùng), L2, G2 (bỏ 17 dòng file không còn trên đĩa khỏi bản kê), G3 (file Clippings chỉ đổi ký tự xuống dòng, cập nhật byte và checksum), I1–I4, I7, I8 (đổi title trang tt1-stickiness), I9 (tách trang nội sinh, thêm 1 trang)
- G1 bỏ qua theo người dùng (11 file chưa kê, đăng ký khi ingest); G4, G5 là việc của `/ingest`, chưa làm; I6 giữ một dòng rút gọn trong `_inbox.md`
- `--all` 839 trang, 0 vấn đề, 0 cặp lệch; `--verify-sources` 203 file, 0 lệch hoặc thiếu; báo cáo: Claude outputs/lint-2026-10-12-832.md

## [2026-10-12:16-30-10] ingest | basel_lcr LCR40 cụm A — tiền gửi bán lẻ và vốn bán buôn không bảo đảm (40.5–40.44)
- Tạo 10 trang: phân loại tiền gửi bán lẻ, tiền gửi ổn định 5%/3%, tiền gửi có kỳ hạn bán lẻ, unsecured-wholesale-funding, doanh nghiệp nhỏ, operational-deposits, quan hệ bù trừ/lưu ký/quản lý tiền mặt, mạng lưới ngân hàng hợp tác xã, nhóm 40%/20%, nhóm 100%; merge link vào total-expected-cash-outflows và stub deposit-insurance
- Không tạo stub; `--graph`: liquidity-coverage-ratio-lcr vào top 25 (hạng 27 lên 18), depreciation ra; `--all` 849 trang, 0 vấn đề
- Chunk còn dở (41%): Secured funding run-off (d.913–952) và Additional requirements (d.953–1185); chú thích d.758 của nguồn bị cắt giữa câu

## [2026-10-12:16-45-16] ingest | basel_lcr LCR40 cụm A — tài trợ có bảo đảm và yêu cầu bổ sung 40.49–40.58
- Tạo 14 trang: secured-funding và 4 trang con (giả định quay vòng, bảng tỷ lệ, vị thế bán khống của khách hàng, collateral swap); dòng ra phái sinh ròng và 2 giả định (quyền chọn, cheapest to deliver); look-back 24 tháng; downgrade trigger; add-on 20%; ba dòng ra 100% về tài sản bảo đảm; ABS và covered bond tự phát hành; nhìn xuyên SPE. Merge link vào 9 trang có sẵn
- Không tạo stub; `--graph`: thêm 14 trang, 109 link, không trang nào vào hay ra top 25; `--all` 863 trang, 0 vấn đề
- `--coverage` báo chunk đã `phu` vì tính theo heading, nhưng mục Additional requirements còn đoạn 40.59–40.74 (d.1072–1185) chưa ingest; câu trả lời FAQ2 của 40.47 (d.940) bị cắt trong nguồn

## [2026-10-12:16-51-19] ingest | basel_lcr LCR40 cụm A — hạn mức cam kết, nghĩa vụ tiềm tàng, dòng ra hợp đồng khác (40.59–40.74)
- Tạo 12 trang: committed-credit-and-liquidity-facilities và 3 trang con (ranh giới hạn mức thanh khoản, bảng tỷ lệ rút, trừ HQLA bảo đảm); nghĩa vụ cho vay theo hợp đồng; other-contingent-funding-obligations và 3 trang con (ngoài hợp đồng, tài trợ thương mại, bán khống phủ bằng tài sản khách hàng khác); dòng ra hợp đồng khác và 2 trang FAQ (giao dịch kỳ hạn, chứng khoán cho mượn không bảo đảm). Merge link vào 7 trang có sẵn
- Không tạo stub; `--graph`: high-quality-liquid-assets-hqla (26 lên 16) và total-expected-cash-outflows (59 lên 24) vào top 25, gdp-deflator và gross-investment ra; `--all` 875 trang, 0 vấn đề
- Cụm A hết nội dung (`--coverage` phủ, 88%); các FAQ dẫn sang dòng vào 40.93 chờ cụm B (d.1186–1324); trang tổng quan thanh khoản chưa cập nhật theo 36 trang mới

## [2026-10-12:16-56-54] ingest | basel_lcr LCR40 cụm B — dòng tiền vào (40.75–40.93)
- Tạo 11 trang: nguyên tắc dòng vào theo hợp đồng, trần 75%, bảng dòng vào của cho vay có bảo đảm, cho vay ký quỹ, tài sản bảo đảm dùng lại để phủ bán khống, vị thế bán khống của ngân hàng, nghĩa vụ trả lại tài sản bảo đảm, hạn mức ở tổ chức khác 0%, dòng vào khác theo đối tác, chứng khoán đáo hạn, tiền gửi vận hành đặt ở tổ chức khác. Merge claim 40.91–40.93 vào total-expected-cash-inflows; merge link và chú thích 40.93 vào 11 trang có sẵn
- Không tạo stub; `--graph`: thêm 11 trang, không trang nào vào hay ra top 25, không mất link; `--all` 886 trang, 0 vấn đề
- LCR40 hết nội dung (cụm A 88%, cụm B 91% theo `--coverage`); `basel_lcr` còn LCR31, LCR90, LCR99 và mục Shari'ah của LCR30; trang tổng quan thanh khoản chưa cập nhật theo 47 trang mới

## [2026-10-13:10-35-00] lint | 886 trang, phạm vi 4 lượt ingest LCR40
- Mục theo mã: K 0, C 2, O 1, S 8, L 12, R 1, G 4, I 1; `--all` 0 vấn đề; `--verify-sources` exit 2 (0 lệch hoặc thiếu, 11 chưa kê)
- Chưa sửa mã nào, chờ người dùng duyệt
- Báo cáo: Claude outputs/lint-2026-10-13-886.md

## [2026-10-13:10-46-30] lint | 894 trang, sửa các mã đã duyệt
- Đã sửa: S1–S8 (8 stub: run-off rate, short selling, PSE, MDB, MMF, correspondent banking, prime brokerage, ABCP; 25 link), O1 (tách nhóm index thành LCR dòng tiền ra 36 trang và dòng tiền vào 11 trang), L1–L7, L9–L12, I1
- Bỏ: L8 phía trang undrawn-facilities và L9 phía trang lcr-retail-deposits (không viết được lý do từ nội dung trang); R1 chuyển `/research`; C1, C2, G1–G4 chưa duyệt
- `--all` 894 trang, 0 vấn đề, 0 cặp lệch; `--graph` +8 trang, +47 link, 766/4.419 link có loại; báo cáo: Claude outputs/lint-2026-10-13-886.md (mục "Đã sửa")

## [2026-10-13:10-55-24] lint | 894 trang, sửa đợt 2: C1, C2
- C1: thêm chú thích vị trí `basel_lcr` cho sáu câu link trên sáu trang có sẵn (40.8, 40.46, 40.51, 40.57, 40.81), đã đối chiếu với `LCR.md`; thêm `basel_lcr` vào `sources` của năm trang; không nâng `last_updated`
- C2: không merge tiêu chí Basel vào stub `deposit-insurance` vì sẽ trùng trang stable-retail-deposits; stub giữ câu link có chú thích, nội dung thật chờ `/ingest` nguồn cargill
- Nhóm G bỏ qua theo người dùng; `--all` 894 trang, 0 vấn đề; `--graph` không đổi

## [2026-10-13:11-09-27] review | 4 trang LCR40 có bảng tỷ lệ
- Đạt, không sửa claim: secured-funding-run-off-rates (sửa chú thích câu mở thành 40.46 và 40.48), other-inflows-assume-continued-lending
- Đã sửa: secured-lending-inflow-rates (câu "cùng tỷ lệ ở hai bảng" bỏ sót dòng cho vay ký quỹ và dòng 25% đối tác công); committed-facility-drawdown-rates (40.63 thiếu dẫn chiếu 40.64)
- Cả bốn đặt `reviewed: 2026-10-13`, `reviewed_by: model`; không trang nào bị giữ lại; `--all` 0 vấn đề, `--graph` không đổi

## [2026-10-13:11-18-03] review | 43 trang LCR40 còn lại
- Đạt 42 trang, đặt `reviewed: 2026-10-13`, `reviewed_by: model`; trong đó sửa claim hai trang: lcr-retail-deposits-split (FAQ kim loại quý thiếu nhánh thứ hai), a-liquidity-facility (tỷ lệ rút hạn mức thanh khoản không cao hơn ở mọi loại đối tác)
- Giữ lại 1 trang: downgrade-triggers, đánh `⚠️ Conflict` vì `LCR.md` chép một FAQ ở hai chỗ với số đoạn khác nhau (40.56 ở d.978–980, 40.55 ở d.1008–1010)
- Sổ sách: đổi loại quan hệ hai link (operational-deposits, retail-term-deposits), thêm một chú thích 40.25; hai mục mới ở `_inbox.md`; `--all` 0 vấn đề

## [2026-10-13:11-24-48] research | tổng quan mẫu số LCR — deep read
- Deep: 15 trang trục LCR40, không enrich; trang tổng quan cũ ở 993 từ nên tách trang riêng
- 1 analysis (lcr-net-outflows-weight-liabilities-…, tổng quan nhóm dòng ra và dòng vào), 2 link (bank-liquidity-rules-pair, total-net-cash-outflows); chặn: basel_lcr LCR99, LCR31
- Báo cáo: Claude outputs/research-2026-10-13-lcr-net-outflows-overview.md

## [2026-10-13:11-36-52] ingest | basel_lcr LCR31 và tách trang tổng quan mẫu số
- Tạo 7 trang LCR31 (trần sử dụng, Option 1–3, ba nguyên tắc, chứng minh thiếu HQLA, nghĩa vụ giám sát); stub alternative-liquidity-approaches thành draft; merge một câu vào level-2-assets-are-capped, level-2a-assets, lcr-is-met-in-one-currency, rclf
- Thêm 2 trang tổng quan nhóm (lcr-cash-outflows-…, lcr-cash-inflows-…) với bảng tỷ lệ từng thành phần; index có nhóm mới "LCR: tổng dòng tiền ra ròng (mẫu số)" nhận 3 trang trục từ nhóm Thanh khoản; --graph: level-1-assets hạng 198 → 110, haircut 193 → 140
- Chunk LCR31 phủ; còn LCR90, LCR99, mục Shari'ah của LCR30

## [2026-10-13:11-43-32] ingest | basel_lcr LCR90, LCR99 và phần còn lại của LCR30
- Tạo sharia-compliant-banks-… và trang tổng quan tử số the-hqla-stock-weights-…; stub intraday-liquidity; merge vào high-quality-liquid-assets-hqla (hệ số, đa dạng hóa, 30 ngày chống hiệu ứng vách), liquidity-coverage-ratio-lcr (LCR90, hai công thức), lcr-stress-scenario, hai trang tổng quan dòng ra và dòng vào
- Index có nhóm mới "LCR: kho HQLA (tử số)" nhận 18 trang từ nhóm Thanh khoản; ⚠️ Conflict trên trang tổng quan tử số (BBB− ở 30.45, "BBB" ở bảng 99.1 d.1352), đã ghi `_inbox.md`
- basel_lcr phủ hết: 8 chunk phu, 1 mien

## [2026-11-09:22-56-49] ingest | tt50_2026_sbv Điều 13–21 (LCR) và so sánh với Basel
- 8 trang mới (entity TT50, ngưỡng 50%→100%, đăng ký sớm, thôi tuân thủ TT22, ba loại LCR, vi phạm LCR, nguy cơ mất khả năng chi trả, Điều 15) và 4 trang analysis so sánh TT50 với Basel; merge vào hqla-operational-requirements, total-net-cash-outflows, high-quality-liquid-assets-hqla
- Stub mới: net-stable-funding-ratio-nsfr, loan-to-deposit-ratio-ldr; tách source id tt50_2026_sbv khỏi vietnam_regulator, tạo 03_state/tt50_2026_sbv.md
- Còn lại: Điều 14 (chunk d.441–722 ở trạng thái `do`, vượt hạn 15 trang/lượt); Điều 4–5, 30, 32–33, 35–36, 38 và các chunk khác

## [2026-11-10:18-34-02] ingest | tt50_2026_sbv Điều 14 (quản lý rủi ro thanh khoản)
- Tạo 10 trang (9 concept, 1 analysis so sánh thanh khoản trong ngày với Basel 30.26); merge 3 trang: lcr-is-met-in-one-currency, contingency-funding-plan, tt50-binds-the-solo-vnd.
- Không tạo stub mới. Chunk d.441–722 đã phủ 100% mục; còn Điều 4, 5 và cụm B (NSFR) chưa ingest.

## [2026-11-10:18-57-17] ingest | tt50_2026_sbv Phụ lục I phần A (cấu phần HQLA)
- Tạo 5 trang (4 concept, 1 analysis so sánh cấu phần HQLA TT50–Basel); merge 5 trang: level-1-assets, level-2a-assets, level-2b-assets, level-2-assets-are-capped..., adjusted-hqla-amounts-unwind...
- Không tạo stub. Chunk d.1133–1393 đã phủ; còn Phụ lục I phần B, C và các điểm đối chiếu ghi ở _inbox.md (Điều 22, Điều 4, Điều 28).

## [2026-11-10:19-04-20] ingest | tt50_2026_sbv Phụ lục I phần B lượt B1 (mục I–III: dòng ra, bán lẻ, bán buôn)
- Tạo 7 trang concept (nguyên tắc 30 ngày, nguồn vốn trên 30 ngày, tiền gửi bán lẻ, DNNVV, tiền gửi hoạt động, bán buôn không bảo đảm, bán buôn có bảo đảm); merge 3 trang: total-expected-cash-outflows, operational-deposit-excess-balance..., liquidity-stress-scenarios-use-10-years...
- Còn lại của chunk d.1394–1857: lượt B2 (mục IV–VII, gồm biểu mẫu). So sánh Basel hoãn tới khi nạp lại LCR40 cụm A.

## [2026-11-10:19-07-50] ingest | tt50_2026_sbv Phụ lục I phần B lượt B2 (mục IV–VII: phái sinh, yêu cầu bổ sung, ngoại bảng, biểu mẫu)
- Tạo 11 trang concept (phái sinh, quyền chọn và tài sản giao nhận, hạ bậc xếp hạng, 20% tài sản bảo đảm, tài sản dư thừa và ký quỹ chưa yêu cầu, ký quỹ 24 tháng, hạn mức cam kết, nghĩa vụ giải ngân, nghĩa vụ tiềm ẩn, dòng ra khác, biểu mẫu); merge total-expected-cash-outflows.
- Chunk d.1394–1857 đã phủ. ⚠️ Conflict biểu mẫu mục 5.2.2 vs văn bản mục V khoản 2.2 chờ người dùng; so sánh Basel hoãn tới khi nạp LCR40 cụm A.

## [2026-11-10:19-46-26] ingest | đính chính mục B2 tt50_2026_sbv: không có Conflict ở biểu mẫu mục 5.2.2
- Người dùng xác nhận biểu mẫu mục 5.2.2 khớp mục V khoản 2.2 (100% áp lên phần vượt 50% dòng vào); gỡ dấu Conflict ở 2 trang, đổi tên trang biểu mẫu thành the-tt50-outflow-form-lists-seven-outflow-lines-and-restates-the-text-leaving-one-coefficient-blank.
- Mục log trước (19-07-50) ghi sai là Conflict; còn lại một ô hệ số để trống ở mục 5.1.3, theo văn bản.

## [2026-11-10:21-05-00] ingest | tt50_2026_sbv Phụ lục I Phần B mục V khoản 2 (bổ sung tiêu chí)
- Cập nhật contractual-disbursement-obligations-run-off-at-100-percent-to-financial-institutions-and-only-above-50-percent-of-inflows-to-others-in-tt50: bốn tiêu chí xác định, định nghĩa tổ chức tài chính theo giấy phép (Điều 3 khoản 11), ba điểm chưa xác định.
- Chờ nạp Phần C để chốt cách tính tổng dòng vào ở khoản 2.2.

## [2026-11-10:21-18-28] ingest | tt50_2026_sbv Phụ lục I phần C (dòng tiền vào)
- Tạo 7 trang: điều kiện ghi nhận, reverse repo, hệ số theo đối tác, tiền gửi hoạt động và đại lý, phái sinh, doanh thu phi tài chính, biểu mẫu dòng vào. Merge: total-expected-cash-inflows, contractual-disbursement-obligations-...-in-tt50; thêm backlink 4 trang dòng ra.
- Điểm treo ở khoản 2.2 mục V Phần B (tổng dòng vào gộp hay sau hệ số) vẫn mở; so sánh Basel LCR40 hoãn.

## [2026-11-10:21-36-01] ingest | tt50_2026_sbv Phụ lục II (NSFR: bảng ASF và RSF)
- Tạo 12 trang tt50-nsfr-* (5 ASF, 7 RSF); merge stub net-stable-funding-ratio-nsfr; thêm backlink 3 trang LCR (bán lẻ, doanh nghiệp nhỏ và vừa, tiền gửi hoạt động).
- Cụm B (Điều 19, 22–26) và Thông tư 41/2016, 14/2025 chưa nạp; so sánh Basel NSFR hoãn.

## [2026-11-10:22-49-55] ingest | tt50_2026_sbv Chương II mục 5 cụm B (Điều 22–27)
- Tạo 13 trang tt50-nsfr-* và tt50-banks-disclose-*; merge net-stable-funding-ratio-nsfr (stub thành draft), level-2-assets-..., 3 trang NSFR phụ lục II; thêm link tới Điều 27 ở 5 trang.
- Văn bản ngoài thông tư (Thông tư 41/2016, 14/2025, chế độ báo cáo thống kê) ghi cần ingest thêm; Phụ lục IV chưa nạp.

## [2026-11-11:18-50-07] schema | sửa hook SessionStart, query và writing-style
- Hook --session-start: handoff dài hơn 8.000 byte chỉ in các mục vừa ngân sách và nêu mục chưa nạp.
- query/SKILL.md: tham chiếu quy tắc bắt buộc 4 đổi thành 3. writing-style: B4 từ hạn ngạch thành cấm mở câu bằng "Cơ chế X"; bỏ tham chiếu H3/I4 và "bước 5" sai; sửa chính tả.

## [2026-11-11:18-54-42] lint | 985 trang
- Phạm vi hẹp, chỉ luật writing-style B4: 102 mã W (câu mở bằng "Cơ chế") trong 84 trang; K, C, O, S, L, R, G và triage _inbox chưa đối chiếu.
- Chưa sửa mã nào, chờ duyệt theo lô A–E.
- Báo cáo: Claude outputs/lint-2026-11-11-985.md

## [2026-11-14:21-22-00] review | 5 trang
- Đạt, chỉ thêm chú thích và loại quan hệ: term-funding-with-over-30-days-remaining-leaves-the-outflow-only-when-no-withdrawal-is-possible-within-30-days.
- Đã sửa: tt50-counts-30-day-outflows (bảng cân đối kế toán → bảng cân đối tài khoản kế toán); unsecured-wholesale-funding-from-corporates (DNNVV không đủ điều kiện thuộc nhóm 40%, không phải 100%); sme-deposits-up-to-30-billion (nêu rõ nhóm 40%); stable-retail-deposits (bỏ "bất kể có được bảo hiểm" nguồn không nói; thêm chú thích d.1468, d.2047–2055).
- Không trang nào bị giữ lại; nguồn đọc trên TT50_2026_SBV_normalized.md.

## [2026-11-14:21-26-19] review | 5 trang
- Đạt, chỉ thêm chú thích và loại quan hệ: secured-wholesale-funding-runs-off-at-0-to-100-percent; derivative-cash-flows-are-netted-per-counterparty; a-rating-downgrade-of-up-to-three-notches.
- Đã sửa: operational-deposits-qualify-only (bỏ câu cũ "Phần C chưa nạp", nêu đủ ngoại lệ 100% của khoản 8b kèm d.1947–1951, thêm chú thích NSFR); derivative-options-are-assumed-exercised (thanh toán tiền mặt là "có thể giả định", không bắt buộc; bỏ chữ "bảo thủ").
- Không trang nào bị giữ lại.

## [2026-11-14:21-28-44] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: committed-credit-and-liquidity-facilities; contractual-disbursement-obligations.
- Đã sửa: collateral-valuation-changes (điều kiện tài sản nhận về nối bằng "hoặc" như văn bản, không phải "và"; phân biệt 2.2 với 2.5 theo đúng tên khoản); margin-calls-on-marked-to-market (bỏ "chênh lệch định giá đã phát sinh", cùng phân biệt đó); excess-non-segregated-collateral (bỏ "đối tác kéo về", khoản 2.4 là tài sản ngân hàng phải nộp).
- Không trang nào bị giữ lại.

## [2026-11-14:21-32-41] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: any-other-contractual-outflow; the-tt50-outflow-form. Đồng bộ part_of total-expected-cash-outflows ở 5 trang lô trước (sổ sách).
- Đã sửa: contingent-obligations (cam kết ngoại bảng khác là nhóm thứ ba, không thuộc nhóm phi hợp đồng); operational-deposit-excess (phần vượt mức xếp 40% hoặc 100% theo bên gửi, không mặc định 100%; ghi chỗ chưa chắc ở 2.4a(iii)); total-expected-cash-outflows (bỏ "không phải ước lượng của ngân hàng" nguồn không nói; "sáu nhóm" → năm mục II–VI; nhãn khoản 2.5).
- Không trang nào bị giữ lại.

## [2026-11-14:21-36-38] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: reverse-repo-and-secured-lending-inflows; receivables-run-in-at-50-percent; operational-and-correspondent-deposits-placed.
- Đã sửa: tt50-counts-an-inflow-only-from-performing (câu "HQLA thấp hơn hoặc bằng tài sản không phải HQLA" dễ đọc thành "≤", tách rõ hai vế); total-expected-cash-inflows (lý do trần 75% thay bằng mục đích ghi ở Basel 40.77 d.1195; chú thích hệ số 0/15/25% thêm mục II d.1898–1905).
- Không trang nào bị giữ lại.

## [2026-11-14:21-39-47] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: non-financial-revenue-is-excluded; the-tt50-inflow-form.
- Đã sửa: level-2-assets-are-capped (bỏ "trần 15% Level 2B giữ nguyên" dưới Option 3, Basel 31.17–31.19 không nói; TT50 khớp bản dựng nhưng không "xác nhận" công thức Basel); adjusted-hqla-amounts (giao dịch thứ hai cũng phải đáo hạn trong 30 ngày, d.1157–1159; gắn nhãn suy luận); net-derivative-inflows (nghĩa vụ nộp thêm bảo đảm, không phải "nghĩa vụ bảo đảm bằng HQLA"; gắn nhãn suy luận).
- Không trang nào bị giữ lại.

## [2026-11-14:21-47-22] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: an-unused-facility-secured-by-level-1-assets.
- Đã sửa: foreign-bank-branches (trần 40% chỉ cần điều kiện a(i), a(ii), a(iv), không phải "ba điều kiện đầu và điều kiện 24 giờ"); level-1-assets (chứng khoán chính phủ, NHTW, PSE "của các nước trừ Việt Nam"; "năm điều kiện" nhưng liệt kê bốn → bốn điều kiện ngoài tổ chức phát hành); the-sbv-may-apply-a-lower (quyền chung Điều 1 khoản 5a gồm cả hệ số thanh khoản; so sánh Basel giới hạn ở 30.40); tt50-hqla-tiers (thêm ngưỡng 40% cổ phiếu 2B; yêu cầu niêm yết không áp cho nợ Chính phủ Việt Nam ở cấp 1).
- Không trang nào bị giữ lại.

## [2026-11-14:21-53-03] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: level-2a-assets (sửa một câu tự quy chiếu); foreign-branch-hqla-keeps-its-tier.
- Đã sửa: level-2b-assets (RMBS cũng phải niêm yết, d.1307; chỉ điều kiện tổ chức phát hành là khác); tt50-and-basel-hqla-operational-requirements (ngưỡng bán tháo 30.23 khác TT50 2g; bỏ câu cũ "đợi ingest Phụ lục I phần A", phần A không có quy tắc rổ bảo đảm); tt50-and-basel-share-the-lcr-formula (bỏ câu cũ "Phụ lục I chưa nằm trong wiki").
- Không trang nào bị giữ lại.

## [2026-11-14:21-55-04] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: vietnamese-banks-stop-complying-with-the-tt22; liquidity-risk-controls-and-hqla-size-are-insulated.
- Đã sửa: vietnamese-banks-may-register-early (IRB: tuân thủ 100% "chậm nhất 90 ngày", không phải "trong 90 ngày"); lcr-is-met-in-one-currency (gắn nhãn suy luận); contingency-funding-plan (TT50 có dùng đúng cụm "kế hoạch tài trợ dự phòng về thanh khoản").
- Không trang nào bị giữ lại.

## [2026-11-14:21-56-02] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: tt50-requires-intraday-liquidity-management; intraday-liquidity-events-and-correspondent-failures.
- Đã sửa: collateral-position-management ("ba nhóm" nhưng khoản 7a chỉ có hai nhóm tài sản; gắn nhãn suy luận); intraday-liquidity-management ("bảy nội dung" liệt kê sáu dòng, ghi rõ gộp (iv)+(v)); vietnamese-banks-must-set-liquidity-reserve-limits (bỏ "trước đỉnh nhu cầu" nguồn không nói; gắn nhãn suy luận).
- Không trang nào bị giữ lại.

## [2026-11-14:21-58-55] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: liquidity-stress-test-reports; vietnam-defines-three-lcr-variants.
- Đã sửa: hqla-size-must-cover (trang nói khớp "thử bán định kỳ", TT50 không có yêu cầu này; link sang trang insulated có lý do sai; gắn nhãn suy luận); liquidity-stress-scenarios (sàn khoản 9c(iii) chỉ cho hệ số rút tiền của tiền gửi; Basel 20.3 "không nêu", không phải "không đặt" sàn); the-sbv-may-order-remedial (Điều 1 khoản 5 gồm cả ngưỡng, giới hạn).
- Không trang nào bị giữ lại.

## [2026-11-14:22-00-07] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: vietnam-lcr-minimum-for-vnd-phases-in; a-vietnamese-bank-breaching-the-solo; tt50-makes-the-lcr-minimum-a-binding-threshold.
- Đã sửa: a-vietnamese-bank-is-at-risk-of-insolvency (link sang Điều 15 gán sai là quyền "trong tình huống này"; gắn nhãn suy luận); total-net-cash-outflows (bỏ "không phải dự báo do ngân hàng tự lập", nguồn không nói).
- Không trang nào bị giữ lại.

## [2026-11-14:22-01-34] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: tt50-nsfr-uses-the-lcr-definitions; tt50-nsfr-counts-repo-gross; tt50-nsfr-assigns-a-liability-the-earliest-date; tt50-nsfr-sets-asf-to-0-percent.
- Đã sửa: tt50-nsfr-is-asf-over-rsf (Điều 24 dẫn chung về Phụ lục II, không phải "toàn bộ"; "LCR bằng VNĐ" → "LCR quy VNĐ").
- Không trang nào bị giữ lại.

## [2026-11-14:22-02-17] review | 5 trang
- Đạt cả 5, chỉ thêm loại quan hệ: tt50-nsfr-assigns-an-asset-the-latest-extension-date; tt50-nsfr-encumbered-assets; tt50-nsfr-counts-settled-purchases; tt50-nsfr-measures-derivative-liabilities-and-assets; tt50-nsfr-nets-only-cash-variation-margin.
- Không có claim sai so với Điều 24–25 (d.799–881).
- Không trang nào bị giữ lại.

## [2026-11-14:22-04-03] review | 5 trang
- Đạt cả 5, chỉ thêm loại quan hệ: tt50-nsfr-derivative-position-nets; tt50-nsfr-dependent-asset-liability-pairs; tt50-banks-disclose-liquidity-ratios; tt50-nsfr-asf-counts-capital; tt50-nsfr-asf-weights-bond-issuance.
- Không có claim sai so với Điều 25 khoản 5 – Điều 27 và Phụ lục II Phần A dòng 1–6, 14 (d.883–953, 2013–2081).
- Không trang nào bị giữ lại.

## [2026-11-14:22-04-52] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: tt50-nsfr-asf-weights-funding-from-the-public-sector; tt50-nsfr-asf-weights-retail-and-sme; tt50-nsfr-asf-weights-funding-from-financial-institutions; tt50-nsfr-rsf-general-rules.
- Đã sửa: tt50-nsfr-rsf-weights-hqla ("tín phiếu NHNN" hẹp hơn nguồn, dòng 8.3 ghi "HQLA do NHNN phát hành").
- Không trang nào bị giữ lại.

## [2026-11-14:22-08-22] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: tt50-nsfr-rsf-weights-securities-commodities; tt50-nsfr-rsf-weights-other-assets.
- Đã sửa: tt50-nsfr-rsf-weights-claims-on-the-government (A.9 không có tổ chức tài chính quốc tế, không "trùng" danh sách dòng vào); tt50-nsfr-rsf-weights-deposits-and-credit (15% chỉ cho tiền gửi tại tổ chức tín dụng, không phải mọi tiền gửi không hoạt động); tt50-nsfr-rsf-weights-real-estate (câu mở bỏ sót dòng 16.1 bất động sản không đủ tiêu chuẩn 100%).
- Không trang nào bị giữ lại.

## [2026-11-14:22-09-56] review | 5 trang
- Đạt, chỉ thêm loại quan hệ: tt50-binds-the-solo-vnd-equivalent-lcr; net-stable-funding-ratio-nsfr; loan-to-deposit-ratio-ldr; high-quality-liquid-assets-hqla.
- Đã sửa: circular-50-2026-tt-nhnn (hiệu lực "trừ khoản 2 Điều 37"; nhóm trái phiếu gồm cả "đầu tư" và trái phiếu được Chính phủ bảo lãnh; chú thích Mục 5 trỏ d.441–443 thay vì d.445).
- Không trang nào bị giữ lại.

## [2026-11-14:22-09-56] review | 1 trang
- Đã sửa: hqla-operational-requirements (quy tắc giữ thêm 30 ngày không phải điểm "TT50 nêu rõ hơn": Basel có ở 30.28, d.204).
- Hoàn tất review 91/91 trang dẫn tt50_2026_sbv trên bản nguồn chuẩn hóa.

## [2026-11-14:22-17-06] ingest | tt50_2026_sbv Điều 8 và Phụ lục III (tỷ lệ đòn bẩy)
- Tạo 4 trang: leverage-ratio-lev; tt50-leverage-exposure-measure-adds-on-balance…; tt50-leverage-on-balance-exposure…; tt50-leverage-derivative-exposure-is-1-4-times…. Merge (chèn link, thêm câu nối): circular-50-2026-tt-nhnn; tt50-nsfr-measures-derivative…; tt50-nsfr-nets-only-cash-variation-margin….
- Không stub mới. Chunk d.259–276 và d.2176–2281 lên phu; còn chua: Mục 1, 3, 4, 6, 7 của Chương II và Phụ lục IV.

## [2026-11-15:21-48-59] ingest | tt83_2025_sbv IRRBB (Mục 7 Chương III, Phụ lục V)
- Đăng ký nguồn `tt83_2025_sbv` (bản kê + state 21 chunk). Tạo 14 trang: hub `circular-83-2025-tt-nhnn-internal-control-systems-of-banks`, Điều 53/54/55/74, ΔEVE (5 bước, NMD lõi, CPR, TDRR), ΔNII, tham số và hình dạng cú sốc; merge Đ3.K22, K33 vào `interest-rate-risk-in-the-banking-book-irrbb`; chèn link TT83 vào 3 trang thanh khoản.
- Không stub mới. --graph: nhóm mới IRRBB ở Việt Nam nối IRRBB (0→42), Quản trị-FTP (0→8), LCR TT50 (0→6), NSFR (0→5); điểm nối duy nhất mới: `tt83-core-non-maturity-…` sang nhóm Tiền gửi.
- Mục 7, Phụ lục V A và B–C: phu. Còn lại: Chương I–V và Phụ lục I–IV, VI; hoãn merge gap/basis/option, `banking-book`, `trading-book` (ghi _inbox).

## [2026-11-17:21-36-50] ingest | tt83_2025_sbv Điều 3 (K22, K32–K34) và Phụ lục VI RWA_IRRBB
- Tạo `banking-book`; nâng stub `trading-book` lên draft; merge TT83 vào `interest-rate-gap-risk-…`, `interest-rate-basis-risk-…`, `interest-rate-option-risk-…`, `vietnamese-banks-may-measure-irrbb-…-until-end-2027` (vốn kinh tế, RWA_IRRBB theo ΔEVE từ 2028); link `banking-book` từ trang IRRBB.
- Không stub mới. --graph: +1 trang, +11 link; hub TT83 hạng ngoài 200 → 65; nhóm IRRBB Việt Nam ↔ IRRBB 42 → 54.
- Chương I và Phụ lục VI ở `do`; Đ25.K3, Đ60.K1.a, Phụ lục III hoãn (ghi _inbox).

## [2026-11-17:21-44-21] review | 5 trang
- Đạt: `liquidity-coverage-ratio-lcr` (thêm chú thích 20.5, gắn loại 3 link TT50), `circular-83-2025-tt-nhnn-internal-control-systems-of-banks`, `the-saving-investment-gap-equals-the-current-account-balance` (thay chú thích "cùng mục" bằng tên mục, gắn loại 7 link).
- Sửa: `interest-rate-risk-in-the-banking-book-irrbb` (CSRBB "khung giám sát yêu cầu bóc tách" → "thường xử lý riêng" d.626; "phải triển khai đồng thời hai góc đo" → không dựa vào một thước đo d.500–502, ngưỡng EVE và NII d.614); `repurchase-agreement` (specials: "phòng hộ bán khống" → giao sàn tương lai, tạo lập thị trường; bỏ "buộc NHTW giám sát" không có trong nguồn; thêm hậu tố file cho chú thích During).
- Không giữ lại trang nào; ghi _inbox: `repurchase-agreement` có 2 source id không còn claim.

## [2026-11-17:21-59-03] ingest | tt83_2025_sbv Điều 4.K2, 6.K4, 25 (ALM, ALCO, ba tuyến bảo vệ)
- Tạo `tt83-alm-unit-runs-the-balance-sheet-funding-plans-ftp-and-pricing-and-polices-liquidity-and-irrbb-limits`, `asset-liability-committee-alco`, `three-lines-of-defence`; merge Đ25.K3.b vào `funds-transfer-pricing-ftp-allocates-margins-and-centralizes-balance-sheet-risks`; nhóm index mới.
- Không stub mới. --graph: +3 trang; nhóm IRRBB Việt Nam ↔ Quản trị ALM TT83 0 → 14.
- Chương I còn Điều 5, 7, 8, 10; Mục 1 còn Điều 17–22, 24; Điều 46 chỉ trích để đối chiếu, Mục 5 để lượt sau (ghi _inbox câu hỏi độc lập đo IRRBB).

## [2026-11-17:22-34-50] ingest | tt83_2025_sbv Mục 9, Phụ lục III, Phụ lục VI (ICAAP)
- Tạo `internal-capital-adequacy-assessment-process-icaap`, `tt83-target-capital-is-the-larger-of-regulatory-capital-and-economic-capital`, `tt83-concentration-risk-rwa-is-floored-by-exposures-above-a-declining-share-of-own-funds`, `tt83-capital-stress-tests-map-rate-fx-gold-and-credit-assumptions-onto-each-risk-type-rwa`, `tt83-capital-plan-closes-the-gap-between-projected-own-funds-and-target-capital`, `tt83-icaap-is-reviewed-independently-and-reported-to-the-sbv-annually-within-90-days`, `risk-adjusted-return-on-capital-raroc`; chèn link từ `asset-liability-committee-alco`, `vietnamese-banks-may-measure-irrbb-…-until-end-2027`.
- Stub mới `capital-adequacy-ratio-car`. --graph: +8 trang; nhóm IRRBB Việt Nam ↔ ICAAP TT83 0 → 11.
- Mục 9, Phụ lục III, Phụ lục VI: phu. TT83 còn Chương II, IV, Mục 2–6, 8, Phụ lục I, IV và phần dở của Chương I, Mục 1, Mục 5, Chương V, Phụ lục II.

## [2026-11-18:18-18-19] ingest | tt83_2025_sbv Chương III Mục 5 — rủi ro thanh khoản
- Tạo 5 trang (Điều 45–49: chiến lược và hạn mức, năm mảng quản lý, nhận dạng và đo lường, ba kịch bản stress test, báo cáo nội bộ); merge 6 trang: circular-83, contingency-funding-plan, intraday-liquidity-management, liquidity-risk, loan-to-deposit-ratio-ldr (stub → draft), liquidity-stress-test-reports (sửa claim "TT83 chưa có trong wiki").
- --graph: circular-83 vào top 25; nhóm mới nối IRRBB TT83 (0→29), Thanh khoản và nguồn vốn (0→19), NSFR TT50 (0→8), LCR TT50 (0→6).
- Mục 5 đã phủ 100%; TT83 còn chưa phủ hoặc dở: Chương I, II, IV, V, Chương III Mục 1–4, 6, 8, Phụ lục I, II, IV.

## [2026-11-18:18-34-30] ingest | tt83_2025_sbv Chương III Mục 2 — rủi ro tín dụng
- Tạo 8 trang: credit-risk (Đ3.K14) và 7 trang TT83 cho Điều 26, 27, 28, 29–31 (gộp một trang quy trình cấp tín dụng), 32, 33, 34; merge circular-83 (đoạn Mục 2, has_part), chèn link credit-risk vào trang nhận dạng rủi ro thanh khoản.
- --graph: nhóm tín dụng TT83 nối IRRBB TT83 (0→41) và thanh khoản TT83 (0→8); non-performing-loans là điểm nối duy nhất với nhóm Hệ thống tài chính, quy định và giám sát.
- Mục 2 phủ 100%; lượt Điều 20 (hạn mức rủi ro, Mục 1) vẫn chờ duyệt.

## [2026-11-18:18-51-32] ingest | tt83_2025_sbv Chương III Mục 3 — rủi ro thị trường
- Tạo 4 trang: market-risk (Đ3.K15), Điều 35 (chiến lược, hạn mức), Điều 36 (đo lường, mô hình giá), Điều 37 (báo cáo ngày T và sáu tháng); stub foreign-currency-position; merge trading-book, circular-83; chèn link market-risk vào trang nhận dạng rủi ro thanh khoản.
- --graph: nhóm thị trường TT83 nối IRRBB TT83 (0→19), IRRBB (0→16), tín dụng TT83 (0→6); circular-83 là điểm nối duy nhất giữa IRRBB TT83 và nhóm thị trường TT83.
- Mục 3 phủ 100%; lượt Điều 20 (Mục 1) vẫn chờ duyệt.

## [2026-11-18:18-55-45] ingest | tt83_2025_sbv Chương III Mục 4 — rủi ro hoạt động
- Tạo 6 trang: operational-risk (Đ3.K16–17), Điều 38 (chiến lược, sáu nhóm, hạn mức), Điều 39 (tám sự kiện, chín công cụ), Điều 40–42 gộp (thuê ngoài, công nghệ, bảo hiểm), Điều 43 (duy trì hoạt động liên tục), Điều 44 (báo cáo sáu tháng); merge circular-83; chèn link operational-risk vào trang nhận dạng rủi ro thanh khoản.
- --graph: liquidity-risk vào top 25; nhóm hoạt động TT83 nối IRRBB TT83 (0→29), circular-83 là điểm nối duy nhất giữa hai nhóm.
- Mục 4 phủ 100%; lượt Điều 20 (Mục 1) vẫn chờ duyệt.

## [2026-11-18:18-58-09] ingest | tt83_2025_sbv Chương III Mục 6 — rủi ro tập trung
- Tạo 4 trang: concentration-risk (Đ3.K21), Điều 50 (chiến lược, hạn mức), Điều 51 (nhận dạng, đo lường, theo dõi), Điều 52 (báo cáo sáu tháng); merge circular-83; chèn link concentration-risk vào trang sàn RWA_COR.
- --graph: nhóm tập trung TT83 nối IRRBB TT83 (0→19), ICAAP TT83 (0→7); điểm nối duy nhất: circular-83 (với IRRBB TT83), trang sàn RWA_COR (với ICAAP TT83).
- Mục 6 phủ 100%; lượt Điều 20 (Mục 1) vẫn chờ duyệt.

## [2026-11-18:19-03-08] ingest | tt83_2025_sbv Chương III Mục 8 — rủi ro mô hình
- Tạo 4 trang: model-risk (Đ3.K23–24), Điều 56 K1–3, K5–6 + Điều 57 (xếp ba mức, mô hình IRB rủi ro cao), Đ56.K4 (vòng đời, kiểm định ba thời điểm), Điều 58 (báo cáo hằng năm); merge three-lines-of-defence (Đ56.K7), circular-83 (2 câu, thân bài 968 từ).
- --graph: nhóm mô hình TT83 nối IRRBB TT83 (0→19), Quản trị ALM TT83 (0→6); bốn điểm nối duy nhất: circular-83, trang mô hình giá thị trường, trang xếp hạng tín dụng nội bộ, three-lines-of-defence.
- Mục 8 phủ 100%; Chương III còn Mục 1 dở (Điều 20 chờ duyệt).

## [2026-11-18:19-05-46] ingest | tt83_2025_sbv Chương III Mục 1 — Điều 20 hạn mức rủi ro
- Tạo trang Điều 20 (thẩm quyền, năm yêu cầu, rà soát hằng năm, áp hạn mức thận trọng hơn); stub risk-appetite (Đ3.K10); chèn link vào trang chiến lược thanh khoản, ALCO, kế hoạch vốn.
- --graph: không có thay đổi vượt ngưỡng.
- Mục 1 còn Điều 17, 18, 19, 21, 22, 24; chỉ trích Điều 20, không gộp Đ18.K1.b và Đ22.

## [2026-11-18:19-08-33] lint | tách trang circular-83: phần sáu loại rủi ro Chương III
- Tạo tt83-chapter-iii-sets-strategy-limits-measurement-and-internal-reporting-for-each-risk-type: chuyển nguyên sáu đoạn (tín dụng, thị trường, hoạt động, thanh khoản, tập trung, mô hình) và 26 has_part từ circular-83, thêm đoạn so chu kỳ báo cáo; circular-83 giữ phần chung và IRRBB, thân bài 968 → 468 từ.
- --graph: liquidity-risk ra top 25, potential-gdp vào lại; không mất link.
- Coverage TT83 không đổi; đã gỡ một chú thích dải rộng d.543–1684 làm Mục 1 hiện sai thành phủ đủ.

## [2026-11-18:19-11-53] ingest | tt83_2025_sbv Chương III Mục 1 — Điều 17, 18, 19, 21, 22, 24
- Tạo 5 trang: chính sách quản lý rủi ro (Đ19), chu trình chung (Đ17, Đ22), quy định nội bộ (Đ18), sản phẩm mới (Đ21), dữ liệu rủi ro (Đ24); merge risk-appetite (stub → draft), risk-adjusted-return-on-capital-raroc; chèn link vào trang Chương III.
- --graph: circular-50 vào top 25; Quản trị ALM TT83 nối IRRBB TT83 (19→40), ICAAP TT83 (8→16).
- Mục 1 phủ đủ, Chương III phủ 100%; TT83 còn Chương I, II, IV, V và Phụ lục I, II, IV.

## [2026-11-18:21-23-11] ingest | tt83_2025_sbv Phụ lục II, Phụ lục IV
- Tạo 3 trang: báo cáo quản lý rủi ro năm (Đ9, PL II mục I, III), khung lặp theo loại rủi ro và stress test bốn loại (PL II mục II), báo cáo kiểm toán nội bộ năm (Đ9, PL IV).
- Merge `risk-appetite`, `tt83-risk-data-…`, `contingency-funding-plan`, `tt83-internal-model-risk-reports-…`; hub TT83 thêm câu bốn báo cáo năm (Đ9.K2); nhóm index đổi tên thành "(Điều 4, 6, 9, 25; Phụ lục II, IV)".
- Phụ lục II, IV: phu. TT83 còn do: Chương I, Chương V; chua: Chương II, Chương IV, Phụ lục I.

## [2026-11-18:21-38-22] ingest | tt83_2025_sbv Điều 23 (stress test, phần còn thiếu K2, K3, K6)
- Tạo 2 trang: khung stress test Điều 23 (vốn và bốn rủi ro, tần suất, quy định nội bộ, cách dùng kết quả), ba phương pháp cho tín dụng và thị trường (K3); merge `tt83-irrbb-is-measured-…` (K6).
- Chèn link từ `tt83-internal-risk-rules-…`, `tt83-annual-risk-report-repeats-…`. `--graph`: `contingency-funding-plan` là điểm nối duy nhất giữa nhóm Quản trị ALM TT83 và nhóm Thanh khoản và nguồn vốn.
- IRRBB stress test (Đ54, Phụ lục V) đã phủ từ trước; TT83 còn do: Chương I, Chương V; chua: Chương II, Chương IV, Phụ lục I.

## [2026-11-19:18-48-06] ingest | vbhn04_2022_sbv Chương I (Điều 1–15)
- Đăng ký nguồn mới `vbhn04_2022_sbv` (bản kê, state file 16 chunk); tạo 7 trang: hub QĐ 16/2007, bốn báo cáo theo VAS, ba cấp riêng/hợp nhất/tổng hợp, chuyển BCTC ngoại tệ sang VND, kỳ lập và hạn nộp, Bảng cân đối tài khoản hằng tháng, công khai BCTC.
- Chèn link từ `tt50-banks-disclose-…`. `--graph`: `circular-50-2026-tt-nhnn-prudential-limits-and-ratios` vào top 25.
- Chương I phu (bỏ qua Điều 12 đã duyệt); còn chua: Chương II–III, biểu mẫu, thuyết minh, BCTC giữa niên độ.

## [2026-11-19:19-08-51] ingest | vbhn04_2022_sbv Chương II–III (Điều 16–30)
- Tạo 2 trang (hợp nhất theo VAS 25, BCTC giữa niên độ đầy đủ/tóm lược) và 2 stub (`non-controlling-interest`, `equity-method-of-accounting`); merge trang ba cấp BCTC, trang bốn báo cáo, hub (Chương II–III).
- `--graph`: độ mạnh nhóm Chế độ BCTC TCTD ↔ Tiền và hệ thống tiền tệ 0 → 6.
- Chương I–III phu; Danh mục biểu mẫu do (hub trích d.619), các chunk biểu mẫu và thuyết minh còn chua.

## [2026-11-19:19-32-59] ingest | vbhn04_2022_sbv Danh mục biểu mẫu và mẫu A01
- Không tạo trang; merge 3 trang: Bảng cân đối tài khoản (bảng cột phần A và B của A01, ba đẳng thức cân đối, chữ ký, đánh giá ghi sổ kép), giữa niên độ (bảng mã đầy đủ/tóm lược kèm -HN), bốn báo cáo (bảng mã năm).
- Sửa ranh giới chunk: biểu mẫu d.619–762, A01 d.763–899, Báo cáo tình hình tài chính d.900–1828. `--graph`: không thay đổi vượt ngưỡng.
- Danh mục biểu mẫu và A01 phu; kế tiếp: Báo cáo tình hình tài chính (d.900–1828).

## [2026-11-19:19-59-16] ingest | vbhn04_2022_sbv Mẫu B02 — trang tổng và Tài sản A.I–A.VI
- Tạo 14 trang (trang tổng B02, 13 node chỉ tiêu A.I → A.VI.2) và 2 stub (A.VIII.1, B.IV); chèn link từ trang bốn báo cáo và trang A01.
- Tách chunk B02 thành 5 dải theo phần của biểu. `--graph`: nhóm B02 ↔ Chế độ BCTC 0 → 40, B02 ↔ Tiền và hệ thống tiền tệ 0 → 14, Chế độ BCTC ↔ Tiền tệ 8 → 2.
- Còn lại: A.VII → XII, phần B, vốn chủ sở hữu, ngoại bảng (khoảng 73 node).

## [2026-11-19:21-37-18] ingest | vbhn04_2022_sbv Mẫu B02 — Tài sản A.VII–A.IX
- Tạo 12 node (A.VII → A.IX.5), nâng 2 stub lên draft (`b02-available-for-sale-investment-securities`, `equity-method-of-accounting`); thêm 13 dòng vào bảng trang tổng B02.
- `--graph`: trang tổng B02 vào hạng 126; nhóm B02 ↔ Chế độ BCTC 40 → 54.
- Còn lại: A.X → A.XII (d.1189–1389), phần B, vốn chủ sở hữu, ngoại bảng.

## [2026-11-19:21-59-25] ingest | vbhn04_2022_sbv Mẫu B02 — Tài sản A.X–A.XI
- Tạo 13 node (A.X → A.X.3.b, A.XI → A.XI.b); thêm 13 dòng vào bảng trang tổng B02, sửa câu cột (6) cho ngoại lệ A.XI.
- `--graph`: `depreciation` vào top 25 (35 → 19) và là điểm nối duy nhất giữa nhóm B02 và nhóm Đại lượng thu nhập và sử dụng; `circular-50-2026-tt-nhnn-prudential-limits-and-ratios` ra top 25.
- Còn lại: A.XII và Tổng tài sản Có (d.1310–1389), phần B, vốn chủ sở hữu, ngoại bảng.

## [2026-11-19:22-04-55] ingest | vbhn04_2022_sbv Mẫu B02 — A.XII và B.I–B.III
- Tạo 14 node (A.XII → A.XII.5 kèm lợi thế thương mại, B.I → B.III) và 2 stub (B.VII.2, B.VII.3); thêm 16 dòng vào bảng trang tổng (kể cả Tổng tài sản Có, tiêu đề B); chèn link A.III → B.II, A.VI → B.III.
- `--graph`: `interbank-market` là điểm nối duy nhất giữa nhóm B02 và nhóm Thị trường tiền tệ, chuẩn lãi suất RFR và repo.
- Phần tài sản B02 xong; còn B.IV → B.VII (d.1472–1561), vốn chủ sở hữu, ngoại bảng.

## [2026-11-19:22-10-23] ingest | vbhn04_2022_sbv Mẫu B02 — B.IV–B.VII và vốn chủ sở hữu (trừ VIII.1)
- Tạo 11 node (B.V, B.VI, B.VII, B.VII.1, B.VII.4, B.VIII, B.VIII.2 → VIII.6), nâng 4 trang lên draft (B.IV, B.VII.2, B.VII.3, `non-controlling-interest`); bổ sung chú thích (3) về bảng cân đối tài khoản sau kết chuyển trên trang tổng và trang A01.
- `--graph`: trang tổng B02 vào top 25 (61 → 21), `final-consumption` ra; nhóm B02 ↔ Chế độ BCTC 60 → 74.
- Còn lại của B02: nhóm con B.VIII.1 và a–g (d.1575–1630), ngoại bảng (d.1713–1828).

## [2026-11-19:22-15-24] ingest | vbhn04_2022_sbv Mẫu B02 — ngoại bảng
- Tạo 14 trang: trang nhóm ngoại bảng và 13 node (chỉ tiêu 1–9, bốn dòng con của chỉ tiêu 2); chèn link từ trang tổng B02 và node B.VII.4.
- `--graph`: không thay đổi vượt ngưỡng.
- Còn lại của B02: nhóm con B.VIII.1 và a–g (d.1575–1630).

## [2026-11-19:22-21-51] ingest | vbhn04_2022_sbv Mẫu B02 — vốn của TCTD (B.VIII.1), khép B02
- Tạo 7 node (B.VIII.1 và a, b, c, d, e, g); chèn link từ trang vốn chủ sở hữu và bảng trang tổng B02.
- `--graph`: `b02-capital-of-the-credit-institution` vào hạng 122.
- B02 khép: năm dải d.900–1828 đều phu; kế tiếp: Báo cáo kết quả hoạt động B03 (d.1829–2095).
## [2026-11-19:22-40-17] query | B02 phái sinh A.V/B.IV — viết lại công thức dạng max
- Thêm công thức max[DN−DC, 0] / max[DC−DN, 0] vào đoạn cách đọc của wiki trên 2 trang `b02-derivatives-and-other-financial-assets`, `b02-derivatives-and-other-financial-liabilities`.
- Sửa "chỉ một" thành "nhiều nhất một" chỉ tiêu khác 0 (trường hợp DN = DC cả hai bằng 0).
## [2026-11-19:23-15-45] ingest | vbhn04_2022_sbv Mẫu B03 — trang tổng và dòng 1 → VIII
- Tạo trang tổng `b03-income-statement-of-vietnamese-credit-institutions` + 14 node (1, 2, I, 3, 4, II, III, IV, V, 5, 6, VI, VII, VIII); 9 stub cho IX → XV; link từ trang bốn báo cáo; nhóm mới trong `index.md`.
- `--graph`: trang tổng B03 vào top 25 (hạng 11); độ mạnh B03 ↔ B02 0 → 26.
- Còn lại: nâng 9 stub IX → XV lên draft và merge các trang B02, hub, khái niệm (lượt 2).
## [2026-11-19:23-17-21] ingest | vbhn04_2022_sbv Mẫu B03 — dòng IX → XV, khép B03
- Nâng 9 stub lên draft (IX, X, XI, 7, 8, XII, XIII, XIV, XV); merge câu nối B03 vào trang tổng B02, `b02-retained-earnings-or-accumulated-losses`, `non-controlling-interest`, `equity-method-of-accounting`.
- `--graph`: độ mạnh B03 ↔ B02 26 → 44; B03 ↔ Chế độ BCTC 4 → 10.
- B03 (d.1829–2095) phu; kế tiếp: B04 (d.2096–3160).
## [2026-11-19:23-21-46] ingest | vbhn04_2022_sbv Mẫu B04 — hai phương pháp, khép B04
- Tạo trang tổng `b04-cash-flow-statement-of-vietnamese-credit-institutions` + 7 trang (trực tiếp, gián tiếp, thay đổi tài sản/công nợ, đầu tư, tài chính, tiền và tương đương tiền, hợp nhất); 2 ⚠️ Conflict trong nguồn (dòng 11 trực tiếp, dòng 03 tài chính); chèn câu nối B04 vào 16 node B02 và 2 node B03.
- `--graph`: B04 ↔ B02 0 → 92, B04 ↔ B03 0 → 21; trang ghép B02 lên hạng 62.
- B04 (d.2096–3160) phu; kế tiếp: Thuyết minh I–IV (d.3161–3310) hoặc V (d.3311–4375).
## [2026-11-19:23-35-01] ingest | vbhn04_2022_sbv Mẫu B04 — node dòng phương pháp trực tiếp 01–08, 13 và II–VI
- Tạo 15 node (dòng 01–08, tổng phụ, 13, II, III, IV, V, VI); thêm cột link vào bảng trang nhóm trực tiếp, has_part cho trang nhóm và trang tổng. Người dùng chốt B04 chỉ theo phương pháp trực tiếp, không tách node gián tiếp.
- `--graph`: trang tổng B04 lên hạng 75; B03 ↔ B04 21 → 41.
- Còn lại: 14 node thay đổi tài sản/công nợ và dòng I (lượt sau), 15 node đầu tư, tài chính.
## [2026-11-19:23-35-36] ingest | vbhn04_2022_sbv Mẫu B04 — node thay đổi tài sản/công nợ 09–22 và dòng I
- Tạo 14 node (dòng 09–12, 14–22 và I); thêm cột node vào bảng trang nhóm thay đổi tài sản/công nợ; đổi đích link B04 trên 14 node B02 và `b03-current-corporate-income-tax-expense` sang đúng node dòng.
- `--graph`: trang tổng B04 vào top 25 (75 → 19); B04 ↔ B02 100 → 130.
- Còn lại: 15 node đầu tư 01–09 và tài chính 01–06 (lượt cuối).
## [2026-11-19:23-36-06] ingest | vbhn04_2022_sbv Mẫu B04 — node đầu tư 01–09 và tài chính 01–06, khép node B04
- Tạo 15 node (đầu tư 01–09, tài chính 01–06); thêm cột link vào bảng hai trang nhóm đầu tư, tài chính.
- `--graph`: không có thay đổi vượt ngưỡng.
- B04 theo phương pháp trực tiếp đủ 44 node dòng; trang nhóm gián tiếp giữ nguyên, không tách node.
## [2026-11-19:23-39-48] ingest | vbhn04_2022_sbv Mẫu B04 — gỡ phương pháp gián tiếp khỏi wiki
- Xoá trang `b04-indirect-method-…`; bỏ cột gián tiếp, chú thích gián tiếp trên 7 trang B04, hợp nhất B04, 16 node B02 và `b03-total-profit-before-tax`; ghi `bỏ qua:` d.2584–3129 vào state file, lý do ở `decisions.md`.
- `--graph`: nhóm B04 đổi tên; độ mạnh B04 ↔ B02 148 → 140, B04 ↔ B03 43 → 34.
- B04 chỉ còn phương pháp trực tiếp (44 node dòng + 7 trang khối); chunk d.2096–3160 vẫn phu.

## [2026-11-20:18-09-12] ingest | vbhn04_2022_sbv Thuyết minh B05 phần I–IV
- tạo 2 trang: trang tổng B05 (phần I–III), trang 20 mục chính sách kế toán (phần IV); merge câu nối vào 8 trang (chuyển đổi tiền tệ, hợp nhất, B04 tiền và tương đương tiền, 5 node B02), link B05 từ trang bốn báo cáo và hub QĐ 16
- --graph: nhóm B05 mới nối B02 (độ mạnh 39) và Chế độ BCTC (12); không mất link
- chunk d.3161–3310 phu 100%; còn Thuyết minh V–X và BCTC giữa niên độ

## [2026-11-20:18-21-06] ingest | vbhn04_2022_sbv Thuyết minh B05 V (lời dẫn, V.01–V.05)
- tạo `b05-notes-classify-every-credit-risk-asset-into-five-debt-groups`; merge trang tổng B05 và 9 node B02 (A.I, A.II, A.III cùng 2 dòng con, A.IV.1, A.IV.2, A.V, B.IV)
- --graph: trang tổng B05 vào hạng 77; độ mạnh B02 ↔ B05 39 → 77; không mất link
- chunk d.3311–4375 còn V.09–V.23 (lượt B, C)

## [2026-11-20:18-23-52] ingest | vbhn04_2022_sbv Thuyết minh B05 V.06–V.15
- tạo `vamc-special-bonds`; merge 14 node B02 (A.VI.1–2, A.VII.1, A.VIII.1–3, A.IX, nguyên giá TSCĐ hữu hình, thuê tài chính, vô hình, BĐS đầu tư, A.XII, A.XII.4, lợi thế thương mại); link VAMC từ 2 node B03
- 1 ⚠️ Conflict trên `b02-other-assets-net-of-provisions` (ghi chú V.14 d.3968 và V.14.2 d.3981 về phải thu nội bộ)
- chunk d.3311–4375 còn V.16–V.23 (lượt C)

## [2026-11-20:18-26-33] ingest | vbhn04_2022_sbv Thuyết minh B05 V.16–V.23
- tạo `b05-statement-of-changes-in-owners-equity-of-vietnamese-credit-institutions`; merge 14 trang (B.I, B.II.1–2, B.III, B.V, B.VI, B.VII, B.VII.4, A.XII.3, B.VII.2, B.VIII, B.VIII.1, B.VIII.1.e, B03 dòng XV)
- 1 ⚠️ Conflict trên `b02-other-liabilities` (B02 dẫn B.VII tới V.22, B05 đánh số V.21); --graph cả ba lượt: trang tổng B05 vào top 25 (hạng 16), độ mạnh B02 ↔ B05 39 → 164, không mất link
- chunk d.3311–4375 phu 99%; kế tiếp Thuyết minh VI–VIII (d.4376–4818)

## [2026-11-20:18-30-27] ingest | vbhn04_2022_sbv Thuyết minh B05 VI (mục 24–33)
- merge trang tổng B05 (lời dẫn VI–VIII) và 11 node B03 (dòng 1, 2, II–VIII, thuế hiện hành, thuế hoãn lại); VIII.36 gộp vào chi phí hoạt động
- không tạo trang; không mất link
- chunk d.4376–4818 còn VII.34–35, VIII.37–44 (lượt E)

## [2026-11-20:18-34-10] ingest | vbhn04_2022_sbv Thuyết minh B05 VII–VIII (mục 34–44)
- tạo 2 trang: tài sản bảo đảm nhận và đưa đi (VIII.38), bên liên quan theo VAS 26 (VIII.42); merge trang tổng B05, B04 tiền và tương đương tiền, B04 hợp nhất, ngoại bảng và 3 chỉ tiêu 7–9, vốn ủy thác, `concentration-risk`
- 1 ⚠️ Conflict trên trang B04 tiền và tương đương tiền (B04 dòng VII 5 khoản, B05 VII.34 4 khoản); --graph: `concentration-risk` thành điểm nối duy nhất giữa cụm tập trung TT83 và B05; không mất link
- chunk d.4376–4818 phu 99%; kế tiếp Thuyết minh IX–X (d.4819–6041)

## [2026-11-20:18-39-56] ingest | vbhn04_2022_sbv Thuyết minh B05 IX–X (mục 45–49)
- tạo 3 trang: bảng định lại lãi suất (47.1), bảng kỳ đáo hạn (47.3), báo cáo bộ phận (X); nâng stub `foreign-currency-position` lên draft (47.2); merge trang tổng B05 (rút gọn để dưới 1.000 từ), `credit-risk`, `market-risk` (đối chiếu cách gom nhóm B05–TT83), `liquidity-risk`, trang repricing gap; link từ hub QĐ 16
- --graph: B05 nối mới với cụm rủi ro thị trường TT83 (16), IRRBB (8), thanh khoản (5); trang bảng định lại là điểm nối duy nhất IRRBB ↔ B05; không mất link
- chunk d.4819–6041 phu 100%; kế tiếp BCTC giữa niên độ dạng đầy đủ (d.6042–7578)

## [2026-11-20:18-44-25] ingest | vbhn04_2022_sbv BCTC giữa niên độ dạng đầy đủ và tóm lược
- tạo 2 trang: thuyết minh chọn lọc B05a, dạng tóm lược B02b–B04b; merge trang giữa niên độ (cột kỳ, B04a trực tiếp hoặc gián tiếp, tên biểu cũ), lợi nhuận chưa phân phối (tách TK 7 − TK 8 và DC TK 69 trên B02a), lãi trên cổ phiếu (dòng XI–XII B03b)
- --graph: độ mạnh Chế độ BCTC ↔ B05 24 → 35, B03 ↔ Chế độ BCTC 10 → 16; không mất link
- vbhn04_2022_sbv: 18 chunk phu, 2 mien, hết chunk chua

## [2026-11-20:18-50-12] lint | gỡ ⚠️ Conflict phải thu nội bộ trên b02-other-assets-net-of-provisions
- người dùng xác nhận V.14.2 không cộng vào dòng 2 "các khoản phải thu (*)" của bảng V.14; thay Conflict bằng câu nêu phạm vi khác nhau
- còn 2 Conflict mới của phiên (B.VII dẫn V.22; tiền và tương đương tiền 5 và 4 khoản)

## [2026-11-20:19-16-42] lint | viết lại các đoạn merge B05 theo writing-style
- sửa 14 trang: tách câu > 60 từ, đổi danh sách nối bằng dấu chấm phẩy thành gạch đầu dòng, tách đoạn quá dài, khôi phục dòng trống trước "Phần sau là cách đọc của wiki" trên b02-other-assets-net-of-provisions; không đổi nội dung claim
- vốn ủy thác: nêu rõ VIII.40.1 (ủy thác) và 40.2 (nhận ủy thác) là hai chiều

## [2026-11-20:19-24-06] review | 5 trang
- đạt: `b05-notes-classify-every-credit-risk-asset-into-five-debt-groups`
- đã sửa: A.II (bỏ câu "khoản phải thu duy nhất có đối tác là NHNN" không có nguồn; đoạn cách đọc trỏ đúng trang bảng cân đối mẫu IMF cho định nghĩa dự trữ), A.I (cùng lỗi link, bỏ câu "phải xuống mức tài khoản" đã cũ), trang tổng B05 (chú thích B05/TCTD-HN dẫn Điều 18), trang 20 mục chính sách (dời câu suy luận vào đoạn cách đọc)
- cả 5 trang đặt reviewed; còn 186 trang VBHN 04 chưa review

## [2026-11-20:19-28-24] review | 5 trang
- đạt: trang báo cáo giữa niên độ (Điều 25–28)
- đã sửa: hub QĐ 16 (ba quyết định bị thay không đều là của NHTMCP; câu TT83 "chạy song song" không có nguồn), trang bốn báo cáo (tên cũ còn sót không chỉ một chỗ), trang tổng B04 (câu thiếu vị ngữ, chú thích TT49 trỏ nhầm vào mẫu gián tiếp, thêm chú thích dòng 09–20), trang tổng B03 (thêm chú thích (3)-2 cho câu B02 dùng bảng đã kết chuyển; ba dòng bảng bỏ sót điều kiện VAMC và hoàn nhập)
- cả 5 trang đặt reviewed; còn 181 trang VBHN 04 chưa review

## [2026-11-20:19-31-46] review | 3 trang
- đạt (sửa nhỏ): trang tổng B02 (81 dòng bảng khớp cột (2), (5) của biểu; câu "tổng hai phần phải bằng nhau" ghi rõ là đẳng thức kế toán)
- đã sửa: phương pháp trực tiếp (chỉ dòng 01, 02, 03, 07 đổi từ dồn tích, không phải cả tám dòng); khối thay đổi tài sản và công nợ (dòng 13, 22 không phải chênh lệch B02; dòng 10 trỏ TK gốc thay vì nhóm sau dự phòng; dòng 14 thêm điều kiện loại lãi, phí phải thu)
- giữ lại: khối thay đổi tài sản và công nợ chưa đặt reviewed (title khái quát quá, ghi `_inbox.md`); thêm `_inbox.md` mục XII.5 dẫn V.14.3; còn 179 trang

## [2026-11-20:19-40-37] lint | rà đoạn "cách đọc của wiki" trên các node VBHN 04
- bỏ hoặc thu hẹp câu suy luận không có nguồn trên 30 trang: kiến thức VAS chưa nạp (quyền kiểm soát, nguồn gốc lợi thế thương mại), khái quát "thường", hệ quả định lượng; viết lại đoạn cách đọc của A.IX, lợi thế thương mại, lợi ích cổ đông không kiểm soát; bỏ 2 câu "chưa nạp" đã cũ
- chỉ xử lý 113 câu có từ dấu hiệu; còn khoảng 400 câu cách đọc chưa đọc lại; --graph mất 7 link theo các câu bị bỏ

## [2026-11-20:20-17-28] lint | bỏ cụm "Phần sau là cách đọc của wiki", lô 1 rà câu cách đọc
- lô 1 (17 trang B05, B05a, tóm lược, equity method, NCI, trạng thái ngoại tệ, VAMC, bên liên quan, A01, bộ phận): câu có nguồn viết lại kèm chú thích, câu suy luận hoặc tự quy chiếu bị xoá; thêm nguồn tt83_2025_sbv, basel_lcr vào 4 trang
- xoá cụm mở đầu trên 160 trang còn lại, nội dung sau cụm giữ nguyên chờ rà theo lô (B03, B04, B02); --graph mất 5 link theo câu bị xoá

## [2026-11-20:20-32-04] lint | rà câu cách đọc lô 2, 23 trang B03
- câu có nguồn viết lại kèm chú thích (B03, B05 VI, dòng B02 tương ứng, Điều 3 và 21); xoá suy luận, câu "chưa nạp", khuyến nghị; xoá cả đoạn ở trang chi phí dịch vụ
- sửa 3 câu sai: V.23.2 có bốn nội dung (lãi cơ bản), VI.26 đã nạp (thu nhập dịch vụ), bỏ cụm "thoái thu" (thu nhập lãi); --graph mất 2 link (foreign-currency-position, trading-book), thêm 1 link

## [2026-11-20:21-07-29] lint | rà câu cách đọc lô 3a, 24 trang B04 (tiền và tương đương tiền, thay đổi tài sản và công nợ, phương pháp trực tiếp 01–08)
- câu có nguồn viết lại kèm chú thích (B04 trực tiếp, dòng B02, B03 tương ứng); xoá suy luận về mục đích của biểu, khái quát "với ngân hàng…", câu tự quy chiếu; thêm basel_lcr vào trang tiền và tương đương tiền
- bỏ 2 câu sai: "B04 không có công thức tài khoản", "dòng III B03 gồm đánh giá lại trạng thái ngoại tệ"; --graph mất 1 link (phương pháp trực tiếp → B03 III), thêm 2 link

## [2026-11-20:21-10-39] lint | rà câu cách đọc lô 3b, 25 trang B04 (đầu tư, tài chính, dòng tổng, dòng trực tiếp 06, 07, 13)
- câu có nguồn viết lại kèm chú thích (B04 trực tiếp, dòng B02, B03, B05 tương ứng); xoá suy luận mục đích, khuyến nghị, câu "chưa nạp"; xoá cả đoạn ở trang IV và I; câu Conflict trang hoạt động tài chính đổi thành "Chờ người dùng xử lý"
- bỏ 3 câu sai: "dòng 18/23", dòng 03 "không đánh dấu (*)", "lãi lỗ thanh lý không ở hoạt động kinh doanh"; --graph mất 3 link, thêm 2 link

## [2026-11-20:21-14-25] lint | rà câu cách đọc lô 4a, 22 trang B02 (hao mòn, chênh lệch đánh giá lại → tiền gửi và vay Chính phủ, NHNN)
- câu có nguồn viết lại kèm chú thích (B02, B05, Điều 21, IMF Box 5.5, TT50); xoá suy luận, câu "ngoài nguồn này", khuyến nghị; xoá cả đoạn ở 5 trang; thêm imf_macro_accounting, tt50_2026_sbv vào 3 trang
- sửa 4 câu sai "V.07, V.10–V.12 chưa nạp", bỏ câu có thể sai về chênh lệch đánh giá lại; ⚠️ Conflict mới ở chứng khoán sẵn sàng để bán (chú thích (1)(2) và dòng A.VIII.2 về TK 12); --graph mất 9 link

## [2026-11-20:21-19-26] lint | rà câu cách đọc lô 4b, 22 trang B02 (tiền gửi và cho vay TCTD → nguyên giá bất động sản đầu tư)
- câu có nguồn viết lại kèm chú thích (B02, B05, Điều 21, IMF, Basel LCR, TT50); xoá suy luận, khuyến nghị, so sánh có điều kiện; xoá cả đoạn ở trang vốn ủy thác; thêm basel_lcr, imf_macro_accounting, tt50_2026_sbv vào 3 trang
- sửa 5 câu sai: trích TT50 nhầm cho tiền gửi vận hành (đúng là Basel), "B.VIII.4, IV.7, ngoại bảng 7 chưa nạp"; --graph mất 2 link

## [2026-11-20:21-23-04] lint | rà câu cách đọc lô 4c, 22 trang B02 (bất động sản đầu tư → các khoản phải trả)
- câu có nguồn viết lại kèm chú thích (B02, B05, Điều 21–22, IMF, Basel LCR, TT50); xoá suy luận, khuyến nghị, câu "chưa nạp"; bỏ cột "đối ứng phía tài sản" tự dựng ở trang nhóm B.VII; 02_wiki không còn chuỗi "cách đọc của wiki"
- sửa 2 câu sai: trích TT50 nhầm cho L/C (đúng là Basel), "V.06 chưa nạp"; --graph mất 6 link

## [2026-11-20:23-09-01] lint | rà câu cách đọc lô 4d, 23 trang B02 (dự phòng công nợ tiềm ẩn → nợ khó đòi đã xử lý, gồm trang tổng B02)
- câu có nguồn viết lại kèm chú thích (B02, B03, B04, B05, Điều 21, IMF, TT50, TT83); xoá suy luận, khuyến nghị, câu "chưa nạp"; sửa chuỗi "]]|" thừa trên trang tổng B02; xong rà 177 trang có cụm "cách đọc của wiki"
- sửa 5 câu sai "V.06.2, V.23, V.20, B.VIII.4, thu hồi nợ chưa nạp"; --graph mất 9 link (gồm provision A.XII.5 → dự phòng cho vay, ngoài dự kiến)

## [2026-11-21:18-44-54] lint | Xử lý hai ⚠️ Conflict trên trang B02 (VBHN 04)
- `b02-available-for-sale-investment-securities`: gỡ Conflict TK 12; chú thích (1)(2) dùng "có thể", không loại trừ A.VIII.2, viết lại thành câu mô tả kèm dự phòng TK 129.
- `b02-other-liabilities`: giữ Conflict, nêu thêm thuyết minh của các dòng con B.VII.1–4 (V.22.2, V.21).
- Conflict B04 dòng 11 (trang phái sinh) để lượt sau. `--all`: 1247 trang, 0 vấn đề; `--graph`: không thay đổi vượt ngưỡng.

## [2026-11-21:20-08-11] lint | Xử lý ⚠️ Conflict B04 dòng 11 (phái sinh phía tài sản) theo quyết định người dùng
- Người dùng xác định cột cách lấy số dòng 11 trực tiếp ghi "khoản nợ tài chính" là lỗi đánh máy; dòng 11 lấy chênh lệch A.V. Trang chỉ dẫn căn cứ trực tiếp (dòng 20); lý do đầy đủ ở decisions.md.
- Gỡ Conflict trên trang nhóm thay đổi tài sản, công nợ B04, trang dòng 11 B04, trang A.V B02; cập nhật 2 dòng index.md.
- `--all`: 1247 trang, 0 vấn đề; `--graph`: không thay đổi vượt ngưỡng.

## [2026-11-21:21-27-37] review | 5 trang B02 (VBHN 04)
- Đạt: b02-off-balance-sheet-items, b02-capital-contributions-and-long-term-investments-net-of-provisions (thêm chú thích, Điều 21 khoản 2 cho phương pháp vốn chủ sở hữu).
- Đã sửa: b02-investment-securities-net-of-provisions (dòng 10 B04 lấy số dư Nợ TK chứng khoán, gộp TK 12 và kinh doanh, có loại trừ); b02-deposits-at-and-loans-to-other-credit-institutions-net-of-provisions (dòng 09 thiếu điều kiện trừ tiền gửi tính vào tiền); b02-derivatives-and-other-financial-assets (chú thích TT50 d.1663 → d.1652, bỏ "không xét đối tác hay hợp đồng").
- 3 link B04 đổi loại related → drives; không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-41-49] review | 5 trang B02 (VBHN 04), lượt 2
- Đạt: b02-other-assets-net-of-provisions (chỉ làm rõ ô cột (6) chung).
- Đã sửa: loans-to-customers-gross (bỏ câu "chưa nạp vào wiki", bỏ suy luận "ngoài hệ thống TCTD"); capital-of-the-credit-institution và owners-equity (ô cột (6) chung phủ sáu dòng con, dòng quỹ ghi "như trên"; "ba dòng" hợp nhất riêng thực là bốn dòng, ba ô; bỏ câu "phía nợ dùng dư Có"); other-assets ("ba điều kiện nếu" thực là hai; dòng 14 B04 gộp phải thu và có điều chỉnh tỷ giá, đánh giá lại).
- 2 link B04 đổi loại related → drives; không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-43-37] review | 5 trang B02 (VBHN 04), lượt 3: tài sản cố định
- Đạt: fixed-assets, tangible-fixed-assets-net, finance-leased-fixed-assets-net.
- Đã sửa: tangible-fixed-assets-cost, accumulated-depreciation-of-tangible-fixed-assets (bỏ "tài khoản cấp 3/cấp 4", nguồn không nói cấp TK; danh sách hao mòn V.10 thiếu "chuyển sang BĐS đầu tư").
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-43-56] review | 5 trang B02 (VBHN 04), lượt 4: TSCĐ thuê tài chính, vô hình
- Đạt: intangible-fixed-assets-net.
- Đã sửa: finance-leased-fixed-assets-cost, intangible-fixed-assets-cost, accumulated-amortisation-of-intangible-fixed-assets (bỏ "cấp 3/cấp 4"); accumulated-depreciation-of-finance-leased-fixed-assets (bỏ "cấp 4"; V.11 hao mòn là mua lại, trả lại TSCĐ thuê tài chính, không phải thanh lý).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-44-22] review | 5 trang B02 (VBHN 04), lượt 5: bất động sản đầu tư, thuế hoãn lại
- Đạt: investment-property-net, investment-property-cost.
- Đã sửa: accumulated-depreciation-of-investment-property, deferred-income-tax-assets, deferred-income-tax-liabilities (bỏ "tài khoản cấp 4"; thêm chú thích B.VII.3 cho câu TK 4535 bị trừ khỏi nhóm 45).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-44-55] review | 5 trang B02 (VBHN 04), lượt 6: các dòng vốn của TCTD
- Đạt: capital-for-construction-and-fixed-asset-purchases, share-premium, treasury-shares, preference-shares.
- Đã sửa: charter-capital (Điều 3a.1.b chỉ áp khi chuyển đổi BCTC lập bằng ngoại tệ, TCTD được kinh doanh ngoại hối; bỏ "không đánh giá lại theo tỷ giá cuối kỳ", thay bằng đối chiếu điểm a).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-45-24] review | 5 trang B02 (VBHN 04), lượt 7: các dòng vốn chủ sở hữu còn lại
- Đạt: other-capital, foreign-exchange-differences-in-equity, asset-revaluation-differences.
- Đã sửa: reserve-funds-of-the-credit-institution (IV.18 là mục thuyết minh chính sách, không phải quy định mọi quỹ trích từ lợi nhuận sau thuế); retained-earnings-or-accumulated-losses (bỏ suy luận "kết quả năm nằm trong số dư nhóm 69", chú thích (3)-2 không nêu TK 69).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-46-02] review | 5 trang B02 (VBHN 04), lượt 8: lợi ích cổ đông không kiểm soát, đầu tư dài hạn
- Đạt: investments-in-subsidiaries, capital-contributions-to-joint-ventures, investments-in-associates, other-long-term-investments.
- Đã sửa: non-controlling-interests-line (bỏ "một trong ba chỉ tiêu chỉ có trên báo cáo hợp nhất": BĐS đầu tư có trên báo cáo công ty con, lợi thế thương mại chỉ để trống cột (5)).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-46-48] review | 5 trang B02 (VBHN 04), lượt 9: dự phòng đầu tư dài hạn, nợ Chính phủ và NHNN, B.II
- Đạt: provision-for-impairment-of-long-term-investments, deposits-and-borrowings-from-the-government-and-the-sbv, government-bond-repos-with-the-state-treasury, deposits-and-borrowings-from-other-credit-institutions.
- Đã sửa: liabilities-to-the-government-and-the-sbv (bỏ câu khái quát "phía nợ dùng dư Có", không có nguồn; thêm chú thích d.1403 cho lỗi "[^77]7").
- 2 link B04 related → drives; không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-47-23] review | 5 trang B02 (VBHN 04), lượt 10: B.II con, B.III, B.IV, B.V
- Đạt: deposits-from-other-credit-institutions, borrowings-from-other-credit-institutions, customer-deposits, derivatives-and-other-financial-liabilities, entrusted-funds-and-funds-for-lending-at-ci-risk.
- Không sửa claim; 3 link B04 related → drives.
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-48-08] review | 5 trang B02 (VBHN 04), lượt 11: B.VI, nhóm B.VII
- Đạt: interest-and-fees-payable.
- Đã sửa: valuable-papers-issued (dòng 18 B04 trừ GTCG dài hạn tính vào hoạt động tài chính); other-payables-and-liabilities (dòng 21 B04 gộp các khoản nợ khác, không gồm phải trả nhân viên, lãi phí phải trả); other-provisions-for-contingent-liabilities (bỏ lý do tự suy cho việc không đánh (*); link ngoại bảng governs → related); other-liabilities (ô cột (6): dòng nhóm trống, VII.2–4 chung ô).
- Giữ lại không đặt reviewed: other-liabilities (⚠️ Conflict B.VII → V.22 còn mở). 2 link B04 related → drives. `--all` sạch.

## [2026-11-21:21-48-41] review | 5 trang B02 (VBHN 04), lượt 12: chứng khoán kinh doanh và đầu tư
- Đạt: trading-securities-gross, available-for-sale-investment-securities, held-to-maturity-investment-securities.
- Đã sửa: trading-securities-net-of-provisions (dòng 10 B04 lấy số dư Nợ các TK chứng khoán, gộp nhóm đầu tư, có loại trừ); provision-for-trading-securities (bỏ "TK 129 là tài khoản dự phòng chung của nhóm TK 12", nguồn không nói).
- 1 link B04 related → drives; không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-49-22] review | 5 trang B02 (VBHN 04), lượt 13: dự phòng chứng khoán đầu tư, cho vay khách hàng, mua nợ
- Đạt: provision-for-investment-securities, loans-to-customers-net-of-provisions, debt-purchases-net-of-provisions, debt-purchases-gross.
- Đã sửa: provision-for-loans-to-customers (bỏ khái quát "tách chung/cụ thể dùng cho mọi bảng dự phòng phần V", nêu đúng V.04.5, V.14.5; câu TT83 viết lại theo Điều 28.2.a, chú thích d.851–853).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-49-53] review | 5 trang B02 (VBHN 04), lượt 14: dự phòng mua nợ, nhóm A.III, phải thu
- Đạt: provision-for-debt-purchases, loans-to-other-credit-institutions, provision-for-deposits-at-and-loans-to-other-credit-institutions.
- Đã sửa: deposits-at-other-credit-institutions (bỏ câu "đều là phải thu trên thị trường liên ngân hàng" không chú thích); receivables (dòng 14 B04 gộp tài sản Có khác, có loại trừ và điều chỉnh).
- 1 link B04 related → drives; không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-50-36] review | 5 trang B02 (VBHN 04), lượt 15: lãi phí phải thu, lợi thế thương mại, dự phòng A.XII.5, ngoại bảng 1–2
- Đạt: interest-and-fees-receivable, goodwill, loan-guarantees, foreign-exchange-commitments.
- Đã sửa: provision-for-other-on-balance-sheet-assets ("không có ô cột (6)" thực là ô trống; điều kiện "nếu nội dung kinh tế phù hợp" đứng cuối danh sách, không rõ áp cho TK 4892; bỏ "nhóm 48 bên nợ phải trả"). Sửa cùng cách đọc điều kiện trên other-provisions-for-contingent-liabilities.
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-51-12] review | 5 trang B02 (VBHN 04), lượt 16: dòng con ngoại bảng 2, ngoại bảng 3
- Đạt: commitments-to-buy-foreign-currency, commitments-to-sell-foreign-currency, foreign-exchange-swap-commitments, foreign-exchange-futures-commitments, irrevocable-loan-commitments.
- Sửa chú thích (không đổi claim): irrevocable-loan-commitments, hệ số rút TT50 5–100% ở khoản 1.2 và 1.5 (d.1733, d.1745–1753), không ở khoản 1.1.
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-51-44] review | 5 trang B02 (VBHN 04), lượt 17: ngoại bảng 4–8
- Đạt: letter-of-credit-commitments, other-guarantees, other-commitments, unrecovered-interest-and-fees-on-loans, written-off-bad-debts.
- Không sửa claim.
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:21-51-55] review | 1 trang B02 (VBHN 04), lượt 18: ngoại bảng 9
- Đạt: other-assets-and-documents-held.
- Cụm B02 xong: 88/89 trang reviewed; b02-other-liabilities giữ lại vì ⚠️ Conflict B.VII → V.22 còn mở.
- `--all` sạch.

## [2026-11-21:21-57-40] lint | Vế trái công thức B02–B04 ghi tên chỉ tiêu kèm mã
- 120 công thức trên 112 trang B02, B03, B04: thay "Dòng N", A.x/B.x, NB.x, số La Mã bằng tên chỉ tiêu theo biểu kèm mã trong ngoặc, ví dụ "Chứng khoán đầu tư sẵn sàng để bán (A.VIII.1)"; ngoại bảng ghi "(ngoại bảng N)".
- Thêm: vế phải "Dòng 5 − Dòng 6" (B03 VI) và "Tổng phụ" (B04 Σ01–08) đổi sang tên chỉ tiêu. Không đổi claim, không nâng last_updated.
- `--all`: 1247 trang, 0 vấn đề; `--graph`: không đổi link.

## [2026-11-21:22-03-30] review | 5 trang B03 (VBHN 04), lượt 1: lãi và dịch vụ
- Đạt: interest-and-similar-income, interest-and-similar-expenses, fee-and-commission-income, fee-and-commission-expenses.
- Đã sửa: net-interest-income (câu ALM không chú thích, nguồn khác khai thiếu; thêm chú thích tata_bank_alm d.1019 và khai vào sources).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:22-03-56] review | 5 trang B03 (VBHN 04), lượt 2: dòng II–V, dòng 5
- Đạt: net-gain-or-loss-from-services, net-gain-or-loss-from-foreign-exchange-trading, net-gain-or-loss-from-trading-securities, net-gain-or-loss-from-investment-securities, other-income.
- Không sửa claim.
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:22-04-28] review | 5 trang B03 (VBHN 04), lượt 3: dòng 6, VI–IX
- Đạt: other-expenses, net-gain-or-loss-from-other-activities, operating-profit-before-credit-loss-provisions, income-from-capital-contributions-and-share-purchases (sửa chú thích cột (6) d.1976–1979 → d.1969–1981).
- Đã sửa: operating-expenses (bỏ "TK 882 là tài khoản chi phí dự phòng", nguồn không nói; câu bảo hiểm tiền gửi thêm chú thích VI.32 d.4546).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:22-04-54] review | 5 trang B03 (VBHN 04), lượt 4: dòng X, XI, thuế 7, 8, XII
- Đạt: total-profit-before-tax, current-corporate-income-tax-expense, deferred-corporate-income-tax-expense, corporate-income-tax-expense.
- Đã sửa: credit-loss-provision-expense ("Như trên" theo "dòng liền trên VIII" sai: dòng liền trên là IX để trống, ô có nội dung gần nhất là VIII).
- Không trang nào bị giữ lại. `--all` sạch.

## [2026-11-21:22-05-22] review | 3 trang B03 (VBHN 04), lượt 5: dòng XIII–XV
- Đạt: non-controlling-interests-in-profit, basic-earnings-per-share.
- Đã sửa: profit-after-tax (bỏ suy luận "kết quả kết chuyển nằm ở B.VIII.5", chú thích (3)-2 không nêu TK 69; link sang B02 đổi drives → related).
- Cụm B03 xong: 24/24 trang reviewed. `--all` sạch.

## [2026-11-29:14-47-57] ingest | basel_srp50 thanh khoản trong ngày (50.47–50.92)
- Tạo 12 trang (bảy công cụ A–C, trang trục, nguồn và sử dụng, phạm vi báo cáo, kịch bản stress, ghép công cụ); merge intraday-liquidity, correspondent-banking (stub → draft), sửa kết luận trang so sánh TT50–Basel.
- Stub mới: large-value-payment-system-lvps. `--graph`: +13 trang, +76 link, -0 link; nhóm TT50 Điều 14 <-> Thanh khoản và nguồn vốn 21 -> 32.
- Còn lại: 50.6–50.46 (maturity mismatch, concentration, unencumbered assets, LCR theo đồng tiền, market tools). `--all` sạch.

## [2026-11-29:14-53-42] ingest | basel_srp50 công cụ giám sát thanh khoản (50.1–50.3, 50.6–50.46)
- Tạo 11 trang (trang trục, maturity mismatch, tập trung nguồn vốn, đồng tiền trọng yếu, unencumbered assets, LCR ngoại tệ, chỉ báo thị trường); merge LCR theo đồng tiền, unencumbered-assets, Sound Principles (stub → draft).
- `--graph`: +11 trang, +125 link, -0 link; điểm nối duy nhất: b05-liquidity-risk-note-… giữa Thanh khoản và nguồn vốn <-> Thuyết minh B05.
- Nguồn basel_srp50 đã nạp trọn. `--all` sạch.

## [2026-11-29:14-57-13] review | 5 trang (basel_srp50, basel_lcr, tt50)
- Đạt: correspondent-banking, basel-intraday-liquidity-monitoring-tools, sound-principles, lcr-is-met-in-one-currency.
- Đã sửa: bỏ sót "dịch vụ khác" của ngân hàng đại lý; thiếu điều kiện ở ba mẫu báo cáo; CFP gán nhầm vào Principle 6/d.23; câu swap line không nguồn.
- Giữ lại: tt50-requires-intraday-…-does-not-cover (title không phủ phần so với SRP50, ghi _inbox). `--all` sạch.

## [2026-11-29:14-59-00] review | 5 trang (basel_srp50), lượt 2
- Đạt: basel-liquidity-monitoring-metrics, concentration-of-funding-metric, intraday-liquidity, time-specific-obligations, available-intraday-liquidity-….
- Đã sửa: mất tính "có thể" ở định nghĩa rủi ro trong ngày; phạm vi "không phủ" là kịch bản LCR; "nguồn thanh khoản" bị viết thành "tài sản bảo đảm" (50.70); thiếu điều kiện của hai mẫu báo cáo; bổ sung chú thích.
- `--all` sạch.

## [2026-11-29:15-01-01] review | 5 trang (basel_srp50), lượt 3: nguồn và sử dụng, A(i), B(i), B(ii), C(i)
- Đạt cả 5. Đã sửa: "nguồn tự có và nguồn khác là cơ sở tính A(ii)" quá nguồn (50.70: chọn và thống nhất); câu đối chiếu A(i)–A(ii) không có ở 50.68, dẫn lại 50.87.
- Bổ sung chú thích cho quan hệ nguồn/sử dụng của B(ii), công thức throughput (ghi rõ cách tính theo bảng ví dụ). `--all` sạch.

## [2026-11-29:15-03-34] review | 5 trang (basel_srp50), lượt 4: phạm vi báo cáo, stress, ghép công cụ, maturity mismatch (2)
- Đạt cả 5. Đã sửa: quy tắc gộp số liệu viết quá chặt; thiếu điều kiện ở 50.54 và 50.59; "lệch múi giờ" → chênh lệch thời điểm; stress sót việc đối tác hoãn trả.
- Bỏ quan hệ nhân quả không có ở 50.12, ghi rõ liên hệ suy ra với kế hoạch dự phòng. `--all` sạch.

## [2026-11-29:15-04-55] review | 5 trang (basel_srp50), lượt 5: unencumbered, giới hạn tập trung, LCR ngoại tệ, chỉ báo thị trường, đồng tiền trọng yếu
- Đạt cả 5. Đã sửa: foreign-currency-lcr đảo nghĩa chú thích 11 (đồng tiền được phòng hộ); loại tài sản ở ngân hàng trung ương thiếu nội dung báo cáo (50.29); "forwards" dịch thành "kỳ hạn".
- `--all` sạch.

## [2026-11-29:15-07-14] review | 3 trang (basel_srp50), lượt 6: đối tác và công cụ tài trợ trọng yếu, tổng thanh toán
- Đạt cả 3, không sửa claim; bổ sung 2 chú thích.
- Trang mới của basel_srp50 đã review hết (trừ stub LVPS). `--all` sạch.

## [2026-11-29:15-07-39] review | 1 trang: đổi title trang so sánh TT50–Basel (người dùng duyệt)
- tt50-requires-intraday-liquidity-management-…-does-not-cover → tt50-sets-intraday-liquidity-duties-while-basel-srp50-sets-supervisory-measurement-tools; đạt, đặt reviewed.
- Sửa link ở index.md và 2 trang; bỏ mục _inbox đã xử lý. `--graph` báo 7 link "mất" là tên cũ. `--all` sạch.

## [2026-11-29:15-15-53] repo | commit và push lên origin/main
- Hai commit: nạp và review basel_srp50 (wiki, state, log); skill handoff cùng handoff 2026-11-29 và _open_items.md.

## [2026-12-03:23-13-41] lint | đăng ký lại nguồn sau khi người dùng dọn 01_sources
- Manifest: `basel_srp50` trỏ sang `alm/01. Liquidity & Funding Risk/` (.md trùng hash; PDF tạo lại 03/12/2026, hash mới); thêm source id `alm` kê 26 file; mục `basel` chỉ còn PDF ICAAP.
- `--verify-sources`: còn thiếu `basel/LCR/LCR.md` (hoãn theo người dùng), 6 file chưa kê ngoài `alm/`. `--all` sạch.

## [2026-12-06:21-19-18] ingest | basel_lcr LCR10 Treatment of liquidity transfer restrictions (10.7–10.8)
- Cập nhật `03_state/_sources_manifest.md` và `03_state/basel_lcr.md` sang `LCR-basel-framework-standard-LCR_normalized.md` (1.540 dòng) + PDF; tạo mới 0, cập nhật 1 trang (`liquidity-transfer-restrictions-exclude-trapped-surplus-hqla-from-the-consolidated-lcr`: siết chi tiết 10.7–10.8, cập nhật dải dòng 10.7/10.8/30.21/30.22, thêm link + `related` sang `hqla-operational-requirements`).
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +1 link, `DOI HANG: hqla-operational-requirements (189 -> 133)`.
- Còn lại: phạm vi lượt này chỉ gồm 10.7–10.8; 119 trang `basel_lcr` khác còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-06:21-26-42] ingest | basel_lcr LCR10 Currencies (10.9)
- Tạo mới 0, cập nhật 1 trang (`lcr-is-met-in-one-currency-while-liquidity-needs-are-monitored-by-significant-currency`: siết chi tiết 10.9 theo phương án B, dẫn chiếu LCR30.29, cập nhật dải dòng 10.9/30.27/31.13, nâng `last_updated: 2026-12-06`) và thêm backlink + `related` 2 chiều với `significant-currency` (không nâng `last_updated` của `significant-currency`).
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +3 link so với HEAD (+2 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại: toàn bộ các mục nội dung của `LCR10` (`10.1–10.9`) đều đã có trang; chỉ còn `10.1–10.6` giữ dải dòng bản `LCR.md` cũ và tiêu đề mở chương `d.20–29`.

## [2026-12-06:21-32-49] ingest | basel_lcr LCR20 (20.1–20.3 và FAQ1)
- Tạo mới 0, cập nhật 3 trang (`liquidity-coverage-ratio-lcr` đổi dải dòng 20.1 và LCR20, không nâng `last_updated`; `lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days` và `lcr-is-a-minimum-that-banks-supplement-with-longer-horizon-internal-liquidity-stress-tests` siết chi tiết 20.2–20.3/FAQ1, đổi dải dòng, nâng `last_updated: 2026-12-06`) cùng backlink + `related` 2 chiều với `climate-risk-transmission-channels-impact-bank-balance-sheets-and-ftp-pricing`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +5 link so với HEAD (+2 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại trong `LCR20`: `20.4–20.8` (cùng `20.6 FAQ1`) còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-07:21-44-28] ingest | basel_lcr LCR10 (10.1–10.9 và lời mở chương)
- Tạo mới 0; merge vào `lcr-applies-to-internationally-active-banks-on-a-consolidated-basis` (link SRP50 qua `basel-liquidity-monitoring-metrics`, thêm câu về đồng tiền báo cáo, nâng `last_updated: 2026-12-07`) cùng backlink `part_of` từ `lcr-is-met-in-one-currency-while-liquidity-needs-are-monitored-by-significant-currency`; đổi 22 chú thích LCR10 trên 10 trang sang dải dòng bản chuẩn hoá, không nâng `last_updated`. Bản kê: cập nhật byte/SHA dòng LCR.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+3 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- LCR10 phủ 76%, 0 mục chưa phủ; chunk kế tiếp `LCR30` (còn 1 mục) hoặc `LCR90`.

## [2026-12-07:21-45-57] ingest | basel_lcr LCR20 (20.1–20.3, đổi dải dòng)
- Tạo mới 0, claim mới 0; đổi 9 chú thích 20.1–20.3 sang dải dòng bản chuẩn hoá trên 4 trang (`bank-liquidity-rules-pair-a-stressed-30-day-hqla-buffer-with-ratio-limits-on-funding-structure`, `hqla-size-must-cover-stress-net-outflows-and-the-lcr-minimum`, `liquidity-stress-scenarios-use-10-years-of-history-and-run-off-rates-no-lower-than-the-circular`, `tt83-liquidity-stress-tests-run-idiosyncratic-system-wide-and-combined-scenarios`), không nâng `last_updated`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại trong `LCR20`: `20.4–20.8` (cùng `20.6 FAQ1`) còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-07:21-47-16] ingest | basel_lcr LCR20 (20.4)
- Tạo mới 0; merge `liquidity-coverage-ratio-lcr` (tham số mẫu số ở LCR30 và LCR40) và sửa claim suy luận ở `bank-liquidity-rules-pair-a-stressed-30-day-hqla-buffer-with-ratio-limits-on-funding-structure` (đánh dấu "suy từ 20.4"), cả hai nâng `last_updated: 2026-12-07`; đổi 9 chú thích 20.4 sang d.96–103 trên 6 trang.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại trong `LCR20`: `20.5–20.8` (cùng `20.6 FAQ1`) còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-07:21-50-19] ingest | basel_lcr LCR20 (20.5, đổi dải dòng)
- Tạo mới 0, claim mới 0; đổi 11 chú thích 20.5 từ d.72 sang d.105 trên 8 trang, không nâng `last_updated`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại trong `LCR20`: `20.6–20.8` (cùng `20.6 FAQ1`) còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-07:21-52-10] ingest | basel_lcr LCR20 (20.6, chú thích 2, FAQ1)
- Tạo mới 0; merge `supervisory-response-to-an-lcr-below-100-percent-is-proportionate-to-the-shortfall` (căn cứ mục tiêu và định nghĩa LCR, nhất quán với khung an toàn; nâng `last_updated: 2026-12-07`); đổi 17 chú thích 20.6 sang d.107–128 trên 7 trang.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- Còn lại trong `LCR20`: `20.7–20.8` còn giữ dải dòng bản `LCR.md` cũ.

## [2026-12-07:21-53-17] ingest | basel_lcr LCR20 (20.7–20.8, đổi dải dòng)
- Tạo mới 0, claim mới 0; đổi 9 chú thích 20.7–20.8 sang d.130 và d.132 trên 4 trang, thêm chú thích 20.8 còn thiếu ở `bank-liquidity-rules-pair-a-stressed-30-day-hqla-buffer-with-ratio-limits-on-funding-structure`; không nâng `last_updated`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- `LCR20` hết dải dòng bản `LCR.md` cũ (phủ 93%); chunk kế tiếp `LCR30` (còn 1 mục) hoặc `LCR90`.

## [2026-12-07:21-56-25] ingest | basel_lcr LCR30 (đổi dải dòng toàn chương)
- Tạo mới 0, claim mới 0; đổi 128 chú thích LCR30 sang dải dòng bản chuẩn hoá trên 27 trang, đánh lại số footnote theo bản mới (3→5, 7→9, 11→13, 12→14, 14–15→16–17, 16→18, 17→19); không nâng `last_updated`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- `LCR30` phủ 85%, 0 mục chưa phủ; chưa trang nào dẫn footnote `[^3]`, `[^7]`, `[^11]`, `[^12]` và 30.45 FAQ5–6. Chunk kế tiếp `LCR31` hoặc `LCR90`.

## [2026-12-07:22-06-05] ingest | basel_lcr LCR31 (đổi dải dòng toàn chương)
- Tạo mới 0, claim mới 0; đổi 104 chú thích LCR31 sang dải dòng bản chuẩn hoá trên 13 trang, đánh lại số footnote theo bản mới (cũ + 19, vd 5→24, 19→38); không nâng `last_updated`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- `LCR31` phủ 84%, 0 mục chưa phủ; chưa trang nào dẫn 31.32, 31.43 và footnote `[^30]`, `[^33]`–`[^37]`, `[^39]`–`[^41]`. Chunk kế tiếp `LCR40` hoặc `LCR90`.

## [2026-12-07:22-08-15] ingest | basel_lcr LCR30 (30.1, chú thích 3)
- Tạo mới 0; merge `high-quality-liquid-assets-hqla` (điều kiện thanh khoản khi căng thẳng và đủ chuẩn ngân hàng trung ương theo 30.1, chú thích 3, chú thích 30.1 cho vế phủ dòng ra ròng 30 ngày; nâng `last_updated: 2026-12-07`).
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- `LCR30` phủ 81% (số cũ 85% tính cả chú thích LCR31 dải dòng cũ rơi vào d.402–451); còn chưa dẫn: footnote `[^7]`, `[^11]`, `[^12]`, `[^15]`, 30.45 FAQ5–6.

## [2026-12-07:22-10-57] ingest | basel_lcr LCR30 (30.2–30.5, chú thích 4)
- Tạo mới 0; merge `hqla-eligibility-rests-on-four-fundamental-and-three-market-related-characteristics` (thanh khoản tuỳ kịch bản, khối lượng, thời gian; mất niềm tin và thanh khoản tư nhân biến mất; lý do đòi đủ chuẩn ngân hàng trung ương và ngoại lệ chú thích 4), nâng `last_updated: 2026-12-07`.
- Stub mới: 0. `--all` sạch (1.271 trang); `--graph`: +8 link so với HEAD (+0 lượt này), 0 thay đổi cấu trúc vượt ngưỡng.
- `LCR30` phủ 81%, 0 mục chưa phủ.

## [2026-12-07:22-13-25] ingest | basel_lcr LCR30 (30.6–30.10)
- Merge vào `hqla-eligibility-rests-on-four-fundamental-and-three-market-related-characteristics`: 30.6 câu mở + rủi ro ngoại hối thấp, 30.7 đồng thuận định giá, 30.10 hai lý do (đa dạng người tham gia d.186, market maker d.187).
- Không trang mới, không link mới; --graph +0 link lượt này, 0 thay đổi cấu trúc vượt ngưỡng.
- LCR30 81% phủ, 0 mục chưa phủ; chú thích 30.6–30.10 đã theo số dòng file mới từ trước.

## [2026-12-07:22-14-39] ingest | basel_lcr LCR30 (30.11–30.12)
- Merge 30.11 (giảm giá mạnh, bán để đáp ứng thanh khoản, hai thước đo gián tiếp) vào `hqla-eligibility-rests-on-four-fundamental-and-three-market-related-characteristics`; 30.12 đã đủ.
- Link mới `analogous` hai chiều với `default-risk-premium-widens-during-recessions-and-narrows-during-expansions` (flight to quality); --graph +2 link, 0 thay đổi cấu trúc vượt ngưỡng.
- LCR30 81% phủ, 0 mục chưa phủ.

## [2026-12-07:22-16-03] ingest | basel_lcr LCR30 (tách trang 30.10–30.12)
- Tạo `hqla-market-related-characteristics-are-an-active-market-low-volatility-and-flight-to-quality` (30.10–30.12 chuyển từ `hqla-eligibility-…`); trang cũ đổi danh sách 4 đặc tính cơ bản thành đoạn văn, đoạn dài nhất từ 274 xuống dưới 250 từ.
- Link `microscopic-versus-…` và `default-risk-premium-…` chuyển sang trang mới; --graph báo LINK MẤT hqla-eligibility → microscopic-versus (chủ ý, link nay ở trang mới).
- LCR30 82% phủ, 0 mục chưa phủ.

## [2026-12-07:22-17-18] ingest | basel_lcr LCR30 (30.13–30.15, FAQ1)
- Merge vào `hqla-operational-requirements`: dải LCR30.40–30.45 và chú thích 30.13 cho câu "không bán kịp", 30.14 lấp khoảng trống dòng tiền vào–ra, 30.15 FAQ1 (không quy định định lượng, ngân hàng tự chứng minh).
- Tách chú thích 30.15 d.199–205 thành 30.15 d.199 + FAQ1 d.203–205 ở 2 trang (`tt50-and-basel-…` chỉ đổi chú thích). --graph lượt này +0 link.
- LCR30 81% phủ (giảm 1 điểm vì d.200–202 là dòng trống/dấu trang không còn trong dải), 0 mục chưa phủ.

## [2026-12-07:22-18-14] ingest | basel_lcr LCR30 (30.16, chú thích 5, FAQ1–2)
- Merge vào `unencumbered-assets`: chú thích 5 tuân theo yêu cầu tập trung/đa dạng hoá của NHTW hoặc PSE; FAQ1–2 tính sau haircut, FAQ2 dẫn về thứ tự giả định; tách chú thích FAQ thành FAQ1 d.211–213 và FAQ2 d.215–217.
- `tt50-and-basel-…`: chỉ đổi chú thích sang 30.16 FAQ2. --graph lượt này +0 link.
- LCR30 81% phủ, 0 mục chưa phủ.

## [2026-12-07:22-20-12] ingest | basel_lcr LCR30 (30.17–30.20)
- Merge vào `hqla-operational-requirements` (yêu cầu 3, 4, 6: loại tài sản thiếu năng lực bán, thẩm quyền liên tục, tiền thu được 30 ngày, Nguyên tắc 9); `tt50-and-basel-…` thêm điểm khác thứ ba (30.18 "không mâu thuẫn" với TT50 2d "kể cả khi mâu thuẫn"), sửa dòng ghép cặp 2d.
- Link mới hai chiều `hqla-operational-requirements` ↔ `principles-for-sound-liquidity-…` (governed_by/governs); --graph lượt này +2 link.
- LCR30 81% phủ, 0 mục chưa phủ.

## [2026-12-07:22-21-43] ingest | basel_lcr LCR30 (30.21–30.28)
- Merge: `unencumbered-assets` (30.24 chú thích 6, vị thế bán khống → LCR40.79), `intraday-liquidity` (30.26 hệ thống thanh toán vận hành trơn tru), `principles-for-sound-liquidity-…` (Nguyên tắc 8). 30.21–30.23, 30.25, 30.27–30.28 đã đủ.
- Link mới hai chiều `intraday-liquidity` ↔ `principles-for-sound-liquidity-…` (governed_by/governs); --graph lượt này +2 link.
- LCR30 81% phủ, 0 mục chưa phủ; mục Operational requirements (30.13–30.28) xong.

## [2026-12-08:18-29-12] ingest | basel_lcr LCR30.29 (Diversification of the stock of HQLA)
Merge: high-quality-liquid-assets-hqla (lý do đa dạng hoá, hạn mức đồng tiền theo dòng tiền ra ròng; link concentration-risk, lcr-is-met-…-significant-currency), concentration-risk (thêm claim Basel về đa dạng hoá HQLA, source basel_lcr).
Không trang mới, không stub; --graph: +2 link, không thay đổi vượt ngưỡng. Chunk LCR30 vẫn phu, 0 mục chưa phủ.

## [2026-12-08:18-34-42] ingest | basel_lcr LCR30.35–30.37 (Definition of HQLA, trần Level 2)
Merge: level-2-assets-are-capped-at-40-percent-and-level-2b-at-15-percent-of-the-hqla-stock (thêm 30.36 câu 1, chú thích 7; sửa đoạn "công thức dựng lại" theo bản chuẩn hoá d.277–287). 30.37 đã phủ ở adjusted-hqla-amounts-…, không đổi.
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. Chunk LCR30 phu 82%, 0 mục chưa phủ.

## [2026-12-08:18-39-31] ingest | basel_lcr LCR30.40 (Level 1 assets)
Sửa claim: level-1-assets, the-sbv-may-apply-a-lower-liquidity-coefficient-to-hqla-or-exclude-level-2b-assets (thêm "rủi ro thị trường" vào căn cứ đặt haircut Level 1, d.291).
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. _inbox: chú thích LCR99 cũ trên 5 trang. Chunk LCR30 phu 82%.

## [2026-12-08:18-43-23] ingest | basel_lcr LCR30.41 (Level 1 assets)
Merge: level-1-assets (chú thích 11 phân loại theo CRE20; chú thích 12 trọng số 0% do tuỳ chọn quốc gia xếp theo nhóm 4–5).
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. level-1-assets 1.062 từ, vượt ngưỡng mềm §4. Chunk LCR30 phu 83%.

## [2026-12-08:18-46-19] ingest | basel_lcr LCR30.43 (Level 2A assets)
Merge: level-2a-assets (xếp hạng ngắn hạn tương đương; thang xếp hạng nội địa theo chú thích 18, áp cả Level 2B; sửa claim phép thử 10% của nhóm 2 khác nhóm 1).
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. Chunk LCR30 phu 83%.

## [2026-12-08:18-47-43] ingest | basel_lcr LCR30.44 (Level 2B assets)
Sửa claim: level-2b-assets (thêm "kiểm soát" rủi ro theo 30.44; đặt lại chú thích câu đầu: 30.44 cho quyền quốc gia, 30.45 cho haircut 25–50%, 30.33 cho trần 15%).
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. Chunk LCR30 phu 83%.

## [2026-12-08:18-50-44] ingest | basel_lcr LCR30.45 (Level 2B assets)
Tạo: tt50-level-2b-adds-foreign-public-sector-debt-and-requires-every-group-to-be-listed (tách phần TT50 khỏi level-2b-assets). Merge: level-2b-assets (FAQ5 chỉ số theo nước, FAQ6, vế tăng haircut 20/40 điểm, xếp hạng ngắn hạn và PD nội bộ); tt50-hqla-tiers-… chèn link.
--graph: +1 trang; circular-50-2026-tt-nhnn-prudential-limits-and-ratios vào top 25, subsidies ra. Chunk LCR30 phu 87%; 30.46 (RCLF) để lượt sau.

## [2026-12-08:18-53-33] ingest | basel_lcr LCR30.46 (RCLF)
Sửa claim: restricted-use-committed-liquidity-facility-rclf (đánh dấu diễn giải về động cơ tự bảo hiểm là suy luận, nguồn không nêu). Nội dung 30.46 đã phủ đủ, dải dòng khớp bản chuẩn hoá.
Không trang mới, không stub; --graph: không thay đổi vượt ngưỡng. Chunk LCR30 phu 87%.

## [2026-12-08:19-01-53] ingest | basel_lcr LCR31.1–31.3 (Introduction)
Merge: alternative-liquidity-approaches (thiếu cả L1 lẫn L2, Option 1 theo hợp đồng, tiêu chí 31.20); thêm chú thích 31.17, 31.4 ở the-hqla-stock-weights-….
Sửa bảng hỏng ở three-principles-… (lỗi định dạng). Không trang mới.

## [2026-12-08:19-03-45] ingest | basel_lcr LCR31.4–31.6 (General rules)
Merge: usage-of-alternative-liquidity-approaches-… (Option 1 có trả phí, ví dụ 65% so với trần 80%, cách đặt trần theo 31.6). Không trang mới.

## [2026-12-08:19-05-53] ingest | basel_lcr LCR31.7–31.11 (General rules)
Merge: usage-of-alternative-liquidity-approaches-… (theo dõi tuân thủ 31.7, rà soát định kỳ 31.9, giữ Level 1 tối thiểu 31.11, thêm chú thích 31.17). Không trang mới.

## [2026-12-08:19-07-59] ingest | basel_lcr LCR31.12 (Option 1)
Merge: option-1-… (bên ký hợp đồng; câu RCLF viết lại theo 30.46, phần cùng logic phí ghi là suy luận).
Sửa tên mục chú thích 31.12 ở option-1-… (5) và restricted-use-committed-liquidity-facility-rclf (1). Không trang mới.

## [2026-12-08:19-09-22] ingest | basel_lcr LCR31.13–31.14 (Option 2)
Merge: option-2-… (sửa công thức chú thích 25 thành trung bình + 3 độ lệch chuẩn, điều chỉnh kỳ 30 ngày; thêm điều kiện đồng tiền 31.13). Không trang mới.

## [2026-12-08:19-10-48] ingest | basel_lcr LCR31.15–31.16 (Option 2)
Merge: option-2-… (cơ quan giám sát chỉ cho ngân hàng kiểm soát được rủi ro ngoại hối dùng Option 2; ngân hàng tự đánh giá khả năng chuyển đổi từng đồng tiền). Không trang mới.

## [2026-12-08:19-31-56] ingest | basel_lcr LCR31.17–31.19 (Option 3)
Merge: option-3-… (chú thích 27 sửa thành "tìm cách tránh"; giải trình mức haircut; lý do rủi ro giá 31.18; độ sâu thị trường và chú thích 31.19). Không trang mới.

## [2026-12-08:19-34-24] ingest | basel_lcr LCR31.20 (Principles)
Merge: three-principles-… (tiêu chí 1a–1c đầy đủ, thêm ngân hàng vào nhu cầu cạnh tranh, ví dụ ràng buộc; chi tiết nghĩa vụ 3a–3c); tách câu tiêu chí Nguyên tắc 1. Không trang mới.

## [2026-12-08:19-36-02] ingest | basel_lcr LCR31.21–31.23 (Principles)
Merge: three-principles-… (31.23 thêm mục đích peer review, tùy số liệu sẵn có); tách câu Nguyên tắc 3 thành 4 câu, chú thích theo dòng d.563–566. Không trang mới.

## [2026-12-08:19-48-40] ingest | basel_lcr LCR31.24–31.26 (Guidance Principle 1)
Merge: hqla-insufficiency-… (bảng 4 nhóm số liệu 31.26 bổ sung đủ chi tiết; nhóm người nắm giữ khác ghi không bắt buộc). Không trang mới.
Trang ở khoảng 960 từ; lượt sau cân nhắc tách bảng ràng buộc 31.33–31.37.

## [2026-12-08:19-52-17] ingest | basel_lcr LCR31.27–31.28 (Guidance Principle 1)
Tạo: hqla-insufficiency-must-stem-from-non-temporary-fiscal-capital-market-or-monetary-constraints (chuyển nguyên phần 31.33–31.37). Merge: hqla-insufficiency-… (ước tính hợp lý 31.27; phương pháp, biểu mẫu, chứng minh phù hợp 31.28).
--graph: +1 trang, +3 link, 0 link mất. --size phát hiện 3 trang vượt mức sau các lượt hôm nay, chờ duyệt cách sửa.

## [2026-12-08:19-56-16] ingest | basel_lcr LCR31 sửa cỡ trang
Tạo: jurisdictions-adopting-option-2-must-designate-currencies-and-control-fx-mismatch-by-bank (chuyển nguyên đoạn 31.44 từ option-2-…).
Tách 2 đoạn ở usage-of-…; dòng người nắm giữ khác ở hqla-insufficiency-… chuyển thành văn xuôi. --size: 0 trang vượt trong các trang sửa hôm nay.

## [2026-12-08:19-58-01] ingest | basel_lcr LCR31.29–31.32 (Guidance Principle 1)
Tạo: hqla-insufficiency-evidence-covers-supply-market-bank-demand-and-other-holders (chuyển nguyên phần số liệu 31.26). Merge: hqla-insufficiency-… (nội dung bình luận 31.29, cung trung hạn 31.30, repo trong ngày 31.31, yếu tố khác 31.32).
--graph: +1 trang, +8 link so với HEAD, 0 link mất.

## [2026-12-08:20-01-59] ingest | basel_lcr LCR31.33–31.37 (Guidance Principle 1, ràng buộc)
Merge: hqla-insufficiency-must-stem-from-… (biện pháp xử lý 31.33; bảng tài khóa, thị trường vốn, currency board đủ chi tiết; chú thích 30; mục đích tỷ lệ 31.35; sửa dòng chú thích 31.34 d.628→d.630). Không trang mới.

## [2026-12-08:20-18-50] ingest | basel_lcr LCR31.38–31.40 (Guidance Principle 2)
Merge: three-principles-… (khớp LCR31.1–31.19; chứng minh mức dùng tối đa, link usage-of-…), option-1-… (bằng chứng tài chính khác, khủng hoảng ngắn hạn, CRE20). Không trang mới.

## [2026-12-08:20-20-17] ingest | basel_lcr LCR31.41–31.43 (Guidance Principle 2)
Merge: option-1-… (31.41 tách đoạn, giải trình giới hạn, link usage-of-…; 31.42 mục đích, hủy trước hạn, bên công bố, cơ sở dự báo), jurisdictions-adopting-option-2-… (31.43 mới).
Chú thích 33–36 không viết: chỉ dẫn ngược về 31.12 đã có trên trang.

## [2026-12-08:20-22-41] ingest | basel_lcr LCR31.44 (Guidance Principle 2, Option 2)
Merge: jurisdictions-adopting-option-2-… (viết lại thành 5 phần có chú thích riêng; thêm chú thích 37, 39, ngưỡng 25%, đánh giá cả hệ thống, link haircut).
Chú thích 40 không viết: lặp định nghĩa đồng tiền chính ở chú thích 24.

## [2026-12-08:20-31-00] ingest | basel_lcr LCR31.45–31.47 (Guidance Principle 2, Option 3)
Tạo: jurisdictions-adopting-option-3-must-show-level-2a-matches-level-1-and-tighten-standards (chuyển phần 31.45–31.47 từ option-3-…). Merge: lý do rủi ro tập trung, tiêu chuẩn cao hơn, minh họa đa dạng hóa, mục đích theo dõi.
--graph: +1 trang, +15 link so với HEAD, 0 link mất. Chú thích 41 không viết: lặp 31.17.

## [2026-12-08:20-32-08] ingest | basel_lcr LCR31.48–31.50 (Guidance Principle 3)
Merge: jurisdictions-using-alternative-liquidity-approaches-… (peer review khi cần; hệ thống theo dõi 31.49; yêu cầu khác theo phương án, chi tiết phần 1, 2, 4 của 31.50). Không trang mới.
Trang sát 1.000 từ; lượt 31.51+ cần tách trước.

## [2026-12-08:20-35-40] ingest | basel_lcr LCR31.51–31.55 (Guidance Principle 3)
Tạo: alternative-liquidity-approach-supervision-requires-bank-requirements-data-collection-and-enforcement-powers (chuyển 31.49–31.54 từ trang mẹ; bổ sung yêu cầu báo cáo 31.51, mục đích thanh tra Option 2 31.52, công cụ và quyền 31.53 là ví dụ). Merge: jurisdictions-using-… (câu tóm tắt + has_part; 31.55 website, minh bạch, cách giám sát).
Graph: 2 link mất có chủ ý (trang mẹ -> Option 2, Option 3, chuyển sang trang mới). Còn LCR31.56–31.61.

## [2026-12-08:20-36-53] ingest | basel_lcr LCR31.56 (nội dung công bố)
Merge: jurisdictions-using-… (bảng công bố: dòng tự đánh giá thêm loại yếu tố và khớp tự đánh giá định kỳ; dòng Option 1 thêm chứng khoán bảo đảm, điều khoản khác; link related sang hqla-insufficiency-evidence-…). Không trang mới.
Còn LCR31.57–31.61.

## [2026-12-08:20-38-11] ingest | basel_lcr LCR31.57–31.61 (công bố, tự đánh giá)
Merge: jurisdictions-using-… (31.57 ví dụ cập nhật; 31.59 quy trình đáng tin cậy, công bố truy cập được; 31.61 ngưỡng thay đổi căn bản, sớm nhất có thể, lý do Ủy ban yêu cầu trước hạn; tách đoạn 31.60–31.61). Không trang mới.
Hết chương LCR31; còn LCR90, LCR99.

## [2026-12-08:20-42-21] ingest | basel_lcr LCR40.1 (định nghĩa tổng dòng tiền ra ròng)
Sửa chú thích 40.1 trên 8 trang (d.709 cũ → d.784, d.784–786, d.784–788). Merge fn42 "khi áp dụng được" vào total-expected-cash-inflows, total-expected-cash-outflows; lcr-cash-outflows-…: bỏ vế "bốn khối" dẫn sai 40.1.
Còn: dò lại toàn bộ chú thích LCR40 theo số dòng cũ (chờ duyệt danh sách).

## [2026-12-08:20-45-09] ingest | basel_lcr LCR40 sửa số dòng chú thích theo bản chuẩn hoá
Script tra số đoạn: 347 chú thích trên 64 trang (đoạn, FAQ, footnote); sửa tay 9 (40.42 fn52–54, 40.46 fn55–56, dòng phiên bản d.776–778, unsecured-wholesale-funding bỏ câu "tỷ lệ lấy từ đề mục" → dẫn 40.22–40.42).
Coverage sau sửa: LCR31 85%, LCR40 A 96%, B 84%. Không đổi claim ngoài câu unsecured-wholesale-funding.

## [2026-12-08:20-46-55] ingest | basel_lcr LCR40.2–40.4
40.2–40.4 đã phủ đủ trên 5 trang, số dòng đúng. Merge: tt50-and-basel-share-the-lcr-formula-… (tách quy tắc nhiều nhóm dòng ra: TT50 hệ số cao nhất, Basel trần theo dòng ra hợp đồng; câu suy luận). Không trang mới.

## [2026-12-08:20-49-46] ingest | basel_lcr LCR40.5 (tiền gửi bán lẻ, FAQ1–2)
Merge: lcr-retail-deposits-split-… (FAQ1 thêm phần đã rút của hạn mức; FAQ2 thêm hai dải đoạn, điều kiện dòng ra nhỏ nhất, vế "nếu chọn"; tách đoạn 258 từ thành hai). Không trang mới.

## [2026-12-08:20-51-54] ingest | basel_lcr LCR40.6–40.7 (tiền gửi ổn định, fn43)
40.6–40.7 đã phủ đủ. Merge: stable-retail-deposits-… (fn43: điều kiện nhận ít nhất 100, bảo hiểm theo tỷ lệ từ đồng đầu tiên thì toàn bộ kém ổn định; bỏ ghi chú "LCR.md bị cắt"). Không trang mới.

## [2026-12-08:20-53-59] ingest | basel_lcr LCR40.8–40.11 (bảo hiểm tiền gửi hiệu quả, tỷ lệ 3%)
Merge: stable-retail-deposits-… (40.11 "có thể chọn", tiền gửi vẫn thỏa tiêu chí ổn định). Sửa chú thích script gán sai: 40.11 fn45 d.855, fn46 d.857 (nhãn 44–46); 40.64 fn61 d.1193 trên committed-facility-drawdown-rates-….

## [2026-12-08:20-56-28] ingest | basel_lcr LCR40.12–40.15 (tiền gửi kém ổn định, ngoại tệ)
Merge: lcr-retail-deposits-split-… (40.13 tùy nước xác định; 40.14 ví dụ và nhóm do giám sát lập; câu TT50 5%/10%), foreign-currency-deposits (40.15, thêm basel_lcr). Link analogous Basel↔TT50 tiền gửi bán lẻ, related sang foreign-currency-deposits.
Graph: +6 link, 0 link mất.

## [2026-12-08:20-59-18] ingest | basel_lcr LCR40.16–40.18 (tiền gửi có kỳ hạn bán lẻ)
Merge: retail-term-deposits-beyond-30-days-… (nhãn fn47; 40.17 tỷ lệ 40.6–40.15; 40.18 không giới hạn, cả thời bình thường, toàn bộ hoặc một phần; "quốc gia, khu vực"; câu so sánh TT50 khoản 4a + suy luận; tách đoạn). Link analogous Basel↔TT50 term-funding-….
Graph: +9 link, 0 mất; điểm nối duy nhất circular-50-2026-… giữa nhóm TT50 và nhóm LCR dòng ra.

## [2026-12-08:21-04-26] lint | đổi cách dịch "jurisdiction" thành "quốc gia, khu vực"
154 chỗ trên 46 trang (nguồn ghi jurisdiction); giữ 16 chỗ nguồn ghi country/national hoặc chữ TT50; tách 2 đoạn vượt 250 từ (three-principles-…, operational-deposits).
Còn: 8 chỗ home/host supervisor SRP50 chờ chốt cách dịch; bank-liquidity-rules-… lên 1.024 từ, cần tách.

## [2026-12-08:21-06-15] lint | home/host supervisor SRP50 và tách trang bank-liquidity-rules-…
8 chỗ home/host supervisor → "cơ quan quản lý, giám sát ngân hàng tại nước nhà/sở tại" (3 trang SRP50). Tạo regulatory-funding-ratios-measure-only-a-slice-… (chuyển 2 đoạn CDR và mối nối tài sản bảo đảm; trang mẹ 749 từ, has_part).
Graph: 7 link mất có chủ ý (trang mẹ → các trang CDR/tài sản bảo đảm, chuyển sang trang mới).

## [2026-12-08:21-20-00] ingest | basel_lcr LCR40.19–40.21
Merge: unsecured-wholesale-funding (chú thích 48 về uy tín khi không thực hiện quyền chọn, chú thích 49 về quyền chọn nhúng, tách đoạn, so sánh TT50); backlink analogous từ 2 trang TT50 (vốn bán buôn không bảo đảm, vốn kỳ hạn trên 30 ngày).
--graph: +23/−7 link so HEAD (7 link mất là lượt tách trang bank-liquidity-rules trước, có chủ ý); nhóm TT50 dòng ra <-> LCR dòng ra: độ mạnh 8 → 16. Còn LCR40 từ 40.22 (d.893+).

## [2026-12-08:21-23-05] ingest | basel_lcr LCR40.22–40.25
Merge: small-business-funding-below-eur-1-million-… (chú thích 50 ví dụ vốn gộp, "hợp nhất khi áp dụng được" ở 40.24, FAQ1 viết rõ ba điều kiện thành đoạn riêng, so ngưỡng TT50 30 tỷ đồng); backlink analogous từ sme-deposits-up-to-30-billion-dong-…-in-tt50.
--graph: +25/−7 link so HEAD (7 link mất có chủ ý từ lượt tách bank-liquidity-rules). Còn LCR40 từ 40.26 (d.917+).

## [2026-12-08:21-53-12] ingest | basel_lcr LCR40.26–40.30
Tạo: operational-deposit-excess-balances-are-treated-as-non-operational-deposits (40.29–40.30, so TT50). Merge: operational-deposits (mục đích phê duyệt, rủi ro tập trung, FAQ1 CCP, ví dụ chi phí chuyển đổi, lãi suất thấp kéo dài, nhãn chú thích 51); backlink analogous từ 2 trang TT50 tiền gửi hoạt động.
--graph: +1 trang, +33/−7 link so HEAD (7 link mất có chủ ý từ lượt tách bank-liquidity-rules). Còn LCR40 từ 40.31 (d.942+).

## [2026-12-08:21-56-45] ingest | basel_lcr LCR40.31–40.36
Merge: prime-brokerage (stub → draft, đủ danh sách dịch vụ chú thích 51, câu 40.32); operational-deposits-placed-at-other-institutions-… (lý do 40.31); correspondent-banking đổi nhãn chú thích 51. 40.33–40.36 đã phủ sẵn.
--graph: +34/−7 link so HEAD (7 link mất có chủ ý từ lượt tách bank-liquidity-rules). Còn LCR40 từ 40.37 (d.964+).

## [2026-12-08:22-00-38] ingest | basel_lcr LCR40.37–40.41
Merge: deposits-within-cooperative-bank-networks-… (câu cuối 40.39 viết theo cách đọc người dùng chốt: 100% cho mục đích ngoài 40.37 và ngoài 40.33–40.35; chú thích 40.37 d.966–969); non-financial-corporate-and-sovereign-… (so TT50 khoản 2.4: chỉ 40%, không có 20%); backlink analogous từ trang TT50 nhóm 40%.
--graph: +36/−7 link so HEAD (7 link mất có chủ ý từ lượt tách bank-liquidity-rules). Còn LCR40 từ 40.42 (d.983+).

## [2026-12-08:22-08-18] ingest | basel_lcr LCR40.40–40.41 (bổ sung)
Merge: non-financial-corporate-and-sovereign-… (đối chiếu chú thích 43 bán lẻ + suy luận: bảo hiểm một phần giữ 40% cả khoản); backlink related từ deposit-insurance, public-sector-entity-pse, multilateral-development-bank-mdb; stable-retail-… đổi nhãn chú thích 43.
--graph: +39/−7 link so HEAD (7 link mất có chủ ý); non-financial-corporate-and-sovereign-… vào hạng 148. Còn LCR40 từ 40.42 (d.983+).

## [2026-12-09:19-19-10] ingest | basel_lcr LCR40.42–40.44
Merge: funding-from-financial-institutions-and-other-legal-entities-runs-off-at-100-percent (40.44 đầy đủ, ghi dẫn chiếu LCR40.87 theo nguồn kèm câu nêu 40.88), prime-brokerage (thêm 40.44); backlink từ maturing-securities-outside-the-hqla-stock-…
Không trang mới, không stub; --graph: +3 link, không thay đổi vượt ngưỡng.
Cụm A còn lại: LCR40.45 trở đi (secured funding run-off).

## [2026-12-09:19-21-37] ingest | basel_lcr LCR40.45–40.48
Merge: secured-funding-run-off-rates-… (sửa chú thích bảng d.917→d.1034–1041, thêm liên hệ LCR30.16), the-lcr-scenario-assumes-only-…-rolls-over (đủ FAQ2, bỏ ghi chú bản cũ bị cắt); chú thích 55/56 ghi rõ ở customer-short-positions-…; backlink từ unencumbered-assets
Không trang mới, không stub; --graph: +5 link, không thay đổi vượt ngưỡng.
Cụm A còn lại: LCR40.49 trở đi (Cash outflows – Additional requirements).

## [2026-12-09:19-28-27] ingest | basel_lcr LCR40.49–40.51
Merge: downgrade-triggers-require-liquidity-… (thêm vế Level 1 tách biệt ở CCP theo 40.52 từ 40.51 FAQ1); net-derivative-cash-outflows-… ghi rõ chú thích 57
Không trang mới, không stub, không link mới; ⚠️ Conflict 40.55/40.56 giữ nguyên chờ người xử lý.
Cụm A còn lại: LCR40.52 trở đi.

## [2026-12-09:19-35-54] ingest | basel_lcr LCR40.52–40.55
Merge: non-level-1-collateral-posted-for-derivatives-… (câu cấm bù trừ khác của 40.52, phạm vi theo FAQ6, CRE20), excess-uncalled-and-substitutable-collateral-… (FAQ phạm vi trùng ở 40.53/40.54/40.55, vế Level 1 ở CCP)
Không trang mới, không stub; +1 link (→ secured-funding, contrasts); --graph không thay đổi vượt ngưỡng.
Cụm A còn lại: LCR40.56 trở đi.

## [2026-12-09:19-41-44] ingest | basel_lcr LCR40.56–40.58
Merge: maturing-own-issued-abs-and-covered-bonds-… (dòng vào phần dư theo 40.93, chú thích 58), structured-financing-facilities-require-look-through-… (chú thích bảng 2 d.1148→d.1151–1154, câu 2 chú thích 59, CRE40.21); backlink từ total-expected-cash-inflows
Không trang mới, không stub; +2 link; --graph không thay đổi vượt ngưỡng.
Cụm A còn lại: LCR40.59 trở đi (committed facilities).

## [2026-12-09:19-48-42] ingest | basel_lcr LCR40.59–40.61
Sửa chú thích: committed-credit-and-liquidity-facilities (40.59 d.1161 + 40.64 chú thích 60 d.1191, thay d.1072, d.1161–1193); undrawn-facilities-are-netted-… ghi rõ đoạn 40.4
Không trang mới, không stub, không link mới; coverage cụm A 94%→92% do bỏ dải rộng, sẽ phủ lại ở 40.62–40.64.
Cụm A còn lại: LCR40.62 trở đi.

## [2026-12-09:19-50-58] ingest | basel_lcr LCR40.62–40.64
Merge: committed-facility-drawdown-rates-rise-… (chú thích bảng d.1181→d.1181–1189, chú thích 61 dẫn cả 40.57 và 40.58, FAQ1 theo 40.64 khoản 7); backlink từ maturing-own-issued-abs-and-covered-bonds-…
Không trang mới, không stub; +2 link; coverage cụm A về lại 94%; --graph không thay đổi vượt ngưỡng.
Cụm A còn lại: LCR40.65 trở đi.

## [2026-12-09:19-56-36] ingest | basel_lcr LCR40.65–40.67
Đối chiếu: contractual-lending-obligations-count-as-outflows-… (40.65–40.66) và other-contingent-funding-obligations (40.67) đã đủ, chú thích đúng dòng; không sửa trang
Không trang mới, không stub, không link mới.
Cụm A còn lại: LCR40.68 trở đi (nghĩa vụ tiềm tàng, d.1201–1273).

## [2026-12-09:19-57-32] ingest | basel_lcr LCR40.68–40.74
Sửa chú thích danh sách theo khoản: other-contingent-funding-obligations (40.73 d.1220–1229), non-contractual-contingent-obligations-… (khoản 3 d.1224–1227), trade-finance-contingent-obligations-… (40.71 d.1213–1216, 40.73 khoản 2 d.1223), customer-shorts-covered-by-other-customers-… (khoản 5 d.1229)
Không trang mới, không stub, không link mới; không đổi claim.
Cụm A (d.772–1274) đã đối chiếu xong với bản chuẩn hoá; kế tiếp cụm B (LCR40.75 trở đi).

## [2026-12-10:18-48-01] ingest | basel_lcr LCR40.75–40.77
- Không trang mới; sửa 1 claim ở only-contractual-inflows-… (40.75 FAQ1: thêm điều kiện kỳ hạn trên 30 ngày, dòng ra tiềm tàng); +1 mục _inbox (câu thiếu chú thích).
- Cụm B d.1275–1427 phủ 84%, 0 mục chưa phủ; tiếp theo LCR40.78.

## [2026-12-10:18-50-37] ingest | basel_lcr LCR40.78
- Không trang mới; sửa 1 claim ở margin-loans-against-non-hqla-collateral-… (mức 50% dòng ra dẫn sang 40.73 khoản 5 d.1229 và FAQ1 d.1231–1233 thay vì 40.78); +1 mục _inbox.
- Cụm B d.1275–1427 phủ 84%, 0 mục chưa phủ; tiếp theo LCR40.79.

## [2026-12-10:18-53-12] ingest | basel_lcr LCR40.79
- Không trang mới; merge 1 claim (40.79 FAQ2, vị thế khách hàng) vào collateral-re-used-to-cover-short-positions-…; sửa chú thích bảng (d.1302–1309, 40.48 d.1034–1041, d.1038, d.1308) ở secured-lending-inflow-rates-… và lcr-cash-inflows-…; xoá 1 mục _inbox đã xử lý.
- Cụm B d.1275–1427 phủ 91%, 0 mục chưa phủ; tiếp theo LCR40.80.

## [2026-12-10:18-55-10] ingest | basel_lcr LCR40.80–40.81
- Đã đối chiếu 40.80, 40.81, chú thích 62, FAQ1 với firm-short-positions-…, banks-must-be-able-to-return-collateral-…, principles-for-sound-liquidity-…: khớp nguồn, không thay đổi trang.
- Cụm B d.1275–1427 phủ 91%, 0 mục chưa phủ; tiếp theo LCR40.82 (Committed facilities).

## [2026-12-10:18-58-37] ingest | basel_lcr LCR40.82
- Không trang mới, không đổi claim; sửa chú thích: facilities-held-at-other-institutions-… (+40.64 khoản 4 d.1186), lcr-cash-inflows-… (40.82 d.1336, 40.89 d.1376, 40.64 khoản 4 d.1186), lcr-net-outflows-… (40.64 khoản 4 d.1186).
- Cụm B d.1275–1427 phủ 91%, 0 mục chưa phủ; tiếp theo LCR40.83.
- Bổ sung sau duyệt: lcr-net-outflows-… đoạn d.16, 40.64 d.1181 → 40.64 khoản 1–7, d.1181–1189.

## [2026-12-10:19-04-30] ingest | basel_lcr LCR40.83–40.85
- Không trang mới; merge 1 claim (40.84, chỉ tính khoản vay trả đủ, ngày muộn nhất) vào other-inflows-assume-continued-lending-…; +2 link hai chiều với only-contractual-inflows-… (governed_by/governs).
- Cụm B d.1275–1427 phủ 91%, 0 mục chưa phủ; tiếp theo LCR40.86 (sửa chú thích d.1252 cũ ở other-inflows-…).

## [2026-12-10:19-05-42] ingest | basel_lcr LCR40.86–40.90
- Không trang mới, không đổi claim; sửa 3 chú thích d.1252 cũ → 40.86–40.87, d.1348, d.1363–1366 ở other-inflows-… (2) và lcr-net-outflows-… (1).
- Mục other inflows by counterparty (d.1338–1378) đã đối chiếu xong; tiếp theo LCR40.91–40.93.

## [2026-12-10:19-07-31] ingest | basel_lcr LCR40.91–40.93
- Đã đối chiếu 40.91–40.93 và FAQ1–FAQ4 với total-expected-cash-inflows, forward-repos-…, securities-lent-…, other-contractual-cash-outflows-…: khớp nguồn, không thay đổi trang.
- Cụm B (d.1275–1427) đối chiếu xong với bản chuẩn hoá; tiếp theo LCR90, rồi LCR99 (sửa trước 5 trang dẫn 99.1 theo dải cũ).

## [2026-12-10:19-11-33] ingest | basel_lcr LCR90
- Không trang mới; liquidity-coverage-ratio-lcr: sửa chú thích 90.1 d.1438, 90.2 d.1440; vietnam-lcr-minimum-for-vnd-…: merge 90.1–90.2 (thay câu "không có thang tăng dần"), +basel_lcr vào sources.
- Chunk LCR90 (d.1428–1443) chuyển phu; tiếp theo LCR99 (sửa trước 5 trang dẫn 99.1 theo dải cũ).

## [2026-12-10:19-14-28] ingest | basel_lcr LCR99
- Không trang mới; sửa 7 chú thích 99.1 theo bản chuẩn hoá (high-quality-liquid-assets-hqla, the-hqla-stock-weights-…, lcr-cash-outflows-…, lcr-cash-inflows-…, liquidity-coverage-ratio-lcr); gỡ ⚠️ Conflict BBB− ở the-hqla-stock-weights-… (người dùng duyệt: d.1466 ghi "A+ and BBB-", khớp 30.45).
- basel_lcr: 8 chunk phu, 1 mien, đối chiếu xong toàn bộ với bản chuẩn hoá; xoá mục _inbox 2026-12-08 về chú thích cũ LCR99.

## [2026-12-10:19-30-39] lint | 1280 trang
- Mục: K4, C58, O0, S33, L0, R5, G3, I27; báo nguồn: 2 file lệch byte, 5 file thiếu (4 file thay bằng bản _normalized khác nội dung), 35 file chưa kê.
- Đã sửa: R1–R5 (0 cặp lệch), I1, I4, I6, I19, I27 (xoá), I22 (repurchase-agreement sources), I17 (+1 câu Basel 40.52, +1 link); G1 chưa sửa vì không phải đổi tên thuần.
- Báo cáo: Claude outputs/lint-2026-12-10-1280.md

## [2026-12-10:19-32-17] lint | G1 đăng ký lại nguồn alm
- Đính chính mục lint trước: G1 làm một phần; bản kê alm thay 3 dòng LQ10, LQ20, ssm-list2019 bằng bản _normalized mới (đo bytes, dòng, sha256), tổng alm 934 KB / 6.724 dòng.
- Chưa làm: SRP50 (basel_srp50) bản mới lệch số dòng so với 161 chú thích trên 29 trang, cần nạp lại như basel_lcr; --verify-sources còn 4 lệch/thiếu, 32 chưa kê.

## [2026-12-10:19-43-21] research | tt50 vs basel lcr run-off — map
- Map: 50 node, 4 sub (S1 tiền gửi và vốn bán buôn 14, S2 phái sinh và TSBĐ 12, S3 hạn mức và nghĩa vụ tiềm ẩn 10, S4 dòng vào 13), 10 node rìa
- Từ các mục I lint 2026-12-10: I5 đã có trên wiki; I7 chờ basel_srp50 ổn định dòng
- Báo cáo: Claude outputs/research-map-tt50-vs-basel-lcr-run-off.md

## [2026-12-10:20-04-16] research | tt50 vs basel lcr run-off — S1
- Deep: S1, đọc 14, enrich 6 trang TT50
- 14 C, 4 L, 1 N (tt50-copies-basel-deposit-and-wholesale-run-off-rates-…); inbox: xoá I5, thu hẹp I10; chặn: không
- Báo cáo: Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S1.md

## [2026-12-10:20-38-38] research | tt50 vs basel lcr run-off — S2
- Deep: S2, đọc 12, enrich 6 trang TT50
- 13 C, 6 L, 1 N (tt50-copies-basel-derivative-and-collateral-outflows-…); chặn: không
- Báo cáo: Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S2.md

## [2026-12-10:20-45-46] research | tt50 vs basel lcr run-off — S3
- Deep: S3, đọc 10, enrich 3 trang TT50
- 7 C, 5 L, 1 N (tt50-copies-basel-facility-and-lending-rules-…); inbox: bỏ việc (3) mục B2; chặn: không
- Báo cáo: Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S3.md

## [2026-12-10:21-21-56] research | tt50 vs basel lcr run-off — S4
- Deep: S4, đọc 13, enrich 6 trang TT50; map xong cả 4 sub
- 6 C, 7 L, 1 N (tt50-copies-basel-inflow-rates-…); inbox: bỏ việc (1) mục phần C; chặn: không
- Báo cáo: Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S4.md

## [2026-12-10:21-37-18] ingest | stub LCR: haircut, run-off-rate, deposit-insurance (lint S1, S3, S8)
- 3 stub → draft: haircut (fixed_income_during Ch.14, bindseil Ch.9, basel_lcr 30.40–30.45, 40.48), run-off-rate (basel_lcr 40.1–40.3, 40.6, 40.13, 40.48; tt50 Đ21 K2a), deposit-insurance (cargill 9.4.1, basel_lcr 40.7–40.11)
- cargill 9.4.1 Deposit Insurance chuyển sang phủ; --graph: +14 link, 0 mất; secured-funding-run-off-… vào top 125
- Còn lại: S2, S4–S7, S9, S10 chưa làm theo yêu cầu người dùng; S5 chờ basel_srp50

## [2026-12-10:21-50-12] ingest | bcbs144 Principle 1 (d.43–106)
- Đăng ký source id bcbs144 (nguồn dài, 679 dòng) + 03_state/bcbs144.md; tạo banks-own-liquidity-risk-…-cushion-…, liquidity-supervision-compensates-…; merge principles-for-sound-…, liquidity-risk-controls-and-hqla-size-are-insulated-…
- --graph: +2 trang, +27 link, 0 mất; --coverage: chunk Principle 1 phủ 97%
- Còn lại: Introduction (d.1–42) và Principle 2–17 chưa ingest

## [2026-12-10:21-58-23] ingest | bcbs144 Principle 2–4 (d.107–152)
- Tạo liquidity-risk-tolerance, senior-management-builds-…-liquidity-risk-strategy-…, independent-liquidity-control-functions-…, the-board-is-alerted-…-six-…-warning-signs, liquidity-costs-benefits-and-risks-are-charged-…; merge liquidity-risk-is-monitored-at-entity-…, principles-for-sound-…
- --coverage: chunk Principle 2–4 phủ 96%; --graph: +5 trang, +61 link, 0 mất; TT83 thanh khoản ↔ Thanh khoản và nguồn vốn 19→25
- Còn lại: Introduction (d.1–42), Principle 5–17

## [2026-12-10:22-22-49] ingest | bcbs144 Principle 5–8 (d.153–398)
- Tạo 13 trang (nhận diện, đo lường, stickiness, cầu tiềm tàng ngoại bảng, SPV, ngoại tệ, hạn mức, early warning indicators, MIS, nội tập đoàn, chiến lược huy động, tiếp cận thị trường, Principle 8); merge correspondent-banking, downgrade-triggers-…, liquidity-risk-is-monitored-…
- --graph: +13 trang, +135 link, 0 mất; principles-for-sound-… hạng 116→30; asset-backed-securitization-… là điểm nối duy nhất Thanh khoản ↔ ABS/RMBS
- Còn lại: Introduction, Principle 9–17; chunk Principle 8–9 còn Principle 9

## [2026-12-10:22-30-09] ingest | bcbs144 Principle 9–12 (d.399–548)
- Tạo 7 trang (3 stress test, 3 CFP, cushion Principle 12); merge collateral-position-management, contingency-funding-plan, principles-for-sound-… (nhóm Principle 5–12)
- --graph: +7 trang, +187 link, 0 mất; principles-for-sound-… vào top 25 (30→19); contingency-funding-plan ngoài 200→128
- Còn lại: Introduction (d.1–42), Principle 13–17

## [2026-12-10:22-33-01] ingest | bcbs144 Principle 13 (d.549–574)
- Tạo liquidity-disclosure-covers-management-structure-…; merge principles-for-sound-… (nhóm công bố)
- --graph: +1 trang, 0 link mất; --coverage: chunk Principle 13 phủ 100%
- Còn lại: Introduction (d.1–42), Principle 14–17

## [2026-12-10:22-41-44] ingest | bcbs144 Principle 14–17 (The Role of Supervisors)
- Tạo 4 trang: supervisors-regularly-assess-…, supervisors-monitor-liquidity-…, supervisors-require-proportionate-remedial-action-…, supervisors-share-liquidity-information-…; merge principles-for-sound-liquidity-risk-management-and-supervision
- Chèn link: liquidity-supervision-compensates-…, the-sbv-may-order-remedial-actions-…, basel-liquidity-monitoring-metrics; --graph: +4 trang, 0 link mất
- Chunk d.575–649 phủ 88%, 0 mục chưa phủ; bcbs144 còn Introduction (d.1–42)

## [2026-12-12:21-42-17] review | 2 trang
- Đạt sau sửa (reviewed: model): liquidity-stress-tests-cover-…, liquidity-stress-test-results-feed-… (bcbs144 Principle 10)
- Sửa claim: đoạn 94 (thiếu vế nhận diện, lượng hoá phơi nhiễm; "Ban đầu" → "dựa trên thảo luận đó"; vai trò định hình CFP), 96, 98, 99 ("gồm cả", "nặng"), 101 (settlement bank), 102 (điều kiện dựa vào dòng tiền liên hệ thống; quản lý tập trung), 105; thêm 5 chú thích
- Đổi loại 2 link (→ drives, → governed_by), gắn part_of hub; đoạn 94 ý "chuẩn bị quản lý thanh khoản khi căng thẳng" chưa có claim, chờ duyệt

## [2026-12-12:21-44-00] ingest | bcbs144 Principle 10 đoạn 94 ý 1
- Merge 1 claim vào liquidity-stress-tests-cover-… (chuẩn bị quản lý thanh khoản khi căng thẳng, d.423); tách đoạn đầu thành hai đoạn
- Trang 1.048 từ, vượt ngưỡng 1.000 (§4); chờ duyệt tách trang; --graph: 0 link mất

## [2026-12-12:21-46-04] ingest | bcbs144 Principle 10 tách trang stress test
- Tạo liquidity-stress-scenarios-combine-market-funding-currency-and-settlement-shocks-with-counterparty-responses (đoạn 98–106, chuyển nguyên câu đã review); liquidity-stress-tests-cover-… còn câu nguyên tắc, đoạn 94–97
- --graph: +1 trang, +5 link, 2 link mất có chủ đích (Principle 8, trang 17 giả định chuyển sang trang mới); index cập nhật
- Hai trang dưới 1.000 từ; Principle 10 phủ 100%

## [2026-12-12:21-51-03] ingest | bcbs144 Principle 10 Scenarios and assumptions
- Merge liquidity-stress-scenarios-combine-… (đoạn 98 rủi ro chính, 99 độ đa dạng cú sốc, 106 bản chất và độ nặng); liquidity-stress-test-assumptions-… (103 "không giới hạn", sửa "có tính đến ràng buộc", câu nối độ bám nguồn vốn, bỏ câu tự quy chiếu)
- 9 link mới từ trang giả định (run-off-rate, secured/unsecured funding, đa dạng hoá, hạn mức cam kết, SPV, downgrade triggers, yêu cầu vận hành HQLA, ngoại tệ); --graph: +14 link so với HEAD
- Principle 10 phủ 100%; tách đoạn dài trên trang giả định

## [2026-12-12:21-53-13] review | 1 trang
- Đạt (reviewed: model): liquidity-stress-test-assumptions-are-set-conservatively-across-seventeen-areas; đủ 17 giả định đoạn 103 và đoạn 107
- Làm rõ "khu vực (sectors) và quốc gia (borders)" ở giả định chuyển thanh khoản; tách lại đoạn phân tích độ nhạy bị dính

## [2026-12-12:22-06-42] schema | Quy ước nguyên văn + dịch + "Ý nghĩa:" cho danh sách kịch bản, giả định
- decisions.md [2026-12-12]: ngoại lệ §7 luật 4 cho câu liệt kê của văn bản chuẩn mực; câu "Ý nghĩa:" là giải thích của wiki, không nguồn, ngoài phạm vi reviewed: model

## [2026-12-12:22-06-42] ingest | bcbs144 Principle 10 đoạn 99 và 103 nguyên văn
- Tạo 5 trang: liquidity-stress-scenarios-include-four-shocks-…, liquidity-stress-test-{asset-and-market, funding, contingent-claim}-assumptions-…, liquidity-stress-test-assumptions-also-cover-…; 4 cú sốc + 17 giả định, mỗi mục nguyên văn, dịch, Ý nghĩa
- Rút trang giả định về quy tắc chung + link 4 trang nhóm; trang kịch bản thêm link trang bốn cú sốc; --graph: +5 trang, +50 link, 5 link mất có chủ đích (chuyển sang trang con)
- Principle 10 phủ 100%; 5 trang mới chưa reviewed

## [2026-12-12:22-09-31] review | 5 trang
- Đạt (reviewed: model): liquidity-stress-scenarios-include-four-shocks-…, liquidity-stress-test-{asset-and-market, funding}-assumptions-…, liquidity-stress-test-assumptions-also-cover-…; 21 câu nguyên văn khớp đúng dòng, bản dịch khớp nghĩa; câu "Ý nghĩa:" không đối chiếu (decisions.md 2026-12-12)
- Sửa: câu cuối đoạn 99 (kịch bản nghiêm trọng nói chung, không phải "bốn cú sốc này"); câu nối bảng cân đối co dần, tĩnh, động
- Giữ lại liquidity-stress-test-contingent-claim-assumptions-…: title thiếu giả định d.459, ghi _inbox.md

## [2026-12-12:22-10-40] review | 1 trang
- Đổi title liquidity-stress-test-contingent-claim-assumptions-cover-margin-calls-committed-lines-… → …-committed-and-received-lines-… (phủ giả định d.459); cập nhật index và trang giả định cha
- Đạt (reviewed: model); --graph: 0 link mất mới; mục _inbox.md [2026-12-12] về title đã xử lý, chờ lint xoá

## [2026-12-12:22-23-39] ingest | bcbs144 Principle 10 nguyên văn từng đoạn (làm thử)
- Tạo 4 trang: liquidity-stress-tests-span-group-entities-… (đoạn 95–97), liquidity-stress-scenarios-reflect-bank-vulnerabilities-… (98–99), liquidity-stress-tests-link-market-and-funding-liquidity-… (100–102), liquidity-stress-tests-model-market-and-counterparty-behaviour-… (104–106); viết lại 4 trang: liquidity-stress-tests-cover-… (nguyên tắc, 94), …-assumptions-are-set-conservatively-… (103, 107), …-results-feed-… (108–109), liquidity-stress-scenarios-combine-… thành trang mục
- Mỗi đoạn: nguyên văn chèn từ nguồn, Dịch, Ý nghĩa (decisions.md 2026-12-12); --graph: +4 trang, +28 link, 2 link mất có chủ đích (chuyển sang trang con)
- Principle 10 phủ 100%; 8 trang chưa reviewed; Principle 1–9, 11–17 chờ người dùng xem mẫu

## [2026-12-12:22-27-22] review | 5 trang
Đạt: liquidity-stress-tests-cover-short-…, …-span-group-entities-…, …-reflect-bank-vulnerabilities-…, …-link-market-and-funding-…, …-model-market-and-counterparty-…; 13 khối nguyên văn khớp từng ký tự.
Sửa dịch: d.423 thêm "trong tương lai" (future); d.427 "it is important" thay "phải"; d.441 "specifically take into account" thay "tính riêng".
Còn lại: liquidity-stress-scenarios-combine-…, …-assumptions-are-set-conservatively-…, …-results-feed-limits-… để lượt sau.

## [2026-12-12:22-29-03] review | 3 trang
Đạt: liquidity-stress-test-results-feed-limits-…; 4 khối nguyên văn (d.447, 477, 481, 483) khớp từng ký tự.
Sửa dịch: d.477 "certain factors" thành "một số yếu tố" (trước là "từng yếu tố").
Giữ lại (title thiếu nội dung, ghi _inbox): …-assumptions-are-set-conservatively-… (thiếu đoạn 107), …-scenarios-combine-…-counterparty-responses (trang mục 98–107).

## [2026-12-12:22-35-24] review | 2 trang
Đổi title theo duyệt: …-seventeen-areas thành …-seventeen-areas-and-tested-for-sensitivity; …-combine-…-counterparty-responses thành liquidity-stress-scenarios-and-assumptions-cover-design-shocks-assumptions-behavioural-responses-and-review.
Sửa link ở 12 file 02_wiki; tổng link giữ 7121. Đặt reviewed cả hai; 8/8 trang Principle 10 đã đạt. Hai mục _inbox đã xử lý, để lint xoá.

## [2026-12-12:23-14-21] schema | Ngoại lệ chép nguyên văn bcbs144 và lệnh --quotes
§7 luật 4, wiki-pages.md, review-node, ingest: thêm ngoại lệ nguyên văn + Dịch + Ý nghĩa theo decisions.md 2026-12-12.
validate_wiki_page.py: thêm --quotes; hook và --all chặn nguyên văn bcbs144 lệch dòng nguồn; --lint gồm --quotes. Kiểm: 38/38 trích đoạn bcbs144 khớp.

## [2026-12-12:23-22-16] schema | CLAUDE.md và README theo /init
CLAUDE.md: decisions.md chỉ có hiệu lực khi đã vào schema/skill; mô tả ba hook và settings deny; thêm --quotes; chuyển dòng log_questions.py sang README; 1003 → 998 từ.
README: thêm ngoại lệ nguyên văn bcbs144 và dòng bản quyền BIS.

## [2026-12-12:23-31-52] schema | Văn bản quy định, chuẩn mực chép nguyên văn kèm giải thích
Thay "ngoại lệ bcbs144" bằng luật theo loại văn bản: §7 luật 4, §10, wiki-pages.md, review-node, ingest, README, decisions.md (đóng mục treo 2026-10-12).
Bản kê thêm cột Loại văn bản (6 nguồn chuẩn mực); --quotes đọc cột này, kiểm cả tiếng Việt và dòng bảng HTML, chặn trang từ 2026-12-12. Kiểm: 0 lệch trang mới, 27 ứng viên trang cũ.

## [2026-12-13:21-10-25] ingest | bcbs144 Principle 1–4 chép nguyên văn (lượt 1/5)
- Chuyển 9 trang sang nguyên văn + Dịch + Ý nghĩa (Principle 1–4, đoạn 8–21, chú thích 4; đoạn 58 trên trang entity); tạo 1 trang mới `board-of-directors-and-senior-management-label-…`; hub sửa chú thích và thêm link Principle 6.
- `--graph`: +1 trang, +8 link, mất link board-alerts → HQLA (xoá câu không có căn cứ, đã duyệt Q7).
- Còn 4 lượt: Principle 5 (hai lượt), Principle 6–7, Principle 8–9.

## [2026-12-13:21-12-02] ingest | bcbs144 Principle 5 đoạn 22–42 và 47–49 chép nguyên văn (lượt 2/5)
- Chuyển 6 trang sang nguyên văn (nhận diện, đo lường, độ bám nguồn vốn, ngoại bảng, SPV); tạo 8 trang mới (illiquidity spiral, sự kiện kích hoạt, chứng khoán hóa, hỗ trợ ngoài hợp đồng, xếp loại SPV, bảo lãnh và cam kết, bộ chỉ tiêu, dự báo dòng tiền pro-forma).
- `--graph`: link mất là link dời sang trang mới (Bindseil, LCR cam kết, contractual maturity), các trang đích vẫn còn backlink.
- Còn 3 lượt: Principle 5 phần còn lại (đoạn 40, 43–45, 50–57), Principle 6–7, Principle 8–9.

## [2026-12-13:21-13-27] ingest | bcbs144 Principle 5 đoạn 40, 50–57 chép nguyên văn (lượt 3/5)
- Chuyển 4 trang sang nguyên văn (downgrade trigger, hạn mức, chỉ báo cảnh báo sớm, MIS); tạo 2 trang mới chép nguyên văn 18 chỉ báo cảnh báo sớm; chú thích Principle 5 thống nhất theo mẫu Principle 10.
- `--graph`: +2 trang; link hạn mức và chỉ báo cảnh báo sớm trỏ sang trang dự báo dòng tiền và trang bộ chỉ tiêu thay trang đo lường.
- Còn 2 lượt: Principle 6–7 (kèm trang FX, đoạn 43–45), Principle 8–9 (kèm `correspondent-banking`).

## [2026-12-13:21-14-29] ingest | bcbs144 Principle 6–7 và Principle 5 đoạn 43–45 chép nguyên văn (lượt 4/5)
- Chuyển 4 trang sang nguyên văn (hạn mức nội tập đoàn, FX, chiến lược huy động, tiếp cận thị trường); tạo 6 trang mới (lây lan danh tiếng, giả định chuyển vốn, tập trung nguồn vốn, quan hệ nhà cấp vốn, nhà cấp vốn rút khi căng thẳng, nguồn vốn thay thế).
- `--graph`: +6 trang; link mất là link dời sang trang mới (tập trung nguồn vốn, chứng khoán hóa, CFP, tolerance).
- Còn 1 lượt: Principle 8–9 (kèm `correspondent-banking`).

## [2026-12-13:21-16-59] ingest | bcbs144 Principle 8–9 và đoạn 46, 87 chép nguyên văn (lượt 5/5)
- Chuyển 3 trang sang nguyên văn (mục tiêu Principle 8, correspondent-banking, collateral-position-management kèm câu ánh xạ TT50); tạo 9 trang mới (đoạn 77, 79, bốn trang sáu yếu tố vận hành, ba trang Principle 9).
- `--graph`: link `collateral-position-management` ↔ trang Principle 8 dời sang trang yếu tố 3–4 và trang nhu cầu tài sản bảo đảm.
- Đoạn nguyên văn 79 (276 từ) vượt ngưỡng 250, người dùng chấp nhận.

## [2026-12-13:21-22-44] review | 5 trang
- Đạt: `collateral-position-management`, `intraday-liquidity-objectives-…-principle-8`, `off-balance-sheet-commitments-…`, `liquidity-measurement-projects-…`; không claim nào sai nguồn, chỉ sửa 4 loại quan hệ.
- Giữ lại: `intragroup-liquidity-limits-…` (title nói quá nội dung sau khi tách, ghi `_inbox.md`).
- Bỏ qua khỏi lượt: hub `principles-for-sound-…` và `correspondent-banking` (file SRP50 mà chú thích dẫn đã mất), `downgrade-triggers-…` (⚠️ Conflict chưa xử lý).

## [2026-12-13:21-24-41] review | 5 trang
- Đạt: `liquidity-risk-is-monitored-…`, `liquidity-risk-tolerance`, `senior-management-…`, trang FX, `funding-strategy-…`; sửa 3 loại quan hệ trên trang theo dõi theo pháp nhân.
- Đã sửa: `funding-strategy-…` ghi "yêu cầu không dựa quá mức vào chứng khoán hóa"; đoạn 76 chỉ nêu mối lo khi dựa quá mức (d.360), tách chú thích đoạn 74–75 và 76.
- Không giữ lại trang nào; LCR10.3 còn diễn giải, ghi `_inbox.md`.

## [2026-12-13:21-28-10] review | 5 trang
- Đạt: `the-board-is-alerted-…`, `a-bank-counts-spv-…`, `banks-own-…`, `liquidity-risk-identification-…`, `market-access-…`; không claim nào sai nguồn.
- Gắn `part_of` về trang Sound Principles cho 3 link chưa có loại (board-alerted, SPV, market-access).

## [2026-12-13:21-29-40] review | 5 trang
- Đạt: `banks-may-support-…`, `intraday-liquidity-shortfalls-…`, `liquidity-early-warning-indicators`, `liquidity-limits-…`; gắn `part_of` về trang Sound Principles cho 3 link chưa có loại.
- Đã sửa chú thích: `funding-stickiness-…` câu mở dẫn cả đoạn 29 cho claim độ bám, đoạn 29 không nói ý đó; bỏ chú thích đoạn 29.
- Giữ lại: `funding-stickiness-…` (title hẹp hơn nội dung, thiếu đoạn 29), ghi `_inbox.md`.

## [2026-12-13:21-31-19] review | 5 trang
- Đạt: `independent-liquidity-control-…`, `liquidity-risk-controls-and-hqla-…`, `no-single-metric-…`, `pro-forma-…`, `securitisation-creates-…`; gắn `part_of` về trang Sound Principles cho 4 link chưa có loại.
- Đã sửa: `securitisation-creates-…` đoạn Ý nghĩa ghi "không tính chứng khoán hóa là nguồn sẵn có"; đoạn 38 (d.214) chỉ yêu cầu phản ánh khả năng mất kênh này.
- TT50 khoản 1–2 trên trang `liquidity-risk-controls-and-hqla-…` còn diễn giải, ghi `_inbox.md`.

## [2026-12-13:21-31-45] review | 5 trang
- Đạt: ba trang Principle 9 (`collateral-positions-are-tracked-…`, `collateral-sources-are-assessed-…`, `collateral-must-cover-…`), `funding-concentration-…`, `intraday-liquidity-management-secures-…`.
- Không claim nào sai nguồn; không giữ lại trang nào.

## [2026-12-13:21-32-10] review | 5 trang
- Đạt: `intraday-liquidity-tools-…`, `a-bank-classifies-each-spv-…`, `liquidity-costs-benefits-and-risks-…` (pricing), hai trang chỉ báo cảnh báo sớm (tình trạng ngân hàng, phản ứng thị trường).
- Không claim nào sai nguồn; gắn `part_of` về trang Sound Principles cho 1 link chưa có loại.

## [2026-12-13:21-33-13] review | 5 trang
- Đạt: `a-local-stress-event-…`, `liquidity-transferability-assumptions-…`, `strong-relationships-with-funds-providers-…`, `alternative-funding-sources-…`, `reliable-funders-may-withdraw-…`.
- Không claim nào sai nguồn; gắn `part_of` về trang Sound Principles cho 2 link chưa có loại.

## [2026-12-13:21-33-45] review | 5 trang
- Đạt: `liquidity-supervision-compensates-…`, `funding-and-market-liquidity-risks-interact-…`, `guarantees-and-commitments-drain-…`, `off-balance-sheet-triggering-events-…`; gắn `part_of` về trang Sound Principles cho 2 link chưa có loại.
- Đã sửa: `board-of-directors-and-senior-management-…` ghi "không chỉ hai cơ quan theo cấu trúc pháp lý"; chú thích 4 (d.119) nói "not to identify legal constructs".

## [2026-12-13:21-34-08] review | 4 trang
- Đạt: `intraday-liquidity-management-measures-…`, `intraday-liquidity-management-controls-…`, `intraday-payment-failures-spread-…`, `liquidity-management-information-systems-…`.
- Không claim nào sai nguồn; gắn loại cho 3 link chưa có loại (2 `related` sang trang đoạn 79, 1 `part_of` về trang Sound Principles).

## [2026-12-14:22-36-44] schema | Nguyên văn chuẩn mực tách khỏi thân bài
- §1 thêm field `quotes:`; §7 luật 4: thân bài viết lại, khối nguyên văn + "Dịch:" ở cuối trang sau `---`, bỏ "Ý nghĩa:"; `decisions.md` [2026-12-14].
- Đồng bộ `.claude/rules/wiki-pages.md` dòng 15 và `review-node/SKILL.md` mục "Diễn đạt lại".
- `--all`: 1352 trang, 0 vấn đề; hook chưa kiểm `quotes:` và luật "khớp hai phía".

## [2026-12-14:22-42-21] review | 1 trang
- Đạt: `collateral-position-management`, đổi sang dạng nguyên văn [2026-12-14] (trang mẫu): thêm nguyên văn TT50 Điều 14 khoản 7a, 7b; khối bcbs144 Principle 9 dời xuống cuối trang sau `---`; field `quotes:`.
- "Ý nghĩa:" chuyển thành claim có chú thích d.401 và một câu ghi rõ là suy luận; không claim nào lệch nguồn; 9 link đúng loại.
- `--quotes` 0 lệch, `--style` 0, `--size` 0, `--all` 1352 trang 0 vấn đề, `--graph` không thay đổi vượt ngưỡng.

## [2026-12-14:22-48-27] schema | Hook kiểm bố cục nguyên văn [2026-12-14]
- `validate_wiki_page.py`: thêm `layout_problems` (field `quotes:`, khớp hai phía, dòng `---`, "Dịch:", cấm "Ý nghĩa:") cho trang `last_updated` từ 2026-12-14; chạy trong hook, `--all`, `--quotes`.
- Thử 10 trường hợp trên bản sao trang mẫu: trang mẫu 0 lỗi, 8 biến thể lỗi đều bị bắt, trang nguồn thường 0 lỗi.
- `--all`: 1352 trang, 0 vấn đề.

## [2026-12-18:14-36-26] ingest | bcbs144 Principle 11 (viết lại dạng nguyên văn)
- Tạo 4 trang, đổi tên và viết lại 2 trang CFP, viết lại trang thử nghiệm và hub; TT83 Đ48 khoản 4 tách trang riêng.
- Không có stub mới; 16 LINK MẤT của --graph đều do đổi tên hoặc chuyển đoạn. Còn Principle 12–17 theo dạng mới.

## [2026-12-18:14-46-50] ingest | bcbs144 Principle 12 (viết lại dạng nguyên văn)
- Đổi tên và viết lại trang quy mô cushion, tạo trang thành phần cushion; trỏ lại link ở 10 trang và index.
- Không có stub mới; LINK MẤT của --graph do đổi tên (cộng dồn lượt Principle 11 chưa commit). Còn Principle 13–17 theo dạng mới.

## [2026-12-18:14-53-29] ingest | bcbs144 Principle 13 (viết lại dạng nguyên văn)
- Thay trang công bố thông tin bằng 3 trang (tổ chức, định lượng, định tính); trỏ lại link ở trang tổng và index.
- Không có stub mới; LINK MẤT của --graph do đổi tên. Còn Principle 14–17 theo dạng mới.

## [2026-12-18:15-20-23] ingest | bcbs144 Principle 14 (viết lại dạng nguyên văn)
- Viết lại trang đánh giá định kỳ, tạo 3 trang (đoạn 134, 135–136, 137); trỏ link ở 2 trang; sửa thuật ngữ "mức chịu rủi ro" ở trang Principle 12.
- Không có stub mới; LINK MẤT mới của lượt này chỉ do chuyển một link sang trang đoạn 135–136. Còn Principle 15–17 theo dạng mới.

## [2026-12-18:15-24-29] ingest | bcbs144 Principle 15 (viết lại dạng nguyên văn)
- Viết lại trang theo dõi thanh khoản (đoạn 138–140), không tách; 1.096 từ.
- Không có trang, stub hay link mới. Còn Principle 16–17 theo dạng mới.

## [2026-12-18:15-30-26] ingest | bcbs144 Principle 16 (viết lại dạng nguyên văn)
- Viết lại trang can thiệp khắc phục (đoạn 141–143), 1.328 từ; claim dẫn SRP50 thay bằng dòng chờ bổ sung, ghi _inbox.md.
- Không có trang, stub hay link mới. Còn Principle 17 theo dạng mới.

## [2026-12-18:15-32-37] ingest | bcbs144 Principle 17 (viết lại dạng nguyên văn)
- Viết lại trang chia sẻ thông tin giám sát (đoạn 144–147), 2.576 từ.
- Không có trang, stub hay link mới. Principle 11–17 đã xong dạng mới.
