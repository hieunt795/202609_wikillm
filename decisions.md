# Decisions

> Lý do các quyết định thiết kế. `log.md` chỉ ghi *chuyện gì đã xảy ra*; file này ghi *vì sao*. Quyết định nào đã có lý do đầy đủ trong `00_schema.md` thì ở đây chỉ trỏ tới mục đó, không chép lại.
>
> Định dạng: mỗi quyết định là 1 mục `## [YYYY-MM-DD] <tiêu đề>`, gồm *Quyết định* · *Lý do* · *Thay cho* (nếu có). Quyết định bị đảo thì thêm mục mới trỏ về mục cũ, không sửa mục cũ.
>
> Bản log dài trước 2026-09-15 (chứa lập luận gốc của các mục 2026-09-12 → 2026-09-14): `git show e2adb7a:log.md`.
>
> Từ 2026-09-17, mục cũ ghi "Lý do: `00_schema.md` §X" được hiểu là tiểu mục §X của mục *[2026-09-17] Lý do dời từ `00_schema.md`* bên dưới; bản schema còn lý do: `git show 812200a:00_schema.md`.

## [2026-09-24] Mở rộng C1/B1, thêm D3 cho writing-style; tách references/

- **Quyết định:** Mở rộng nội dung rule C1 (chủ thể cụ thể) và B1 (quota động từ sáo) để làm rõ định nghĩa; thêm rule D3 (tiếng Anh trong văn bản tiếng Việt) với cảnh báo dịch sai; tạo thư mục `references/` trong `writing-style` để chứa chi tiết, ví dụ, danh sách (progressive disclosure). Giữ nguyên số ID rule, chỉ mở rộng nội dung ngắn gọn trỏ link.
- **Lý do:** Audit skill writing-style (2026-09-24) phát hiện 3 vấn đề ưu tiên cao: (1) C1 không rõ loại chủ thể nào tính là "cụ thể" — gây áp dụng không nhất quán; (2) B1 không định nghĩa phạm vi tính "toàn văn bản" — dễ misinterpret khi ingest; (3) thiếu rule về tiếng Anh → không ngăn tái diễn lỗi dịch nghiêm trọng "sterilization → tiệt trùng" (y học sai, đã sửa 8 file wiki trong audit 2026-09-23). Progressive disclosure (tách chi tiết sang `references/`) giúp (a) SKILL.md giữ gọn dễ đọc, (b) cập nhật danh sách/ví dụ mà không động SKILL.md → bảo vệ prompt cache, (c) model chỉ load chi tiết khi cần. Tiền lệ đầu tiên dùng thư mục `references/` trong project.
- **File thay đổi:** `.claude/skills/writing-style/SKILL.md` (C1/B1/D3 mở rộng, +6 dòng so với 158 dòng gốc → ~164 dòng), `.claude/skills/writing-style/references/subject-guidelines.md` (mới), `.claude/skills/writing-style/references/hollow-verbs.md` (mới), `.claude/skills/writing-style/references/vietnamese-translation-errors.md` (mới, seed 1 case xác nhận).

## [2026-09-14] Thêm mục `## Sources` vào `index.md`
- **Quyết định:** bảng trạng thái cấp nguồn ở đầu `index.md`, cập nhật mỗi lượt ingest kể cả lượt không tạo trang.
- **Lý do:** trước đó muốn biết nguồn nạp tới đâu phải diễn giải lại văn xuôi trong `log.md`.

## [2026-09-14] Trạng thái ingest nằm ở `03_state/`, không đặt cạnh nguồn
- **Quyết định:** lớp thứ tư `03_state/`, luật `01_sources/` bất biến không ngoại lệ. Lý do đầy đủ: `00_schema.md` §10.
- **Thay cho:** file `_ingest_state.md` đặt trong `01_sources/` (đã hoàn nguyên cùng ngày — tiền tố `_` không phân biệt được nguồn với không-nguồn, vì `Modern Money Mechanics` đã có sẵn 15 file `_page_*.jpeg`).

## [2026-09-14] Ngưỡng nguồn dài: > 120 KB hoặc > 1.200 dòng
- Lý do và lý do không dùng số heading: `00_schema.md` §10. Ngưỡng đặt ở schema chứ không ở skill vì nó quyết định nguồn có state file hay không — là thuộc tính data model.

## [2026-09-14] Chú thích vị trí cho claim từ nguồn dài, không backfill
- Lý do: `00_schema.md` §7 luật 5. Nợ backfill theo dõi ở `_inbox.md`.

## [2026-09-14] Thêm `_inbox.md`
- Lý do `status: stub` không thay được vùng capture: `00_schema.md` §11.

## [2026-09-14] Lint có tiêu chí *Nhiễu OCR còn sót*
- 6 họ mẫu, đối chứng ngược bắt 8/9 lỗi thật của nguồn IMF; giới hạn đã biết ghi trong `lint/SKILL.md`.

## [2026-09-14] `reviewed:` là trường tuỳ chọn, không có tiêu chí lint
- Lý do: `00_schema.md` §9 mục *`status` không đo việc người dùng đã đọc qua*.

## [2026-09-14] Không đưa `01_sources/` lên GitHub; bù bằng bản kê SHA-256
- **Lý do:** repo public, nguồn là ấn phẩm IMF có bản quyền. Chú thích §7.5 trỏ tới số dòng nên cần checksum để người clone kiểm chứng được: `03_state/_sources_manifest.md`. `.claude/` được commit vì hook và skill là đặc tả thực thi.

## [2026-09-15] Rollback toàn bộ về `e2adb7a`
- **Quyết định:** bỏ lượt ingest Ch.1 + Ch.3 (117 trang), giữ ở tag `ch3-snapshot`.
- **Lý do:** người dùng chọn làm lại từ bản 51 trang. Chi tiết audit bản 117 trang: `Claude outputs/audit-2026-09-15.md` (không commit).

## [2026-09-15] Lấy lại riêng hook từ `ch3-snapshot`
- **Quyết định:** chỉ phục hồi `.claude/hooks/validate_wiki_page.py` (có `--all`, bắt link chết, `sources` rỗng, trang mồ côi, §7.5 theo `last_updated`); không phục hồi nội dung Ch.3, không phục hồi các thay đổi §2/§5 của commit đó.
- **Lý do:** hook cũ cho qua trang có link chết và `sources: []` (đã thử). Các thay đổi §2 (*ưu tiên lý luận trước tường thuật*) và §5 (*ba phép kiểm, bỏ tiêu chí độ dài*) là chính sách nội dung gắn với lượt ingest Ch.3 — để người dùng quyết khi làm lại Ch.3.

## [2026-09-15] Định dạng log mới
- **Quyết định:** `## [YYYY-MM-DD:hh-MM-ss] <op> | <tiêu đề>` + tối đa 3 dòng; 6 op cố định; giờ Việt Nam; mục cũ không rõ giờ ghi `00-00-00`. Chi tiết: `00_schema.md` §12.
- **Lý do:** gist Karpathy dùng tiền tố `## [` để grep được; log cũ dài 431–3.779 ký tự/mục, có 10 loại động từ, kiêm cả biên bản quyết định.
- **Ánh xạ động từ cũ:** `bồi đắp` → `ingest`; `schema-batch`, `đính chính` → `schema`; `publish` → `repo`.

## [2026-09-15] Thêm operation Promote
- **Quyết định:** lint đưa ra danh sách *Đủ điều kiện `stable`* (hook sạch, outlink ≥ 1, backlink ≥ 2, không conflict, không bị flag) → người dùng duyệt → `/promote` đổi status.
- **Lý do:** §9 cũ không gán bước `draft → stable` cho operation nào nên 51/51 trang kẹt ở `draft`, kéo theo tiêu chí stale và sai vòng đời không bao giờ kích hoạt. Ngưỡng backlink ≥ 2 do người dùng duyệt.

## [2026-09-15] Ingest có bước 0: duyệt 3–5 ý chính
- **Lý do:** gist Karpathy đặt bước "đọc và bàn ý chính" trước khi ghi; audit đo được `reviewed` 0/51 và `_inbox.md` chưa từng dùng — người dùng vắng mặt khỏi vòng lặp.

## [2026-09-15] `last_updated` đo nội dung, không đo liên kết
- **Quyết định:** chỉ chèn `[[wikilink]]` vào câu có sẵn thì không nâng `last_updated` (`00_schema.md` §7 luật 5).
- **Lý do:** tiêu chí stale so `last_updated` với ngày ingest nguồn; và hook đòi chú thích §7.5 cho mọi trang có ngày từ 2026-09-14 — nâng ngày vì một cái link sẽ buộc backfill chú thích cho claim không hề đổi.

## [2026-09-15] Không tạo trang tóm tắt nguồn
- Lý do: `00_schema.md` §2.

## [2026-09-15] Title tiếng Anh, thân bài tiếng Việt
- Lý do: `00_schema.md` §3. Chốt theo thực tế 51/51 trang.

## [2026-09-15] Không tạo stub `fiscal-deficit`
- **Lý do:** audit đề xuất dựa trên đếm chuỗi "thâm hụt" (5 trang), nhưng 4/5 trang nói thâm hụt vãng lai; thâm hụt ngân sách chỉ xuất hiện ở 1 trang — dưới ngưỡng ≥ 3 trang. Tạo lại khi ingest Ch.3.

## [2026-09-15] Cho phép model tự review trang
- **Quyết định:** agent được đặt `reviewed:` qua `/review`, luôn kèm `reviewed_by: model`; người dùng đặt `reviewed_by: user`. Agent không ghi đè `user`.
- **Lý do:** người dùng chọn giao việc review cho model. Tách `reviewed_by` để trường vẫn phân biệt được *model đã đối chiếu nguồn* với *người đã đọc* — lý do gốc của quyết định 2026-09-14 (`reviewed:` chỉ người đặt).
- **Thay cho:** mục [2026-09-14] *`reviewed:` là trường tuỳ chọn, không có tiêu chí lint* — phần "chỉ người dùng đặt" bị thay; phần "không có tiêu chí lint" giữ nguyên.
- **Giới hạn đã biết:** model soát trang do model viết, không độc lập hoàn toàn; bù bằng yêu cầu đọc lại đúng đoạn nguồn và gắn chú thích §7.5 cho từng claim đã đối chiếu.

## [2026-09-15] Ch.3 chỉ ingest phần lý luận, ingest lại từ nguồn
- **Quyết định:** ingest 5 cụm lý luận A–E; bỏ qua bối cảnh tài khoá Ba Lan (d.2531–2603) và Exercises/bảng/phụ lục (d.2604–3425). Viết mới từ nguồn, không khôi phục trang từ tag `ch3-snapshot`. Duyệt ý chính từng cụm.
- **Lý do:** người dùng chọn. Phục hồi nguyên tắc §2 *ưu tiên lý luận trước tường thuật* làm căn cứ ghi trong bản đồ chunk.

