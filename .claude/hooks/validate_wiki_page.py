#!/usr/bin/env python3
"""PostToolUse hook: kiem tra trang wiki ngay sau khi ghi.

Ap dung cho file .md trong 02_wiki/ (tru index.md). Kiem cac luat trong
00_schema.md: frontmatter (§1), taxonomy (§2), ten file khop title (§3),
than bai khong heading + link kem ly do + chu thich vi tri (§7), quy uoc
title (§8), vong doi status + cap reviewed/reviewed_by (§9).

Che do:
  - hook              : doc JSON tu stdin (PostToolUse tren Write|Edit).
  - --all             : quet toan bo 02_wiki/, ke ca trang mo coi va trang chua co
                        trong index.md. Dung cho file ghi bang shell, vi hook chi bat
                        duoc tool Write|Edit.
  - --backlinks [p]   : khong co p -> bang so backlink moi trang (giam dan);
                        co p -> liet ke trang tro toi p (ca dang [[p|nhan]]).
  - --ocr             : quet than bai (bo [[link]], $cong thuc$, `code`) tim 6 ho
                        mau loi OCR (lint). Ket qua la ung vien, can doc xac nhan.
  - --verify-sources  : so bytes/dong/SHA-256 cua 01_sources/ voi
                        03_state/_sources_manifest.md (quy tac bat buoc 1).
  - --coverage [sid]  : chunk trong 03_state/ -> trang thai tinh tu chu thich §7 luat 5
                        (phu / do / chua / mien, §10), % dong duoc trich va cac muc
                        (heading) chua trang nao trich. Khong doc cot Xong ghi tay.
                        Khong doi so -> tong ket moi nguon.
  - --size [p]        : trang > 1.000 tu hoac co doan > 250 tu (Atomic, §4). Khong doi so
                        -> tat ca trang. Trang do duoc dung cho ingest/research de chac
                        merge co nay phai tach trang moi, khong cong them claim vao trang cu.
  - --style [p]       : tim cum cam B2, filler I1-I4, in dam >= 5/trang (G3), heading con
                        sot (G4) va nhom §7 luat 6 (giong khuyen nghi, nhan manh vai tro
                        khong kem so, tu quy chieu toi trang/nguon). Khong doi so -> tat ca
                        trang. Tin hieu tho cho lint doc tay, khong phan quyet.
  - --quotes [p]      : trich doan tieng Anh trong ngoac kep dung truoc chu thich (sid, ..., d.N)
                        phai khop tung ky tu dong nguon; khoi `> "..."` phai bang ca dai dong.
                        Nguon "chuẩn mực (en|vi)" o cot cuoi bang Source id cua ban ke: trang co
                        last_updated tu 2026-12-12 ma lech -> exit 2, hook va --all cung chan; trang
                        cu va nguon khac chi in ung vien de doc tay. Trang tu 2026-12-14 kiem them
                        bo cuc (§7 luat 4): khoi nguyen van sau dong `---` o cuoi trang, "Dịch:" sau
                        khoi tieng Anh, khong "Ý nghĩa:", field `quotes:` khop cac khoi, moi chu
                        thich dong toi nguon chuan muc trong than bai nam trong dai mot khoi.
  - --now             : gio Viet Nam dang YYYY-MM-DD:hh-MM-ss cho log.md (§12).
  - --lint            : chay gop --all, --verify-sources, --coverage, --size, --style,
                        --ocr, --quotes, --relations, --graph --no-save va in mot bang tong (buoc 1 cua lint).
  - --graph [--no-save] : do thi quan he (§6): so xep hang, do manh cap nhom voi
                        03_state/_graph_snapshot.tsv va link mat / doi loai voi HEAD cua git,
                        in thong bao, luu anh chup moi. Chay sau moi operation co ghi trang.
  - --neighbors p [--type t] [--hops n] : lang gieng cua trang p theo loai quan he, ca hai chieu.
  - --relations [x]   : khong doi so -> so link da gan loai va cap gan loai lech nhau;
                        x la ten trang hoac ten nhom -> tung link kem cau chua no (de gan loai).
  - --map <linh vuc>  : ban do HTML cua mot linh vuc vao Claude outputs/.
  - --session-start   : in bang no va handoff moi nhat trong .claude/session_handoffs/
                        (hook SessionStart). Luon exit 0.
  - --guard-sources   : hook PreToolUse tren Bash|PowerShell: chan lenh shell ghi vao
                        01_sources/ (quy tac bat buoc 1). Loc theo mau, khong phai sandbox.

Exit 0 = dat. Exit 2 = co van de, stderr duoc chuyen lai cho agent.
Moi loi khong luong truoc deu exit 0 de khong chan luong lam viec.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

REQUIRED_FIELDS = ["title", "type", "tags", "sources", "status", "last_updated"]
VALID_TYPES = {"entity", "concept", "case", "analysis"}
VALID_STATUS = {"stub", "draft", "stable", "stale"}
VALID_REVIEWERS = {"user", "model"}
# §6: loai quan he ghi o frontmatter cua trang chua link. Danh sach dong.
RELATION_FIELDS = ["part_of", "has_part", "governs", "governed_by", "drives", "driven_by",
                   "contrasts", "analogous", "related"]

# §7 luat 5 chi ap cho trang duoc ghi TU ngay luat co hieu luc tro di.
# 51 trang cu giu nguyen, khong backfill hang loat -- nhung trang nao
# duoc cham vao (last_updated duoc nang len) thi phai co chu thich.
CITATION_RULE_FROM = datetime.date(2026, 9, 14)

DEBUG = os.environ.get("WIKI_HOOK_DEBUG") == "1"

PARA_SOFT_LIMIT = 250  # §4: nguong mem, vuot thi xem xet tach trang


def long_paras(body, limit=PARA_SOFT_LIMIT):
    """(so tu, 8 tu dau) cua moi doan vuot nguong mem (§4)."""
    paras = [p.split() for p in body.split("\n\n") if p.strip()]
    return [(len(p), " ".join(p[:8])) for p in paras if len(p) > limit]


def bail(exc):
    """Fail-open: khong bao gio chan luong lam viec vi loi cua chinh hook."""
    if DEBUG:
        import traceback

        traceback.print_exception(type(exc), exc, exc.__traceback__, file=sys.stderr)
    sys.exit(0)


def read_stdin_path():
    raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="replace")
    payload = json.loads(raw)
    tool_input = payload.get("tool_input") or {}
    return tool_input.get("file_path") or tool_input.get("notebook_path")


def in_wiki(path):
    parts = [p.lower() for p in os.path.normpath(path).split(os.sep)]
    return "02_wiki" in parts and path.lower().endswith(".md")


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = re.search(r"^---\s*$", text[3:], re.MULTILINE)
    if not end:
        return None, text
    raw = text[3 : 3 + end.start()]
    body = text[3 + end.end() :]
    fields = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields, body


def strip_code_fences(body):
    out, fenced = [], False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            out.append(line)
    return "\n".join(out)


def kebab(s):
    s = s.strip().strip("\"'").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def yaml_list(raw):
    """`[a, b]` hoac `[]` -> list cac phan tu khong rong."""
    raw = (raw or "").strip()
    if raw.startswith("[") and raw.endswith("]"):
        raw = raw[1:-1]
    return [x.strip().strip("\"'") for x in raw.split(",") if x.strip().strip("\"'")]


def link_targets(clean):
    """[[a]] va [[a|nhan hien thi]] deu tra ve 'a' (§6)."""
    return [m.group(1).split("|")[0].strip() for m in re.finditer(r"\[\[([^\]]+)\]\]", clean)]


def wiki_dir_of(path):
    d = os.path.dirname(os.path.abspath(path))
    return d if os.path.basename(d).lower() == "02_wiki" else None


def existing_pages(wiki_dir):
    if not wiki_dir or not os.path.isdir(wiki_dir):
        return None
    return {
        os.path.splitext(f)[0]
        for f in os.listdir(wiki_dir)
        if f.lower().endswith(".md") and f.lower() != "index.md"
    }


def manifest_sources(root):
    """Bang Source id trong 03_state/_sources_manifest.md -> {id: phan loai}."""
    path = os.path.join(root, "03_state", "_sources_manifest.md")
    out = {}
    try:
        with open(path, encoding="utf-8-sig") as fh:
            for line in fh:
                m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*`[^|]*/`\s*\|\s*([^|]+?)\s*\|", line)
                if m:
                    out[m.group(1)] = m.group(2)
    except OSError:
        pass
    return out


def long_sources(wiki_dir):
    """Nguon dai (§10) = nguon ban ke xep 'Nguon dai' HOAC co file trang thai
    trong 03_state/. Doc ban ke de nguon dai chua dung state file van bi ep §7 luat 5."""
    if not wiki_dir:
        return set()
    root = os.path.dirname(wiki_dir)
    found = {k for k, v in manifest_sources(root).items() if "dài" in v.lower()}
    state = os.path.join(root, "03_state")
    if os.path.isdir(state):
        found |= {
            os.path.splitext(f)[0]
            for f in os.listdir(state)
            if f.lower().endswith(".md") and not f.startswith("_")
        }
    return found


def known_sources(wiki_dir):
    return set(manifest_sources(os.path.dirname(wiki_dir))) if wiki_dir else set()


def parse_date(raw):
    try:
        return datetime.date.fromisoformat((raw or "").strip().strip("\"'"))
    except ValueError:
        return None


def check(path, pages=None, longsrc=None, known=None):
    problems = []
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()

    fields, body = split_frontmatter(text)
    if fields is None:
        return ["Thieu frontmatter YAML (§1). Trang wiki phai mo dau bang khoi ---."]

    for field in REQUIRED_FIELDS:
        if field not in fields:
            problems.append("Frontmatter thieu truong `%s` (§1)." % field)

    ptype = fields.get("type", "")
    if ptype and ptype not in VALID_TYPES:
        problems.append(
            "type=`%s` khong hop le (§2). Chi chap nhan: %s."
            % (ptype, ", ".join(sorted(VALID_TYPES)))
        )

    status = fields.get("status", "")
    if status and status not in VALID_STATUS:
        problems.append(
            "status=`%s` khong hop le (§9). Chi chap nhan: %s."
            % (status, ", ".join(sorted(VALID_STATUS)))
        )

    title = fields.get("title", "")
    stem = os.path.splitext(os.path.basename(path))[0]
    if title and kebab(title) != stem.lower():
        problems.append(
            "Ten file `%s` khong khop kebab-case cua title `%s` (§3)." % (stem, title)
        )

    # §8: case/analysis phai dat title dang cau, khong phai danh tu.
    # Chi bat truong hop ro rang (<= 2 tu) de khong bao gia.
    if ptype in ("case", "analysis") and stem.count("-") < 2:
        problems.append(
            "Trang `%s` dat title dang danh tu (§8). `case`/`analysis` phai dung "
            "cau khang dinh hoan chinh, hoac cau hoi neu nguon chua ket luan." % ptype
        )

    srcs = yaml_list(fields.get("sources", ""))
    if "sources" in fields and not srcs:
        problems.append(
            "`sources: []` rong (§1). Moi trang phai tro ve it nhat 1 nguon trong "
            "01_sources/ -- tru khi trang duoc sinh tu Query, khi do ghi nguon goc "
            "cua cac trang da tong hop."
        )

    if known:
        unknown = [s for s in srcs if s not in known]
        if unknown:
            problems.append(
                "`sources:` co nguon khong co trong 03_state/_sources_manifest.md: %s (§10). "
                "Dung dung source id cua ban ke; nguon moi phai them vao ban ke o luot ingest dau."
                % ", ".join(unknown)
            )

    updated = parse_date(fields.get("last_updated", ""))
    if "last_updated" in fields and updated is None:
        problems.append(
            "`last_updated: %s` khong phai ngay dang YYYY-MM-DD (§1)."
            % fields.get("last_updated", "")
        )

    # §9: reviewed + reviewed_by di thanh cap.
    if "reviewed" in fields or "reviewed_by" in fields:
        if parse_date(fields.get("reviewed", "")) is None:
            problems.append(
                "`reviewed: %s` phai la ngay YYYY-MM-DD va di kem `reviewed_by` (§9)."
                % fields.get("reviewed", "")
            )
        who = fields.get("reviewed_by", "").strip().strip("\"'")
        if who not in VALID_REVIEWERS:
            problems.append(
                "`reviewed_by: %s` khong hop le (§9). Chi chap nhan: user, model."
                % fields.get("reviewed_by", "")
            )

    clean = strip_code_fences(body)

    for i, line in enumerate(clean.splitlines(), 1):
        if re.match(r"^#{1,6}\s+\S", line):
            problems.append(
                "Dong %d co heading trong than bai (§7 luat 1): %s\n"
                "  -> Can heading de tach y = dau hieu phai TACH TRANG (§5), "
                "khong them heading." % (i, line.strip()[:60])
            )
            break

    targets = link_targets(clean)
    if status != "stub" and not targets:
        problems.append(
            "Than bai khong co [[wikilink]] nao (§6). Trang se thanh mo coi o lint. "
            "Neu khai niem can link chua co trang -> tao trang status: stub roi link ngay, "
            "khong hoan sang batch sau."
        )

    # Link chet: [[x]] va [[x|nhan]] deu phai tro toi trang co that.
    if pages is not None:
        for t in sorted(set(targets)):
            if t and t != stem and t not in pages:
                problems.append(
                    "[[%s]] tro toi trang khong ton tai (§6). Tao trang `status: stub` "
                    "roi link, hoac sua lai ten trang." % t
                )

    for i, line in enumerate(clean.splitlines(), 1):
        if re.match(r"^\s*[-*+]\s*\[\[", line):
            problems.append(
                "Dong %d don link thanh danh sach kieu \"xem them\" (§7 luat 3). "
                "[[wikilink]] phai nam TRONG cau van kem ly do lien ket." % i
            )
            break

    # §6: quan he co loai chi chu giai cho link da co trong than bai.
    linked = set(targets)
    for rf in RELATION_FIELDS:
        if rf not in fields:
            continue
        raw = fields[rf].strip()
        if not (raw.startswith("[") and raw.endswith("]")):
            problems.append(
                "`%s:` phai la inline list `[trang-a, trang-b]` tren mot dong (§1, §6)." % rf
            )
            continue
        for t in yaml_list(raw):
            if t == stem:
                problems.append("`%s:` tro toi chinh trang nay (§6)." % rf)
            elif pages is not None and t not in pages:
                problems.append("`%s:` tro toi trang khong ton tai: %s (§6)." % (rf, t))
            elif t not in linked:
                problems.append(
                    "`%s: %s` khong co [[wikilink]] tuong ung trong than bai (§6). Quan he co "
                    "loai chi chu giai cho link da co kem ly do; them link vao cau van hoac bo "
                    "quan he." % (rf, t)
                )

    # §7 luat 5: claim tu nguon dai phai kem chu thich vi tri.
    if longsrc and status != "stub" and updated and updated >= CITATION_RULE_FROM:
        from_long = [s for s in srcs if s in longsrc]
        if from_long:
            has_cite = re.search(r"d\.\d+\s*[–-]\s*\d+", clean) or any(
                re.search(r"\(\s*%s\s*," % re.escape(s), clean) for s in from_long
            )
            if not has_cite:
                problems.append(
                    "Claim lay tu nguon dai (%s) ma than bai khong co chu thich vi tri (§7 luat 5).\n"
                    "  -> Moi claim ghi `(<nguon>, <chuong>, <muc>, d.<tu>-<den>)` ngay sau claim.\n"
                    "  -> Dai dong lay tu chunk dang doc trong 03_state/<nguon>.md."
                    % ", ".join(from_long)
                )

    # §7 luat 4: nguon loai "chuan muc" (cot Loai van ban cua ban ke) chep nguyen van; trang ghi
    # tu VERBATIM_RULE_FROM tro di phai khop dong nguon. Trang cu doi dan (--quotes bao ung vien).
    root = os.path.dirname(wiki_dir_of(path)) if wiki_dir_of(path) else None
    if root and updated and updated >= VERBATIM_RULE_FROM:
        try:
            langs = verbatim_sources(root)
            if langs:
                problems += quote_problems(path, body, root, langs)[0]
                if updated >= LAYOUT_RULE_FROM and status != "stub":
                    problems += layout_problems(fields, body, langs)
        except Exception as exc:
            if DEBUG:
                sys.stderr.write("quote check loi: %s\n" % exc)

    return problems


# §7 luat 4 (decisions.md 2026-12-12): van ban quy dinh, chuan muc chep nguyen van kem giai
# thich. Trich doan trong ngoac kep dung truoc chu thich (sid, ..., d.N) phai khop tung ky tu
# dong nguon. Nguon tieng Anh chi xet trich doan "tieng Anh" (>= 3 tu, khong dau tieng Viet) de
# khong bat nham ban dich trong ngoac kep; nguon tieng Viet xet moi trich doan >= 3 tu.
QUOTE_RE = re.compile(r'"([^"\n]{3,}?)"')
QCITE_RE = re.compile(r"\(([a-z0-9_]+),([^()]*?)\bd\.(\d+)(?:\s*[–-]\s*(\d+))?[^()]*\)")
VI_MARKS = set("ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ")
VERBATIM_RULE_FROM = datetime.date(2026, 12, 12)
_QSRC = {}


def verbatim_sources(root):
    """Cot cuoi bang Source id: `chuẩn mực (en)` / `chuẩn mực (vi)` -> {source id: "en"|"vi"}."""
    out = {}
    try:
        with open(os.path.join(root, "03_state", "_sources_manifest.md"), encoding="utf-8-sig") as fh:
            for line in fh:
                m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*`[^|]*/`\s*\|", line)
                if m:
                    k = re.search(r"chuẩn mực\s*\((en|vi)\)", line.split("|")[-2])
                    if k:
                        out[m.group(1)] = k.group(1)
    except OSError:
        pass
    return out


# §7 luat 4 dang [2026-12-14]: than bai viet lai; khoi nguyen van `> "..." (chu thich)` (+ "Dịch:"
# voi nguon tieng Anh) o cuoi trang sau dong `---`; field `quotes:` ke dung dai dong cac khoi;
# moi chu thich dong toi nguon chuan muc trong than bai nam trong dai cua mot khoi (khop hai phia).
LAYOUT_RULE_FROM = datetime.date(2026, 12, 14)
QENTRY_RE = re.compile(r"^([a-z0-9_]+)\s+d\.(\d+)(?:\s*[–-]\s*(\d+))?$")


def layout_problems(fields, body, langs):
    """-> danh sach van de bo cuc nguyen van cua mot trang; [] neu trang khong dan nguon chuan muc."""
    paras = [p.strip() for p in re.split(r"\n[ \t]*\n", strip_code_fences(body)) if p.strip()]
    out, blocks, cites = [], [], []
    for i, p in enumerate(paras):
        refs = [(c.group(1), int(c.group(3)), int(c.group(4) or c.group(3)))
                for c in QCITE_RE.finditer(p) if c.group(1) in langs]
        if p.startswith('> "'):
            if refs:
                blocks.append((i,) + refs[0])
        elif refs:
            cites += refs
    raw = fields.get("quotes")
    if not blocks and not cites and raw is None:
        return out
    fmt = lambda s, a, b: "%s d.%s" % (s, a if a == b else "%d-%d" % (a, b))

    for p in paras:
        if re.search(r"\n---$", p):
            out.append("Dong `---` thieu dong trong phia truoc (§7 luat 4): Markdown doc doan tren "
                       "thanh heading. Chen mot dong trong truoc `---`.")
        if p.startswith("Ý nghĩa:"):
            out.append("Trang dang [2026-12-14] khong co doan \"Ý nghĩa:\" (§7 luat 4, decisions.md "
                       "2026-12-14). Chuyen y thanh claim co chu thich trong than bai, hoac ghi ro la suy luan.")
            break

    seps = [i for i, p in enumerate(paras) if p == "---"]
    sep = seps[-1] if seps else None
    if blocks and sep is None:
        out.append("Khoi nguyen van chua tach khoi than bai (§7 luat 4): them dong `---` (co dong trong "
                   "truoc va sau) roi dat moi khoi `> \"...\"` sau dong do, o cuoi trang.")
    elif blocks:
        early = [fmt(*b[1:]) for b in blocks if b[0] < sep]
        if early:
            out.append("Khoi nguyen van nam trong than bai, truoc dong `---` (§7 luat 4): %s. Doi xuong "
                       "cuoi trang." % ", ".join(early))
        bidx = {b[0] for b in blocks}
        for i in range(sep + 1, len(paras)):
            p = paras[i]
            if i in bidx or (p.startswith("Dịch:") and i - 1 in bidx):
                continue
            out.append("Sau dong `---` chi co khoi nguyen van va doan \"Dịch:\" (§7 luat 4); doan khac: "
                       "\"%s\". Dua doan nay len than bai." % p[:60].replace("\n", " "))
            break
    for i, s, a, b in blocks:
        if langs.get(s) == "en" and not (i + 1 < len(paras) and paras[i + 1].startswith("Dịch:")):
            out.append("Khoi nguyen van %s (nguon tieng Anh) thieu doan \"Dịch:\" ngay sau (§7 luat 4)."
                       % fmt(s, a, b))
        if langs.get(s) == "vi" and i + 1 < len(paras) and paras[i + 1].startswith("Dịch:"):
            out.append("Khoi nguyen van %s la nguon tieng Viet, khong co \"Dịch:\" (§7 luat 4)." % fmt(s, a, b))

    have = {(s, a, b) for _, s, a, b in blocks}
    for s, a, b in sorted(set(cites)):
        if not any(s == bs and ba <= a and b <= bb for bs, ba, bb in have):
            out.append("Chu thich %s trong than bai khong nam trong dai cua khoi nguyen van nao (§7 luat 4, "
                       "khop hai phia). Chep nguyen van doan do vao khoi cuoi trang, hoac sua chu thich."
                       % fmt(s, a, b))

    if raw is None:
        out.append("Trang dan nguon chuan muc ma thieu field `quotes:` (§1, §7 luat 4). Ghi inline list "
                   "dai dong cac khoi: `quotes: [%s]`." % ", ".join(fmt(*k) for k in sorted(have)))
        return out
    if not (raw.strip().startswith("[") and raw.strip().endswith("]")):
        out.append("`quotes:` phai la inline list `[sid d.N, sid d.N-M]` tren mot dong (§1).")
        return out
    listed = set()
    for e in yaml_list(raw):
        m = QENTRY_RE.match(e)
        if not m:
            out.append("`quotes:` co muc sai dang: `%s` (§1). Dang dung: `<source id> d.<tu>-<den>`." % e)
            continue
        listed.add((m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))))
    for k in sorted(listed - have):
        out.append("`quotes:` ke %s nhung cuoi trang khong co khoi nguyen van dung dai do (§7 luat 4)." % fmt(*k))
    for k in sorted(have - listed):
        out.append("Khoi nguyen van %s chua duoc ke trong `quotes:` (§1, §7 luat 4)." % fmt(*k))
    return out


def q_norm(s):
    s = s.strip()
    s = re.sub(r"^>\s*", "", s)
    s = re.sub(r"^[-*+]\s+", "", s)
    s = re.sub(r"^\*\*\d+\.\*\*\s*", "", s)
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()


def q_english(q):
    return len(q.split()) >= 3 and not any(c in VI_MARKS for c in q.lower())


def q_source(root, sid, inner):
    """File nguon cua mot chu thich: theo 03_state/<sid>.md; nhieu file thi theo `file <ten>`."""
    if sid not in _QSRC:
        try:
            _QSRC[sid] = cov_state(root, sid)[0]
        except OSError:
            _QSRC[sid] = []
    files = _QSRC[sid]
    if len(files) == 1:
        return files[0]
    m = re.search(r"\bfile\s+(.+?\.md)", inner) or re.search(r"\bfile\s+([^\s,]+)", inner)
    if m:
        name = m.group(1).strip()
        hit = [p for p in files if os.path.basename(p).endswith(name)
               or os.path.basename(p).endswith(name + ".md")]
        return hit[0] if hit else None
    return None


def q_lines(path):
    if path not in _QSRC:
        with open(path, "rb") as fh:
            _QSRC[path] = [x.decode("utf-8", "replace").rstrip("\r") for x in fh.read().split(b"\n")]
    return _QSRC[path]


def quote_problems(path, body, root, langs=None):
    """-> (van de, so trich doan da kiem). langs = {sid: "en"|"vi"}: chi xet cac nguon do, theo
    ngon ngu; None: moi nguon, chi trich doan tieng Anh. Khoi `> "..." (chu thich)` phai bang ca
    dai dong; trich doan trong cau phai la chuoi con cua dai dong (dau ... / … tach nhieu doan)."""
    out, n = [], 0
    for para in strip_code_fences(body).split("\n\n"):
        para = para.strip()
        block = para.startswith('> "')
        prev = 0
        for c in QCITE_RE.finditer(para):
            seg, prev = para[prev:c.start()], c.end()
            sid = c.group(1)
            if langs is not None and sid not in langs:
                continue
            vi = langs is not None and langs[sid] == "vi"
            quotes = [q for q in QUOTE_RE.findall(seg) if (len(q.split()) >= 3 if vi else q_english(q))]
            if not quotes:
                continue
            f = q_source(root, sid, c.group(2))
            if not f or not os.path.isfile(f):
                continue
            a, b = int(c.group(3)), int(c.group(4) or c.group(3))
            src = q_lines(f)
            if a < 1 or b > len(src):
                out.append("Chu thich d.%d-%d vuot do dai nguon %s (§7 luat 5)." % (a, b, sid))
                continue
            # bang HTML cua ban chuyen doi docx: bo the, <br> thanh khoang trang (dong bang chep nguyen van)
            text = " ".join(q_norm(re.sub(r"<[^>]+>", " ", x)) for x in src[a - 1:b] if x.strip())
            text = re.sub(r"\s+", " ", text)
            for q in quotes:
                n += 1
                qn = q_norm(q)
                if block and seg.startswith('> "') and len(quotes) == 1:
                    ok = qn == text
                else:
                    ok = all(p.strip() in text for p in re.split(r"\.\.\.|…", qn) if p.strip())
                if not ok:
                    out.append(
                        "Trich nguyen van khong khop %s d.%s (§7 luat 4, decisions.md 2026-12-12): \"%s\"\n"
                        "  -> Chep lai dung tung ky tu tu dong nguon; khoi `> \"...\"` phai bang ca dai dong."
                        % (sid, a if a == b else "%d-%d" % (a, b), qn[:70]))
    return out, n


def cmd_quotes(root, wiki_dir, target=None):
    """Kiem trich doan nguyen van voi dong nguon. Exit 2 neu trang ghi tu VERBATIM_RULE_FROM co
    trich doan lech o nguon chuan muc; trang cu va nguon khac chi in ung vien."""
    names = [target if target.endswith(".md") else target + ".md"] if target else sorted(
        f for f in os.listdir(wiki_dir) if f.lower().endswith(".md") and f.lower() != "index.md")
    langs = verbatim_sources(root)
    bad = old = soft = total = pages = 0
    for f in names:
        p = os.path.join(wiki_dir, f)
        if not os.path.isfile(p):
            sys.stderr.write("Khong co trang %s\n" % f)
            sys.exit(2)
        with open(p, encoding="utf-8-sig") as fh:
            fields, body = split_frontmatter(fh.read())
        body = body or ""
        updated = parse_date((fields or {}).get("last_updated", ""))
        scoped, n1 = quote_problems(p, body, root, langs)
        if updated and updated >= LAYOUT_RULE_FROM and (fields or {}).get("status") != "stub":
            scoped += layout_problems(fields or {}, body, langs)
        other, n2 = quote_problems(p, body, root, None)
        other = [x for x in other if x not in scoped]
        total += n1 + n2
        pages += 1 if (n1 or n2) else 0
        if scoped and updated and updated >= VERBATIM_RULE_FROM:
            bad += len(scoped)
            report(p, scoped, sys.stdout)
            scoped = []
        for label, rows in (("trang cu, nguon chuan muc, doi khi cham toi", scoped),
                            ("nguon ngoai chuan muc, doc tay", other)):
            if rows:
                if rows is scoped:
                    old += len(rows)
                else:
                    soft += len(rows)
                sys.stdout.write("Ung vien (%s): %s\n" % (label, os.path.basename(p)))
                for x in rows:
                    sys.stdout.write("  - %s\n" % x.split("\n")[0])
    sys.stdout.write("%d trich doan tren %d trang: %d lech o trang moi cua nguon chuan muc, %d ung vien "
                     "o trang cu cua nguon chuan muc, %d ung vien o nguon khac (chuan muc: %s).\n"
                     % (total, pages, bad, old, soft, ", ".join(sorted(langs)) or "chua kê"))
    sys.exit(2 if bad else 0)


def report(path, problems, stream=sys.stderr):
    stream.write("Kiem tra trang wiki `%s` — %d van de:\n" % (os.path.basename(path), len(problems)))
    for p in problems:
        stream.write("  - %s\n" % p)


def backlink_counts(wiki_dir, pages):
    """Dem backlink cho tung trang. Day la thuoc tinh cua CA DO THI nen hook
    chay tren mot file khong the biet duoc -- chi che do --all tinh duoc."""
    counts = {p: 0 for p in pages}
    for f in sorted(os.listdir(wiki_dir)):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        stem = os.path.splitext(f)[0]
        try:
            with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
                _, body = split_frontmatter(fh.read())
        except Exception:
            continue
        for t in set(link_targets(strip_code_fences(body))):
            if t in counts and t != stem:
                counts[t] += 1
    return counts


def run_all(wiki_dir):
    pages = existing_pages(wiki_dir)
    longsrc = long_sources(wiki_dir)
    known = known_sources(wiki_dir)
    total = bad = 0
    for f in sorted(os.listdir(wiki_dir)):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        total += 1
        p = os.path.join(wiki_dir, f)
        try:
            problems = check(p, pages, longsrc, known)
        except Exception as exc:  # mot file hong khong duoc chan ca luot quet
            problems = ["Khong doc duoc: %s" % exc]
        if problems:
            bad += 1
            report(p, problems, sys.stdout)

    # Trang mo coi theo chieu BACKLINK (§6). Hook tren tung file khong bat duoc
    # vi no khong nhin thay do thi -- day la lo hong da tao ra 12 trang mo coi
    # o hai luot ingest 2026-09-14.
    orphans = sorted(n for n, c in backlink_counts(wiki_dir, pages).items() if c == 0)
    if orphans:
        sys.stdout.write(
            "\n%d trang MO COI — khong trang nao tro toi (§6):\n" % len(orphans)
        )
        for n in orphans:
            sys.stdout.write("  - %s\n" % n)
        sys.stdout.write(
            "  -> Them lien ket co ly do that tu trang lien quan; khong va cho du chi tieu.\n"
        )

    # Trang chua co dong nao trong index.md: query dinh huong qua index nen
    # trang sot index la trang khong tim thay duoc.
    unindexed = []
    try:
        with open(os.path.join(wiki_dir, "index.md"), encoding="utf-8-sig") as fh:
            listed = set(link_targets(fh.read()))
        unindexed = sorted(n for n in pages if n not in listed)
    except OSError:
        pass
    if unindexed:
        sys.stdout.write("\n%d trang SOT INDEX — chua co dong nao trong index.md:\n" % len(unindexed))
        for n in unindexed:
            sys.stdout.write("  - %s\n" % n)

    sys.stdout.write(
        "\n%d trang quet, %d trang co van de, %d trang mo coi, %d trang sot index.\n"
        % (total, bad, len(orphans), len(unindexed))
    )
    sys.exit(2 if (bad or orphans or unindexed) else 0)


# ---------------------------------------------------------------------------
# Lenh phu tro cho skill (B14 audit 2026-09-17): gom viec lap lai vao script
# de model khong phai tu dung grep/awk moi luot.

VN_TZ = datetime.timezone(datetime.timedelta(hours=7))
LOG_HEAD = re.compile(r"^## \[(\d{4}-\d{2}-\d{2}):(\d{2})-(\d{2})-(\d{2})\] (\w+) \|")


def now_vn():
    return datetime.datetime.now(VN_TZ).strftime("%Y-%m-%d:%H-%M-%S")


def log_entries(root):
    """[(datetime VN hoac None gio, date, op)] tu log.md. Muc 00-00-00 = khong ro gio."""
    out = []
    try:
        with open(os.path.join(root, "log.md"), encoding="utf-8-sig") as fh:
            for line in fh:
                m = LOG_HEAD.match(line)
                if not m:
                    continue
                d = datetime.date.fromisoformat(m.group(1))
                hms = tuple(int(x) for x in m.group(2, 3, 4))
                when = None if hms == (0, 0, 0) else datetime.datetime(d.year, d.month, d.day, *hms, tzinfo=VN_TZ)
                out.append((when, d, m.group(5)))
    except OSError:
        pass
    return out


def cmd_backlinks(wiki_dir, target):
    pages = existing_pages(wiki_dir)
    if target:
        target = os.path.splitext(os.path.basename(target))[0]
        if target not in pages:
            sys.stdout.write("Khong co trang `%s` trong 02_wiki/.\n" % target)
            sys.exit(2)
        hits = []
        for f in sorted(os.listdir(wiki_dir)):
            stem = os.path.splitext(f)[0]
            if not f.lower().endswith(".md") or f.lower() == "index.md" or stem == target:
                continue
            with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
                _, body = split_frontmatter(fh.read())
            if target in link_targets(strip_code_fences(body)):
                hits.append(stem)
        for h in hits:
            sys.stdout.write(h + "\n")
        sys.stdout.write("%d backlink toi %s (khong tinh index.md).\n" % (len(hits), target))
        sys.exit(0)
    counts = backlink_counts(wiki_dir, pages)
    for name, c in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        sys.stdout.write("%d\t%s\n" % (c, name))
    sys.exit(0)


OCR_PATTERNS = [
    ("l/O thay chu so hoac I hoa", re.compile(r"\bl[bcdfgkmnpqstvwxz][a-z]+\b|\b[a-z]{1,3}O\b|[a-z]lO\b")),
    ("so chu thich dinh vao tu", re.compile(r"\b[A-Za-z]{4,}l?\d{1,2}\b")),
    ("chu so bi tach", re.compile(r"\b(?:1 9|2 0)\d{2}\b")),
    ("HOA-thuong lan trong mot tu", re.compile(r"\b[A-Z]{2,}[a-z]{3,}\b")),
    ("nguyen am nhan doi bat thuong", re.compile(r"\b(?=[A-Za-z]{4,}\b)[A-Za-z]*(?:aa|ii|uu)[A-Za-z]*\b")),
    ("rac markdown OCR", re.compile(r"<sup>|<span id=|\[#page-|�")),
]


def ocr_clean(line):
    line = re.sub(r"\[\[[^\]]*\]\]", " ", line)
    line = re.sub(r"\$[^$]*\$", " ", line)
    line = re.sub(r"`[^`]*`", " ", line)
    line = re.sub(r"\([^()]*d\.\d+[^()]*\)", " ", line)  # chu thich §7 luat 5 chua ten muc tieng Anh
    return line


def cmd_ocr(wiki_dir):
    hits = 0
    for f in sorted(os.listdir(wiki_dir)):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
            _, body = split_frontmatter(fh.read())
        for i, raw in enumerate(strip_code_fences(body).splitlines(), 1):
            line = ocr_clean(raw)
            for label, rx in OCR_PATTERNS:
                for m in rx.finditer(line):
                    hits += 1
                    sys.stdout.write("%s:%d\t%s\t%s\n" % (f, i, label, m.group(0)))
    sys.stdout.write(
        "%d ung vien OCR. Mo trang de xac nhan; ten rieng (Paasche...) la bao gia.\n" % hits
    )
    sys.exit(0)


def cmd_verify_sources(root):
    manifest = os.path.join(root, "03_state", "_sources_manifest.md")
    rx = re.compile(r"^\|\s*`(01_sources/[^`]+)`\s*\|\s*([\d.]+)\s*\|\s*([\d.]+|—)\s*\|\s*`([0-9a-f]{64})`\s*\|")
    listed, bad = set(), []
    with open(manifest, encoding="utf-8-sig") as fh:
        for line in fh:
            m = rx.match(line)
            if not m:
                continue
            rel, size, lines, sha = m.groups()
            listed.add(rel)
            p = os.path.join(root, *rel.split("/"))
            if not os.path.isfile(p):
                bad.append("THIEU   %s" % rel)
                continue
            h = hashlib.sha256()
            nl = n = 0
            with open(p, "rb") as src:
                for chunk in iter(lambda: src.read(1 << 20), b""):
                    h.update(chunk)
                    n += len(chunk)
                    nl += chunk.count(b"\n")
            if h.hexdigest() != sha:
                bad.append(
                    "LECH    %s (ban ke %s byte, thuc te %d byte; dong ban ke %s, thuc te %d)"
                    % (rel, size, n, lines, nl)
                )
    extra = []
    src_root = os.path.join(root, "01_sources")
    for d, _, files in os.walk(src_root):
        for f in files:
            if not f.lower().endswith((".md", ".pdf")):
                continue  # file phu cua OCR (json, anh) khong can ke
            rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")
            if rel not in listed:
                extra.append("CHUA KE %s" % rel)
    for line in bad + extra:
        sys.stdout.write(line + "\n")
    sys.stdout.write(
        "%d file trong ban ke, %d lech/thieu, %d file .md/.pdf chua ke.\n"
        % (len(listed), len(bad), len(extra))
    )
    if bad:
        sys.stdout.write(
            "  -> Quy tac bat buoc 1: khong sua lai nguon cho khop. Bao nguoi dung; "
            "lech CRLF/LF thi noi dung va so dong co the van dung.\n"
        )
    sys.exit(2 if (bad or extra) else 0)


# --coverage: muc (heading) nao trong chunk chua duoc chu thich §7 luat 5 nao trich.
COV_SKIP_HEAD = re.compile(
    r"^(references|bibliography|index|(table of )?contents|exercises?|questions|acknowledg\w*|tài liệu tham khảo"
    r"|introduction|overview|summary|conclusions?|concluding)\b",  # gioi thieu/tom tat chuong: lo trinh, lap y
    re.I,
)
COV_MIN_LINES = 3  # muc ngan hon (vd "## Period 1:") khong tinh


def cov_norm(s):
    s = re.sub(r"<[^>]+>|\]\([^)]*\)|[\[\]]", "", s)  # bo the HTML va cu phap link markdown cua ban OCR
    s = re.sub(r"^[#\s]*", "", s)
    s = re.sub(r"^(chapter\s+)?[\dIVX]+(\.\d+)*[.:)]?\s+", "", s, flags=re.I)  # bo so muc dau heading
    return re.sub(r"\s+", " ", s).strip().lower()


def cov_state(root, sid):
    """-> (danh sach file nguon, [(ten chunk, a, b, file, dong state)])."""
    with open(os.path.join(root, "03_state", sid + ".md"), encoding="utf-8-sig") as fh:
        text = fh.read()
    fm = re.match(r"^---\n(.*?)\n---", text, re.S)
    raw = []
    if fm:
        m = re.search(r"^file:[ \t]*(.*)$((?:\n[ \t]+-[ \t]*.*)*)", fm.group(1), re.M)
        if m:
            raw = [m.group(1).strip()] if m.group(1).strip() else []
            raw += [x.strip()[1:].strip() for x in m.group(2).split("\n") if x.strip()]
    files = []
    for r in raw:
        r = r.split(" (")[0].strip()
        if "<" in r:  # mau ten file -> moi .md trong thu muc
            d = os.path.join(root, os.path.dirname(r))
            if os.path.isdir(d):
                files += sorted(os.path.join(d, f) for f in os.listdir(d) if f.lower().endswith(".md"))
        else:
            files.append(os.path.join(root, *r.split("/")))
    chunks = []
    for line in text.splitlines():
        r = re.search(r"d\.(\d+)\s*[–-]\s*(\d+)", line)
        if not line.startswith("|") or not r:
            continue
        # cot Xong ([x]/[~]/[ ]) cua state file cu khong con duoc doc (§10)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        cells = [c for c in cells if not re.match(r"^`\[.\]`$", c)]
        # dong chunk co mot o mo dau bang dai dong; bang phu trong state file thi khong
        if not any(re.match(r"^`?d\.\d+", c) for c in cells):
            continue
        name = cells[0] if cells else ""
        f = files[0] if len(files) == 1 else None
        if not f:
            for tok in re.findall(r"`([^`]+\.md)`", line):
                hit = [p for p in files if os.path.basename(p).endswith(tok)]
                if hit:
                    f = hit[0]
                    break
        chunks.append((name, int(r.group(1)), int(r.group(2)), f, line))
    return files, chunks


def cov_cited(wiki_dir, sid, files):
    """{duong dan file: tap dong duoc trich}, so chu thich khong xac dinh duoc file."""
    cited, lost = {}, 0
    head = re.compile(r"^\s*" + re.escape(sid) + r"\b")

    def by_name(name):
        name = name.strip()
        hit = [p for p in files if os.path.basename(p).endswith(name)]
        if not hit and not name.endswith(".md"):  # "file -5", "file TT14_1" (khong .md)
            hit = [p for p in files if os.path.basename(p).endswith(name + ".md")]
        return hit[0] if hit else None

    for f in os.listdir(wiki_dir):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
            body = fh.read()
        prev = None  # file cua chu thich truoc cung nguon trong trang -> cho "cung file"/"cung bai"
        # mot ngoac co the gop nhieu nguon, ngan bang ";" -> xet tung doan bat dau bang source id
        for grp in re.finditer(r"\(([^()]*)\)", body):
            for inner in grp.group(1).split(";"):
                if not head.match(inner):
                    continue
                inner = head.sub("", inner, count=1)
                pos = inner.find("d.")
                if pos < 0:
                    continue
                target = files[0] if len(files) == 1 else None
                fm = re.search(r"\bfile\s+(.+?\.md)", inner) or re.search(r"\bfile\s+([^\s,]+)", inner)
                if fm:
                    target = by_name(fm.group(1))
                elif re.search(r"\bcùng (file|bài)\b", inner):
                    target = prev
                elif not target:
                    ch = re.search(r"\bCh\.(\d+)", inner)  # fixed_income_during: Ch.n nam o file -(n+1).md
                    if ch:
                        target = by_name("-%d.md" % (int(ch.group(1)) + 1))
                if not target:
                    lost += 1
                    continue
                prev = target
                tail = re.match(r"[\sd.,–\-0-9]*", inner[pos:]).group(0)
                lines = cited.setdefault(target, set())
                for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*(\d+))?", tail):
                    lines.update(range(int(a), int(b or a) + 1))
    return cited, lost


def cov_source(root, wiki_dir, sid):
    """-> (lost, [(ten chunk, a, b, % phu | None | "mien" | "?", [(tu, den, heading)])])."""
    files, chunks = cov_state(root, sid)
    cited, lost = cov_cited(wiki_dir, sid, files)
    cache, out = {}, []
    for st, a, b, f, row in chunks:
        if "bỏ qua, không tạo trang" in row.lower() or not f or not os.path.isfile(f):
            out.append((st, a, b, "mien" if f else "?", []))
            continue
        if f not in cache:
            with open(f, "rb") as fh:
                cache[f] = [x.decode("utf-8", "replace").rstrip("\r") for x in fh.read().split(b"\n")]
        src, got = cache[f], cited.get(f, set())
        body = [i for i in range(a, min(b, len(src)) + 1) if src[i - 1].strip()]
        hit = sum(1 for i in body if i in got)
        if not hit:
            out.append((st, a, b, None, []))
            continue
        skip = [cov_norm(x) for x in re.findall(r"bỏ qua:\s*([^—;|]+)", row, re.I)]
        starts = [a] + [i for i in range(a + 1, min(b, len(src)) + 1) if src[i - 1].startswith("#")]
        miss = []
        for k, s in enumerate(starts):
            e = starts[k + 1] - 1 if k + 1 < len(starts) else b
            head = src[s - 1] if src[s - 1].startswith("#") else "(đầu chunk)"
            if src[s - 1].strip() == "---":  # frontmatter YAML cua file chuyen doi, khong phai noi dung
                continue
            h = cov_norm(head)
            if COV_SKIP_HEAD.match(h) or any(x and (x in h or h in x) for x in skip):
                continue
            rng = [i for i in range(s, e + 1) if i <= len(src) and src[i - 1].strip()]
            if len(rng) >= COV_MIN_LINES and not any(i in got for i in rng):
                miss.append((s, e, head.strip()))
        out.append((st, a, b, round(100.0 * hit / max(1, len(body))), miss))
    return lost, out


def cov_status(pct, miss):
    """Trang thai chunk tinh tu chu thich (§10): phu / do / chua / mien / ?."""
    if pct in ("mien", "?"):
        return pct
    if pct is None:
        return "chua"
    return "do" if miss else "phu"


COV_ORDER = ("phu", "do", "chua", "mien", "?")


def cov_fmt(n):
    return ", ".join("%s %d" % (k, n[k]) for k in COV_ORDER if n.get(k))


def cov_sids(root):
    state = os.path.join(root, "03_state")
    return sorted(os.path.splitext(f)[0] for f in os.listdir(state) if f.endswith(".md") and not f.startswith("_"))


def cov_totals(root, wiki_dir, sids):
    """-> {sid: (lost, rows, {trang thai: so chunk})}."""
    out = {}
    for s in sids:
        lost, rows = cov_source(root, wiki_dir, s)
        n = {}
        for r in rows:
            st = cov_status(r[3], r[4])
            n[st] = n.get(st, 0) + 1
        out[s] = (lost, rows, n)
    return out


def cmd_coverage(root, wiki_dir, sid):
    sids = [sid] if sid else cov_sids(root)
    for s in sids:
        if not os.path.isfile(os.path.join(root, "03_state", s + ".md")):
            sys.stdout.write("Khong co 03_state/%s.md\n" % s)
            sys.exit(2)
    tot = {}
    for s, (lost, rows, n) in cov_totals(root, wiki_dir, sids).items():
        if sid:
            for name, a, b, pct, miss in rows:
                p = "%d%%" % pct if isinstance(pct, int) else "-"
                sys.stdout.write("%-5s d.%d–%d\t%s\t%d muc chua phu\t%s\n" % (
                    cov_status(pct, miss), a, b, p, len(miss), name[:70]))
                for x, y, h in miss:
                    sys.stdout.write("      d.%d–%d  %s\n" % (x, y, h[:90]))
        else:
            sys.stdout.write("%s\t%s\n" % (s, cov_fmt(n)))
        if lost:
            sys.stdout.write("  (%s: %d chu thich khong xac dinh duoc file)\n" % (s, lost))
        for k, v in n.items():
            tot[k] = tot.get(k, 0) + v
    sys.stdout.write("%d chunk: %s (§10: trang thai tinh tu chu thich, khong ghi tay).\n" % (
        sum(tot.values()), cov_fmt(tot)))
    sys.exit(0)


def cmd_size(wiki_dir, target=None):
    """Trang hoac doan vu qua 1.000 tu / 250 tu (Atomic). Dau vao: trang.md hoac khong."""
    words_threshold, para_threshold = 1000, PARA_SOFT_LIMIT
    rows = []
    for f in sorted(os.listdir(wiki_dir)):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        if target and not f.lower().startswith(target.lower()):
            continue
        try:
            with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
                _, body = split_frontmatter(fh.read())
            words = len(body.split())
            paras = [p.split() for p in body.split("\n\n") if p.strip()]
            max_para = max(len(p) for p in paras) if paras else 0
            if words > words_threshold or max_para > para_threshold:
                rows.append((f, words, max_para))
        except Exception:
            pass
    for f, w, mp in rows:
        sys.stdout.write("%s\t%d tu\t%d tu/doan_max\n" % (f, w, mp))
    sys.stdout.write("%d trang > %d tu hoac doan > %d tu (§4, Atomic).\n" % (len(rows), words_threshold, para_threshold))
    sys.exit(0)


def cmd_style(wiki_dir, target=None):
    """Cum cam B2, filler I1-I4, in dam >= 5, giua heading, luat 6 (khuyennghikhom, nhannhac vai tro, tu quy chieuitung)."""
    b2_words = ["chết người", "bạo liệt", "ký sinh", "tàn khốc", "khốc liệt", "thiêu rụi", "nghiền nát", "quét sạch", "tàn phá", "đào mồ"]
    i4_words = ["nhìn chung", "nói chung", "đáng chú ý là", "không thể phủ nhận", "cần nhấn mạnh rằng", "hoàn thiện", "chỉn chu"]
    rule6_khuyennghikhom = ["khuyến nghị", "cần phải", "nên", "đề xuất rằng"]
    rule6_nhannhac = ["vai trò then chốt", "vai trò trung tâm", "trụ cột", "nền tảng cốt lõi"]
    rule6_tuquychieu = ["trang này", "bài viết này", "chương này", "theo tác giả", "từng trang"]

    rows = []
    for f in sorted(os.listdir(wiki_dir)):
        if not f.lower().endswith(".md") or f.lower() == "index.md":
            continue
        if target and not f.lower().startswith(target.lower()):
            continue
        try:
            with open(os.path.join(wiki_dir, f), encoding="utf-8-sig") as fh:
                _, body = split_frontmatter(fh.read())
            issues = []
            body_lower = body.lower()
            # B2
            for w in b2_words:
                if w in body_lower:
                    issues.append("B2:" + w[:15])
            # I4
            for w in i4_words:
                if w in body_lower:
                    issues.append("I4:" + w[:15])
            # in dam
            bold_count = len(re.findall(r"\*\*[^*]+\*\*", body))
            if bold_count >= 5:
                issues.append("bold:%d" % bold_count)
            # giua heading
            if re.search(r"^\s*(\d+\.|[-*])\s+\*\*", body, re.M):
                issues.append("G4:list-heading")
            # luat 6
            for w in rule6_khuyennghikhom:
                if w in body_lower:
                    issues.append("rule6:" + w[:12])
            for w in rule6_nhannhac:
                if w in body_lower:
                    issues.append("rule6:" + w[:12])
            for w in rule6_tuquychieu:
                if w in body_lower:
                    issues.append("rule6:" + w[:12])
            if issues:
                rows.append((f, issues))
        except Exception:
            pass
    for f, issues in rows:
        sys.stdout.write("%s\t%s\n" % (f, ", ".join(issues)))
    sys.stdout.write("%d trang co cum cam / luat 6 (tim signal tho, doc tay chu y).\n" % len(rows))
    sys.exit(0)


def cmd_lint():
    """Chay gop cac lenh quet, moi lenh mot dong tong. Chi tiet: chay rieng lenh do."""
    worst = 0
    sys.stdout.write("Lenh\tExit\tDong tong\n")
    for c in ("--all", "--verify-sources", "--coverage", "--size", "--style", "--ocr", "--quotes",
              "--relations", "--graph --no-save"):
        try:
            r = subprocess.run(
                [sys.executable, os.path.abspath(__file__)] + c.split(),
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
            )
            lines = [x for x in (r.stdout + r.stderr).splitlines() if x.strip()]
            last, code = (lines[-1].strip() if lines else ""), r.returncode
        except Exception as exc:
            last, code = "khong chay duoc: %s" % exc, 2
        worst = max(worst, code)
        sys.stdout.write("%s\t%d\t%s\n" % (c, code, last))
    sys.exit(2 if worst else 0)


def debt_lines(root):
    """Bang no ngan cho dau phien; moi dong tu lo loi cua minh."""
    out = []
    try:
        since = 0
        for _, _, op in reversed(log_entries(root)):
            if op == "lint":
                break
            since += op == "ingest"
        out.append("%d luot ingest tu lan lint gan nhat" % since)
    except Exception:
        pass
    try:
        wiki, stubs = os.path.join(root, "02_wiki"), 0
        for f in os.listdir(wiki):
            if f.lower().endswith(".md") and f.lower() != "index.md":
                with open(os.path.join(wiki, f), encoding="utf-8-sig") as fh:
                    stubs += bool(re.search(r"^status:\s*stub\s*$", fh.read(600), re.M))
        out.append("%d trang stub chua co noi dung" % stubs)
        tot = {}
        for _, _, n in cov_totals(root, wiki, cov_sids(root)).values():
            for k, v in n.items():
                tot[k] = tot.get(k, 0) + v
        out.append("chunk nguon: %s" % cov_fmt(tot))
    except Exception:
        pass
    try:
        import wiki_graph
        out.append(wiki_graph.debt(root))
    except Exception:
        pass
    try:
        with open(os.path.join(root, "_inbox.md"), encoding="utf-8-sig") as fh:
            out.append("%d muc trong _inbox.md" % sum(1 for x in fh if x.startswith("- [")))
    except OSError:
        pass
    return out


def cmd_session_start(root):
    """Hook SessionStart: in bang no va handoff moi nhat (ten file YYYY-MM-DD-HHmm-... xep theo thoi gian)."""
    debt = debt_lines(root)
    if debt:
        sys.stdout.write("Bang no: %s. Chi tiet: --lint.\n\n" % "; ".join(debt))
    d = os.path.join(root, ".claude", "session_handoffs")
    files = sorted(f for f in os.listdir(d) if f.endswith(".md") and f[:4].isdigit())
    if not files:
        return
    with open(os.path.join(d, files[-1]), encoding="utf-8-sig") as fh:
        body = fh.read().strip()
    rel = ".claude/session_handoffs/%s" % files[-1]
    if len(body.encode("utf-8")) <= SESSION_START_CAP:
        sys.stdout.write(
            "Handoff moi nhat (%s), hook SessionStart da nap san tron file; "
            "khong can doc lai file nay o buoc Dau phien.\n\n%s\n" % (rel, body)
        )
        return
    # Harness truncates long hook output to a short preview, so a full dump would
    # silently drop the open-work sections. Emit only what fits and say what is missing.
    title, sections = handoff_sections(body)
    picked, left = [], []
    used = len(title.encode("utf-8"))
    for name in HANDOFF_PRIORITY:
        for head, text in sections:
            if head.lower().startswith(name):
                size = len(text.encode("utf-8"))
                if used + size <= SESSION_START_CAP:
                    picked.append(text)
                    used += size
                else:
                    left.append(head)
    loaded = set(picked)
    left += [h for h, t in sections if t not in loaded and h not in left]
    sys.stdout.write(
        "Handoff moi nhat (%s) dai %d byte, hook SessionStart CHI nap mot phan. "
        "Chua nap: %s. Doc cac muc do trong file truoc khi lam viec ton.\n\n%s\n"
        % (rel, len(body.encode("utf-8")), "; ".join(left) or "khong", "\n\n".join([title] + picked))
    )


# Byte budget for the handoff part of the SessionStart output. The harness cut a
# 15.2 KB output down to a 2 KB preview; the exact limit is not documented here,
# so stay well below 10 KB.
SESSION_START_CAP = 8000
HANDOFF_PRIORITY = ("bước tiếp theo", "blocker", "việc còn lại", "kết quả", "kiểm tra đã chạy")


def handoff_sections(body):
    """Split a handoff into (title block, [(heading, section text), ...]) on '## ' headings."""
    parts = re.split(r"(?m)^(?=## )", body)
    title = parts[0].strip()
    sections = []
    for p in parts[1:]:
        p = p.strip()
        sections.append((p.splitlines()[0][3:].strip(), p))
    return title, sections


# Hook PreToolUse tren Bash|PowerShell (quy tac bat buoc 1). permissions.deny chi chan
# tool Edit/Write; lenh shell di vong qua no. Day la luoi loc theo mau, khong phai sandbox:
# script tu viet (python -c ...) van ghi duoc.
GUARD_VERB = re.compile(
    r"(?i)(^|[\s;&|(])(rm|rmdir|mv|del|erase|ren|rename|touch|mkdir|truncate|tee|dos2unix|unix2dos|"
    r"remove-item|move-item|rename-item|new-item|set-content|add-content|clear-content|out-file)(\s|$)"
    r"|\bsed\s+(-[a-z]*i|--in-place)|\bgit\s+(rm|mv|checkout|restore)\b"
)
GUARD_COPY = re.compile(r"(?i)(^|[\s;&|(])(cp|copy|xcopy|robocopy|copy-item)\s")
GUARD_REDIR = re.compile(r"""(?i)>>?\s*("[^"]*01_sources|'[^']*01_sources|[^\s"']*01_sources)""")
GUARD_CLEAN = re.compile(r"\bgit\s+clean\b.*\s-[a-zA-Z]*[xX]")


