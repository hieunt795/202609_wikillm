# Việc còn mở

File sống: sửa tại chỗ, mỗi mục một dòng `- <trang hoặc việc> | <câu hỏi hoặc việc cần làm> | <nguồn:dòng>`. Quy trình: `.claude/skills/handoff/SKILL.md`. Chuyển từ handoff `2026-11-21-2158` (chuỗi 9 phiên, 2026-11-10 → 2026-11-21).

## A. Chờ người dùng quyết

- `b02-other-liabilities` | ⚠️ Conflict: dòng nhóm B.VII dẫn V.22, dòng con dẫn V.22.2 và V.21; trong B05 V.21 là "Các khoản nợ khác", V.22 là thuế hoãn lại. Có thể quyết theo tiền lệ lỗi đánh máy ở `decisions.md`; quyết xong thì review trang này | d.1499–1507
- `b04-cash-and-cash-equivalents-of-vietnamese-credit-institutions` | ⚠️ Conflict: B04 dòng VII kê 5 khoản (có tín phiếu Chính phủ, GTCG tái chiết khấu; "tiền mặt tại quỹ"), B05 VII.34 kê 4 khoản ("tiền mặt và các khoản tương đương tiền tại quỹ") | d.2566–2575 so với d.4605–4611
- B04 hoạt động tài chính dòng 03 | ⚠️ Conflict: dòng 03 là "tiền chi thanh toán" nhưng cách lấy chép câu "tiền nhận được" của dòng 02 | d.2502–2509
- B02 XII.5 | dẫn V.14.3 trong khi B05 để dự phòng ở V.14.5; đã ghi `_inbox.md`, chưa đánh Conflict | —
- `b04-changes-in-operating-assets-and-liabilities-are-period-changes-of-b02-lines` | đổi title (dòng 13, 22 không phải chênh lệch B02) | —
- Trang tổng B04 | giữ hay bỏ câu "hai mẫu trực tiếp/gián tiếp, wiki chỉ ghi phương pháp trực tiếp"; B04a, B04b giữa niên độ ghi "trực tiếp hoặc gián tiếp" | d.2098, d.2585
- Hub TT83 | giữ hay chỉ để link câu về bốn báo cáo năm (nằm ngoài bảng merge đã duyệt) | Đ9.K2
- `downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade` | trang đã review 2026-12-01 nhưng giữ chưa `reviewed` vì ⚠️ Conflict; người dùng chọn giữ để review sau; cần đối chiếu bản gốc bis.org: ghi "40.51, 40.52 and 40.56" và "…40.55" | `LCR.md` d.978–980 và d.1008–1010
- `the-hqla-stock-weights-…` | ⚠️ Conflict cần đối chiếu bản gốc bis.org: ngưỡng dưới Level 2B là BBB− ở 30.45, bảng 99.1 ghi "A+ and BBB" | `LCR.md` d.325–332 và d.1352
- Các trang LCR | giữ hay bỏ câu minh hoạ ngoài nguồn (150/100, repo 7 ngày, chênh phí 25 điểm cơ bản…) | —
- Ba commit sửa văn phong `8c32c43`, `51d5c3c`, `b8ee3d6` | áp hay không | —
- Phần TT83 người dùng cho dừng | nạp tiếp (Đ16 trước, Đ8 chỉ khi cần) hay ghi `bỏ qua:` vào state file để `--coverage` thôi báo; còn: Chương I Đ5, 7, 8, 10; Chương II Đ11–16; Chương IV Đ64–73; Chương V Đ75; Phụ lục I | `03_state/`
- `_inbox.md` mục [2026-10-10] | ngoại lệ ingest văn bản quy phạm (mỗi điều một node) chưa quyết; TT50, TT83 vẫn ingest như nguồn thường | `_inbox.md`
- `b02-provision-for-other-on-balance-sheet-assets → b02-provision-for-loans-to-customers` | link mất ngoài dự kiến; thêm lại hay không | —
- Vế phải công thức trên 3 trang B04 | còn mã chỉ tiêu (`\text{B.VIII}`, nhãn `\underbrace` như `IX.1`) và `\sum \text{Dòng } k`; đổi hay không | —
- Mục log 2026-11-19 22-40-17 | ghi op `query` (thêm dạng max vào hai trang phái sinh B02); §12 không có op riêng; đổi thì ghi mục đính chính | `log.md`
- Ba file bản thử trong `Claude outputs/` | xoá hay giữ: `wiki_graph.py`, `relations-draft.tsv`, `graph-snapshot.json` | —
- `current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies` | ⚠️ Conflict: tham số dài hạn IDR 300 bp (Basel, cả bảng 2019 lẫn bảng hiện hành 2000–2023) vs 350 bp (TT83 Bảng 5); đối chiếu BCBS d578 hoặc ghi nhận là khác biệt của TT83 | `basel_irrbb_cd2026` d.636; `tt83_2025_sbv` d.2687
- `deposit-beta` | Tata đo beta theo thay đổi lãi suất, chú thích BCBS (SRP98-5) viết PTR như tỷ lệ hai mức lãi suất; coi là ⚠️ Conflict hay giữ ghi chú hiện tại | `tata_bank_alm` d.2385; `basel_irrbb_cd2026` d.1126
- `balance-sheet-evolution-assumptions-…` | SRP98.25 gọi bảng cân đối động là cách "có ý nghĩa nhất", SRP31 chú thích 5 cảnh báo nó có thể che rủi ro; agent ghi là hai mục đích khác nhau, không đánh Conflict; người dùng xác nhận | `basel_irrbb_cd2026` d.1100, d.280
- `tt50-sets-intraday-liquidity-duties-while-basel-srp50-sets-supervisory-measurement-tools` | câu mở đầu còn nói về LCR, chưa nêu ý cốt lõi theo title (§7 luật 2); thêm câu mở đầu hay không | —

