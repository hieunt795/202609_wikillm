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
- `downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade` | ⚠️ Conflict (lint 2026-12-10 K1, nguồn nghiêng về 40.56; K2–K4 là ba Conflict B02/B04 ở trên): ghi "40.51, 40.52 and 40.56" (40.51 FAQ2) và "…40.55" (40.52 FAQ6) | `LCR_normalized` d.1070–1072 và d.1098–1100
- Các trang LCR | giữ hay bỏ câu minh hoạ ngoài nguồn (150/100, repo 7 ngày, chênh phí 25 điểm cơ bản…) | —
- Ba commit sửa văn phong `8c32c43`, `51d5c3c`, `b8ee3d6` | áp hay không | —
- Phần TT83 người dùng cho dừng | nạp tiếp (Đ16 trước, Đ8 chỉ khi cần) hay ghi `bỏ qua:` vào state file để `--coverage` thôi báo; còn: Chương I Đ5, 7, 8, 10; Chương II Đ11–16; Chương IV Đ64–73; Chương V Đ75; Phụ lục I | `03_state/`
- `_inbox.md` mục [2026-10-10] | ngoại lệ ingest văn bản quy phạm (mỗi điều một node) chưa quyết; TT50, TT83 vẫn ingest như nguồn thường | `_inbox.md`
- `b02-provision-for-other-on-balance-sheet-assets → b02-provision-for-loans-to-customers` | link mất ngoài dự kiến; thêm lại hay không | —
- Vế phải công thức trên 3 trang B04 | còn mã chỉ tiêu (`\text{B.VIII}`, nhãn `\underbrace` như `IX.1`) và `\sum \text{Dòng } k`; đổi hay không | —
- Mục log 2026-11-19 22-40-17 | ghi op `query` (thêm dạng max vào hai trang phái sinh B02); §12 không có op riêng; đổi thì ghi mục đính chính | `log.md`
- Ba file bản thử trong `Claude outputs/` | xoá hay giữ: `wiki_graph.py`, `relations-draft.tsv`, `graph-snapshot.json` | —
- `option-1-counts-a-fee-based-committed-central-bank-liquidity-facility-as-hqla` | tách câu 31.42 (khoảng 110 từ, sáu nhóm yếu tố) thành nhiều câu hay không | `LCR_normalized` d.658–667
- `unsecured-wholesale-funding` | thêm câu so sánh hay không: TT50 khoản 4b chỉ tính quyền mua lại của ngân hàng khi đã thông báo, Basel 40.20 tính cả khi thị trường kỳ vọng mua lại | LCR d.883, TT50 d.1416–1424
- `tt50-sets-intraday-liquidity-duties-while-basel-srp50-sets-supervisory-measurement-tools` | câu mở đầu còn nói về LCR, chưa nêu ý cốt lõi theo title (§7 luật 2); thêm câu mở đầu hay không | —
- Memory `name-the-principle-and-its-document` | sửa 6 lần "Nguyên tắc N" của bcbs144 trên 5 trang (`principles-for-sound-…` ×2, `banks-must-be-able-to-return-collateral-…`, `hqla-operational-requirements`, `intraday-liquidity`, `tt50-sets-intraday-liquidity-duties-…`)? 57 lần nhắc lại "Principle N" trơn trên 28 trang: sửa hết hay nới quy tắc (bắt buộc ở lần nhắc đầu trang)? Áp cho "nguyên tắc 1, 2, 3" của LCR31 ALA trên 3 trang không? | —
- `liquidity-risk-tolerance` | thêm link sang trang Principle 14 (`supervisors-regularly-assess-…`) ở câu cuối hay không | bcbs144 d.113

## B. Review