## [2026-09-15] Viết lại Ch.2 từ nguồn, theo từng cụm
- **Quyết định:** viết lại toàn bộ Ch.2 thay cho ingest bổ sung hay review tiếp. Bản cũ lưu ở tag `ch2-snapshot` (commit 49efa84). Trang cũ của một cụm chỉ bị thay/xoá khi cụm đó được viết lại; giữ title cũ khi title vẫn đúng. Tách cụm A thành A1 (d.607–795) và A2 (d.797–934); chuyển d.1011–1017 từ cụm B sang C. Duyệt ý chính từng cụm.
- **Lý do:** người dùng chọn. Khoảng 39 link từ Ch.3 trỏ vào trang Ch.2 — xoá cả 51 trang một lần sẽ để lại link chết qua nhiều lượt và `--all` không sạch (ingest bước 8). Cụm A cũ vượt ngưỡng 15 trang/lượt (§4). d.1011–1017 là văn bản chính của mục *Measuring Inflation* nằm sau Box 2.3.
- **Bổ sung theo yêu cầu người dùng (cụm A1):** trang riêng cho năm khu vực phân tích (d.636–648) và stub `macroeconomic-sectors` — tương tác giữa các khu vực là trọng tâm cần phát triển (Ch.6 flow of funds); stub `net-exports`.

## [2026-09-15] Hạ `current-account-balance` về stub cho tới khi ingest Ch.4
- **Quyết định:** trang chuyển `draft → stub`, thân bài còn 1 câu định nghĩa nối tới hai đồng nhất thức đối ngoại.
- **Lý do:** người dùng chọn. Trong Ch.2, định nghĩa CAB chỉ có ở chú thích 10 (d.831); chương gốc là Ch.4 (d.3426–4529). Bước chuyển này không có trong bảng §9 — là ngoại lệ có chủ đích, trang sẽ lên `draft` khi ingest Ch.4.

## [2026-09-16] Title phủ định là hợp lệ
- **Quyết định:** bỏ luật "ưu tiên khẳng định tích cực thay vì phủ định" (§8 luật 1 cũ). Title phủ định hợp lệ khi nhận định vốn là phủ định; lint không còn flag title phủ định. Giữ nguyên `full-employment-does-not-mean-zero-unemployment` và `when-interest-exceeds-growth-a-permanent-primary-deficit-cannot-exceed-seigniorage`.
- **Lý do:** người dùng chỉ ra phủ định thường không có dạng xác định tương đương ("không ăn cơm" không đồng nghĩa "ăn cháo"); ép đổi sẽ làm sai nghĩa. "Khẳng định" trong §8 được hiểu là câu trần thuật.
- **Thay cho:** §8 luật 1 bản trước 2026-09-16.


## [2026-09-16] Thành phần có tên kinh tế riêng phải có trang wiki riêng
- **Quyết định:** áp dụng hồi tố cho toàn bộ wiki đã ingest (Ch.2–Ch.6, ~211 trang). Mọi thành phần trong một đồng nhất thức, bảng cân đối hay box có tên gọi kinh tế/tài chính thật (compensation of employees, operating surplus, private/government consumption, required/excess reserves, Treasury bills, SDR holdings...) được tách thành trang `concept` riêng, kể cả khi trang đó rất ngắn. Không tách trang cho hệ số/tỷ trọng đại số thuần tuý không mang tên riêng (trọng số tăng trưởng, $b$, $t$/$t-1$...). Chi tiết: `00_schema.md` §5.
- **Lý do:** người dùng phát hiện qua Box 2.1 (SNA: Key Aggregates) rằng nhiều đại lượng có tên riêng (W, OS, TSP, CP, CG, Y_f, TR_f...) chỉ được giải thích lồng trong câu văn của trang identity, không tra được như một node độc lập.
- **Hệ quả vận hành:** backfill là một dự án nhiều lượt, đi theo từng chương (Ch.2 trước vì vừa được rà, sau đó Ch.3–Ch.6); mỗi lượt vẫn theo ngưỡng 5–15 trang/lượt (§4) và phải chạy `validate_wiki_page.py --all` + ghi log riêng.

## [2026-09-16] §5 không có ngoại lệ mới — huỷ các "quyết định phạm vi" của backfill Batch 2–4
- **Quyết định:** mọi thành phần có tên kinh tế riêng đều có trang riêng, kể cả mục liệt kê định tính trong box (Box 3.5, 3.6, 3.7, 4.4) và khoản mục chi tiết của bảng cân đối MA/DMB (vàng, ngoại hối, SDR, tín phiếu kho bạc, tiền gửi chính phủ, CY, DD, NDA, NCG, CPS, CDMB, OIN...). Chỉ giữ hai ngoại lệ đã có ở `00_schema.md` §5 (hệ số đại số thuần tuý; đại lượng đã có trang dưới tên khác). Làm theo lượt B–D, mỗi lượt duyệt ý chính riêng.
- **Lý do:** người dùng chốt khi xử lý lint 240 trang: không đặt ngoại lệ, tìm phương án tách trang cho từng thành phần.
- **Thay cho:** các đoạn "Quyết định phạm vi (giữ nguyên, không tách trang)" trong ghi chú Backfill §5 Batch 2–4 ở `03_state/imf_macro_accounting.md`.

## [2026-09-16] Promote 188 trang không qua `/review`
- **Quyết định:** nâng toàn bộ danh sách *Đủ điều kiện `stable`* của lint 240 trang mà không chạy `/review` trước.
- **Lý do:** người dùng chọn. Hệ quả: `stable` ở lượt này chỉ có nghĩa hook sạch, đủ liên kết và không Conflict; 0/188 trang có `reviewed`.

## [2026-09-17] Reset về `38d3381`, bỏ toàn bộ việc ngày 2026-09-17
- **Quyết định:** đưa `main` về bản cuối ngày 2026-09-16 và force-push; không giữ nhánh backup. Bị bỏ: 10 commit `6287ec9` → `b1ba033` (audit skill lần 1 với đổi tên `review-node` và cờ `--backlinks/--ocr/--now`; trường `school`; source id; ingest Bindseil Intro–Ch.13 và Capitalism and Freedom Ch.II–V, IX; lint 479 trang). Các commit này chỉ còn trong reflog máy cục bộ, sẽ mất khi git dọn reflog.
- **Lý do:** người dùng chọn làm lại từ bản 295 trang.
- **Lưu ý cho lượt audit sau:** một số thứ bị bỏ được làm lại có chủ đích trong batch audit v2 cùng ngày (đổi tên `review-node`, cờ hook, source id, bản kê đủ 10 nguồn). Trường `school` và nội dung ingest Bindseil/Friedman **không** được làm lại; đừng đề xuất khôi phục chỉ vì chúng từng tồn tại.

## [2026-09-17] Khôi phục CRLF cho file OCR của IMF
- **Quyết định:** đổi `Macroeconomic Accounting and Analysis IMF.md` từ LF về CRLF để khớp lại SHA-256 trong bản kê.
- **Lý do:** lúc 13:40 ngày 2026-09-17 một công cụ đã đổi ký tự xuống dòng CRLF sang LF (giảm đúng 6.065 byte = số dòng). Nội dung và số dòng không đổi nên chú thích §7.5 vẫn đúng; khôi phục CRLF cho đúng từng byte bản gốc. Người dùng duyệt việc ghi vào `01_sources/` này. Phòng ngừa: `validate_wiki_page.py --verify-sources` ở bước 0 của lint.

## [2026-09-17] Chuyển `_source_note.md` ra khỏi `01_sources/`
- **Quyết định:** ghi chú người dùng trong `01_sources/fixed_income_during/_source_note.md` (ISBN, chia phần, PDF có text layer, dự kiến file highlight) chuyển sang bản kê và `03_state/fixed_income_during.md`; file gốc xoá theo quyết định của người dùng.
- **Lý do:** giữ phép thử §3 "mọi file `.md`/`.pdf` trong `01_sources/` đều là nguồn có trong bản kê" đúng tuyệt đối, cùng lý do đã hoàn nguyên `_ingest_state.md` ngày 2026-09-14.

## [2026-09-17] Sách During là một nguồn nhiều file
- **Quyết định:** 42 file chương của *Fixed Income Trading and Risk Management* là một source id `fixed_income_during`, một state file, 42 dòng chunk; chú thích §7.5 thêm hậu tố file.
- **Lý do:** người dùng chọn. Từng file đều dưới ngưỡng nguồn dài nhưng tổng 1.112 KB / 7.300 dòng vượt ngưỡng; tách 42 nguồn sẽ làm `sources:` và `index.md` §Sources vụn theo chương, trái với cách các sách khác được khai.
- **Thay cho:** —. Quy ước chung: `00_schema.md` §10 mục *Nguồn nhiều file*.

## [2026-09-17] Đổi skill `review` thành `review-node`
- **Quyết định:** thư mục và `name:` đổi thành `review-node`; op trong `log.md` vẫn là `review`.
- **Lý do:** skill không nạp được vì description chứa `reviewed_by: model` không có nháy (YAML đọc thành mapping); tên `review` còn trùng lệnh dựng sẵn `/review` của Claude Code. Description giờ đặt trong nháy kép.

## [2026-09-17] Ingest, review-node và trang `analysis` của query áp skill `writing-style`
- **Quyết định:** khi viết hoặc sửa thân bài trang wiki, agent áp skill `writing-style` (cấp tài khoản) theo profile wiki.
- **Lý do:** người dùng chọn cho ingest và review; trang `analysis` của query là trang wiki nên áp cùng quy tắc. Câu trả lời query không tạo trang thì không bắt buộc.
- **Thay cho:** việc chưa có quyết định nào (audit v2, B16).

## [2026-09-17] Gộp `agents.md` vào `CLAUDE.md`
- **Quyết định:** xoá `agents.md`; ràng buộc 6 (cập nhật §Sources + state file mỗi lượt ingest), mẫu hai lượt và danh sách lượt bắt buộc chạy `--all` chuyển vào `CLAUDE.md`. README chỉ trỏ.
- **Lý do:** ba file lặp bảng operation và quy tắc bắt buộc, và đã lệch nhau (5 quy tắc so với 7 ràng buộc). `CLAUDE.md` là file Claude Code tự nạp nên giữ nó.

## [2026-09-17] Báo cáo lint/audit lưu ở `Claude outputs/`
- **Quyết định:** mọi báo cáo do Claude xuất ra nằm ở `Claude outputs/` (không commit), tên theo `00_schema.md` §3. Thư mục `.audit_reports/` bị bỏ; báo cáo lint 479 trang của nhánh đã reset chuyển sang `Claude outputs/lint-2026-09-17-479-discarded.md`.
- **Lý do:** preference của người dùng; lint skill trước đó không quy định đường dẫn nên log và thư mục thực tế lệch nhau.

## [2026-09-17] Hook xác định nguồn dài từ bản kê; thêm lệnh phụ trợ
- **Quyết định:** `validate_wiki_page.py` coi một nguồn là nguồn dài khi bản kê xếp "Nguồn dài" hoặc có state file, và báo `sources:` trỏ tới id không có trong bản kê. Thêm `--backlinks`, `--ocr`, `--stub-debt`, `--inbox-debt`, `--verify-sources`, `--now`.
- **Lý do:** trước đó nguồn dài chưa có state file lọt qua kiểm §7.5. Các phép đếm backlink, quét OCR, đếm nợ và lấy giờ trước đây skill bắt model tự dựng bằng grep/awk; lint từng ghi nhận grep `[[...]]` sai cả hai chiều và awk so ngày đếm sai nợ stub.

## [2026-09-17] Lint gộp *Trang stale* và *Sai vòng đời status*
- **Quyết định:** còn 11 tiêu chí; tiêu chí gộp tên *Stale chưa đánh dấu*.
- **Lý do:** hai tiêu chí cùng định nghĩa "trang `stable` có nguồn liên quan ingest sau `last_updated`".

