# Schema — Quy tắc dự án LLM Wiki

> File này định nghĩa mô hình dữ liệu của wiki (§1–§12): wiki trông như thế nào. Quy trình từng bước của mỗi operation nằm ở `SKILL.md` trong `.claude/skills/` và đó là nguồn thực thi duy nhất; sửa quy trình thì sửa `SKILL.md` và ghi lý do vào `decisions.md`. `CLAUDE.md` và các skill tham chiếu tới các mục dưới đây, không lặp lại nội dung. Lý do đứng sau từng luật nằm ở `decisions.md` (mục *[2026-09-17] Lý do dời từ `00_schema.md`* và các mục trước đó); schema chỉ giữ luật.

## 1. Frontmatter chuẩn cho trang wiki (`02_wiki/*.md`)

```yaml
title:
type: entity | concept | case | analysis
tags: []
sources: []        # source id trong 03_state/_sources_manifest.md (§10)
quotes: []         # TUỲ CHỌN — chỉ trang dẫn nguồn chuẩn mực (§7 luật 4): dải dòng của các đoạn chép nguyên văn ở cuối thân bài, dạng `<source id> d.<từ>–<đến>`, inline list
status: stub | draft     # §9; trang cũ còn stable/stale được giữ nguyên
last_updated:
reviewed:          # TUỲ CHỌN — ngày trang được review đối chiếu nguồn; không có = chưa review (§9)
reviewed_by:       # user | model — bắt buộc khi có reviewed (§9)
part_of: []        # TUỲ CHỌN — quan hệ có loại (§6); 9 field, mỗi field một dòng, chỉ ghi field có giá trị:
                   # part_of · has_part · governs · governed_by · drives · driven_by · contrasts · analogous · related
```

## 2. Taxonomy (phân loại trang wiki)

| type | Mô tả | Tạo ở operation nào |
|---|---|---|
| entity | Người, tổ chức, công cụ, khung/hệ thống có danh tính riêng (vd: SNA, GFS) | Ingest |
| concept | Khái niệm, ý tưởng, định nghĩa tổng quát — áp dụng được ngoài 1 bối cảnh cụ thể | Ingest |
| case | Tường thuật gắn với 1 bối cảnh cụ thể (quốc gia + giai đoạn thời gian), không tổng quát hóa được, dùng làm minh chứng thực tế cho `concept` liên quan | Ingest |
| analysis | Tổng hợp, so sánh, nhận định agent tự sinh ra từ nhiều nguồn/trang đã có trong wiki | Query, Research (cần xác nhận người dùng trước khi tạo — `.claude/skills/query/SKILL.md` bước 5, `.claude/skills/research/SKILL.md` Pha 2–3) |

Loại trừ (không tạo trang wiki): bài tập/exercise cuối chương, bảng số liệu thô. Nếu cần, chỉ trích dẫn số liệu bên trong trang `case` liên quan, không tạo trang riêng cho bảng.

`concept` có một pattern con: **bridge note** — trang chỉ mô tả *quan hệ* giữa 2 khái niệm liền kề (vd `current-account-deficit-means-absorption-exceeds-national-income` nối `absorption` với `gndi`). Bridge note là trang độc lập, không nhét vào một trong hai trang đầu mút.

`analysis` có một pattern con: **tổng quan nhóm** — trang tổng hợp một nhóm chủ đề của `index.md`, nối các trang trục của nhóm và nêu nhóm đó gắn với nhóm nào. Mỗi nhóm tối đa một trang; trong `index.md` nó đứng dòng đầu của nhóm, dòng tóm tắt mở bằng `*(tổng quan nhóm)*`. Trang này tổng hợp theo chủ đề từ các trang đã có, nên không phải trang tóm tắt nguồn nói ở dưới.

**Ưu tiên lý luận trước tường thuật.** Khi một nguồn tách rõ phần khung khái niệm với phần tường thuật bối cảnh, ingest phần khung khái niệm trước; ingest phần bối cảnh **chỉ khi** wiki còn thiếu minh chứng cho một `concept` đã có. Phần bối cảnh bị bỏ qua vẫn có dòng riêng trong bản đồ chunk kèm lý do (§10).