- Đổi title 2 trang bcbs144 bị giữ lại khi review (đề xuất ở `_inbox.md` 2026-12-13): `intragroup-liquidity-limits-contain-transfer-constraints-and-reputational-contagion`, `funding-stickiness-is-assessed-for-wholesale-providers-and-retail-deposits` | duyệt rồi review lại
- B04 dòng 09–22 | đối chiếu lại cột cách lấy số; cùng kiểu lỗi đã gặp ở B02: câu nối bỏ điều kiện, chữ "cấp TK", danh sách thuyết minh chép thiếu | d.2205–2375
- Trang `vbhn04_2022_sbv` chưa `reviewed` | khoảng 47 B04, 22 B03, 6 B05; soát: câu suy luận không chú thích trong đoạn claim, link đúng chủ đề nhưng sai trang, bảng tóm tắt bỏ điều kiện "không bao gồm…", chú thích trỏ vào vùng `bỏ qua` (B04 gián tiếp d.2584–3129) | —
- Trang mới phiên 2026-11-20 chưa `reviewed` | `vamc-special-bonds`, bảng thay đổi vốn chủ sở hữu, tài sản bảo đảm, bên liên quan, định lại lãi suất, kỳ đáo hạn, báo cáo bộ phận, `b05a-…`, `condensed-…` (dòng XI–XII B03b), `foreign-currency-position` | —
- Trang TT83, IRRBB, ICAAP, ALM/ALCO, ba tuyến, đòn bẩy chưa `reviewed` hoặc `reviewed` cũ hơn `last_updated` | gồm 13 trang TT83 (2026-11-15), 5 + 40 trang của hai phiên 2026-11-18, 7 trang ICAAP, 4 trang đòn bẩy, hai trang NSFR phái sinh có thêm câu nối sau review; điểm agent tự rút cần soát nằm ở handoff `2026-11-21-2158` mục "Từ phiên …" | handoff cũ
- 13 trang LCR chưa `reviewed` | 5 trang mới phiên 2026-12-08 (`hqla-insufficiency-evidence-…`, `hqla-insufficiency-must-stem-from-…`, `jurisdictions-adopting-option-2-…`, `jurisdictions-adopting-option-3-…`, `alternative-liquidity-approach-supervision-…`) và các trang LCR31 sửa cùng phiên; 7 trang LCR31, `alternative-liquidity-approaches`, `sharia-compliant-banks-…`, bốn trang tổng quan LCR; người dùng nói chưa cần vội; thêm `lcr-stress-scenario-…` và ba trang tách từ `repo-specialness-…` | —
- `securities-lending-programmes-and-central-bank-collateral-swaps` | "giữa các bên thị trường" không có ở đoạn 40.46 | d.917
- `unencumbered-assets` | chưa `reviewed`; phiên 2026-11-29 chỉ thêm link sang chỉ tiêu SRP50 | `LCR_normalized` d.207–241
- `tt50-and-basel-hqla-operational-requirements-…` | điểm khác thứ ba: Basel 30.18 "không mâu thuẫn trực tiếp" với chiến lược, TT50 Đ20 khoản 2d "kể cả khi mâu thuẫn trực tiếp"; xác nhận TT50 cố ý hay lỗi soạn; title chỉ nêu phép thử bán định kỳ | LCR d.223, TT50 d.685
- Trang `basel_srp50` (2026-11-29) | `reviewed_by: model` do chính model viết trang; muốn kiểm độc lập thì đọc tay hoặc cho dùng `source-verifier` | `basel/Liquidity/`
- Trang sửa 2026-12-08 chưa review lại | trang mới `tt50-level-2b-adds-foreign-public-sector-debt-and-requires-every-group-to-be-listed` (tách từ `level-2b-assets`); `level-1-assets`, `level-2a-assets`, `level-2b-assets`, trang trần 40%/15%, `the-sbv-may-apply-…`, `restricted-use-…`, `high-quality-liquid-assets-hqla`, `concentration-risk` có `last_updated` mới hơn `reviewed` | —
- Trang LCR40 sửa phiên 2026-12-08 tối chưa review lại | 2 trang mới `regulatory-funding-ratios-measure-only-a-slice-…`, `operational-deposit-excess-balances-are-treated-as-non-operational-deposits`; `prime-brokerage` (stub → draft); các trang LCR40 cụm A có `last_updated` 2026-12-08 mới hơn `reviewed`; câu 40.39 trên `deposits-within-cooperative-bank-networks-…` viết theo cách đọc người dùng chốt | `log.md` 2026-12-08
- Trang LCR40 sửa phiên 2026-12-09 chưa review lại | 21 trang trong `git status` (LCR40.42–40.74), phần lớn chỉ sửa chú thích; 10 trang nâng `last_updated` 2026-12-09 | `log.md` 2026-12-09
- `downgrade-triggers-require-liquidity-…` | câu "Giả định hạ 3 bậc khớp với một hệ quả của kịch bản căng thẳng LCR" không có chú thích | —
- `forward-repos-and-unsettled-trades-…`, `securities-lent-or-borrowed-unsecured-…` | lượt 40.74 chỉ kiểm dải dòng chú thích, chưa đọc lại thân bài | `LCR_normalized` d.1239–1273
- Trang so sánh TT50–SRP50 | kết luận "TT50 không định nghĩa chỉ tiêu, không nêu báo cáo trong ngày" mới đối chiếu khoản 6 Điều 14, chưa rà phần khác của TT50 | TT50 d.493–521
- Trang enrich bởi research TT50–Basel (2026-12-10) | 15 trang TT50 dòng ra, dòng vào có thêm câu so với Basel LCR40 và 4 trang analysis mới `tt50-copies-basel-…` chưa `reviewed`; `contractual-disbursement-…-in-tt50` 974 từ, không thêm câu | `Claude outputs/research-2026-12-10-tt50-vs-basel-lcr-run-off-S1..S4.md`
- `haircut`, `run-off-rate`, `deposit-insurance` | stub → draft 2026-12-10, chưa `reviewed` | `log.md` 2026-12-10 21-37-18
- Trang bcbs144 | Principle 1–10 đã review (P1–9: 2026-12-13, 47 trang đạt); còn 5 trang: `principles-for-sound-…` và `correspondent-banking` chờ SRP50 (chú thích dẫn file đã mất), `downgrade-triggers-…` chờ ⚠️ Conflict; `contingency-funding-plan` có `reviewed` cũ hơn `last_updated` | `log.md` 2026-12-13 21-22 → 21-34