## B. Review

- B04 dòng 09–22 | đối chiếu lại cột cách lấy số; cùng kiểu lỗi đã gặp ở B02: câu nối bỏ điều kiện, chữ "cấp TK", danh sách thuyết minh chép thiếu | d.2205–2375
- Trang `vbhn04_2022_sbv` chưa `reviewed` | khoảng 47 B04, 22 B03, 6 B05; soát: câu suy luận không chú thích trong đoạn claim, link đúng chủ đề nhưng sai trang, bảng tóm tắt bỏ điều kiện "không bao gồm…", chú thích trỏ vào vùng `bỏ qua` (B04 gián tiếp d.2584–3129) | —
- Trang mới phiên 2026-11-20 chưa `reviewed` | `vamc-special-bonds`, bảng thay đổi vốn chủ sở hữu, tài sản bảo đảm, bên liên quan, định lại lãi suất, kỳ đáo hạn, báo cáo bộ phận, `b05a-…`, `condensed-…` (dòng XI–XII B03b), `foreign-currency-position` | —
- Trang TT83, IRRBB, ICAAP, ALM/ALCO, ba tuyến, đòn bẩy chưa `reviewed` hoặc `reviewed` cũ hơn `last_updated` | gồm 13 trang TT83 (2026-11-15), 5 + 40 trang của hai phiên 2026-11-18, 7 trang ICAAP, 4 trang đòn bẩy, hai trang NSFR phái sinh có thêm câu nối sau review; điểm agent tự rút cần soát nằm ở handoff `2026-11-21-2158` mục "Từ phiên …" | handoff cũ
- 13 trang LCR chưa `reviewed` | 7 trang LCR31, `alternative-liquidity-approaches`, `sharia-compliant-banks-…`, bốn trang tổng quan LCR; người dùng nói chưa cần vội; thêm `lcr-stress-scenario-…` và ba trang tách từ `repo-specialness-…` | —
- `securities-lending-programmes-and-central-bank-collateral-swaps` | "giữa các bên thị trường" không có ở đoạn 40.46 | d.917
- `tt83-chapter-iii-sets-strategy-limits-measurement-and-internal-reporting-for-each-risk-type` | câu "khung chung… cho từng loại rủi ro" khái quát quá: Mục 8 rủi ro mô hình không có điều chiến lược, hạn mức; review riêng | `_inbox.md` 2026-12-01; tt83 d.1521–1569
- 40 trang `cebs_liquidity_buffers` (2026-12-01) | `reviewed_by: model` do chính model viết trang; muốn kiểm độc lập thì đọc tay hoặc cho dùng `source-verifier`; các câu gắn nhãn "nhận xét/suy luận của trang" chưa ai soát | `03_state/_sources_manifest.md`
- `unencumbered-assets` | chưa `reviewed`; phiên 2026-11-29 chỉ thêm link sang chỉ tiêu SRP50 | `LCR.md` d.166–196
- Trang `basel_srp50` (2026-11-29) | `reviewed_by: model` do chính model viết trang; muốn kiểm độc lập thì đọc tay hoặc cho dùng `source-verifier` | `basel/Liquidity/`
- Khoảng 57 trang mới `basel_bcbs144` (2026-11-29) chưa `reviewed` | 11 trang nhóm Principle 1–4, 11 trang Principle 5, 6 trang Principle 6–7, 4 trang Principle 8–9, 5 trang stress test, 4 trang CFP, 7 trang giám sát; các câu suy luận đã ghi rõ trong trang nhưng chưa ai soát | `03_state/basel_bcbs144.md`
- 26 trang mới `basel_srp31` (2026-11-30) chưa `reviewed` | nhóm index "Nguyên tắc IRRBB của Basel (SRP31)"; thêm 14 trang merge có `reviewed` cũ hơn `last_updated` (IRRBB, gap, basis, option, CSRBB, ALCO, risk-appetite, EV/thu nhập, ba góc nhìn bảng cân đối, model-risk, icaap, IMS…); các câu so sánh với TT83 và EU do agent viết, chưa ai soát | `basel_srp31`
- 30 trang mới `basel_irrbb_cd2026` (2026-11-30) chưa `reviewed` | nhóm index "Bản tham vấn Pillar 2 bổ sung về IRRBB của Basel (2026)" (16 trang) và 14 trang SRP98 hiện hành rải trong nhóm IRRBB, tiền gửi, SRP31; thêm khoảng 20 trang merge có `reviewed` cũ hơn `last_updated` (gap, basis, CSRBB, EVE, repricing gap, rolling portfolio, ba góc nhìn bảng cân đối, deposit-beta, TT83 cỡ sốc…); soát các câu so sánh và ví dụ tự tính do agent viết (EUR 146 bp so với 104 bp; đếm đồng tiền tăng, giảm) | `03_state/basel_irrbb_cd2026.md`
- So sánh stress test thanh khoản Basel với TT83/TT50 | đọc lại TT83 Đ48 và TT50 Đ14 khoản 9 về trục kịch bản ngắn hạn/kéo dài và stress test trong ngày, rồi mới tạo trang analysis qua `/query` hoặc `/research` | `_inbox.md` 2026-11-29
- `supervisory-remedial-actions-for-liquidity-weaknesses-…` | chưa so bước leo thang của Basel (đoạn 143) với TT50 Điều 15; kiểm TT50 trước khi viết câu so sánh | bcbs144 d.624; TT50 d.555
- Trang so sánh TT50–SRP50 | kết luận "TT50 không định nghĩa chỉ tiêu, không nêu báo cáo trong ngày" mới đối chiếu khoản 6 Điều 14, chưa rà phần khác của TT50 | TT50 d.493–521