**Không có trang tóm tắt nguồn.** Vai trò đó chia cho `03_state/` (bản kê và bản đồ chunk) và trường `sources:` cộng chú thích §7 luật 5 trên từng trang. Đây là lựa chọn có chủ đích, không phải thiếu sót.

## 3. Quy ước cấu trúc & đặt tên

- `02_wiki/` là cấu trúc phẳng — không tách thư mục con theo loại; phân loại qua trường `type`.
- Tên file trang wiki: kebab-case, khớp với `title`.
- **Ngôn ngữ:** `title` và tên file viết bằng **tiếng Anh**; thân bài viết bằng **tiếng Việt**, theo profile wiki của skill `writing-style`.
- `01_sources/` chỉ đọc theo quy tắc bắt buộc 1 của `CLAUDE.md`. Phép thử: mọi file `.md`/`.pdf` trong `01_sources/` đều có trong bản kê và khớp SHA-256 (`validate_wiki_page.py --verify-sources`).
- `03_state/` là vùng trạng thái do agent sở hữu, máy đọc được, gồm 1 bản kê xuất xứ chung `03_state/_sources_manifest.md` và 1 bản đồ chunk `03_state/<source id>.md` cho mỗi nguồn dài đã bắt đầu ingest (§10). `03_state/_graph_snapshot.tsv` là ảnh chụp đồ thị quan hệ do `--graph` ghi (§6); không sửa tay.
- Vùng capture tạm `_inbox.md` nằm ở gốc dự án, **không** nằm trong `02_wiki/` (§11).
- Báo cáo lint/audit/research lưu ở `Claude outputs/` (không commit), tên `lint-<YYYY-MM-DD>-<số trang>.md`, `audit-<YYYY-MM-DD>-<chủ đề>.md`, hoặc `research-<YYYY-MM-DD>-<chủ đề>-<sub id>.md`; bản đồ chủ đề của research là `research-map-<chủ đề>.md`, cập nhật qua các lượt. Research, audit, draft, log và transcript không phải tri thức đã được chấp nhận; chỉ trang trong `02_wiki/` mới là.

## 4. Ngưỡng vận hành

| Hoạt động | Ngưỡng |
|---|---|
| Kích thước 1 trang | Ngưỡng mềm: ≤ 1.000 từ/trang, ≤ 250 từ/đoạn dài nhất. Vượt ngưỡng là tín hiệu cần xem xét tách trang theo §5, đo bằng `--size`. Trang cũng phải đủ nhỏ để viết trọn trong 1 lượt; không viết hết được nghĩa là trang đang gộp nhiều ý, phải tách (§5) |
| Đọc wiki | Ingest, query, lint, research dùng mẫu hai lượt: lượt 1 quét frontmatter (rẻ), lượt 2 chỉ mở full content trang đã xác định là cần. Đây là cơ chế kiểm soát token chính |
| Ingest | Tạo/cập nhật tối đa 15 trang wiki mỗi lượt (stub không tính); không có ngưỡng dưới. Chunk chưa phủ hết thì lượt sau làm tiếp (§10) |
| Lint | Chạy khi người dùng gọi; bảng nợ in đầu phiên cho biết lúc nào nên chạy |
| Review | Tối đa 5 trang mỗi lượt |
| Research | Map: quét metadata không giới hạn, neighborhood 1 vòng. Deep read: 1 subcluster/lượt, đọc trọn tối đa 15 trang; enrich (ghi claim mới) tối đa 7 trang, ≤ 3 claim/trang; proposal ≤ 20 mục |

## 5. Nguyên tắc Atomic

Mỗi trang wiki chỉ chứa 1 ý tưởng/khái niệm duy nhất — **nhưng phải bao quát đầy đủ ý tưởng đó**. Atomic là điểm cân bằng, không phải "càng nhỏ càng tốt". Nội dung trích từ nguồn chứa >1 ý tưởng độc lập có thể đứng riêng → tách thành nhiều trang.

Ba dấu hiệu vi phạm:
- Trang có heading cấp 2+ trong thân bài → cần tách (§7).
- **Không đặt được title sắc gọn** → tư duy chưa rõ, hoặc trang đang chứa nhiều ý (§8).
- Vượt ngưỡng 1.000/250 từ sau merge/enrich (§4) → gợi ý tách trang mới, đo bằng `--size`.