## C. Ingest

- `19_VBHN_NHNN_2026_He_thong_tai_khoan_ke_toan.pdf` | đăng ký manifest và ingest để có tên tài khoản cho node B02, B03; có dòng TK 486 ở `_inbox.md` | `01_sources/vietnam-regulator/accounting/`
- Thông tư 14/2025/TT-NHNN | chưa đăng ký manifest; cấu phần vốn, vốn cấp 1, hệ số rủi ro, định nghĩa vỡ nợ, CCF, PFE; thư mục có cả bản gốc và bản chuẩn hóa, bỏ bản gốc trước khi ingest | `TT14_2025_SBV/`
- Văn bản ngoài TT50 cần ingest | TT 41/2016/TT-NHNN (sửa đổi bởi 22/2019, 22/2023); khoản 9 Phụ lục II thông tư vốn (Điều 25 khoản 1); chế độ báo cáo thống kê (Điều 22 khoản 4); phân loại tài sản có/CIC (Phụ lục I phần C mục I) | `_inbox.md`
- Chunk TT50 chưa ingest | Đ4–5 (d.141–194); Đ6–7 (d.195–258); Đ9–11 (d.277–372); Đ12 LDR (d.373–440); Đ28–29 (d.955–1012); Đ30, 32, 33, 35, 36, 38 (d.1013–1132); Phụ lục IV công bố (d.2282–2310) | `--coverage`
- Basel NSF, LEV, IRRBB-d368 | chưa ingest, chưa kê manifest; 12 khái niệm ALM chờ; khi nạp IRRBB so tham số Phụ lục V (Bảng 2–6) với Basel; `BaselFramework.md` ghi `bỏ qua` phần LCR trùng (d.14570 trở đi) | `_inbox.md`
- Nguồn chưa kê manifest | `basel/BaselFramework/BaselFramework.md`, `basel/IRRBB-d368/d368_irrbb.md`, `basel/LEV/LEV.md`, `basel/NSF/NSF.md`, `Clippings/ALM P11 TT50(P4)…`, `vietnam-regulator/alm/ftp_transmission_analysis.md`, `TT14_2025_SBV/14_2025_TT-NHNN.md`, `…_normalized.md`, `VAB - Phương pháp luận FTP/VAB - Phương pháp luận FTP.md` | `03_state/_sources_manifest.md`
- `tata_bank_alm` | 15 mục chưa phủ (Ch.1, Ch.2 cụm A và B, Ch.3, Ch.5, Ch.6) | `--coverage`
- Bản kê sau đợt chuyển PDF→md (2026-12-06/07) | lint 2026-12-10 G1 đã kê lại LQ10, LQ20, ssm-list2019; `--verify-sources` còn 4 lệch/thiếu, 32 chưa kê. Chi tiết cũ: 2 LECH (LCR đã cập nhật 2026-12-07; còn `EBA-Guidelines-on-Liquidity-Buffers_normalized.md`, `ssm-ilaap-guide-201811_normalized.md`: người dùng đã chép bản sửa chú thích BẢNG, cập nhật SHA/byte); THIẾU đường cũ `basel/ICAAP-…pdf`, `SRP-50-basel-framework-SRP50_normalized.md`, `LQ10-….md`, `LQ20-….md`, `05. Stress Testing/ssm-list2019-methodological-note_normalized.md`; khoảng 25 file `_normalized.md` và PDF mới trong `alm/`, `imf_macro_accounting/`, `tata_bank_alm/` đang CHUA KE | `03_state/_sources_manifest.md`
- `--verify-sources` 2026-12-12 | vẫn THIẾU SRP50 `_normalized`, `basel/ICAAP-…pdf` (nay ở `alm/`); LECH byte EBA Liquidity Buffers, ssm-ilaap (số dòng giữ nguyên); thêm NSFR, LCR FAQ, intraday, MBI, 2023 banking turmoil, NMD literature CHUA KE: người dùng xác nhận rồi kê lại ở lint | `--verify-sources`
- Bản sửa chú thích BẢNG chưa chép | `NSFR-basel-framework-standard-NSF_normalized.md`, `SRP-50-Liq-…-81531_normalized.md` trong `Claude outputs/fix-bang-2026-12-07/` (kiểm lại cả 5 đã chép đủ chưa) | `Claude outputs/fix-bang-2026-12-07/`
- `bcbs144` Introduction | d.1–42 chưa ingest; các chunk còn lại đã phủ | `--coverage bcbs144`
- `bcbs144` Principle 11–17 | ingest lại theo dạng [2026-12-14] (§7 luật 4): thân bài viết lại có chú thích, cuối trang sau `---` là khối nguyên văn + "Dịch:", không có "Ý nghĩa:", field `quotes:`. Mẫu điều phối `Claude outputs/ingest_proposals/MASTER_PROPOSAL.md` (Principle 1–9, xong 2026-12-13) dùng được cho cách chia chunk và gộp, không cho dạng trang; trang mẫu dạng mới: `collateral-position-management` (`decisions.md` [2026-12-14]). ≤ 15 trang mỗi lượt; ước số từ khi chia trang cần ước lại cho dạng mới; chép nguyên văn bằng script, `--quotes` phải sạch | `03_state/bcbs144.md`
- Trang cũ của nguồn chuẩn mực (`basel_lcr`, `basel_srp50`, `tt50_2026_sbv`, `tt83_2025_sbv`, `vbhn04_2022_sbv`) | đổi sang dạng [2026-12-14] khi review hoặc ingest lại (§7 luật 4); 27 ứng viên trích dẫn lệch nguồn trên 20 trang cũ (phần lớn VBHN04: chữ hoa, cụm viết tắt) | `--quotes`
- 56 trang có đoạn mở bằng "Ý nghĩa:" (đếm 2026-12-14), dạng nguyên văn trước [2026-12-14] (bcbs144 Principle 1–10, vài trang LCR, SRP50, TT50) | nguyên văn, "Dịch:", "Ý nghĩa:" xen trong thân bài; vẫn hợp lệ, đổi sang dạng mới khi review hoặc ingest lại; trang mẫu `collateral-position-management` đã được duyệt trong chat 2026-12-14 nhưng chưa ghi | `grep -l "^Ý nghĩa:" 02_wiki/*.md`
- Hook chưa kiểm dạng [2026-12-14] | field `quotes:` khớp các khối `> "…"`, luật "khớp hai phía" (chú thích dòng tới nguồn chuẩn mực trong thân bài nằm trong dải một khối), dòng `---` trước khối nguyên văn | `.claude/hooks/validate_wiki_page.py`
- `bcbs144` bản cũ | `bcbs144-principles-sound-liquidity_normalized.md` (676 dòng) trong `alm/` trùng bản đã kê, không được trích; xoá hay giữ (người dùng tự làm, agent không sửa `01_sources/`) | `03_state/_sources_manifest.md`
- Bản trùng trong `alm/01. Liquidity & Funding Risk/` | `intraday-ECB-ssm…_normalized.md` trùng `ECB-ssm…_normalized.md` (PDF cũ `intraday-ECB…pdf` đã bỏ); `Claude outputs/EBA-Guidelines-on-Liquidity-Buffers_normalized.md` (04/12, lệch dòng) khác bản trong `01_sources/`: xoá hay giữ | —
- `tata_bank_alm` bản chuẩn hoá | 44 chú thích trên 25 trang rơi vào dòng sửa nội dung (đảo 15 cặp gạch đầu dòng, Δ, 8 công thức); chạy `/review-node`, danh sách trong `Claude outputs/doi-chieu-2026-12-06-tata-bank-alm.md`; d.1551 PDF in "+" nhưng phép tính cần "−"; 6 bảng hỏng (Table 1.1, 2.1, 2.8, 2.34, 2.35, d.2958) chưa dựng lại | báo cáo đối chiếu
- `imf_macro_accounting` bản chuẩn hoá | chữ giữ lỗi OCR (≥12,7% dòng văn xuôi); bảng xoay 2.9–2.14 (d.1698–1953), Chart 3.1/3.2 hỏng; muốn sạch thì OCR lại thành bản riêng kèm bản đồ dòng | `Claude outputs/doi-chieu-2026-12-06-imf-macro-accounting.md`
- Nguồn ALM mới chuyển md chưa ingest | BCBS stress testing 201810, FSI Insight 59, LiST 2019, ICAAP 202607, EBA GL 2022/14, SRP31, SRP98, FTP FSI 10, intraday 201304/ECB 2024, MBI 201401, LCR/NSFR FAQ, 2023 turmoil, NMD review; lỗi PDF ghi trong từng `Claude outputs/doi-chieu-2026-12-06-*.md` | —
- `basel_srp50` ingest lại theo file `_normalized` | bản mới lệch dòng với 161 chú thích trên 29 trang; làm như `basel_lcr` (đã xong 2026-12-10); chặn so sánh TT50 với SRP50 (lint I7); Sound Principles đã nạp từ `bcbs144` Principle 1–17 | lint 2026-12-10 G1
- Stub chờ nguồn | `foreign-currency-position` (cách xác định trạng thái ngoại tệ, vàng; TT14 Phụ lục IV mục IV.2 d.3759–3773), `capital-adequacy-ratio-car` (chờ TT14), `large-value-payment-system-lvps`, `loan-to-deposit-ratio-ldr` (chờ Đ12 TT50); khoảng 37 stub | —
- Stub lint 2026-12-10 còn lại | S2 `interbank-market`, S4 `managed-float`, S6 `parallel-foreign-exchange-market`, S7 `money-supply`, S9 `term-premium`, S10 `modified-duration`: người dùng chỉ cho làm phần LCR; đã có đề xuất nguồn trong phiên 2026-12-10 (Bindseil 2.4 chưa phủ cho S2); S5 `large-value-payment-system-lvps` chờ `basel_srp50` | lint 2026-12-10 S