## [2026-09-17] Bỏ `.claude/memory/`
- **Quyết định:** xoá hai file tóm tắt khái niệm Karpathy/Matuschak trong `.claude/memory/`; nguồn tham chiếu duy nhất là hai link gốc trong phần Context của Project (và README).
- **Lý do:** hai nơi cùng giữ một nội dung dễ lệch nhau; người dùng đã chọn Context dạng link để luôn đọc bản gốc. Bản cũ: `git show 812200a:.claude/memory/`.

## [2026-09-17] Lý do dời từ `00_schema.md`
Schema chỉ giữ luật; lý do dời về đây theo từng mục.
- **§2 Ưu tiên lý luận trước tường thuật:** `case` tồn tại để chống lưng cho `concept`, nên khi concept đã đủ minh chứng thì thêm case không tăng sức giải thích mà chỉ làm loãng wiki.
- **§2 Không có trang tóm tắt nguồn:** gist Karpathy tạo trang tóm tắt cho mỗi nguồn; Evergreen yêu cầu wiki hướng khái niệm, và trang "tóm tắt cuốn X" chính là *literature note* mà Matuschak xếp ngoài thang evergreen.
- **§3 Title tiếng Anh:** giữ được thuật ngữ gốc của nguồn và không phải bỏ dấu khi chuyển sang kebab-case.
- **§5 Thành phần có tên riêng:** người dùng phát hiện qua Box 2.1 rằng nhiều đại lượng có tên riêng chỉ được giải thích lồng trong câu của trang đồng nhất thức, không tra được như một node độc lập (xem mục 2026-09-16).
- **§6 Hai dạng link:** grep `[[tên-trang]]` trần bỏ sót toàn bộ link dạng `[[tên-trang|nhãn]]`, và `[[...]]` trong grep bị hiểu là bracket expression.
- **§6 Stub link:** liên kết bị hoãn sang batch sau thường mất luôn.
- **§7.4 Viết lại, không chép:** chỉ khi diễn đạt lại mới lộ ra chỗ chưa hiểu và chỗ mâu thuẫn. Đồng nhất thức viết dạng công thức vì người đọc cần nhận ra ngay và trích lại chính xác; `S − I = CAB` lẫn trong câu dễ bị đọc lướt như một cụm từ (người dùng chốt 2026-09-16).
- **§7.5 Chú thích vị trí:** `sources:` chỉ nói claim đến từ file nào; với file 849 KB, xác minh một câu phải đọc lại phần lớn nguồn. Nguồn ngắn đọc trọn lại được trong 1 lượt nên không bắt buộc. Không backfill hàng loạt để không sinh một dự án sửa 51 trang cùng lúc; nợ trả dần khi trang được sửa.
- **§7.5 `last_updated` đo nội dung:** xem mục 2026-09-15.
- **§8 Title là API:** title đứng độc lập khỏi nguồn thì trang tái sử dụng được ở ngữ cảnh khác. Title phủ định hợp lệ vì phủ định thường không có dạng xác định tương đương: "không ăn cơm" không đồng nghĩa với "ăn cháo" (người dùng chốt 2026-09-16).
- **§9 Bảng "Ai làm":** trước 2026-09-15 không operation nào sở hữu bước `draft → stable`, nên mọi trang kẹt ở `draft` và tiêu chí stale không bao giờ kích hoạt. Backlink ≥ 2 để một trang `stable` không thành mồ côi chỉ vì mất một cạnh.
- **§9 `reviewed` tách khỏi `status`:** hai trục trực giao; gộp lại sinh ô lai vô nghĩa (`stale` nhưng đã duyệt, `stub` đã duyệt) và làm bảng chuyển tiếp mất tính đơn tuyến. Tách `reviewed_by` để trường vẫn trả lời được *người dùng đã đọc trang này chưa* (lọc `reviewed_by: user`). Không có tiêu chí lint cho `reviewed:` cũ hơn `last_updated:` vì ở quy mô một người dùng nó chỉ tạo nhiễu phải bỏ qua mỗi lượt.
- **§10 Ngưỡng 120 KB:** khoảng 30k token, vẫn đọc trọn được 1 lượt nhưng chiếm gần hết ngân sách context, không còn chỗ cho bước đối chiếu với toàn bộ `02_wiki/`. Không dùng số heading: `Modern Money Mechanics` có 66 heading trong 721 dòng mà vẫn đọc trọn được.
- **§10 `03_state/` thay vì đặt cạnh nguồn:** đặt cạnh nguồn tra cứu tiện hơn một nhịp nhưng phải khoét ngoại lệ vào luật bất biến, và quy tắc bắt buộc đã có ngoại lệ thứ nhất thì sẽ có ngoại lệ thứ hai. Đánh đổi: nhớ thêm một đường dẫn, state file tự khai `file:`.
- **§10 Bản kê SHA-256:** `01_sources/` không commit (tài liệu bên thứ ba); chú thích §7.5 và bản đồ chunk trỏ tới số dòng, nên người đọc chỉ kiểm chứng được khi đối chiếu đúng bản file. Chunk bỏ qua vẫn có dòng riêng để lượt sau không tưởng còn sót. Số dòng dùng làm khoá được vì nguồn bất biến.
- **§11 `_inbox.md` tách khỏi `02_wiki/`:** mọi trang trong `02_wiki/` phải atomic hợp lệ và bị hook kiểm mỗi lần ghi; ý tưởng dang dở không thoả luật đó, không có chỗ riêng thì bị nhét bừa vào một trang hoặc mất luôn.
- **§12 Tiền tố `## [`:** theo gist Karpathy, để `grep` lấy được các mục gần nhất.

## [2026-09-23] Copy skill `writing-style` từ cấp tài khoản vào project local

- **Quyết định:** tạo bản sao `writing-style` SKILL.md vào `.claude/.claude/skills/writing-style/` (cùng cấp với `ingest`, `lint`, `promote`, `query`, `review-node`). Skill `/ingest` gọi tường minh bản local qua Skill tool trước khi viết/sửa thân bài trang wiki, thay vì chỉ nhắc tên skill cấp tài khoản.
- **Lý do:** skill cấp tài khoản nằm ngoài repo, có thể đổi hoặc không sync giữa máy/phiên; bản local đảm bảo ingest luôn áp đúng bộ quy tắc A–I đã kiểm chứng, theo dõi được qua git history.
- **Phạm vi:** chỉ sửa `ingest/SKILL.md` bước 3 theo yêu cầu người dùng. `review-node` và `query` vẫn trích dẫn skill `writing-style` cấp tài khoản như quyết định 2026-09-17 — chưa đồng bộ, cần quyết định riêng nếu sau này muốn áp toàn bộ.
- **Rủi ro theo dõi:** nếu bản cấp tài khoản được cập nhật thêm rule hoặc đổi ID, bản local sẽ lệch — cần đối chiếu thủ công khi phát hiện khác biệt.

## [2026-09-23] Sửa lỗi nesting `.claude/.claude/` và dọn file thừa

- **Phát hiện:** commit `abd8dbc` (2026-09-21) đã vô tình rename `.claude/{hooks,rules,skills,settings.json}` thành `.claude/.claude/{hooks,rules,skills,settings.json}` — lồng sai một cấp. Hậu quả: `.claude/settings.json` hook path tự tham chiếu đúng nội bộ nhưng không nằm ở vị trí chuẩn, và 6 skill chính bị harness scope riêng cho `.claude/` thay vì project-wide.
- **Quyết định:** (1) Dùng `git mv` để đưa `.claude/.claude/*` lên `.claude/` (rename-tracked, giữ lịch sử); sửa path tự tham chiếu trong `settings.json`, 5 SKILL file, và rule `source-management.md`. (2) Xoá `.claude/CLAUDE.md` (duplicate), giữ root `CLAUDE.md` (có session status) làm bản chính thức. (3) Archive `CLAUDEV4_1.local.md` và `CLAUDE_RULES_REPORT.md` vào `.claude/archive/`. (4) Sửa root `CLAUDE.md:65` path `log_questions.py` → `Claude outputs/log_questions.py`.
- **Lý do:** lỗi nesting gây mất chức năng, không chỉ tổ chức. Skill bị scope sai khiến lệnh cốt lõi có thể không xuất hiện bình thường.
- **Rủi ro:** không có — all changes là git mv + path updates. Kiểm chứng: 0 ref tới `.claude/.claude/` còn lại ngoài log; hook chạy được; skill project-wide.

## [2026-09-23] Bỏ trạng thái phiên khỏi `CLAUDE.md`

- **Quyết định:** xoá mục "Trạng thái phiên làm việc" (~35 dòng) khỏi root `CLAUDE.md`, thay bằng 1 dòng trỏ tới handoff mới nhất + `index.md` §Sources. Hai quy tắc định dạng còn dùng lâu dài (`sources:` inline list; bullet không mở đầu bằng `[[wikilink]]`) chuyển vào mục "Nhắc nhanh về trang wiki".
- **Lý do:** `CLAUDE.md` nạp vào mọi lượt của mọi session; trạng thái phiên trùng với `.claude/session_handoffs/` và đã lỗi thời (còn ghi Part One trong khi handoff 14:32 đã xong Part Two). Người dùng duyệt để tối ưu token.
- **Ch.17 `fixed_income_during`:** năm thời kỳ lịch sử được tách thành trang atomic xoay quanh cơ chế thất bại chính sách (policy failure) và xung đột thể chế, không tường thuật sự kiện — chuyển từ `CLAUDE.md` sang đây.

## [2026-09-23] `/query` lượt đắt luôn gọi `--backlinks` cho trang cốt lõi

- **Quyết định:** với mỗi trang trực tiếp liên quan tới câu hỏi (không phải mọi trang mở rộng qua outlink), lượt đắt của `/query` luôn gọi `validate_wiki_page.py --backlinks <trang>` bên cạnh việc đi theo `[[wikilink]]` outlink, rồi triage kết quả bằng tên file như lượt rẻ. Áp dụng mọi lượt, không chỉ khi outlink có vẻ chưa đủ.
- **Lý do:** ingest chỉ *yêu cầu* backlink 2 chiều khi tạo/sửa trang (§6), không đảm bảo mọi trang cũ tuân thủ đủ — một trang B có thể trỏ vào A mà A không có outlink ngược lại B, khiến đi outlink từ A không bao giờ thấy B. `--backlinks` là lệnh CLI rẻ (không tốn token đọc file), nên chạy đều mỗi lượt rẻ hơn việc dựa vào phán đoán chủ quan "outlink có vẻ thiếu" — người dùng chọn phương án luôn chạy để nhất quán.
- **Phạm vi:** chỉ sửa `query/SKILL.md` bước 3; không đổi lượt rẻ, không đổi `00_schema.md` (không phải thay đổi data model).

## [2026-09-23] `/query` — 3 kỷ luật mượn từ `anthropic-skills:deep-research`