Chủ đề (topic) là đơn vị gom nhóm tạm thời khi ingest (`.claude/skills/ingest/SKILL.md` bước 3) — một chủ đề thường chứa nhiều trang atomic. Luật Atomic quyết định ranh giới trang cuối cùng.

**Thành phần có tên kinh tế riêng phải có trang riêng.** Mọi thành phần trong một đồng nhất thức, bảng cân đối hay box có tên gọi kinh tế/tài chính thật (vd $W$ compensation of employees, $OS$ operating surplus, $CP$/$CG$, Treasury bills, SDR holdings) được tách thành trang `concept` riêng, dù trang có thể rất ngắn. Không có ngoại lệ theo loại box hay bảng (quyết định 2026-09-16).

**Không tách trang cho:** hệ số/tỷ trọng thuần đại số không mang tên kinh tế riêng (trọng số tăng trưởng trong công thức 5.4, tỷ lệ $b$ trong số nhân tiền, chỉ số thời gian $t$/$t-1$); đại lượng đã có trang riêng dưới tên khác — kiểm trùng bằng grep title/alias trước khi tạo.

## 6. Liên kết giữa các trang wiki (densely linked)

- Liên kết giữa trang wiki dùng `[[wikilink]]` ngay trong thân bài. Frontmatter không tạo liên kết; nó chỉ ghi *loại* của liên kết đã có (mục *Quan hệ có loại* bên dưới).
- **Hai dạng link, cùng một đích.** `[[tên-trang]]` và `[[tên-trang|nhãn hiển thị]]` là như nhau; phần trước `|` luôn là tên file. Đếm liên kết bằng `validate_wiki_page.py --backlinks [<trang>]`, không grep tay.
- `sources: []` chỉ trỏ tới nguồn (source id), không dùng để liên kết giữa các trang wiki.
- Trang hợp lệ có ít nhất 1 outlink và lý tưởng có backlink — trừ trang `status: stub` (§9). Tiêu chí lint: `.claude/skills/lint/SKILL.md`.
- Cách viết `[[wikilink]]` trong câu: §7.
- **`tags` KHÔNG phải cơ chế liên kết.** Tag chỉ là chỉ mục rẻ để lọc khi quét frontmatter. Quan hệ ý tưởng phải viết thành `[[wikilink]]` có lý do.
- **Stub link được khuyến khích:** khi cần trỏ tới khái niệm chưa ingest, tạo luôn trang `status: stub` rồi link — không hoãn sang batch sau.
- Heuristic chọn trang để link khi ingest: hỏi **"trang này sẽ cần xuất hiện lại trong ngữ cảnh nào?"** — không hỏi "trang này thuộc category nào".

### Quan hệ có loại

Mỗi `[[wikilink]]` có thể được gắn loại quan hệ bằng field frontmatter (§1). Danh sách loại là danh sách đóng, đọc từ trang chứa link sang trang đích:

| Field | Trang này … trang đích | Dạng ngược |
|---|---|---|
| `part_of` | là thành phần, cấp con hoặc trường hợp riêng của | `has_part` |
| `governs` | đo lường, quy định hoặc giới hạn | `governed_by` |
| `drives` | tác động tới, hoặc là đầu vào của | `driven_by` |
| `contrasts` | được đặt đối chiếu, phân biệt với | `contrasts` |
| `analogous` | mô tả cùng cơ chế ở một bối cảnh khác với | `analogous` |
| `related` | có liên hệ mà năm loại trên không nói đúng (vd "phần này được giải thích ở trang kia") | `related` |