## D. Lint và hook

- `/lint` trọn bộ | chạy `--verify-sources`, `--relations`, `--coverage`; quét `grep -n "chưa nạp\|wiki chỉ\|ngoài nguồn này" 02_wiki/*.md` | —
- `--quotes` ứng viên | 10 trích đoạn tiếng Anh lệch nguồn ở 8 trang ngoài bcbs144 (vd "Bad money drives out good money", "Whatever it takes", "Free reserves targeting"): sửa cho khớp nguồn hay bỏ ngoặc kép | `--quotes`
- Hook `--style` | thêm cụm cấm "Phần sau là cách đọc của wiki" và "chưa nạp vào wiki"; gộp vào lần sửa hook theo batch | `.claude/hooks/`
- Link chưa có loại | khoảng 3.800/6.500; tỷ lệ link mạnh khoảng 12%, dưới mục tiêu 15–30%; kiểm "tổng quan nhóm đã cũ" trong `--relations` chưa cài; loại quan hệ là phán đoán của model, chưa ai soát | `--relations`
- Trang vượt ngưỡng từ | `multitiered-irrbb-regulatory-framework-…` (1.236 từ, tách chuỗi CRD và CRR), `supervisory-irrbb-reporting-…` (đoạn 730 từ), `supervisory-outlier-test-…` (1.144 từ), trang tổng B05 (gần 1.000 từ) | `--size`
- `level-1-assets` 1.062 từ | người dùng quyết giữ, không tách (2026-12-08); lint bỏ qua mục này | `--size`
- Thiếu link, backlink | hub TT83 chưa link cụm ALM (`tt83-alm-unit-…`, ALCO) và ICAAP, Chương III chưa nối ICAAP; hai trang IMF `consolidation-nets-out-…`, `foreign-currency-items-in-monetary-statistics-…` chưa backlink về trang mới | —
- `--coverage` | 74 chunk `[x]` còn 247 mục chưa phủ, quyết định [2026-09-26] hạ về `[~]` chưa thực hiện; B04 báo 47% vì vùng `bỏ qua`; dải chú thích rộng làm báo sai | `decisions.md`
- Lỗi bản chuyển đổi VBHN 04 | "Điền 11" (d.349), ngoặc kép thừa Điều 3a (d.108), tên cũ "Bảng cân đối kế toán giữa niên độ" (d.148), "[^77]7" ở B.I, "được và được" ở lợi thế thương mại cột (6), XII.5 thiếu ô cột (6), "hành chính" thay "hoàn chỉnh" ở chú thích (3), tiêu đề "Báo cáo TTHC" ngoại bảng, "Vl" thay "VI" ở B03 | d.1961 và các dòng trên
- Tính hiện hành VBHN 04 | căn cứ là Luật TCTD 1997, Luật Kế toán 2003; chưa đối chiếu sau Luật TCTD 2024 | —
- Hook `--size <trang>` | phải truyền tên trang trần; truyền đường dẫn `02_wiki/….md` thì in "0 trang >…" mà không báo lỗi tham số; đề xuất báo lỗi khi không khớp trang nào. `--coverage` tính cả heading và `<!-- p.N -->` vào mẫu số; đề xuất loại ra, chờ duyệt | `.claude/hooks/validate_wiki_page.py`
- `supervisors-regularly-assess-…` (Principle 14 bcbs144) | 944 từ; tách trước khi thêm claim | `--size`
- Cờ `--style` có sẵn | `contingency-liquidity-and-embedded-optionality-require-specialized-ftp-add-ons`, `supervisory-stress-testing-provides-forward-looking-macroprudential-evaluation` ("trụ cột"), vài trang IRRBB ("nên", in đậm, G4) | `--style`
- `hqla-operational-requirements` | thân bài sát 1.000 từ; tách trước khi thêm claim | `--size`
- `operational-deposits` | 963 từ, đoạn cuối đúng 250 từ; tách phần 40.31–40.32 trước khi thêm claim | `--size`
- `LCR.md` cũ cắt giữa câu ở d.758 và d.940 | kiểm lại đoạn tương ứng trên `_normalized` (công thức 30.38–30.39 đã có đủ trong bản chuẩn hoá, trang trần 40%/15% đã sửa 2026-12-08) | `LCR.md` d.758, d.940
- `repurchase-agreement` | khai `bindseil_monetary_policy`, `cargill_central_bank_policy` trong `sources:` nhưng không còn claim dẫn hai nguồn này | `_inbox.md`
- `decisions.md` | thiếu quyết định "tối thiểu là dạng chỉ tiêu, không đánh Conflict" (ba chỗ LCR99 ghi 10%, 50%, 0–5% so với LCR40) | `decisions.md`
- B02 hai node mất câu nối B04 | `b02-interest-and-fees-receivable`, `b02-interest-and-fees-payable` (dòng tương ứng chỉ có ở gián tiếp) | —
- 41 "LINK MẤT" của `--graph` so với HEAD trước merge | chưa kiểm từng link; nhiều khả năng do lint remote gỡ; đối chiếu diff `origin/main`; `--graph` chưa nhận ra đổi tên trang | —
- Lint lượt tới, từ research S1–S4 | `lcr-cash-inflows-count-contractual-receivables-…` ghi "do từng nước" → "quốc gia, khu vực"; xoá mục `_inbox.md` "Phụ lục I phần B lượt B2" (cả hai việc đã xong); cờ "nên" có sẵn trên vài trang Basel LCR40; I10 còn: cập nhật `total-expected-cash-outflows` | báo cáo research S1–S4
- Backlink trang Principle 10 mới | ~15 trang đích (`run-off-rate`, `haircut`, `secured-funding`, `contingency-funding-plan`…) chưa link ngược về 5 trang giả định/cú sốc; mỗi trang mới đã có backlink từ trang cha | `--backlinks`
- Trang vượt ngưỡng `--size` đã được người dùng chấp nhận (ingest bcbs144 P1–9) | senior-management 1.672, FX 1.414, pricing 1.195, banks-own 1.090, pro-forma 1.066, stickiness 1.029, entity 1.019, market-access 1.017 từ; đoạn nguyên văn 79 (276 từ); lint không cần tách lại | `--size`