- **Quyết định:** sau khi đọc trực tiếp `SKILL.md` thật của `deep-research` (kiến trúc coordinator → N subagent song song → report writer) và so với `query/SKILL.md`, thêm 3 kỷ luật không cần subagent: (1) bước 3 giới hạn đúng 1 vòng mở rộng qua outlink/`--backlinks` mới phát hiện, không đệ quy vòng 2; (2) bước 2 thêm hướng dẫn hỏi làm rõ khi thuật ngữ Việt có ≥ 2 cách dịch Anh không tương đương nghĩa, chỉ hỏi khi lựa chọn sai đổi hẳn kết quả; (3) bước 5 thêm dedup `grep -l "^type: analysis" 02_wiki/*.md` trước khi tạo trang `analysis` mới, theo đúng mẫu `ingest` bước 2.
- **Lý do:** deep-research giới hạn cứng "chỉ 1 vòng bổ sung" để tránh phình chi phí/độ trễ vô hạn — `/query` vừa thêm `--backlinks` (mục trên) nhưng chưa có cap, có thể đệ quy không giới hạn. Deep-research có bước hỏi làm rõ trước khi nghiên cứu khi thuật ngữ mơ hồ — `/query` mới chỉ cảnh báo rủi ro dịch Việt→Anh, chưa có hướng dẫn khi nào nên hỏi lại. Deep-research kiểm trùng thư mục báo cáo trước khi tạo report mới — `/query` bước 5 (tạo `analysis`) chưa có bước tương đương, khác `ingest` vốn luôn dedup trước khi tạo trang.
- **Không mượn:** cơ chế fan-out song song qua subagent (giá trị cốt lõi của deep-research) — đụng quy tắc bắt buộc CLAUDE.md global "không tự động spawn agent/subagent"; `/query` giữ nguyên thiết kế đơn luồng vì corpus là kho đóng đã ingest, không cần đi tìm nguồn mới.

## [2026-09-23] Thêm skill `/research` và op thứ 8 `research`

- **Quyết định:** thêm `.claude/skills/research/SKILL.md`, gộp 3 chức năng (tổng hợp/đối chiếu nội bộ nhiều trang, bổ sung claim từ nguồn đã ingest, đánh giá gap tri thức theo cluster chủ đề). Ghi log bằng op mới `research` — không tái dùng `query`/`review`/`lint`. Sửa `00_schema.md` §2 (Taxonomy `analysis`: Query, Research), §4 (ngưỡng cluster/enrich), §9 (stable/stale→draft thêm Research khi enrich), §12 (7→8 giá trị `<op>`).
- **Lý do thêm op mới thay vì tái dùng:** research vừa đọc liên trang như `query` (nhưng chủ động chọn cả cụm, không dừng ở 1 câu hỏi), vừa quay lại nguồn như `review-node` (nhưng THÊM claim mới thay vì chỉ verify claim có sẵn), vừa xuất báo cáo như `lint` (nhưng giới hạn trong 1 cluster, không toàn wiki). Không op nào trong 7 op cũ mô tả đúng "chủ động mở rộng nội dung 1 cụm theo chủ đề, có quay lại nguồn". Gộp vào op cũ sẽ xoá mất khả năng phân biệt sau này khi đọc `log.md`: "trang X được sửa vì nghi sai" (review) khác hẳn "cụm trang Y được chủ động đào sâu, thêm claim mới" (research) — hai loại rủi ro khác nhau khi audit lại lịch sử.
- **Lý do giới hạn phạm vi enrich chỉ chunk `[x]`:** `03_state/<source id>.md` là nguồn sự thật duy nhất cho tiến độ ingest (`.claude/rules/source-management.md`). Nếu research tự đọc thêm chunk `[~]`/`[ ]` để lấy claim, nội dung wiki sẽ vượt trước bản đồ chunk mà không ai cập nhật nó — vi phạm nguyên tắc "không dựng lại trạng thái từ dấu vết khác" theo chiều ngược (nội dung đi trước, state file theo sau, thay vì state file luôn phản ánh đúng hiện trạng). Research dừng và đề xuất `/ingest` để giữ đúng vai: research đào sâu phần đã có, ingest mở rộng phần mới.
- **Lý do không mượn fan-out subagent:** nhất quán với quyết định [2026-09-23] "`/query` — 3 kỷ luật mượn từ `anthropic-skills:deep-research`" — quy tắc bắt buộc CLAUDE.md global cấm tự động spawn agent/subagent song song. Research cũng đọc trên kho đã ingest (đóng), không cần tốc độ song song vốn chỉ có giá trị khi phải tìm nguồn mới trên web.

## [2026-09-23] `/research` — sửa theo audit skill-creator + eval 3 case

- **Quyết định:** viết lại `research/SKILL.md`: (1) một cổng duyệt nội dung duy nhất (bước 2 — đề xuất gộp A+B+link+analysis+hệ quả status), thay cho cổng rời ở A và B; (2) đọc `00_schema.md` theo nhánh, chỉ khi sắp ghi (§7, §9, §10 nhiều file; +§1, §8 nếu analysis); (3) gom trang theo chunk, đọc trọn **mục** thay vì trọn chương; (4) chú thích nguồn nhiều file có hậu tố `file`; (5) nhánh mâu thuẫn nguồn → `⚠️ Conflict`, claim sai của chính nguồn → `_inbox.md`, khái niệm thiếu trang → gap C (không tạo stub); (6) link-only không nâng `last_updated`; (7) analysis vào `index.md`, `--all` bắt buộc khi có ghi trang; (8) research luôn ghi log, như lint. Đồng bộ `CLAUDE.md` (bảng operation, quy tắc bắt buộc 4, `--all`), description `query`, `.claude/rules/project-records.md`.
- **Enrich liên nguồn có giới hạn:** ngoài `sources:` của trang, chỉ được dùng chunk `[x]` mà trang khác trong cluster đã trích dẫn tới đúng chủ đề — định vị rẻ qua chú thích §7.5 sẵn có, không lục toàn bộ nguồn. Giữ được giá trị đối chiếu Bindseil/Cargill/During mà không phình chi phí.
- **Grep tag nhiều dòng:** thêm vế `^  - .*<kw>` vào lượt rẻ của `research` và `query` — 60/661 trang viết `tags:` dạng YAML nhiều dòng; lệnh cũ bỏ sót (vd `bond-futures`: 1 → 10 trang).
- **Bằng chứng (eval dry-run, bản mới vs snapshot cũ, `Claude outputs/research-workspace/`):** cả hai 9/9 assertion (assertion chưa phân biệt được — bản cũ bù bằng đọc trọn schema); token +5%; dòng nguồn đọc bond futures 277 vs 501; bản mới tách được 2 mâu thuẫn nguồn thật ở cụm LOLR mà bản cũ gộp thành "lệch khung", và 1 cổng duyệt thay vì 2.

## [2026-09-24] Chú thích §7.5 cho nguồn `fixed_income_during` chấp nhận định dạng số chương

- **Quyết định:** chuẩn hóa quy ước chú thích vị trí cho nguồn `fixed_income_during` theo định dạng `(fixed_income_during, Ch.X, Sec.X.Y, d.A–B)` mà không bắt buộc hậu tố `file` (`Fixed Income - Alexander During-k.md`), vì ánh xạ giữa số chương và số file là đơn ánh xác định một chiều theo bảng mục lục trong `03_state/fixed_income_during.md` (chương $X$ tương ứng file $-(X+1)$). Hook kiểm tra và các skill chấp nhận định dạng này; không yêu cầu backfill hàng loạt 777 chú thích hiện hành.
- **Lý do:** giải quyết mâu thuẫn giữa header `03_state/fixed_income_during.md` và `00_schema.md` §7.5 (ghi nhận tại `_inbox.md` ngày 2026-09-23). Việc giữ định dạng số chương đảm bảo tính ngắn gọn, trực quan khi đọc và nhất quán trên toàn bộ 42 chương của nguồn.


## [2026-09-25] Ingest lại theo chế độ đối chiếu không đẩy trang stable sang `stale`

- **Quyết định:** trong lượt ingest lại một chunk đã `[x]` ở chế độ đối chiếu (đọc lại nguồn, đối chiếu từng trang đang trích dẫn chunk đó), trang `stable` đã được đối chiếu và thấy đúng thì giữ `stable`, kể cả khi lượt chỉ thêm link/locator hoặc không đổi gì. Chỉ trang bị sửa claim mới về `draft` (§9). Luật "trang stable liên quan nhưng không được merge → `stale`" ở `ingest/SKILL.md` bước 3 chỉ áp cho lượt ingest nguồn mới hoặc chunk mới, nơi trang cũ không được đọc lại.
- **Lý do:** `stale` báo rằng trang có thể lệch so với nguồn vừa nạp mà chưa ai kiểm. Ở chế độ đối chiếu, việc kiểm đó chính là nội dung của lượt ingest, nên gắn `stale` sẽ báo sai. Lint 2026-09-25 (766 trang) gặp khoảng 85 trang rơi vào trường hợp này sau khi làm lại Ch.2, Ch.5 và Ch.6 của `imf_macro_accounting`.
- **Phạm vi:** thêm một câu ngoại lệ vào `ingest/SKILL.md` bước 3; không đổi `00_schema.md`.

## [2026-09-25] `title` phải đúng bằng tên file, không chỉ khớp sau khi kebab hoá

- **Quyết định:** chuẩn hoá 29 trang có `title` dạng Title Case (có dấu cách, có ngoặc kép) về đúng chuỗi kebab-case của tên file, theo quy ước 742/766 trang đang dùng. 5 trang Ch.5 gắn `type: analysis` dù chỉ một nguồn và nội dung là concept được đổi về `concept`.
- **Lý do:** hook so `kebab(title)` với tên file nên Title Case lọt qua `--all`, trong khi `00_schema.md` §3 yêu cầu tên file khớp `title`. Hai cách viết song song làm lệch grep `^title:` ở lượt rẻ của query/research.
- **Việc còn mở:** hook chưa bắt lỗi này; nên siết phép so khi sửa hook lần tới (gộp batch). 4 trang `type: analysis` một nguồn của `tata_bank_alm` chưa đổi, vì cần đọc thân bài để chọn `concept` hay `case`.

## [2026-09-26] Chunk `[x]` phải qua `--coverage`; ingest bỏ ngưỡng dưới; hạ `[~]` các chunk cũ còn mục chưa phủ

- **Quyết định:** `[x]` nghĩa là mọi mục (heading) của chunk đã được chú thích §7.5 trích hoặc được ghi `bỏ qua: <heading> — <lý do>`, kiểm bằng lệnh mới `validate_wiki_page.py --coverage`. Ngưỡng ingest đổi từ "5–15 trang" thành "tối đa 15 trang/lượt", chunk chưa hết giữ `[~]`. Bước 0 vẫn giữ 3–5 ý chính, nhưng ý chính chỉ để bàn, không khoanh phạm vi. Lint thêm tiêu chí thứ 12 "Nguồn chưa phủ hết". Người dùng chọn tự hạ `[~]` cho các chunk `[x]` cũ còn mục chưa phủ.
- **Lý do:** đo `bindseil_monetary_policy` (100% `[x]`): mỗi lượt chỉ tạo 1–4 trang, trần 15 chưa từng bị chạm, còn ngưỡng dưới 5 bị vi phạm nhiều lần. Độ phủ chú thích lệch mạnh: Ch.15 15%, Ch.1–2 26%, Ch.13 53%. Research không bù được lỗ hổng này vì nó đi từ trang đã có; review-node chỉ kiểm claim đã có. Không dùng bản kê khái niệm do agent tự viết: chính agent đã nén nội dung sẽ tự chấm bài mình, và danh sách dài làm bước duyệt vốn đã bị lướt qua càng bị lướt. Heading nguồn là đơn vị cơ học, máy kiểm được.
- **Luật miễn của `--coverage`:** mục < 3 dòng không trống; frontmatter YAML của file chuyển đổi; References/Index/Contents/Exercises/Questions/Introduction/Overview/Summary/Conclusion; chunk "bỏ qua, không tạo trang". Chunk không có chú thích nào (ingest trước 2026-09-14) là *không đo được*, không tính lỗi. Nguồn ít heading (clippings) cho % thấp nhưng ít mục bị báo, chỉ tham khảo. Văn bản pháp quy (sbv_*) báo theo từng Điều nên số mục chưa phủ cao.
- **Số liệu lúc chốt:** 96/217 chunk `[x]` đo được còn mục chưa phủ (~44%), chi tiết ở `Claude outputs/coverage-2026-09-26.md`.