- **Quan hệ chú giải link, không thay link.** Trang đích của mọi field phải xuất hiện như `[[wikilink]]` kèm lý do trong thân bài của chính trang đó (§7 luật 3). Hook từ chối quan hệ không có link tương ứng.
- **Chỉ ghi một chiều**, trên trang chứa link. Chiều ngược do máy suy ra; hai trang link qua lại thì mỗi trang ghi loại theo câu văn của mình.
- **Loại lấy từ câu chứa link**, không từ hiểu biết ngoài trang. Câu nói hai quan hệ thì trang đích nằm ở hai field.
- **Cặp lệch.** Hai trang link qua lại mà loại của hai phía không phải dạng ngược của nhau thì `--relations` liệt kê là *cặp lệch*. Đây là cảnh báo cho lint, không chặn ghi. `related` không tính là lệch với loại nào.
- **Gắn loại là sổ sách** (quy tắc bắt buộc 3 của `CLAUDE.md`): ingest gắn cho link nó viết, review-node gắn cho link của trang nó đọc trọn. Link cũ chưa có loại vẫn hợp lệ.
- **Trang tổng quan nhóm được miễn.** Link đi ra từ trang tổng quan nhóm (§2) không gắn loại: trang này nối tới mọi trang trục của nhóm nên loại của nó gần như luôn là `related` và làm loãng số đếm. `--relations` không tính các link đó là chưa có loại. Link từ trang khác trỏ về trang tổng quan vẫn gắn loại như thường.
- **Dữ liệu dẫn xuất.** Độ mạnh của link (mạnh = nằm trong câu đầu tiên của trang, vừa = phần còn lại), thứ hạng trang, độ mạnh giữa hai nhóm và bản đồ đều do `--graph`, `--neighbors`, `--map` tính từ thân bài, frontmatter và `index.md`. Chúng dùng để điều hướng và xếp ưu tiên, không phải tri thức đã được chấp nhận, và không được trích như claim.
- **Ghi nhận thay đổi.** `--graph` so thứ hạng và độ mạnh cặp nhóm với `03_state/_graph_snapshot.tsv`, so link mất và link đổi loại với commit gần nhất, in phần vượt ngưỡng rồi lưu ảnh chụp mới. Ảnh chụp được commit cùng lượt đã sinh ra nó.

## 7. Cấu trúc thân bài trang wiki

Thân bài (phần dưới frontmatter) tuân theo 6 luật:

1. **Không dùng heading (`##`, `###`...) trong thân bài.** Title là heading duy nhất. Cần heading để tách ý = phải tách trang (§5).
2. **Câu đầu tiên nêu thẳng định nghĩa/ý tưởng cốt lõi**, không dẫn nhập kiểu "Trong chương này...". Không giải thích lại kiến thức phổ quát.
3. **`[[wikilink]]` nằm trong câu văn, kèm lý do liên kết ngắn** — không dồn thành danh sách "xem thêm" cuối trang.
4. **Viết lại bằng ngôn ngữ của mình, không sao chép nguyên văn nguồn.** Công thức/định nghĩa kỹ thuật được giữ ký hiệu, phần diễn giải phải là lời viết lại. **Đồng nhất thức và công thức trình bày dưới dạng công thức**: `$$...$$` cho công thức đứng riêng dòng, `$...$` cho ký hiệu chèn trong câu.

   **Văn bản quy định, chuẩn mực: thân bài viết lại, nguyên văn đặt ở cuối trang** (`decisions.md` [2026-12-14]). Áp cho nguồn ghi `chuẩn mực (en)` hoặc `chuẩn mực (vi)` ở cột Loại văn bản của bản kê (§10). Sách, giáo trình và nguồn khác chỉ có thân bài viết lại.
   - **Thân bài** giống mọi trang: câu đầu nêu ý cốt lõi, claim viết lại kèm chú thích dòng (luật 5), wikilink nằm trong câu. Không có đoạn "Ý nghĩa:". Câu suy luận mà nguồn không nói thẳng thì ghi rõ là suy luận, như trang thường.
   - **Khối nguyên văn** là phần cuối của thân bài, sau mọi đoạn giải thích, ngăn với thân bài bằng một dòng `---` có dòng trống ở trước và sau (thiếu dòng trống phía trước thì Markdown đọc đoạn bên trên thành heading). Mỗi câu nguyên tắc, đoạn đánh số hoặc điều, khoản, điểm mà thân bài dẫn được chép một lần, dạng `> "…" (chú thích dòng)`. Nguồn tiếng Anh: ngay sau mỗi khối có một đoạn "Dịch:" đủ câu, thuật ngữ giữ theo wiki kèm tiếng Anh trong ngoặc. Nguồn tiếng Việt không có "Dịch:". Bảng, biểu mẫu: chỉ chép các dòng trang dùng tới (tên chỉ tiêu, mã số, hệ số), không chép cả bảng.
   - **Khớp hai phía:** mọi chú thích dòng tới nguồn chuẩn mực trong thân bài phải nằm trong dải của một đoạn ở khối nguyên văn. Field `quotes:` (§1) kê đúng các dải đó.
   - **Kiểm:** nguyên văn khớp từng ký tự với dòng nguồn (`--quotes`; hook chặn trang có `last_updated` từ 2026-12-12); khối `> "…"` bằng cả dải dòng, kể cả ký hiệu điểm như "a) " và dấu câu cuối dòng. Với trang có `last_updated` từ 2026-12-14, hook, `--all` và `--quotes` kiểm thêm bố cục: dòng `---`, khối nằm sau nó, "Dịch:" theo ngôn ngữ nguồn, không có "Ý nghĩa:", `quotes:` khớp các khối và luật khớp hai phía. `/review-node` đối chiếu "Dịch:" với nguyên văn, và đối chiếu claim thân bài với nguyên văn như claim thường.
   - **Trang cũ:** trang đã chép theo dạng trước (nguyên văn, "Dịch:", "Ý nghĩa:" xen trong thân bài) vẫn hợp lệ cho tới khi được review hoặc ingest lại. Trang có `last_updated` từ 2026-12-14 theo dạng mới. Trang của nguồn chuẩn mực còn viết lại hoàn toàn thì bổ sung khối nguyên văn khi được review hoặc ingest lại.