def guard_reason(command):
    for seg in re.split(r"\|\||&&|[;|\n]", command):
        if GUARD_CLEAN.search(seg):
            return "git clean -x xoa ca thu muc bi ignore, trong do co 01_sources/"
        if "01_sources" not in seg.lower():
            continue
        if GUARD_VERB.search(seg):
            return "lenh ghi/xoa/doi ten nham vao 01_sources/"
        if GUARD_REDIR.search(seg):
            return "chuyen huong output vao 01_sources/"
        toks = seg.strip().split()
        if GUARD_COPY.search(seg) and toks and "01_sources" in toks[-1].lower():
            return "sao chep vao 01_sources/"
    return None


def cmd_guard_sources():
    data = json.load(sys.stdin)
    why = guard_reason((data.get("tool_input") or {}).get("command") or "")
    if why:
        sys.stderr.write(
            "CHAN (quy tac bat buoc 1): %s. 01_sources/ chi doc; ghi ve nguon thi ghi ra 03_state/. "
            "Neu day la lenh chi doc bi bat nham, viet lai lenh cho khong chua dong tu ghi.\n" % why
        )
        sys.exit(2)


def main():
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    args = sys.argv[1:]
    if args and args[0] in ("-h", "--help"):
        sys.stdout.write(__doc__)
        sys.exit(0)
    if args and args[0] == "--now":
        sys.stdout.write(now_vn() + "\n")
        sys.exit(0)
    if args and args[0] == "--session-start":
        try:
            cmd_session_start(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
        except Exception:
            pass
        sys.exit(0)
    if args and args[0] == "--guard-sources":
        try:
            cmd_guard_sources()
        except Exception:
            pass
        sys.exit(0)
    if args and args[0].startswith("--"):
        here = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
        wiki = os.path.join(here, "02_wiki")
        if not os.path.isdir(wiki):
            sys.stderr.write("Khong tim thay 02_wiki/ duoi %s\n" % here)
            sys.exit(0 if args[0] == "--all" else 2)
        cmd = args[0]
        if cmd == "--all":
            run_all(wiki)
        elif cmd == "--backlinks":
            cmd_backlinks(wiki, args[1] if len(args) > 1 else None)
        elif cmd == "--ocr":
            cmd_ocr(wiki)
        elif cmd == "--verify-sources":
            cmd_verify_sources(here)
        elif cmd == "--coverage":
            cmd_coverage(here, wiki, args[1] if len(args) > 1 else None)
        elif cmd == "--size":
            cmd_size(wiki, args[1] if len(args) > 1 else None)
        elif cmd == "--lint":
            cmd_lint()
        elif cmd == "--style":
            cmd_style(wiki, args[1] if len(args) > 1 else None)
        elif cmd == "--quotes":
            cmd_quotes(here, wiki, args[1] if len(args) > 1 else None)
        elif cmd in ("--graph", "--neighbors", "--relations", "--map"):
            import wiki_graph
            wiki_graph.run(cmd, args[1:], here, wiki)
        else:
            sys.stderr.write("Lenh khong hop le: %s. Xem --help.\n" % cmd)
            sys.exit(2)
        sys.exit(0)

    try:
        path = read_stdin_path()
    except Exception as exc:
        bail(exc)

    if not path or not in_wiki(path):
        sys.exit(0)
    if os.path.basename(path).lower() == "index.md":
        sys.exit(0)
    if not os.path.isfile(path):
        sys.exit(0)

    try:
        wiki = wiki_dir_of(path)
        problems = check(path, existing_pages(wiki), long_sources(wiki), known_sources(wiki))
    except Exception as exc:
        bail(exc)

    try:
        with open(path, encoding="utf-8-sig") as fh:
            _, body = split_frontmatter(fh.read())
        warn = "".join(
            "Canh bao mem (§4): doan %d tu > %d (\"%s ...\"). Xem xet tach trang (§5); khong bat buoc sua.\n"
            % (n, PARA_SOFT_LIMIT, head) for n, head in long_paras(body))
    except Exception:
        warn = ""

    if problems:
        report(path, problems)
        sys.stderr.write(warn)  # kem canh bao, nhung exit 2 la do problems
        sys.stderr.write("Sua ngay truoc khi di tiep; khong de don toi luot lint.\n")
        sys.exit(2)

    if warn:
        sys.stdout.write(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PostToolUse", "additionalContext": warn}}))
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:  # vd `--backlinks | head`: nguoi doc dong pipe som
        try:
            sys.stdout = open(os.devnull, "w")
        except Exception:
            pass
        sys.exit(0)