## [2026-09-26] `bỏ qua:` chỉ ghi cho mục người dùng đã duyệt ở bước 0 ingest

- **Quyết định:** với chunk `[~]` hoặc đã ingest một phần, ingest bước 0 chạy `--coverage` và trình danh sách mục chưa phủ kèm hướng xử lý (viết / merge / đề xuất bỏ qua). Bước 7 chỉ được ghi `bỏ qua: <heading>` cho mục đã duyệt.
- **Lý do:** nếu agent tự ghi `bỏ qua:` thì chính agent đã nén nội dung có thể bỏ qua hàng loạt để đạt `[x]`, và cổng độ phủ mất tác dụng. Lượt IMF cùng ngày cho thấy nhiễu có dạng riêng theo nguồn (trang bìa, danh sách thành viên, bảng số liệu, tường thuật bối cảnh): người duyệt phân loại nhanh hơn việc dạy máy nhận diện từng dạng. Danh sách mục không chép vào state file vì nó đổi mỗi khi wiki thêm trang; state chỉ giữ con trỏ tới `--coverage`.

## [2026-09-26] Audit skill ingest: đánh số lại theo thứ tự chạy, danh sách mục ở bước duyệt cho mọi chunk

- **Quyết định:** đánh số lại ingest 1–10 theo thứ tự chạy thật (chọn nguồn → duyệt ý chính và danh sách mục → cụm hoá → viết → liên kết → ngưỡng → state + `--coverage` → index → `--all` → log). Bước duyệt (nay là bước 2, trước là bước 0) trình danh sách mục cho cả chunk `[ ]` (từ heading) lẫn `[~]` (từ `--coverage`). Nguồn nhiều file ghi `file <tên>` trong mọi chú thích, mỗi ngoặc một nguồn.
- **Lý do:** bản trước để bước 0 dùng kết quả bước 1, và ghi index trước khi chốt `[x]`/`[~]`. Chỉ chunk `[~]` được trình mục, nên chunk mới không thể có mục bỏ qua đã duyệt và gần như luôn kết thúc ở `[~]`. Hook bỏ sót 17 chú thích ("cùng file", ngoặc gộp nguồn), làm bản đo 2026-09-26 báo thiếu độ phủ ở 2 chunk.
- **Tham chiếu cũ:** các mục `decisions.md`/`log.md` trước ngày này nói "ingest bước 0" là bước duyệt ý chính, nay là bước 2; "bước 2" dò trùng nay là bước 3. Không sửa hồ sơ cũ.

## [2026-09-26] Ingest bước 2 trình 5–10 ý chính thay cho 3–5

- **Quyết định:** người dùng nâng số ý chính ở bước duyệt của ingest lên 5–10.
- **Lý do:** người dùng chọn. Ý chính là để bàn, không khoanh phạm vi (phạm vi do danh sách mục và `--coverage` giữ), nên số ý lớn hơn giúp chunk dày không bị nén thành vài ý chung mà không làm lỏng cổng độ phủ.

## [2026-09-29] `/research` tổ chức lại theo pha Map → Deep read, không tách `research-node`/`research-topic`

- **Quyết định:** bỏ trục chức năng A/B/C và câu hỏi "chạy A/B/C nào"; skill chia hai pha. **Map** quét metadata + neighborhood 1 vòng, chia chủ đề thành subcluster ≤ 15 node, lưu `Claude outputs/research-map-<chủ đề>.md` có trạng thái từng sub. **Deep read** đọc 1 sub/lượt (≤ 15 trang), enrich ≤ 7 trang (≤ 3 claim/trang, ưu tiên `draft`), trình proposal gộp có mã mục C/L/K/N ≤ 20 mục. Đầu vào là trang/danh sách/sub có sẵn thì vào thẳng Deep read. Schema §4 đổi 10/5 → 15/7.
- **Lý do không tách skill:** "node research" chỉ là Deep read một sub cỡ 1; tách skill nhân đôi các luật chunk `[x]`/conflict/inbox/status/§7.5 và làm ranh giới với `/review-node` mờ hơn, lại thêm op vào schema §12.
- **Lý do lưu map:** lượt "bank sources-and-uses" 2026-09-28 chia 3 sub nhưng ranh giới sub chỉ nằm trong chat và handoff; lượt sau phải quét lại.
- **Chặn scope creep:** các lượt 2026-09-28 tự dọn format "Xem thêm" (việc của lint), tạo 2 trang mới ngoài proposal, và đẩy 5/7 trang `stable → draft` một lượt. Skill mới cấm mọi thay đổi ngoài mục đã duyệt và ưu tiên enrich trang `draft`.
- **Không dùng:** hai bản phân tích cũ `Claude outputs/research-skill-analysis.md`, `research-dual-approach.md` (thiết kế dạng thư viện Python/flag, lệch bản chất skill).

## [2026-09-30] Thêm 3 lệnh hook + schema luật 6 để kiểm nguyên tắc Evergreen

- **Quyết định:** thêm 3 lệnh hook `--size` (Atomic), `--tags` (tag vocabulary), `--style` (luật 6); schema thêm §7 luật 6 ("người đọc là chủ wiki"), §5 thêm dấu hiệu vượt ngưỡng, §6 thêm tag vocabulary rule; skill ingest/research/lint/writing-style sửa để tham chiếu luật mới; CLAUDE.md thêm 3 dòng công cụ.
- **Lý do:** audit Evergreen (2026-09-30 sáng) phát hiện 4 khoảng hở: (1) Atomic không có ngưỡng đo — 139 trang > 1.000 từ, 301 trang có đoạn > 250 từ; (2) tag vocabulary không được kiểm — 1.511 tag, 1.029 (68%) dùng 1 lần; (3) "viết cho chính mình" (chủ wiki là người đọc lâu dài) không rule nào nêu rõ — trang `analysis` mẫu kể lại theo mạch nguồn (12 nhóm chú thích/17 câu), 68 trang nhấn mạnh vai trò, 31 trang giọng khuyến nghị; (4) văn phong không công cụ kiểm — 224 trang in đậm, 30 trang filler I4. Ngưỡng 1.000/250 từ được chốt khi `--size` có 139 trang (thay vì 800/150 kiều nghị sẽ là 301 trang mà hook gắp không kịp). Tag từ vựng kiểm soát: không dọn tag cũ hàng loạt, chỉ ghi quy tắc dùng lại khi ingest tiếp. Luật 6 định nghĩa rõ "người đọc là chủ wiki", trang tự đủ nghĩa qua link, tổ chức theo ý không theo nguồn, không khuyến nghị/nhấn mạnh, ưu tiên mật độ. Writing-style F4 chuyên về profile wiki (chỉ phân tích kỹ thuật, không BIS mở bài/kết, không giải thích phổ thông).
- **File thay đổi:** `.claude/hooks/validate_wiki_page.py` (đã commit 1adb5d7, thêm 3 lệnh), `00_schema.md` (§4 ngưỡng mềm; §5 thêm dấu hiệu; §6 tag rule; §7 luật 6), `CLAUDE.md` (3 dòng công cụ), `ingest/SKILL.md` (bước 3 `--tags`; bước 4 `--size` + phép thử luật 6; bước 5 sửa outlink logic; bước 9 `--size/--style`), `research/SKILL.md` (Pha 2 loại node vượt ngưỡng; Pha 3 luật 6 + `--style`), `lint/SKILL.md` (bước 0 thêm 3 lệnh; 12 → 15 tiêu chí; thêm 3 tiêu chí mới), `writing-style/SKILL.md` (thêm F4 profile wiki).
- **Phạm vi:** không sửa trang `02_wiki/`, không dọn tag cũ, không đổi promotion policy hay promote hàng loạt. Quy tắc mới áp từ lượt ingest/research/lint/review tiếp. Hook `--size/--tags/--style` là lệnh báo cáo chỉ (exit 0), không chặn ghi file — sau này có thể siết thành cảnh báo/lỗi khi chốt thay đổi chiến lược.
- **Áp lại 2026-10-09:** các mục từ [2026-09-26] (`--coverage`) đến [2026-09-30] được áp lại lên nền `6adf39e` sau khi `main` lùi về trước loạt ingest 26–28/09; chỉ lấy phần quy trình (hook, skill, schema, `CLAUDE.md`), không lấy trang wiki và `03_state/`. Hệ quả: các chunk `[x]` cũ chưa được hạ `[~]` như mục [2026-09-26] mô tả, nên `--coverage` báo `NO` cho tới khi xử lý. Số liệu audit ở dòng *Lý do* đo trên wiki 1.033 trang, không phải 790 trang hiện tại.

## [2026-10-10] Luồng vận hành vào `00_schema.md` §13; `CLAUDE.md` chỉ giữ phần nạp mọi lượt

- **Quyết định:** thêm `00_schema.md` §13 "Luồng vận hành" gồm trình tự 8 bước của một phiên và bảng operation 5 cột (Skill · Đọc thêm · Dừng chờ duyệt · Ghi log), nêu thứ tự ràng buộc `CLAUDE.md` → `00_schema.md` → skill. `CLAUDE.md` bỏ mục "Sáu operation" và "Trạng thái phiên làm việc", thay bằng mục "Khởi động" 2 bước (đọc handoff; đọc §13 trước mọi operation). Bảng công cụ trong `CLAUDE.md` chia nhóm bắt buộc / theo nhu cầu, bỏ số bước của skill, chi tiết trỏ `--help`. Thêm tiền tố `/init`. Số thứ tự quy tắc bắt buộc 1–6 và §1–§12 giữ nguyên.
- **Lý do:** theo gist Karpathy, lớp schema là một tài liệu chứa cả cấu trúc, quy ước và workflow. Dự án đã tách lớp đó thành `CLAUDE.md` + `00_schema.md` + skill, nhưng chưa nơi nào nói thứ tự giữa ba thứ, và các nghĩa vụ theo trình tự (đọc handoff, đọc schema, `--all` trước log, `--now`, handoff cuối phiên) nằm ở bốn chỗ. Người dùng chốt đặt luồng ở schema để schema đủ cả quy ước lẫn workflow.
- **Vì sao `CLAUDE.md` vẫn giữ 2 bước:** schema không tự nạp; không có bước mồi thì §13 không bao giờ được đọc.
- **Bảng operation chỉ ở một nơi:** tiền lệ [2026-09-17] — `agents.md` bị gộp vì ba file chép bảng operation rồi lệch nhau. `CLAUDE.md` không giữ bản sao; ngưỡng mỗi lượt chỉ ghi ở §4.
- **Ngoại lệ đọc schema:** `/query` và `/research` là tác vụ thủ công do người dùng dẫn hướng trên tri thức đã có — đọc riêng §13, chỉ đọc data model §1–§12 khi sắp ghi trang. Sửa 1 dòng ở `query/SKILL.md` và `research/SKILL.md` cho khớp.
- **Sửa lệch:** quy tắc 4 ghi research chờ duyệt ở "bước 2" (đúng là Pha 3); bảng công cụ cũ ghi `--style` "ingest bước 9" và `--coverage` thiếu bước 2.
- **Phạm vi:** `00_schema.md`, `CLAUDE.md`, `query/SKILL.md`, `research/SKILL.md`, `README.md` (bảng "Đọc từ đâu"). Không sửa hook, bốn skill còn lại, `.claude/docs/luong-van-hanh.html`.