5. **Claim lấy từ nguồn dài phải kèm chú thích vị trí** ngay sau claim, dạng `(<source id>, <chương>, <mục>, d.<từ>–<đến>)`. Nguồn nhiều file (§10) thêm file: `(<source id>, <chương>, <mục>, file <hậu tố>, d.<từ>–<đến>)`, vd `(fixed_income_during, Ch.4, Bank Money Creation, file -5, d.12–30)`. Nguồn ngắn không bắt buộc.

   Chú thích đi kèm **claim**, không đi kèm trang: mỗi claim mang chú thích của mục sinh ra nó; không dồn thành một chú thích cuối trang.

   **Áp dụng cho trang có `last_updated` từ 2026-09-14.** Trang cũ hơn không backfill hàng loạt; nợ trả dần khi trang được sửa nội dung. Hook thực thi theo `last_updated`.

   **`last_updated` đo nội dung, không đo liên kết.** Chỉ nâng khi claim thay đổi (thêm, sửa, xoá claim; merge nguồn mới). Chỉ chèn `[[wikilink]]`, thêm chú thích vị trí cho claim có sẵn, hoặc thêm, sửa field quan hệ (§6) → **không** nâng.

6. **Người đọc là chủ wiki khi quay lại sau này.** Trang tự đủ nghĩa: đọc riêng trang cùng các link của nó vẫn hiểu ý chính và lý do nối với các trang khác, không cần mở nguồn gốc. Tổ chức theo ý, không theo trình tự chương của nguồn. Không giọng thuyết phục, khuyến nghị hay nhấn mạnh tầm quan trọng bằng từ ngữ (danh từ hành động/tính từ cảm tính); ưu tiên mật độ ý hơn trau chuốt. Áp dụng cách viết `--style` của skill `writing-style`.

Ví dụ:

```markdown
---
title: gdp
type: concept
tags: [national-accounts, sna]
sources: [imf_macro_accounting]
status: draft
last_updated: 2026-09-12
---

GDP (Gross Domestic Product) là tổng giá trị gia tăng (value added) của tất cả các khu vực
trong nền kinh tế, tính theo nguyên tắc cư trú (residency) — chỉ sản xuất của đơn vị cư trú
được tính, không phân biệt quốc tịch (imf_macro_accounting, Ch.2, The Main Aggregates, d.650–679).

GDP có thể tính theo 3 cách tương đương: [[production-income-and-expenditure-approaches-yield-the-same-gdp]]
(imf_macro_accounting, Ch.2, Alternative Approaches to Determining GDP, d.684–750). Đây là khái niệm gross —
đã bao gồm khấu hao — nên khi cần đo năng lực sản xuất tăng thêm thật sự thì phải trừ khấu hao ra.
Bản thân con số GDP trộn lẫn thay đổi giá với thay đổi sản lượng, nên mọi so sánh qua thời gian
đều phải đi qua [[real-gdp]] (imf_macro_accounting, Ch.2, Nominal and Real GDP, d.882–915). Vì GDP chỉ
tính thu nhập phát sinh trong nước, nó bỏ qua thu nhập nhận từ/trả cho người không cư trú — đây là
lý do cần [[gni]] bổ sung (imf_macro_accounting, Ch.2, Gross National Income, d.757–779).
```