- `tt50-binds-the-solo-vnd-equivalent-lcr-…` | so TT50 Đ14.K4 (đồng tiền trọng yếu, khả năng hoán đổi khi căng thẳng) với LCR30 30.27; chuyển từ `_inbox.md` lint 2026-11-30 | TT50 Đ14
- Trang so sánh TT50–SRP50 / bcbs144 | so TT50 Đ14 khoản 5b (hạn mức mùa cao điểm) và khoản 7 (quản lý tài sản bảo đảm) với bcbs144; chuyển từ `_inbox.md` | TT50 Đ14
- Trang dòng ra, dòng vào TT50 | so hệ số run-off, inflow (gồm trần 75% Điều 21, phái sinh, cam kết ngoại bảng, "other contractual obligations") với Basel LCR40 cụm A; tạo trang analysis; chuyển từ `_inbox.md` | `basel_lcr` d.701–1185
- `contractual-disbursement-obligations-…-in-tt50` | khoản 2.2 mục V Phần B: tổng dòng vào là số gộp hay sau hệ số thu tiền; Phần C không trả lời | TT50 Phụ lục I
- `net-stable-funding-ratio-nsfr` | bổ sung công thức NSFR, định nghĩa ASF, RSF; dòng A.3 ô dưới 6 tháng để trống trong bảng RSF, xem lại cùng Điều 24 | TT50 Phụ lục II