## [2026-10-10] Chặn ghi `01_sources/` ở tầng permission; skill `/handoff` chép lại việc tồn

- **Quyết định:** `.claude/settings.json` thêm `permissions.deny` cho `Edit(/01_sources/**)` và `Write(/01_sources/**)`. Thêm skill `handoff` với `disable-model-invocation: true`.
- **Lý do chặn:** quy tắc bắt buộc 1 trước đây chỉ được kiểm sau khi vi phạm (`--verify-sources`), mà `01_sources/` nằm ngoài git nên sửa nhầm không khôi phục được. Chọn `deny` thay cho hook `PreToolUse` vì là cách đơn giản nhất và không chặn nhầm lệnh đọc.
- **Giới hạn đã biết:** lệnh shell (`mv`, `Set-Content`, chuyển hướng `>`) không bị chặn. Chưa thêm hook dò lệnh shell vì dễ chặn nhầm lệnh đọc nguồn; `--verify-sources` giữ vai lưới sau.
- **Lý do skill handoff:** handoff 2026-10-10-1446 trỏ sang 2026-10-10-1427, rồi sang 2026-10-09 bằng câu "việc tồn không đổi", nên phải đọc ngược ba file mới biết còn nợ gì. Skill buộc chép lại nguyên các mục còn mở để handoff mới nhất tự đủ.
- **Phạm vi:** không sửa `CLAUDE.md`, `00_schema.md`, sáu skill còn lại, `02_wiki/`, `03_state/`.

## [2026-10-10] Hook `SessionStart`, subagent `source-verifier`, evals `research`, tắt plugin theo project

- **Quyết định:** người dùng duyệt cả bốn mục sau khi đã nghe chi phí context. (1) Hook thêm lệnh `--session-start` in handoff mới nhất; `.claude/settings.json` gọi nó ở `SessionStart` với matcher `startup|clear`. (2) Subagent `.claude/agents/source-verifier.md`, tool `Read, Grep, Glob`, model `sonnet`. (3) `research/evals/evals.json` với 3 eval: Map chủ đề mới, Deep read từ tên trang, enrich bị chặn bởi chunk `[ ]`. (4) `.claude/settings.local.json` tắt `github`, `harness`, `engineering`, `design`, `cowork-plugin-management` cho riêng project này.
- **Hook chỉ in handoff, không in mục `## Sources`:** handoff khoảng 30–50 dòng; bảng Sources dài hơn và phiên hỏi đáp không cần. Dòng đầu output báo agent không đọc lại file, để bước "Đầu phiên" trong `CLAUDE.md` không nạp hai lần mà không phải sửa `CLAUDE.md`.
- **Matcher `startup|clear`:** phiên `resume` đã có handoff trong context; `compact` giữ lại bản tóm tắt.
- **Subagent không được skill gọi tự động:** quy tắc global của người dùng cấm tự spawn agent, nên `review-node/SKILL.md` không đổi; agent chỉ chạy khi người dùng gọi tên. Agent chỉ trả bảng khớp / lệch / không tìm thấy / sai vị trí; việc sửa trang, đặt `reviewed`, ghi `_inbox.md` vẫn ở phiên chính theo bước 5 của review-node (quy tắc bắt buộc 2).
- **Tắt plugin ở `settings.local.json` thay vì cấp user:** các plugin này có thể còn dùng ở project khác; file local không vào git vì danh sách plugin là chuyện của từng máy.
- **Phạm vi:** không sửa `CLAUDE.md`, `00_schema.md`, bảy skill, `02_wiki/`, `03_state/`.

## [2026-10-10] Mỗi quy tắc một chỗ ở; xoá `00_schema.md` §13, quy trình về skill

- **Quyết định:** tách lớp chỉ dẫn theo thời điểm file được nạp. `CLAUDE.md` (nạp mọi lượt) giữ quy tắc bắt buộc, khởi động, lệnh kiểm bắt buộc. `.claude/rules/` có `paths:` giữ lời nhắc cho đúng loại file đang chạm. `00_schema.md` §1–§12 mô tả wiki trông như thế nào. `SKILL.md` giữ trình tự của từng operation, mở đầu bằng ba dòng *Đọc schema · Dừng chờ duyệt · Ghi log*.
- **Tiêu chí đặt chỗ:** thứ gì cần thấy trước khi quyết định đọc gì thì phải ở file nạp sẵn; thứ gì chỉ thuộc một operation thì ở skill của operation đó. Áp tiêu chí này cho các lần sau, không hỏi lại "schema hay `CLAUDE.md`".
- **Vì sao xoá §13 (đảo quyết định cùng ngày):** §13 đặt chỉ dẫn "đọc gì trước" vào file không được nạp sẵn, nên phụ thuộc việc model tự mở schema. Bước 3–8 của nó chép quy tắc bắt buộc 4, 5, 6 và bảng công cụ. Phần duy nhất chỉ có ở §13 là bảng operation, mà từng hàng thuộc đúng một skill. Mẫu đọc hai lượt chuyển về §4.
- **Mô hình Karpathy không quy định cách tách file:** gist chỉ có một file schema. Việc tách này giảm token và chỗ lệch, không tự nó làm dự án sát mô hình hơn.
- **Handoff thủ công:** rule `session-handoff.md` trước đây bắt mọi phiên có thay đổi phải tạo handoff, trong khi skill `/handoff` khoá chỉ người dùng gọi. Người dùng chọn thủ công; agent chỉ nhắc một câu cuối phiên.
- **Xoá `rules/project-records.md`:** mọi dòng đã có ở quy tắc bắt buộc 3, 5 và §11, §12; câu "research, audit, draft không phải tri thức đã chấp nhận" chuyển về §3.
- **Ký hiệu:** `§7.x` đổi thành `§7 luật x` ở schema, skill, hook, tài liệu để khớp `CLAUDE.md`.
- **Hoãn:** ngoại lệ cho văn bản pháp luật ghi `_inbox.md`, quyết khi ingest lại TT50/2026.
- **Đóng băng:** sau batch này không sửa `CLAUDE.md`, schema, skill, rule, hook cho tới khi ingest bù xong 247 mục chưa phủ. Phát hiện mới ghi `_inbox.md`.

## [2026-10-10] Tối giản vận hành: 5 operation, 4 quy tắc, trạng thái do máy tính

- **Quyết định:** người dùng duyệt cơ chế vận hành mới sau lượt đánh giá theo gist Karpathy. Bỏ `/promote` và hai giá trị `stable`/`stale`; lint sửa các mã mục đã duyệt; trạng thái chunk do `--coverage` tính (`phu`/`do`/`chua`/`mien`); bỏ bảng Sources ghi tay, luật tag từ vựng kiểm soát và bộ đếm nợ stub/inbox; `CLAUDE.md` còn 4 quy tắc bắt buộc. Research giữ nguyên ba pha.
- **Đảo mục "Đóng băng" của quyết định liền trước (cùng ngày):** batch này sửa `CLAUDE.md`, schema, skill, rule và hook trước khi ingest bù xong. Người dùng duyệt trực tiếp cả hai batch.
- **Vì sao bỏ `stable`:** điều kiện lên `stable` thuần cấu trúc (backlink ≥ 2, không conflict). 594 trang `stable` nhưng chỉ 56 trang có `reviewed`, nên nhãn này không nói gì về việc trang khớp nguồn. Độ tin cậy đo bằng `reviewed`. Trang cũ giữ nguyên giá trị, hook vẫn chấp nhận.
- **Vì sao không đánh dấu chunk bằng tay:** 74 chunk `[x]` còn mục chưa phủ theo `--coverage`; thứ ghi tay lệch với thứ đo được. Giờ chỉ còn một nguồn sự thật là chú thích trên trang cộng dòng `bỏ qua:` đã duyệt. Cột `Xong` trong 7 state file cũ không còn được đọc, không xoá.
- **Vì sao lint được sửa:** trước đây lint chỉ báo cáo, review-node đẩy lỗi cấu trúc sang `_inbox.md`, research đẩy sang lint, nên không operation nào sở hữu việc sửa và nợ tồn qua nhiều lượt. Lint vẫn không sửa gì ngoài mã mục người dùng duyệt.
- **Vì sao thêm bảng merge ở ingest bước 2:** 713/790 trang chỉ có 1 source id dù 7 nguồn trùng chủ đề; ingest nghiêng về tạo trang mới thay vì hợp nhất. Bảng merge đưa lựa chọn đó ra trước mắt người dùng.
- **Research với nguồn chưa phủ:** research được đọc chunk `phu` và các mục đã phủ của chunk `do`; mục chưa phủ vẫn chặn, vì phần đó chưa qua bước bàn ý chính của ingest.
- **`writing-style` tự gọi:** người dùng xác nhận đây là skill nền của việc viết trang; ghi thành một dòng trong `CLAUDE.md` để không vướng quy tắc global "không gọi skill chủ động".
- **Làm tiếp cùng ngày, sau khi người dùng duyệt:** thay bảng `## Sources` trong `02_wiki/index.md` bằng một dòng trỏ tới `--coverage` và bản kê; thêm 11 trang sót vào index; viết lại `.claude/docs/luong-van-hanh.html` theo cơ chế mới.

## [2026-10-12] `index.md` xếp theo lĩnh vực và nhóm chủ đề, không theo nguồn

- **Quyết định:** người dùng duyệt sắp lại `02_wiki/index.md` thành 9 lĩnh vực (heading `##`) và 62 nhóm chủ đề (dòng in đậm), thay cho 111 mục phần lớn đặt tên theo nguồn và chương. Từng dòng trang giữ nguyên, chỉ đổi chỗ. Trang mới vào nhóm có sẵn hợp ý nhất.
- **Lý do:** index là chỗ query định hướng; mục kiểu "Bindseil — Ch.3" buộc người tra phải biết khái niệm đến từ sách nào, và cùng một chủ đề (đường cong lợi suất, repo, vận hành chính sách tiền tệ) bị chia theo từng nguồn. Cách xếp mới theo cùng hướng với §7 luật 6: tổ chức theo ý, không theo trình tự chương của nguồn. Lĩnh vực ngân hàng lấy khung nhóm từ một bản đồ khái niệm ALM người dùng đưa: nền tảng ALM, IRRBB, tiền gửi và hành vi, thanh khoản và nguồn vốn, quản trị và quy định.
- **Giới hạn:** gán nhóm theo cả mục cũ, chỉ 25 trang được chuyển riêng (các mục lẫn chủ đề: Clippings cụm 1 và 3, stub từ lint, Tata Ch.1, nhóm tỷ giá trong "Chính sách giá và thu nhập"). Trang nằm lệch nhóm thì sửa khi gặp. `tags` không đổi: luật tag từ vựng kiểm soát đã bỏ ngày 2026-10-10 và quyết định này không khôi phục nó.