Bốn chú thích trỏ tới bốn mục khác nhau của cùng một chương: mỗi claim về đúng chỗ sinh ra nó.

## 8. Quy ước đặt title

Title là **giao diện (API) của trang** — thứ các trang khác gọi tới qua `[[wikilink]]`. Đọc riêng title vẫn hiểu trang nói gì, không cần biết nguồn.

| Loại nội dung | Dạng title | Ví dụ |
|---|---|---|
| Thuật ngữ cốt lõi nhiều trang trỏ tới (`concept`, `entity`) | Danh từ / cụm danh từ | `gdp`, `absorption`, `system-of-national-accounts-sna` |
| Nhận định, phát hiện, tường thuật (`case`, `analysis`, bridge note) | **Câu trần thuật hoàn chỉnh** | `polands-excess-wage-tax-popiwek-was-discontinued-after-five-years` |
| `concept` có nội dung là nhận định (*declarative note*) | **Câu trần thuật hoàn chỉnh** | `wage-controls-lose-effectiveness-rapidly-after-a-short-period` |
| Nội dung nguồn còn tranh luận, chưa đủ chứng cứ | **Câu hỏi** | `to-what-extent-was-polands-early-transition-output-decline-overstated` |

Ba luật kèm theo:

1. **Title phủ định hợp lệ khi bản thân nhận định là phủ định.** Không ép đổi sang dạng xác định; chỉ viết lại khi có dạng xác định vừa giữ nghĩa vừa nói được nhiều hơn (vd `mps-cannot-measure-non-material-services` → `mps-counts-only-output-of-the-material-sphere`).
2. **Title dạng câu hỏi là trạng thái tạm.** Đủ chứng cứ thì refactor thành câu trần thuật và cập nhật các `[[wikilink]]` trỏ tới.
3. **Không đặt được title sắc gọn = trang vi phạm Atomic** (§5) — tách trang.

Tên file luôn là kebab-case của title (§3).

## 9. `status` và `reviewed`

| status | Nghĩa | Chuyển tiếp |
|---|---|---|
| `stub` | Chỉ có title + frontmatter, thân bài rỗng hoặc 1 câu. Sinh ra khi trang khác cần link tới khái niệm chưa ingest (§6) | → `draft` khi ingest ghi nội dung thật |
| `draft` | Đã có nội dung từ ít nhất 1 nguồn | Không có bước tiếp; độ tin cậy đo bằng `reviewed` |

Trang ghi trước 2026-10-10 còn mang `stable` hoặc `stale`. Hook vẫn chấp nhận hai giá trị này; không operation nào đọc hay ghi chúng nữa, và không sửa hàng loạt.

### Trường `reviewed` / `reviewed_by`

`status` chỉ phân biệt trang giữ chỗ với trang có nội dung. Việc trang đã được đối chiếu nguồn dùng cặp trường tuỳ chọn **`reviewed:` + `reviewed_by:`** (§1). Không có cặp này = chưa review.

- Hook chỉ kiểm khi trường có mặt: `reviewed:` là ngày `YYYY-MM-DD` và đi kèm `reviewed_by: user` hoặc `reviewed_by: model`.
- **`reviewed_by: model`** — agent đặt qua `/review-node` (`.claude/skills/review-node/SKILL.md`) sau khi đối chiếu từng claim với đúng đoạn nguồn. Đây là kiểm chứng nội dung khớp nguồn, không phải *người đã đọc*.
- **`reviewed_by: user`** — chỉ người dùng ghi. Agent không ghi đè `user`; người dùng được ghi đè `model` bằng `user`.
- `reviewed:` cũ hơn `last_updated:` = trang đã đổi sau lần duyệt. Lint liệt kê các trang này ở tiêu chí *claim cũ*; hàng đợi mặc định của `/review-node` nhặt lại chúng.