## C. Ingest

- `19_VBHN_NHNN_2026_He_thong_tai_khoan_ke_toan.pdf` | đăng ký manifest và ingest để có tên tài khoản cho node B02, B03; có dòng TK 486 ở `_inbox.md` | `01_sources/vietnam-regulator/accounting/`
- Thông tư 14/2025/TT-NHNN | chưa đăng ký manifest; cấu phần vốn, vốn cấp 1, hệ số rủi ro, định nghĩa vỡ nợ, CCF, PFE; thư mục có cả bản gốc và bản chuẩn hóa, bỏ bản gốc trước khi ingest | `TT14_2025_SBV/`
- Văn bản ngoài TT50 cần ingest | TT 41/2016/TT-NHNN (sửa đổi bởi 22/2019, 22/2023); khoản 9 Phụ lục II thông tư vốn (Điều 25 khoản 1); chế độ báo cáo thống kê (Điều 22 khoản 4); phân loại tài sản có/CIC (Phụ lục I phần C mục I) | `_inbox.md`
- Chunk TT50 chưa ingest | Đ4–5 (d.141–194); Đ6–7 (d.195–258); Đ9–11 (d.277–372); Đ12 LDR (d.373–440); Đ28–29 (d.955–1012); Đ30, 32, 33, 35, 36, 38 (d.1013–1132); Phụ lục IV công bố (d.2282–2310) | `--coverage`
- Basel NSF, LEV, IRRBB-d368 | chưa ingest, chưa kê manifest; 12 khái niệm ALM chờ; Bảng 5 Phụ lục V TT83 khớp bảng Basel 2019 (trừ IDR), khác bảng hiện hành 2000–2023 ở 15 đồng tiền; `BaselFramework.md` ghi `bỏ qua` phần LCR trùng (d.14570 trở đi) | `_inbox.md`
- Nguồn chưa kê manifest | `basel/BaselFramework/BaselFramework.md`, `basel/IRRBB-d368/d368_irrbb.md`, `basel/LEV/LEV.md`, `basel/NSF/NSF.md`, `Clippings/ALM P11 TT50(P4)…`, `vietnam-regulator/alm/ftp_transmission_analysis.md`, `TT14_2025_SBV/14_2025_TT-NHNN.md`, `…_normalized.md`, `VAB - Phương pháp luận FTP/VAB - Phương pháp luận FTP.md` | `03_state/_sources_manifest.md`
- `tata_bank_alm` | 15 mục chưa phủ (Ch.1, Ch.2 cụm A và B, Ch.3, Ch.5, Ch.6) | `--coverage`
- Stub chờ nguồn | `foreign-currency-position` (cách xác định trạng thái ngoại tệ, vàng; TT14 Phụ lục IV mục IV.2 d.3759–3773), `capital-adequacy-ratio-car` (chờ TT14), `large-value-payment-system-lvps`, `deposit-insurance` (chờ `cargill_central_bank_policy`), `loan-to-deposit-ratio-ldr` (chờ Đ12 TT50); khoảng 37 stub | —

## D. Lint và hook