## [2026-10-12] Quan hệ có loại ở frontmatter; đồ thị quan hệ là dữ liệu dẫn xuất

- **Quyết định:** sửa §6: mỗi `[[wikilink]]` có thể được gắn loại bằng 9 field frontmatter (`part_of`/`has_part`, `governs`/`governed_by`, `drives`/`driven_by`, `contrasts`, `analogous`, `related`). Quan hệ chỉ ghi trên trang chứa link, trang đích phải có link trong thân bài, một trang đích được nằm ở nhiều field. Gắn loại là sổ sách. Thêm `.claude/hooks/wiki_graph.py` với bốn lệnh `--graph`, `--neighbors`, `--relations`, `--map` và ảnh chụp `03_state/_graph_snapshot.tsv`. §2 thêm pattern *tổng quan nhóm* cho `analysis`.
- **Thay cho:** vế "(không dùng field frontmatter riêng)" của §6. `decisions.md` không ghi lý do cho vế đó; mục đích được hiểu là buộc mỗi link có lý do viết thành câu. Luật mới giữ mục đích này: field không tạo link, chỉ chú giải link đã có, và hook từ chối quan hệ không có link tương ứng.
- **Vì sao đặt trên trang, không đặt file riêng trong `03_state/`:** đổi tên, gộp, xoá trang thì quan hệ đi cùng trang; hook kiểm ngay mỗi lần ghi; lượt quét frontmatter rẻ của query và research đọc được luôn; một diff thấy cả claim lẫn quan hệ. Người dùng nêu hướng này ("sửa đổi bổ sung luật") sau khi phương án file riêng được đề xuất để né §6.
- **Vì sao có dạng ngược:** quan hệ chỉ ghi ở trang chứa link, nên trang HQLA phải ghi được "chịu giới hạn bởi trần 40%". Trong bản thử, 52 trên 111 link có hướng rơi vào dạng ngược.
- **Vì sao cho nhiều loại trên một link, và cặp lệch chỉ cảnh báo:** bản thử gắn loại 152 link của nhóm "Thanh khoản và nguồn vốn" (32 trang). Ba loại gốc lấy từ bản đồ khái niệm ALM người dùng đưa phủ 73%. Trong 44 cặp trang link qua lại, 8 cặp (18%) nhận hai loại không phải dạng ngược của nhau: một phần là hai quan hệ cùng đúng (kịch bản căng thẳng vừa là thành phần của LCR vừa quy định tham số mẫu số), phần còn lại là phán đoán không ổn định. Sau khi xét lại và ghi đủ hai loại ở các cặp cùng đúng, còn 0 cặp lệch. Loại là phán đoán của model từ câu chứa link nên không chặn ghi; lưới bắt lỗi là review-node và mã `R` của lint.
- **Vì sao gộp "giải thích thêm" và "khác" thành `related`:** cả hai chỉ nói "xem trang kia", không mô tả quan hệ. `related` không tính là lệch với loại nào.
- **Độ mạnh:** quy tắc bản thử (link trong đoạn đầu, hoặc hai trang link qua lại) xếp 2.551 trên 4.030 link là mạnh (63%), không phân biệt được gì. Quy tắc chốt: mạnh khi link nằm trong câu đầu tiên của trang, cho 445 link (11%). Không chấm tay.
- **Ảnh chụp và thông báo:** người dùng yêu cầu mọi thay đổi cấu trúc phải được ghi nhận và báo. Ảnh chụp giữ số link theo loại, độ mạnh từng cặp nhóm, cặp nhóm chỉ nối qua một trang, và 200 hạng đầu. Link mất và link đổi loại không lưu trong ảnh chụp mà so với commit gần nhất, vì link đã nằm trong git; hệ quả là trước khi commit, mỗi lần chạy `--graph` báo lại cùng các link vừa gắn loại. Ngưỡng báo (top 25, nhảy 50 bậc, độ mạnh cặp nhóm đổi từ 20% và từ 5 điểm) là số tạm, chưa qua một lượt ingest thật.
- **Chưa làm:** sửa skill `query` để đi theo đồ thị và bộ câu hỏi đo (lô B); các trang tổng quan nhóm (lô C); tìm theo nghĩa bằng vector (lô D, chỉ mở khi bộ câu hỏi đo cho thấy query sót trang). `.claude/docs/luong-van-hanh.html` chưa cập nhật theo các lệnh mới.

## [2026-10-12] Skill `query` đi theo đồ thị bằng `--neighbors`; kết quả đo chưa cho thấy khác biệt về điểm

- **Quyết định:** bước 3 của `query` gọi `--neighbors <trang>` thay cho dò outlink bằng mắt cộng `--backlinks`; câu hỏi cấu trúc lọc `--type`; câu hỏi toàn cảnh đi từ nhóm trong `index.md` (mở trang tổng quan nhóm trước khi có). Giới hạn 1 vòng giữ nguyên, riêng `has_part` được 2 vòng. Bộ evals thêm 6 câu (3 cấu trúc, 2 toàn cảnh, 1 ngoài phạm vi wiki).
- **Kết quả đo** (15 lượt, model Sonnet cho cả hai phía, mỗi câu chạy một lần; chi tiết ở `Claude outputs/query-workspace/iteration-1/`): trên 6 câu mới, skill mới đạt 49/49 tiêu chí, skill cũ 48/49. Tiêu chí duy nhất tách hai phía là ca ranh giới. Token trung bình mỗi lượt gần như bằng nhau (70,9 nghìn so với 71,0 nghìn); skill mới dùng ít lệnh hơn (trung bình 9,0 so với 12,5 lần gọi công cụ) và nhanh hơn (46 giây so với 58 giây, phần lớn do một lượt cũ chạy 98 giây).
- **Đọc kết quả thế nào:** bộ tiêu chí không phân biệt được hai bản. Phần lớn tiêu chí có dạng "nêu mục X", và cả hai bản đều tìm được các trang cần thiết trong một nhóm 32 trang đã link dày. Không có bằng chứng định lượng rằng đi theo đồ thị cho câu trả lời tốt hơn. Người chấm ghi nhận khác biệt định tính: bản mới mở ít trang hơn và trúng hơn, bản cũ liệt kê rộng hơn nhưng nhiều trang chỉ dựa dòng tóm tắt trong index.
- **Vì sao vẫn giữ bản mới:** không tệ hơn ở tiêu chí nào, ít lệnh hơn, và ba câu cũ không hỏng (3 tiêu chí không đạt đều do tiêu chí viết từ khi wiki chưa có trang về lender of last resort, hoặc đòi hỏi vô điều kiện bước hỏi xác nhận; đã sửa hai câu đó trong `evals.json`).
- **Giới hạn của phép đo:** mỗi câu một lượt nên không đo được dao động; `CLAUDE.md` nhắc tên `--neighbors` nên phía cũ không hoàn toàn mù lệnh mới; chỉ 152 trên 4.030 link có loại và cả 6 câu mới đều rơi vào nhóm đã gắn loại; trace do lượt chạy tự khai. Cần tiêu chí khó hơn (gắn với trang cụ thể phải được mở, claim cụ thể phải đúng) trước khi dùng bộ này để quyết việc thêm vector (lô D).

## [2026-10-12] Trang tổng quan nhóm không gắn loại quan hệ; title tổng quan thanh khoản đổi sang bản trung tính

- **Quyết định:** link đi ra từ trang tổng quan nhóm được miễn gắn loại (§6). `--relations` và bảng nợ đầu phiên bỏ các link đó khỏi mẫu số. Link từ trang khác trỏ về trang tổng quan vẫn gắn loại.
- **Vì sao:** hai trang tổng quan đầu tiên đưa 60 link vào `related`, nâng loại này từ 51 lên 111 và chiếm 39% số link có loại. `related` không mô tả quan hệ nào, nên tỷ lệ "đã gắn loại" tăng mà đồ thị không thêm thông tin. Với 62 nhóm, hiệu ứng này sẽ lấn át các loại có nghĩa.
- **Title:** bản cũ ("... ratio compliance leaves the funding mismatch in place") là một nhận định mà trang chưa dẫn đủ nguồn cho mọi câu. Bản mới chỉ mô tả hai lớp quy định. Các câu chưa truy được tới dòng nguồn trên hai trang tổng quan để lượt review sau xử lý, theo quyết định của người dùng.
- **Ghi nhận phụ:** thao tác bỏ field là lần đầu thông báo "ĐỔI LOẠI" của `--graph` được thử trên dữ liệu thật, và nó in 21 dòng cho trang IRRBB. Trang thanh khoản bị đổi tên cùng lượt nên hiện ra thành 40 dòng "LINK MẤT": `--graph` so theo tên file và chưa nhận ra thao tác đổi tên.

## [2026-10-12] Mâu thuẫn AA− và AA trên level-2a-assets: theo chuẩn mực Basel

- **Quyết định (người dùng):** khi Basel và nguồn thứ cấp ghi khác nhau về một điều khoản của chuẩn mực, trang theo văn bản Basel. Trên `level-2a-assets`, ngưỡng xếp hạng là AA− (`basel_lcr`, 30.43); con số AA của Bindseil được giữ lại như một ghi nhận kèm chú thích, bỏ dấu `⚠️ Conflict`.
- **Phạm vi:** quyết định này không áp cho hai mâu thuẫn trên các trang Ba Lan, nơi hai claim đến từ lời văn và bảng của cùng nguồn `imf_macro_accounting`; hai mục đó còn mở.

## [2026-10-12] Việc còn mở: ngoại lệ ingest cho văn bản quy phạm pháp luật

- **Đã quyết ở mục [2026-12-12] "Văn bản quy định, chuẩn mực: chép nguyên văn kèm giải thích".**
- **Chưa quyết.** Chuyển từ `_inbox.md` ở lượt lint 2026-10-12 vì đây là câu hỏi về schema §10, không thành trang wiki.
- **Nội dung gốc:** Văn bản quy phạm pháp luật (TT50/2026): các lượt ingest thử dùng ngoại lệ ngoài schema — mỗi điều một node, giữ nguyên văn kèm diễn giải, đọc `.docx` thay `.md`. Ngoại lệ này ngược §5 và §7 luật 4, chưa ghi ở đâu. Quyết khi ingest lại TT50/2026: thêm lớp nguồn riêng ở §10 hay ingest như nguồn thường.

## [2026-11-14] TT50: wiki dẫn bản nguồn chuẩn hóa

- **Quyết định (người dùng):** nguồn của `tt50_2026_sbv` là `01_sources/vietnam-regulator/alm/TT50_2026_SBV/TT50_2026_SBV_normalized.md`, do người dùng tự thay vào `01_sources/` (bản `.md` chuyển đổi cũ đã bỏ). `03_state/tt50_2026_sbv.md` và bản kê trỏ tới file này; chú thích `d.N` trên trang wiki giữ nguyên.
- **Lý do:** bản chuẩn hóa sinh ra từ đối chiếu `.docx` (skill `normalize-source`, báo cáo `Claude outputs/doi-chieu-2026-11-13-TT50_2026_SBV.md`). Nó giữ đủ 2.310 dòng, không đổi chữ hay số, chỉ sửa ký hiệu markdown ở 41 dòng và gắn địa chỉ điều-khoản-điểm `<!-- @Đ… -->` ở cuối 734 dòng. Vì số dòng không đổi, không chú thích nào phải dời, còn địa chỉ `@Đ…` cho phép tra thẳng một điều khoản bằng `grep`.
- **Thay cho:** file `TT50_2026_SBV.md` chuyển đổi ngoài dự án, kê ngày 2026-11-09.
- **Áp cho nguồn khác:** TT83 cũng đã được thay bằng bản chuẩn hóa nhưng chưa có source id; khi đăng ký thì kê bản chuẩn hóa. Thư mục TT14 còn cả bản gốc lẫn bản chuẩn hóa, chưa quyết giữ bản nào.