## E. Vặt

- `README.md:27` | danh sách skill thiếu `research` | `README.md`
- `.claude/docs/luong-van-hanh.html` | chưa có lệnh đồ thị và luật quan hệ, còn ghi "§1–§12", "Đọc schema: Không" cho query | —
- Schema và skill | `ingest/SKILL.md:13` ghi "(§1–§12)"; §4 có hai hàng cùng tên "Kích thước 1 trang"; còn dạng `§7.5`; docstring `--tags`, `--style` hỏng chữ; `CLAUDE.md` 999 từ | `00_schema.md`
- Evals | `lint` và `promote` chưa có evals; chưa chạy 3 eval `research`; `query/evals/evals.json` cần viết lại cho khó hơn trước khi quyết lô D (vector) | `.claude/skills/`
- Ngưỡng thông báo `--graph` | là số tạm; `index.md` gán nhóm theo mục cũ, nhóm "Công cụ và cơ chế vận hành chính sách tiền tệ" nên tách | —
- Câu "văn bản chưa nạp vào wiki" | đã bỏ ở `b02-loans-to-customers-gross`; quét các trang khác theo mục D | —
- Hook `--guard-sources` | chưa thử với lệnh ghi thật vào `01_sources/` | —
- Thử nghiệm đồ thị | người dùng chưa mở `Claude outputs/graph-map-alm.html` và `Claude outputs/query-workspace/iteration-1/review.html`; chưa xuất báo cáo research cho bốn nhóm lô C | `Claude outputs/`