## 10. Nguồn: phân loại, bản kê và file trạng thái

### Ngưỡng phân loại

Một nguồn là **nguồn dài** khi vượt bất kỳ ngưỡng nào:

| Chỉ số | Ngưỡng nguồn dài |
|---|---|
| Dung lượng text | > 120 KB |
| Số dòng | > 1.200 dòng |
| Một chương đơn lẻ | tự nó vượt một trong hai ngưỡng trên |

Không dùng số heading làm tiêu chí. Đo bằng lệnh `wc -c -l <file>`, không ước lượng. Nguồn nhiều file đo trên tổng các file.

Phân loại của từng nguồn ghi ở bản kê (dưới), không ghi ở đây.

### Bản kê xuất xứ nguồn

`03_state/_sources_manifest.md` là nơi duy nhất liệt kê nguồn. Gồm:

- **Bảng Source id**: `source id` · thư mục trong `01_sources/` · phân loại · state file · loại văn bản (`chuẩn mực (en)`, `chuẩn mực (vi)` cho văn bản quy định, chuẩn mực theo §7 luật 4; `—` cho nguồn khác). `source id` là khoá dùng trong `sources:` (§1), trong chú thích §7 luật 5 và làm tên `03_state/<source id>.md`. Nguồn mới dùng snake_case. Hook đọc bảng này để biết nguồn nào là nguồn dài và để báo `sources:` trỏ tới id lạ.
- **Mỗi nguồn một mục**: nhan đề, tác giả, nơi và năm xuất bản, cách có file, và bảng đường dẫn · bytes · số dòng · SHA-256 cho từng file `.md`/`.pdf`.

Thêm nguồn mới vào bản kê **ngay trong lượt ingest đầu tiên** của nguồn đó. `validate_wiki_page.py --verify-sources` so bản kê với đĩa; `--lint` đã gồm lệnh này.

### File trạng thái ingest

Mỗi **nguồn dài** có đúng 1 file `03_state/<source id>.md`, tạo ở lượt ingest đầu. File này chỉ giữ hai thứ ghi tay: bản đồ chunk và các mục người dùng đã duyệt bỏ qua. Câu hỏi "còn lại phần nào" do `validate_wiki_page.py --coverage <source id>` trả lời, tính từ chú thích §7 luật 5 trên các trang; không ai đánh dấu chunk xong bằng tay. `log.md` kể *chuyện gì đã xảy ra*, không dùng để suy ra tiến độ.

Không đặt file trạng thái cạnh nguồn trong `01_sources/` (luật bất biến §3). Lượt audit sau đừng đề xuất chuyển ngược lại.

Cấu trúc: frontmatter tối thiểu + một bảng bản đồ chunk.

```markdown
---
source: <source id>
file: <đường dẫn file nguồn, tính từ gốc dự án>
total_lines: <số dòng>
last_updated: YYYY-MM-DD
---

| Chunk | Dòng | Mục trong nguồn | Ghi chú |
|---|---|---|---|
| Ch.2 · cụm A — đại lượng hạch toán | d.607–934 | The System of National Accounts → Problems of GDP Measurement | bỏ qua: Exercises — bài tập |
| Ch.3 — Fiscal Accounting | d.1954–3425 | ... | |
| Mục lục | d.1–120 | Contents | bỏ qua, không tạo trang |
```

`--coverage` xếp mỗi chunk vào một trong bốn trạng thái:

| Trạng thái | Nghĩa |
|---|---|
| `phu` | mọi mục (heading) của chunk đã được chú thích §7 luật 5 trích, hoặc được ghi `bỏ qua: <heading> — <lý do>` ở cột *Ghi chú* |
| `do` | đã có chú thích trích tới chunk nhưng còn mục chưa phủ; lệnh liệt kê từng mục |
| `chua` | chưa trang nào trích tới chunk |
| `mien` | cả chunk được ghi "bỏ qua, không tạo trang" |