## [2026-11-19] B04: wiki chỉ theo phương pháp trực tiếp

- **Quyết định (người dùng):** Báo cáo lưu chuyển tiền tệ B04/TCTD (`vbhn04_2022_sbv`) chỉ ghi theo phương pháp trực tiếp; mỗi dòng một node. Phương pháp gián tiếp (d.2584–3129) được gỡ khỏi wiki và ghi `bỏ qua:` trong `03_state/vbhn04_2022_sbv.md`.
- **Đã gỡ:** trang nhóm `b04-indirect-method-…`, cột gián tiếp trong bảng thay đổi tài sản/công nợ, số dòng gián tiếp trên các node B02, link từ `b03-total-profit-before-tax`. Trang tổng B04 giữ một câu nêu biểu có hai mẫu.
- **Hệ quả:** ⚠️ Conflict dòng 11 (phái sinh) nay chỉ dựa trên chỗ lệch giữa tên dòng và cột cách lấy của bản trực tiếp.

## [2026-11-21] B04 dòng 11: cột cách lấy số liệu là lỗi đánh máy

- **Quyết định (người dùng):** trong `vbhn04_2022_sbv`, Mẫu B04/TCTD phương pháp trực tiếp, dòng 11 "(Tăng)/Giảm các công cụ tài chính phái sinh và các tài sản tài chính khác" có cột cách lấy số liệu dẫn chỉ tiêu "... các khoản nợ tài chính khác" (d.2229–2240). Đây là lỗi đánh máy; wiki ghi dòng 11 lấy chênh lệch của chỉ tiêu B02 A.V và gỡ ⚠️ Conflict. Đóng hệ quả nêu ở mục [2026-11-19] B04.
- **Lý do:** tên dòng và dấu (Tăng)/Giảm chỉ phía tài sản; chỉ tiêu phía nợ đã có dòng 20 với tên và cách lấy khớp nhau (d.2353–2360). Dòng 13 cùng tên của phương pháp gián tiếp dẫn đúng chỉ tiêu phía tài sản (d.2745–2755); căn cứ này chỉ ghi ở đây, không đưa lên trang, vì wiki đã gỡ phương pháp gián tiếp.
- **Tiền lệ:** lần đầu wiki đọc một chỗ trong nguồn là lỗi soạn thảo. Chỉ áp khi người dùng quyết từng trường hợp; `01_sources/` giữ nguyên, trang ghi rõ chữ trong nguồn và nói đó là lỗi đánh máy. Hai lệch số thuyết minh (B.VII → V.22, XII.5 → V.14.3) chưa được quyết theo tiền lệ này.

## [2026-12-12] Danh sách kịch bản và giả định chuẩn mực: nguyên văn + dịch + "Ý nghĩa:"

- **Quyết định (người dùng):** danh sách kịch bản và giả định trong văn bản chuẩn mực được đưa nguyên vẹn vào wiki. Mỗi mục gồm câu tiếng Anh gốc trong ngoặc kép kèm chú thích dòng, bản dịch tiếng Việt, và một câu giải thích mở bằng "Ý nghĩa:". Áp lần đầu cho bcbs144 Principle 10 đoạn 99 (bốn cú sốc) và đoạn 103 (17 giả định).
- **Ngoại lệ §7 luật 4:** chỉ câu liệt kê được chép nguyên văn; phần diễn giải khác vẫn viết lại.
- **Câu "Ý nghĩa:" là giải thích của wiki, không có nguồn.** `reviewed: model` không bảo đảm các câu này; `/review-node` không đối chiếu chúng với nguồn và không đánh không đạt vì thiếu chú thích. Người dùng chọn cách này sau khi được nêu rủi ro trái §7 luật 5.
- **Tách trang:** 17 giả định chia bốn trang nhóm theo cách chia sẵn có trên trang giả định (tài sản và thị trường, nguồn vốn, nghĩa vụ tiềm tàng, chuyển thanh khoản và vận hành); bốn cú sốc một trang riêng.

## [2026-12-12] bcbs144: chép nguyên văn từng đoạn của Principle, kèm dịch và "Ý nghĩa:"

- **Quyết định (người dùng):** mở rộng mục [2026-12-12] về danh sách nguyên văn. Với bcbs144, câu nguyên tắc và mọi đoạn đánh số của Principle 1–17 được chép nguyên văn tiếng Anh (khối trích `>` trong ngoặc kép, kèm chú thích dòng), rồi một đoạn "Dịch:" đủ câu và một đoạn "Ý nghĩa:". Lý do: bản viết lại trước bỏ sót chi tiết (ví dụ vế ngân hàng đại lý ở đoạn 101).
- **Bản quyền:** dòng 4 của nguồn chỉ cho phép trích hoặc dịch đoạn ngắn ("Brief excerpts"). Người dùng đã được nêu rủi ro và chọn chép toàn bộ.
- **Phạm vi "Ý nghĩa:":** từ chữ "Ý nghĩa:" tới hết đoạn văn đó là giải thích của wiki, không có nguồn; `/review-node` đối chiếu nguyên văn và đoạn "Dịch:", không đối chiếu phần "Ý nghĩa:".
- **Làm thử:** Principle 10 trước (2026-12-12); các Principle khác làm sau khi người dùng xem mẫu.

## [2026-12-12] Batch quy tắc: Git, phạm vi duyệt, thuật ngữ, normalize-source

- **Quyết định (người dùng):** commit message tiếng Việt, giữ prefix Conventional Commits tiếng Anh; "handoff + commit/push" chạy trọn trong một lượt (`CLAUDE.md` mục Git, `close-session/SKILL.md`).
- **Đặt theo nơi chịu trách nhiệm, không dồn vào `CLAUDE.md`:** phạm vi duyệt và lời duyệt mơ hồ vào Quy tắc 3; quy ước trang (thuật ngữ, claim chỉ từ nguồn đã ingest, tự quy chiếu, 250 từ, B04 trực tiếp) vào `.claude/rules/wiki-pages.md`; kiểm cùng văn bản, comment đánh dấu trang, ghi output giống hệt vào `normalize-source/SKILL.md`.
- **250 từ/đoạn giữ là ngưỡng mềm** như §4; `00_schema.md` không đổi.

## [2026-12-12] Văn bản quy định, chuẩn mực: chép nguyên văn kèm giải thích

- **Quyết định (người dùng):** văn bản quy định, chuẩn mực, nguyên tắc phải được trích nguyên văn và đi kèm giải thích, vì chỉ giải thích thì không giữ đủ nguyên văn của quy định. Đây là luật theo loại văn bản, không phải ngoại lệ của bcbs144; bcbs144 Principle 10 là văn bản áp đầu tiên. Thay cách gọi "ngoại lệ" ở hai mục [2026-12-12] về danh sách nguyên văn và bcbs144.
- **Phạm vi:** Basel (`bcbs144`, `basel_lcr`, `basel_srp50`), guideline EBA/ECB/BCBS trong `alm/` khi được kê, và văn bản NHNN (`tt50_2026_sbv`, `tt83_2025_sbv`, `vbhn04_2022_sbv`). Đánh dấu bằng cột Loại văn bản của bản kê (`chuẩn mực (en)` / `chuẩn mực (vi)`); hook đọc cột này. Sách, giáo trình, Clippings vẫn viết lại.
- **Cách trình bày:** nguồn tiếng Anh: nguyên văn + "Dịch:" + "Ý nghĩa:". Nguồn tiếng Việt: nguyên văn + "Ý nghĩa:", thuật ngữ chính kèm tiếng Anh trong ngoặc. Bảng, biểu mẫu: chép nguyên văn các dòng trang dùng tới (tên chỉ tiêu, mã số, hệ số), không chép cả bảng.
- **Trang cũ:** đổi dần khi được review hoặc ingest lại. Hook chỉ chặn nguyên văn lệch trên trang có `last_updated` từ 2026-12-12; trang cũ được `--quotes` báo ứng viên.
- **Đóng mục treo [2026-10-12]** về ngoại lệ ingest cho văn bản quy phạm pháp luật (TT50): giữ nguyên văn kèm diễn giải là luật chung; bỏ phần "đọc `.docx` thay `.md`" (wiki dẫn bản `.md` chuẩn hoá theo mục [2026-11-14]).
- **Rủi ro đã nêu:** trang dài gấp khoảng 3 lần nên số trang tăng; bản quyền BIS chỉ cho phép "brief excerpts", người dùng chấp nhận.

## [2026-12-14] Văn bản quy định, chuẩn mực: nguyên văn tách khỏi thân bài, đặt ở cuối trang

- **Quyết định (người dùng):** trang dẫn nguồn `chuẩn mực (en|vi)` có thân bài viết lại như mọi trang (claim, chú thích dòng, wikilink) và một khối nguyên văn ở cuối thân bài, ngăn bằng dòng `---`: `> "…" (chú thích dòng)`, thêm "Dịch:" với nguồn tiếng Anh. Bỏ đoạn "Ý nghĩa:"; thân bài giữ vai trò giải thích. Field mới `quotes:` kê dải dòng các đoạn được chép. Thay phần "Cách trình bày" của mục [2026-12-12] "Văn bản quy định, chuẩn mực…" và phần "Phạm vi 'Ý nghĩa:'" của mục [2026-12-12] bcbs144; phạm vi nguồn và luật chép nguyên văn giữ nguyên. Người dùng duyệt sau khi xem trang mẫu `collateral-position-management` (TT50 7a, 7b và bcbs144 Principle 9).
- **Lý do:** mọi node có cùng một thân bài; ranh giới giữa chữ của văn bản và lời của wiki nằm ở một chỗ cố định. "Ý nghĩa:" không có nguồn nên review không bảo đảm được; thay bằng claim có chú thích thì review-node đối chiếu được với chính đoạn trích trên trang.
- **Phương án bị loại:** đặt nguyên văn và bản dịch trong frontmatter. Hook đọc frontmatter theo dòng (`split_frontmatter`), không đọc YAML nhiều dòng hay danh sách object; escape YAML làm nguyên văn lệch ký tự so với nguồn; trang có tới 5 đoạn trích; khối properties dài khó đọc.
- **Rủi ro đã nêu:** thân bài vẫn là lời viết lại nên có thể bỏ sót chi tiết như đoạn 101 bcbs144; review-node phải đối chiếu thân bài với khối nguyên văn. Khối trích nằm xa claim dẫn nó. 56 trang đã chép theo dạng trước (có đoạn mở bằng "Ý nghĩa:", đếm 2026-12-14) được giữ tới lần review hoặc ingest lại. Tới khi hook được sửa, `quotes:` và luật "khớp hai phía" chưa được kiểm bằng máy.