- `_inbox.md` | hai mục 2026-11-29 đã xử lý, chờ lint xoá: `liquidity-cushion` "TT50 chép lại" (đã sửa) và "wiki thiếu Principle 8" (đã có trang `basel-intraday-liquidity-management-…`) | `_inbox.md`
- `/lint` trọn bộ | chạy `--verify-sources`, `--relations`, `--coverage`; quét `grep -n "chưa nạp\|wiki chỉ\|ngoài nguồn này" 02_wiki/*.md` | —
- Hook `--style` | thêm cụm cấm "Phần sau là cách đọc của wiki" và "chưa nạp vào wiki"; gộp vào lần sửa hook theo batch | `.claude/hooks/`
- Link chưa có loại | khoảng 3.800/6.500; tỷ lệ link mạnh khoảng 12%, dưới mục tiêu 15–30%; kiểm "tổng quan nhóm đã cũ" trong `--relations` chưa cài; loại quan hệ là phán đoán của model, chưa ai soát | `--relations`
- Trang vượt ngưỡng từ | `multitiered-irrbb-regulatory-framework-…` (1.236 từ, tách chuỗi CRD và CRR), `supervisory-irrbb-reporting-…` (đoạn 730 từ), `supervisory-outlier-test-…` (1.144 từ), `bank-liquidity-rules-pair-…` (đúng 1.000 từ, chưa nhắc LCR31), trang tổng B05 (gần 1.000 từ) | `--size`
- Thiếu link, backlink | hub TT83 chưa link cụm ALM (`tt83-alm-unit-…`, ALCO) và ICAAP, Chương III chưa nối ICAAP; hai trang IMF `consolidation-nets-out-…`, `foreign-currency-items-in-monetary-statistics-…` chưa backlink về trang mới | —
- `--coverage` | 74 chunk `[x]` còn 247 mục chưa phủ, quyết định [2026-09-26] hạ về `[~]` chưa thực hiện; B04 báo 47% vì vùng `bỏ qua`; dải chú thích rộng làm báo sai | `decisions.md`
- Lỗi bản chuyển đổi VBHN 04 | "Điền 11" (d.349), ngoặc kép thừa Điều 3a (d.108), tên cũ "Bảng cân đối kế toán giữa niên độ" (d.148), "[^77]7" ở B.I, "được và được" ở lợi thế thương mại cột (6), XII.5 thiếu ô cột (6), "hành chính" thay "hoàn chỉnh" ở chú thích (3), tiêu đề "Báo cáo TTHC" ngoại bảng, "Vl" thay "VI" ở B03 | d.1961 và các dòng trên
- Tính hiện hành VBHN 04 | căn cứ là Luật TCTD 1997, Luật Kế toán 2003; chưa đối chiếu sau Luật TCTD 2024 | —
- `LCR.md` | cắt giữa câu ở d.758 và d.940; công thức kho HQLA (30.38) mất ở d.229, công thức trần 15% hỏng ở d.233; trang trần 40%/15% dùng công thức dựng lại, cần đối chiếu bis.org | d.229, d.233, d.758, d.940
- `repurchase-agreement` | khai `bindseil_monetary_policy`, `cargill_central_bank_policy` trong `sources:` nhưng không còn claim dẫn hai nguồn này | `_inbox.md`
- `decisions.md` | thiếu quyết định "tối thiểu là dạng chỉ tiêu, không đánh Conflict" (ba chỗ LCR99 ghi 10%, 50%, 0–5% so với LCR40) | `decisions.md`
- B02 hai node mất câu nối B04 | `b02-interest-and-fees-receivable`, `b02-interest-and-fees-payable` (dòng tương ứng chỉ có ở gián tiếp) | —
- 41 "LINK MẤT" của `--graph` so với HEAD trước merge | chưa kiểm từng link; nhiều khả năng do lint remote gỡ; đối chiếu diff `origin/main`; `--graph` chưa nhận ra đổi tên trang | —

## E. Vặt

- `README.md:27` | danh sách skill thiếu `research` | `README.md`
- `.claude/docs/luong-van-hanh.html` | chưa có lệnh đồ thị và luật quan hệ, còn ghi "§1–§12", "Đọc schema: Không" cho query | —
- Schema và skill | `ingest/SKILL.md:13` ghi "(§1–§12)"; §4 có hai hàng cùng tên "Kích thước 1 trang"; còn dạng `§7.5`; docstring `--tags`, `--style` hỏng chữ; `CLAUDE.md` 999 từ | `00_schema.md`
- Evals | `lint` và `promote` chưa có evals; chưa chạy 3 eval `research`; `query/evals/evals.json` cần viết lại cho khó hơn trước khi quyết lô D (vector) | `.claude/skills/`
- Ngưỡng thông báo `--graph` | là số tạm; `index.md` gán nhóm theo mục cũ, nhóm "Công cụ và cơ chế vận hành chính sách tiền tệ" nên tách | —
- Câu "văn bản chưa nạp vào wiki" | đã bỏ ở `b02-loans-to-customers-gross`; quét các trang khác theo mục D | —
- Hook `--guard-sources` | chưa thử với lệnh ghi thật vào `01_sources/` | —
- Thử nghiệm đồ thị | người dùng chưa mở `Claude outputs/graph-map-alm.html` và `Claude outputs/query-workspace/iteration-1/review.html`; chưa xuất báo cáo research cho bốn nhóm lô C | `Claude outputs/`