Dòng `bỏ qua:` chỉ ghi cho mục người dùng đã duyệt ở ingest bước 2. State file tạo trước 2026-10-10 còn cột `Xong` với `[x]`/`[~]`/`[ ]`; lệnh không đọc cột này nữa và không cần xoá.

Đơn vị chunk: **chương** với nguồn có chương; **cụm chủ đề** khi một chương tự nó vượt ngưỡng nguồn dài. Mỗi chunk ghi dải dòng `d.<từ>–<đến>` theo file khai ở `file:`. Chunk cố ý bỏ qua (mục lục, lời tựa, bài tập, phụ lục số liệu thô — §2) vẫn có dòng riêng và ghi "bỏ qua, không tạo trang".

**Nguồn nhiều file** (một cuốn sách tách thành nhiều file, vd `fixed_income_during` có 42 file theo chương): một source id, một mục bản kê liệt kê mọi file, một state file. `file:` khai mẫu tên file; mỗi dòng chunk ghi file ở cột *Mục trong nguồn* (vd `File -5.md: Chapter 4`); dải dòng tính trong file đó. Chú thích §7 luật 5 thêm hậu tố file.

Dòng ghi chú về nguồn (ghi chú người dùng, đặc điểm bản chuyển đổi) được phép đặt giữa frontmatter và bảng; lịch sử xử lý không đặt ở đây.

## 11. Vùng capture tạm (`_inbox.md`)

`_inbox.md` ở gốc dự án ghi ý tưởng/insight chưa đủ chín thành trang evergreen: câu hỏi chợt nảy ra khi đọc nguồn, nghi ngờ về một trang đã có, liên kết chưa chắc, chủ đề muốn ingest sau, vấn đề cấu trúc do review phát hiện. `status: stub` không thay được vùng này: stub giữ chỗ cho khái niệm *đã biết tên*.

- Định dạng phẳng, mỗi ý 1 gạch đầu dòng kèm ngày: `- [YYYY-MM-DD] <ý tưởng>`. Không frontmatter, không luật trang wiki.
- `_inbox.md` nằm **ngoài mạng liên kết**: không `[[wikilink]]` nào trỏ vào, không xuất hiện trong `index.md`.
- **Hàng chờ chung của mọi operation.** Việc phát hiện ngoài phạm vi của lượt đang chạy (lỗi cấu trúc, claim nghi sai, câu hỏi wiki chưa trả lời được) ghi một dòng vào đây thay vì sửa tiện tay.
- **Triage mỗi lượt lint.** Mỗi mục có đúng 3 kết cục: nâng thành trang wiki, gộp vào trang đã có, hoặc xoá.

## 12. Định dạng `log.md`

`log.md` là nhật ký append-only, mỗi operation đúng **1 mục**:

```markdown
## [YYYY-MM-DD:hh-MM-ss] <op> | <tiêu đề ngắn>
- tối đa 3 dòng gạch đầu dòng: kết quả, số trang, phần còn lại
```

- **Dấu thời gian:** giờ Việt Nam (UTC+7), 24 giờ. Lấy bằng `python .claude/hooks/validate_wiki_page.py --now` — không ước lượng, không dùng giờ UTC của máy. Mục ghi trước 2026-09-15 để `00-00-00` = *không rõ giờ*.
- **`<op>` chỉ nhận 7 giá trị:** `ingest` · `query` · `lint` · `review` (skill `/review-node`) · `research` (skill `/research`) · `schema` (sửa schema/skill/hook/tài liệu vận hành) · `repo` (git: publish, rollback, tag).
- **Tiền tố `## [` là giao diện máy đọc** — `grep "^## \[" log.md | tail -5` lấy 5 mục gần nhất. Không viết `## [` ở đầu dòng cho mục đích khác.
- Mục `promote` ghi trước 2026-10-10 giữ nguyên; operation này đã bỏ.
- **Log không chứa lập luận.** Lý do → `decisions.md`. Ý tưởng dang dở → `_inbox.md`. Trạng thái "còn lại phần nào" → `03_state/`.
- Mục mới luôn thêm ở **cuối file**; không sửa mục cũ. Mục cũ sai thì mục kế tiếp cùng loại ghi đính chính.
- Bản log dài trước khi rút gọn (2026-09-15): `git show e2adb7a:log.md`.
