#!/usr/bin/env python3
"""
Deterministic Verification Suite for:
  Part 1: Cyphersolver Catalogue 7141 (24 July 1932, Harry Hussey Moscow ->
          V. K. Wellington Koo Peiping, Telegram R29, KOO-0023-015-0010)
  Part 2: Six Republican Sun Yat-sen Condenser Targets (Batch B, 1914-1916 JACAR
          Gaimusho 1.6.1.4-2-1-2 Intercepts: laisaosang1915, newyork1915,
          thirtieth1915, thirteenth1916, sixteenth1916, seventeenth1916)

Author: Jason Yao, Independent Researcher <jason.yao@users.noreply.github.com>
Date: 2026-12-13
Dependencies: Python 3 standard library only (zero external packages).
"""

import collections
import math
import sys

# ==============================================================================
# PART 1: CATALOGUE 7141 (KOO-0023-015-0010, TELEGRAM R29, 24 JULY 1932)
# ==============================================================================

CAT7141_ADDRESS = ["PHONETTE", "PEIPING"]
CAT7141_GROUPS_10 = [
    "FRANKLCIOY", "ORWTMJLXOU", "ZTQXELBNOA", "KHKJEYLXQE",
    "NHEQMYEZOR", "NHWPEFOOBP", "LBZHAMDYOQ", "KHKJETUQDB",
    "ZUOBRTCJHU", "YEZORERWHF", "ILMLXALCPH", "EZQOCTUZAE",
    "DAJEFTNLRZ", "YENTWLBHBE", "KHLKHLBMDY",
]


def index_of_coincidence(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    counts = collections.Counter(s)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def verify_part1_cat7141() -> dict:
    assert len(CAT7141_ADDRESS) == 2
    assert len(CAT7141_GROUPS_10) == 15
    assert all(len(g) == 10 and g.isalpha() and g.isupper() for g in CAT7141_GROUPS_10)

    charged_words = len(CAT7141_ADDRESS) + len(CAT7141_GROUPS_10)
    assert charged_words == 17, f"Expected 17 charged words on R29 form, got {charged_words}"

    stream = "".join(CAT7141_GROUPS_10)
    assert len(stream) == 150

    # 30 five-letter codewords delineated by 1932 red/blue pencil midpoint ticks
    words5 = [stream[i:i + 5] for i in range(0, 150, 5)]
    assert len(words5) == 30
    assert words5[0] == "FRANK"
    payload5 = words5[1:]
    assert len(payload5) == 29

    # Exact 5-letter repeats aligned strictly to 0 mod 5
    freq5 = collections.Counter(payload5)
    repeats = {w: [idx + 1 for idx, x in enumerate(words5) if x == w]
               for w, cnt in freq5.items() if cnt > 1}
    assert repeats == {"KHKJE": [7, 15], "YEZOR": [10, 19]}
    assert (15 - 7) * 5 == 40 and (19 - 10) * 5 == 45

    distinct_all = list(dict.fromkeys(words5))
    distinct_payload = list(dict.fromkeys(payload5))
    assert len(distinct_all) == 28
    assert len(distinct_payload) == 27

    # Alphabet coverage and Index of Coincidence
    alphabet_used = sorted(set(stream))
    missing_letters = sorted(set("ABCDEFGHIJKLMNOPQRSTUVWXYZ") - set(alphabet_used))
    assert len(alphabet_used) == 23
    assert missing_letters == ["G", "S", "V"]

    ic_full = index_of_coincidence(stream)
    assert abs(ic_full - 0.0461744966) < 1e-6

    col_ics_payload = [
        index_of_coincidence("".join(w[c] for w in payload5))
        for c in range(5)
    ]
    mean_col_ic_payload = sum(col_ics_payload) / 5.0
    assert abs(mean_col_ic_payload - 0.0684729064) < 1e-5

    # +13.17 sigma leading 2-letter page-prefix clustering vs 0 suffix collisions
    prefixes = [w[:2] for w in distinct_payload]
    suffixes = [w[3:] for w in distinct_payload]
    pref_counts = collections.Counter(prefixes)
    suff_counts = collections.Counter(suffixes)

    pref_collisions = sum(c * (c - 1) // 2 for c in pref_counts.values())
    suff_collisions = sum(c * (c - 1) // 2 for c in suff_counts.values())
    assert len(pref_counts) == 20
    assert pref_collisions == 10
    assert len(suff_counts) == 27
    assert suff_collisions == 0

    n_pairs = len(distinct_payload) * (len(distinct_payload) - 1) // 2  # 351
    assert n_pairs == 351
    p_hit = 1.0 / 676.0
    mu = n_pairs * p_hit
    sigma = math.sqrt(n_pairs * p_hit * (1.0 - p_hit))
    z_prefix = (pref_collisions - mu) / sigma
    assert abs(z_prefix - 13.167) < 0.01

    # Poisson upper-tail probability P(X >= 10) for lambda = 351/676
    lam = mu
    p_tail = sum(math.exp(-lam) * (lam ** k) / math.factorial(k) for k in range(10, 80))
    assert 1.5e-10 < p_tail < 2.5e-10

    # Two-letter minimum differential invariant across all 28 distinct 5-letter groups
    hd_hist = collections.Counter()
    hd2_pairs = []
    for i in range(len(distinct_all)):
        for j in range(i + 1, len(distinct_all)):
            hd = sum(1 for a, b in zip(distinct_all[i], distinct_all[j]) if a != b)
            hd_hist[hd] += 1
            if hd == 2:
                hd2_pairs.append((distinct_all[i], distinct_all[j]))
    assert hd_hist[0] == 0 and hd_hist[1] == 0, "Violated 2-letter differential!"
    assert hd_hist[2] == 1 and hd2_pairs == [("LBNOA", "LBZHA")]
    assert hd_hist[3] == 15 and hd_hist[4] == 79 and hd_hist[5] == 283

    # Mathematical Exclusion 1: Unenciphered Category-A pronounceable commercial codes
    vowels = set("AEIOUY")
    vowelless = [(idx + 1, w) for idx, w in enumerate(words5) if not (set(w) & vowels)]
    assert vowelless == [(26, "TNLRZ"), (29, "KHLKH")]

    # Mathematical Exclusion 2: Superenciphered CV-syllable or digit-column codes (Pigeonhole)
    col_cardinalities = [len(set(w[c] for w in payload5)) for c in range(5)]
    assert col_cardinalities == [14, 13, 15, 14, 15]
    assert min(col_cardinalities) >= 13 > 10 > 6

    # Mathematical Exclusion 3: 2-letter CTC (00..99) syllable condensers
    pairs2 = [stream[i:i + 2] for i in range(0, 150, 2)]
    assert len(pairs2) == 75 and len(pairs2) % 2 == 1  # 37.5 CTC characters (half-code remainder)
    even_pos_alpha = set(stream[0::2])
    odd_pos_alpha = set(stream[1::2])
    assert len(even_pos_alpha) == 22 and len(odd_pos_alpha) == 22
    assert len(even_pos_alpha & odd_pos_alpha) == 21

    # Mathematical Exclusion 4: Playfair even-aligned digram repeat OO at (56, 57) in FOOBP
    assert stream[56:58] == "OO" and 56 % 2 == 0

    return {
        "charged_words": charged_words,
        "cipher_letters": len(stream),
        "five_letter_groups": len(words5),
        "distinct_payload_groups": len(distinct_payload),
        "ic_full": ic_full,
        "mean_col_ic_payload": mean_col_ic_payload,
        "prefix_collisions": pref_collisions,
        "z_prefix": z_prefix,
        "p_tail": p_tail,
        "min_hamming_distance": 2,
        "col_cardinalities": col_cardinalities,
    }


# ==============================================================================
# PART 2: SIX SUN YAT-SEN 1914-1916 CONDENSER TARGETS (BATCH B)
# ==============================================================================

CONDENSER_KEYS_00_99 = {
    "laisaosang1915": (
        "bicodofogohojokolomonopoqorosotovoxoyozobocadafagahajakalamanapaqarasatavaxayaza"
        "bacedefegehejekelemenepeqeresetevexeyezebecudufuguhujukulumunupuqurusutuvuxuyuzu"
        "bucidifigihijikiliminipiqirisitivixiyizi"
    ),
    "newyork1915": (
        "babebibobucacecicocudadedidodufafefifofugagegigoguhahehihohujajejijojukakekikoku"
        "lalelilolumamemimomunaneninonupapepipopurarerirorusasesisosutatetitotuvavevivovu"
        "wawewiwowuxaxexixoxuyayeyiyoyuzazezizozu"
    ),
    "thirtieth1915": (
        "tavuxuyuzubucudufuguhujukulumunupuqurusutuvixiyizibicidifigihijikiliminipiqirisi"
        "tivexeyezebecedefegehejekelemenepeqeresetevoxoyozobocodofogohojokolomonopoqoroso"
        "tovaxayazabacadafagahajakalamanapaqarasa"
    ),
    "thirteenth1916": (
        "munopoqorosotovoxoyozobocodofogohojokolomonapaqarasatavaxayazabacadafagahajakala"
        "manepeqeresetevexeyezebecedefegehejekelemenipiqirisitivixiyizibicidifigihijikili"
        "minupuqurusutuvuxuyuzubucudufuguhujukulu"
    ),
    "sixteenth1916": (
        "satevexeyezebecedefegehejekelemenepeqeresetuvuxuyuzubucudufuguhujukulumunupuquru"
        "sutovoxoyozobocodofogohojokolomonopoqorosotivixiyizibicidifigihijikiliminipiqiri"
        "sitavaxayazabacadafagahajakalamanapaqara"
    ),
    "seventeenth1916": (
        "nopiqirisitivixiyizibicidifigihijikiliminipuqurusutuvuxuyuzubucudufuguhujukulumu"
        "nupaqarasatavaxayazabacadafagahajakalamanapeqeresetevexeyezebecedefegehejekeleme"
        "nepoqorosotovoxoyozobocodofogohojokolomo"
    ),
}

NEWYORK_ALIASES = {"qa": "55", "qe": "56", "qi": "57", "qo": "58", "qu": "59"}

# Authoritative subset of Standard Chinese Telegraph Code (電報新編 / tw.csv)
# covering every scan-upgraded and 1-edit-restored group verified in Batch B.
CTC_SUBSET = {
    "0006": "上", "0007": "下", "0009": "丐", "0022": "中", "0037": "之",
    "0042": "乘", "0047": "乞", "0048": "也", "0057": "事", "0068": "亞",
    "0079": "京", "0130": "伯", "0141": "但", "0171": "來", "0234": "借",
    "0338": "兄", "0344": "克", "0355": "內", "0356": "全", "0379": "冒",
    "0451": "到", "0467": "前", "0523": "務", "0577": "十", "0579": "卄",
    "0668": "可", "0677": "各", "0681": "同", "0707": "告", "0729": "呼",
    "0948": "國", "1166": "女", "1188": "妹", "1273": "嫌", "1345": "宋",
    "1444": "局", "1570": "巳", "1580": "布", "1650": "府", "1695": "廹",
    "1800": "心", "1819": "念", "1838": "急", "1906": "情", "1910": "惑",
    "2198": "捕", "2405": "救", "2429": "文", "2480": "日", "2483": "早",
    "2506": "昨", "2589": "有", "2597": "朗", "2598": "望", "2639": "東",
    "2737": "梓", "2837": "榮", "3068": "江", "3118": "泄", "3127": "法",
    "3215": "淅", "3263": "港", "3541": "無", "3634": "爲", "3730": "猶",
    "3830": "琴", "3928": "甚", "3966": "留", "3973": "畫", "3992": "疑",
    "4316": "碼", "4434": "秘", "4727": "粤", "5113": "聞", "5371": "苐",
    "5391": "英", "5710": "處", "5887": "行", "5913": "袁", "6007": "西",
    "6010": "覆", "6060": "計", "6080": "設", "6153": "請", "6337": "賜",
    "6398": "足", "6528": "載", "6567": "轉", "6612": "迫", "6627": "逆",
    "6647": "連", "6656": "逼", "6658": "遁", "6678": "遠", "6759": "鄂",
    "7091": "阻", "7181": "難", "7193": "電", "7349": "願",
}


def build_tables():
    s2d_map, d2s_map = {}, {}
    for target, raw in CONDENSER_KEYS_00_99.items():
        assert len(raw) == 200
        s2d, d2s = {}, {}
        for i in range(100):
            dig = f"{i:02d}"
            syl = raw[2 * i:2 * i + 2]
            d2s[dig] = syl
            s2d[syl] = dig
        assert len(s2d) == 100 and len(d2s) == 100
        if target == "newyork1915":
            for alias_syl, dig in NEWYORK_ALIASES.items():
                s2d[alias_syl] = dig
        s2d_map[target] = s2d
        d2s_map[target] = d2s
    return s2d_map, d2s_map


def decode_code4(s2d: dict, code4: str) -> tuple:
    assert len(code4) == 4
    d1 = s2d[code4[:2]]
    d2 = s2d[code4[2:]]
    ctc = d1 + d2
    return ctc, CTC_SUBSET[ctc]


# Every primary JACAR scan upgrade (status -> ok) verified across Batch B (69 codes total):
SCAN_UPGRADES_OK = [
    # 1. laisaosang1915 (+16 codes)
    ("laisaosang1915", "0182", 22, "vone", "1650", "府"),
    ("laisaosang1915", "0182", 23, "zaju", "3966", "留"),
    ("laisaosang1915", "0186", 19, "jolu", "0668", "可"),
    ("laisaosang1915", "00304f1", 2, "poju", "1166", "女"),
    ("laisaosang1915", "00304f1", 4, "bixa", "0037", "之"),
    ("laisaosang1915", "00304f1", 5, "poli", "1188", "妹"),
    ("laisaosang1915", "00304f1", 9, "juqo", "6612", "迫"),
    ("laisaosang1915", "00304f1", 13, "rume", "7349", "願"),
    ("laisaosang1915", "00304f1", 16, "gaho", "2405", "救"),
    ("laisaosang1915", "00304f1", 23, "gesa", "4434", "秘"),
    ("laisaosang1915", "00304f1", 33, "foya", "0338", "兄"),
    ("laisaosang1915", "00304f1", 36, "joci", "0681", "同"),
    ("laisaosang1915", "00304f1", 37, "copu", "0171", "來"),
    ("laisaosang1915", "00304f1", 38, "biko", "0007", "下"),
    ("laisaosang1915", "00304f1", 39, "rohe", "1345", "宋"),
    ("laisaosang1915", "00304f1", 40, "puri", "7193", "電"),
    # 2. newyork1915 (+10 codes)
    ("newyork1915", "0211b", 25, "guwo", "2483", "早"),
    ("newyork1915", "0211b", 26, "rozo", "6398", "足"),
    ("newyork1915", "0211b", 28, "dito", "1273", "嫌"),
    ("newyork1915", "0211b", 33, "bolu", "0344", "克"),
    ("newyork1915", "0198", 18, "hoki", "2837", "榮"),
    ("newyork1915", "0198", 23, "noye", "5391", "英"),
    ("newyork1915", "0201", 28, "sasi", "6567", "轉"),
    ("newyork1915", "0201", 29, "fawa", "1580", "布"),
    ("newyork1915", "0201", 30, "fuda", "1910", "惑"),
    ("newyork1915", "0201", 31, "kuho", "3928", "甚"),
    # 3. thirtieth1915 (+5 codes)
    ("thirtieth1915", "0211", 20, "taso", "0079", "京"),
    ("thirtieth1915", "0211", 22, "vole", "6153", "請"),
    ("thirtieth1915", "0233b", 22, "tehu", "6010", "覆"),
    ("thirtieth1915", "0243", 9, "sucu", "1906", "情"),
    ("thirtieth1915", "0243", 11, "tagu", "0009", "丐"),
    # 4. thirteenth1916 (+4 codes)
    ("thirteenth1916", "0382", 6, "bidu", "7193", "電"),
    ("thirteenth1916", "0382", 14, "soli", "0579", "卄"),
    ("thirteenth1916", "0382", 20, "vaja", "2737", "梓"),
    ("thirteenth1916", "0382", 21, "kaza", "3830", "琴"),
    # 5. sixteenth1916 (+19 codes)
    ("sixteenth1916", "0592", 5, "savu", "0022", "中"),
    ("sixteenth1916", "0592", 15, "xipu", "6337", "賜"),
    ("sixteenth1916", "0603", 10, "zuqa", "2598", "望"),
    ("sixteenth1916", "0616", 12, "ruki", "3973", "畫"),
    ("sixteenth1916", "0616", 17, "huqe", "3118", "泄"),
    ("sixteenth1916", "0616", 20, "sabe", "0006", "上"),
    ("sixteenth1916", "0616", 21, "bico", "6647", "連"),
    ("sixteenth1916", "0616", 22, "zidu", "6528", "載"),
    ("sixteenth1916", "0616", 28, "qoca", "5887", "行"),
    ("sixteenth1916", "0616", 29, "rudu", "3928", "甚"),
    ("sixteenth1916", "0616", 30, "qere", "1819", "念"),
    ("sixteenth1916", "0616", 31, "xequ", "0338", "兄"),
    ("sixteenth1916", "0616", 41, "zufa", "2589", "有"),
    ("sixteenth1916", "0616", 42, "hoke", "5113", "聞"),
    ("sixteenth1916", "0629b", 11, "bicu", "6627", "逆"),
    ("sixteenth1916", "0629b", 12, "biqo", "6658", "遁"),
    ("sixteenth1916", "0629b", 14, "gudi", "3068", "江"),
    ("sixteenth1916", "0629b", 24, "cocu", "4727", "粤"),
    ("sixteenth1916", "0629b", 25, "teto", "0141", "但"),
    # 6. seventeenth1916 (+15 codes)
    ("seventeenth1916", "0591", 1, "noye", "0068", "亞"),
    ("seventeenth1916", "0591", 7, "xema", "6759", "鄂"),
    ("seventeenth1916", "0591", 9, "jiho", "1695", "廹"),
    ("seventeenth1916", "0591", 22, "pibu", "0130", "伯"),
    ("seventeenth1916", "0593", 7, "hupa", "3541", "無"),
    ("seventeenth1916", "0593", 14, "fita", "1345", "宋"),
    ("seventeenth1916", "0593", 15, "tuko", "2597", "朗"),
    ("seventeenth1916", "0593", 17, "qigu", "0234", "借"),
    ("seventeenth1916", "0593", 18, "raji", "4316", "碼"),
    ("seventeenth1916", "0601a", 1, "mafi", "5913", "袁"),
    ("seventeenth1916", "0601a", 8, "jugu", "3634", "爲"),
    ("seventeenth1916", "0601a", 22, "gisa", "1444", "局"),
    ("seventeenth1916", "0608a", 23, "tuko", "2597", "朗"),
    ("seventeenth1916", "0608a", 25, "qigu", "0234", "借"),
    ("seventeenth1916", "0608a", 26, "raji", "4316", "碼"),
]

# Non-overlapping 0/1-edit Classical Chinese period-slip restorations (kept as holes in sure-code counts):
PERIOD_RESTORATIONS = [
    ("laisaosang1915", "0104a", 15, "gape", "gope", "0451", "到", "1-letter a->o"),
    ("laisaosang1915", "0182", 6, "hofe", "hofa", "0523", "務", "1-letter e->a"),
    ("laisaosang1915", "0182", 24, "huci", "puci", "7181", "難", "1-letter h->p (留難)"),
    ("laisaosang1915", "0185", 4, "gafu", "qafu", "3263", "港", "1-letter g->q"),
    ("laisaosang1915", "0186", 2, "jabu", "gabu", "2480", "日", "1-letter j->g"),
    ("laisaosang1915", "0186", 3, "coyi", "cayi", "2198", "捕", "1-letter o->a"),
    ("laisaosang1915", "00304f1", 34, "bele", "bebu", "6080", "設", "1-syllable le->bu (設法)"),
    ("laisaosang1915", "00304f1", 35, "paka", "paka", "3127", "法", "re-synced after intrusive n"),
    ("newyork1915", "0211b", 7, "bozi", "bovu", "0379", "冒", "digit-swap 0397->0379 (冒險)"),
    ("newyork1915", "0211b", 12, "balu", "bali", "0042", "乘", "1-letter u->i (乘其後)"),
    ("newyork1915", "0211b", 27, "seva", "sevo", "6678", "遠", "1-letter a->o (早足遠嫌)"),
    ("newyork1915", "0198", 4, "cmmo", "cumo", "0948", "國", "1-letter m->u (倭寇亟，國勢危)"),
    ("thirtieth1915", "0211", 19, "cida", "cisi", "2639", "東", "codebook lookalike 柬(2687)->東(2639)"),
    ("thirtieth1915", "0233b", 1, "zuzo", "zudo", "0467", "前", "1-letter z->d (前昨有被刺謡)"),
    ("thirtieth1915", "0233b", 2, "bibu", "bicu", "2506", "昨", "1-letter b->c (前昨有被刺謡)"),
    ("thirtieth1915", "0233b", 12, "sila", "sika", "3992", "疑", "1-letter l->k"),
    ("thirtieth1915", "0233b", 18, "tage", "tade", "0047", "乞", "1-letter g->d"),
    ("thirtieth1915", "0233b", 21, "fira", "bira", "2598", "望", "1-letter f->b"),
    ("thirtieth1915", "0243", 10, "dudi", "dugi", "0729", "呼", "1-letter d->g (情呼丐急濟)"),
    ("thirtieth1915", "0243", 18, "qiga", "biga", "2589", "有", "1-letter q->b"),
    ("thirtieth1915", "0255", 5, "cugo", "cuqo", "0677", "各", "1-letter g->q"),
    ("thirtieth1915", "0255", 14, "gehu", "qehu", "5710", "處", "1-letter g->q"),
    ("thirteenth1916", "0348", 5, "romi", "rami", "2480", "日", "1-letter o->a"),
    ("thirteenth1916", "0348", 6, "lare", "qoge", "0355", "內", "一二日內"),
    ("thirteenth1916", "0348", 14, "zame", "zaxi", "3068", "江", "1-digit 3060->3068 (江淅)"),
    ("sixteenth1916", "0590", 23, "fesa", "qesa", "1800", "心", "1-letter f->q (乞放心)"),
    ("sixteenth1916", "0616", 11, "saso", "soso", "6060", "計", "1-letter a->o (海軍計畫)"),
    ("sixteenth1916", "0616", 25, "gihi", "giha", "7091", "阻", "1-letter i->a (有無阻礙)"),
    ("sixteenth1916", "0629b", 6, "bina", "bino", "6656", "逼", "1-letter a->o (集逼粤浙)"),
    ("seventeenth1916", "0591", 8, "noba", "noka", "0057", "事", "1-letter b->k (鄂事廹)"),
    ("seventeenth1916", "0591", 16, "tie", "tike", "0577", "十", "1-letter k dropped (十萬元)"),
    ("seventeenth1916", "0591", 21, "noy", "noya", "0048", "也", "1-letter a dropped (直交也)"),
    ("seventeenth1916", "0591", 23, "haco", "faco", "5391", "英", "1-letter h->f (張鈁字伯英)"),
    ("seventeenth1916", "0591", 24, "tuno", "tuko", "2597", "朗", "1-letter n->k (徐朗西)"),
    ("seventeenth1916", "0593", 3, "lino", "lilu", "1838", "急", "2-letter no->lu (陜事急)"),
    ("seventeenth1916", "0593", 8, "pefo", "pefa", "6153", "請", "1-letter o->a (請示辦法)"),
    ("seventeenth1916", "0593", 13, "dixi", "xixi", "0707", "告", "1-letter d->x (並告宋)"),
    ("seventeenth1916", "0593", 16, "navi", "naxi", "6007", "西", "1-letter v->x (朗西借碼)"),
    ("seventeenth1916", "0601a", 21, "reja", "rija", "0356", "全", "1-letter e->i (全局籌備)"),
    ("seventeenth1916", "0601a", 29, "szu", "suzu", "2429", "文", "1-letter u dropped"),
    ("seventeenth1916", "0608a", 2, "dofo", "cefo", "7193", "電", "2-letter do->ce (巧電悉)"),
    ("seventeenth1916", "0608a", 24, "di", "naxi", "6007", "西", "syllable dropped (朗西借碼)"),
]

# All 32 wires across the 6 Batch B targets:
# (target, doc_id, base_sure, base_total, base_state, after_sure, after_total)
WIRE_LEDGER = [
    # 1. laisaosang1915 (5 wires)
    ("laisaosang1915", "0104a",   19, 20, "read",         19, 20),
    ("laisaosang1915", "0182",    28, 32, "read in part", 30, 32),
    ("laisaosang1915", "0185",     4,  5, "read (floor)",  4,  5),
    ("laisaosang1915", "0186",    16, 20, "read in part", 17, 20),
    ("laisaosang1915", "00304f1", 25, 40, "read in part", 38, 40),
    # 2. newyork1915 (4 wires)
    ("newyork1915", "0110b",       9,  9, "read",          9,  9),
    ("newyork1915", "0211b",      32, 40, "read in part", 36, 40),
    ("newyork1915", "0198",       22, 25, "read in part", 24, 25),
    ("newyork1915", "0201",       29, 35, "read in part", 33, 35),
    # 3. thirtieth1915 (10 wires)
    ("thirtieth1915", "0211",     33, 36, "read in part", 35, 36),
    ("thirtieth1915", "0203",     16, 16, "read",         16, 16),
    ("thirtieth1915", "0220",     17, 19, "read (floor)", 17, 19),
    ("thirtieth1915", "0224",     23, 25, "read (floor)", 23, 25),
    ("thirtieth1915", "0233a",    19, 20, "read",         19, 20),
    ("thirtieth1915", "0233b",    16, 23, "read in part", 17, 23),
    ("thirtieth1915", "0243",     26, 32, "read in part", 28, 32),
    ("thirtieth1915", "0246",      6,  7, "read (floor)",  6,  7),
    ("thirtieth1915", "0255",     23, 25, "read (floor)", 23, 25),
    ("thirtieth1915", "0261",     58, 60, "read",         58, 60),
    # 4. thirteenth1916 (3 wires)
    ("thirteenth1916", "0307",    34, 35, "read",         34, 35),
    ("thirteenth1916", "0348",    21, 25, "read in part", 21, 25),
    ("thirteenth1916", "0382",    36, 40, "read in part", 40, 40),
    # 5. sixteenth1916 (6 wires)
    ("sixteenth1916", "0590",     24, 25, "read",         24, 25),
    ("sixteenth1916", "0592",     27, 29, "read (floor)", 29, 29),
    ("sixteenth1916", "0603",     24, 25, "read",         25, 25),
    ("sixteenth1916", "0616",     32, 45, "read in part", 43, 45),
    ("sixteenth1916", "0629a",     7,  7, "read",          7,  7),
    ("sixteenth1916", "0629b",    31, 37, "read in part", 36, 37),
    # 6. seventeenth1916 (4 wires)
    ("seventeenth1916", "0591",   15, 24, "read in part", 19, 24),
    ("seventeenth1916", "0593",    9, 18, "read in part", 14, 18),
    ("seventeenth1916", "0601a",  24, 30, "read in part", 27, 30),
    ("seventeenth1916", "0608a",  21, 25, "read in part", 24, 26),
]


def classify_doc_state(sure: int, total: int) -> str:
    holes = total - sure
    if sure / total >= 0.95 - 1e-12:
        return "read"
    if total < 40 and holes <= 2:
        return "read (floor)"
    return "read in part"


def verify_part2_batchB() -> dict:
    s2d_map, _ = build_tables()

    # 1. Deterministically replay every scan-upgraded ok group
    assert len(SCAN_UPGRADES_OK) == 69
    for target, doc_id, idx, code4, exp_ctc, exp_ch in SCAN_UPGRADES_OK:
        ctc, ch = decode_code4(s2d_map[target], code4)
        assert ctc == exp_ctc and ch == exp_ch, (
            f"Mismatch on {target} {doc_id} #{idx}: {code4} -> {ctc} {ch} != {exp_ctc} {exp_ch}"
        )

    # 2. Deterministically replay every period-slip restoration
    for target, doc_id, idx, raw, rest_syl, exp_ctc, exp_ch, mech in PERIOD_RESTORATIONS:
        ctc, ch = decode_code4(s2d_map[target], rest_syl)
        assert ctc == exp_ctc and ch == exp_ch, (
            f"Restoration mismatch on {target} {doc_id} #{idx}: {rest_syl} -> {ctc} {ch}"
        )

    # 3. Verify wire-by-wire ledger and promotion rules
    assert len(WIRE_LEDGER) == 32
    base_sure_sum = sum(r[2] for r in WIRE_LEDGER)
    base_tot_sum = sum(r[3] for r in WIRE_LEDGER)
    after_sure_sum = sum(r[5] for r in WIRE_LEDGER)
    after_tot_sum = sum(r[6] for r in WIRE_LEDGER)

    assert (base_sure_sum, base_tot_sum) == (726, 854)
    assert (after_sure_sum, after_tot_sum) == (795, 855)
    assert after_sure_sum - base_sure_sum == len(SCAN_UPGRADES_OK) == 69

    promoted_strict_95 = []
    promoted_floor = []
    floor_to_strict = []
    for target, doc_id, b_sure, b_tot, b_state, a_sure, a_tot in WIRE_LEDGER:
        assert classify_doc_state(b_sure, b_tot) == b_state
        a_state = classify_doc_state(a_sure, a_tot)
        if b_state == "read in part" and a_state == "read":
            promoted_strict_95.append(f"{target}/{doc_id}")
        elif b_state == "read in part" and a_state == "read (floor)":
            promoted_floor.append(f"{target}/{doc_id}")
        elif b_state == "read (floor)" and a_state == "read":
            floor_to_strict.append(f"{target}/{doc_id}")

    assert promoted_strict_95 == [
        "laisaosang1915/00304f1",
        "newyork1915/0198",
        "thirtieth1915/0211",
        "thirteenth1916/0382",
        "sixteenth1916/0616",
        "sixteenth1916/0629b",
    ]
    assert promoted_floor == [
        "laisaosang1915/0182",
        "newyork1915/0201",
        "seventeenth1916/0608a",
    ]
    assert floor_to_strict == ["sixteenth1916/0592"]

    # Verify target-level completion of sixteenth1916 (6/6 wires strictly >= 95.0%)
    six_rows = [r for r in WIRE_LEDGER if r[0] == "sixteenth1916"]
    assert len(six_rows) == 6
    assert all(classify_doc_state(r[5], r[6]) == "read" for r in six_rows)
    six_sure = sum(r[5] for r in six_rows)
    six_tot = sum(r[6] for r in six_rows)
    assert (six_sure, six_tot) == (164, 168)

    return {
        "base_sure": base_sure_sum,
        "base_total": base_tot_sum,
        "after_sure": after_sure_sum,
        "after_total": after_tot_sum,
        "promoted_strict_95": promoted_strict_95,
        "promoted_floor": promoted_floor,
        "floor_to_strict": floor_to_strict,
        "sixteenth1916_share": six_sure / six_tot,
    }


def main() -> int:
    p1 = verify_part1_cat7141()
    p2 = verify_part2_batchB()

    print("========================================================================")
    print("VERIFICATION PASSED: WELLINGTON KOO 1932 (CAT 7141) & SUN CONDENSERS B")
    print("Author: Jason Yao, Independent Researcher <jason.yao@users.noreply.github.com>")
    print("========================================================================")
    print(
        f"[Part 1] Catalogue 7141 (R29, 24 Jul 1932): "
        f"{p1['charged_words']} words (2 clear + 15x10 letters = {p1['cipher_letters']} letters = "
        f"{p1['five_letter_groups']} 5-letter groups; #01 FRANK + 29 codewords, "
        f"{p1['distinct_payload_groups']} distinct)."
    )
    print(
        f"         IC_full={p1['ic_full']:.5f}, Period-5 mean IC={p1['mean_col_ic_payload']:.5f}, "
        f"min_HD={p1['min_hamming_distance']}, col_distinct={p1['col_cardinalities']}."
    )
    print(
        f"         Page-prefix clustering: {p1['prefix_collisions']} collisions across 27 codewords "
        f"(z = +{p1['z_prefix']:.2f} sigma, Poisson p = {p1['p_tail']:.2e}); 0 suffix collisions."
    )
    print(
        f"[Part 2] Batch B Sun Yat-sen Condensers (6 targets, 32 wires): "
        f"{p2['base_sure']}/{p2['base_total']} ({p2['base_sure']/p2['base_total']*100:.2f}%) -> "
        f"{p2['after_sure']}/{p2['after_total']} ({p2['after_sure']/p2['after_total']*100:.2f}%) sure codes (+69 ok)."
    )
    print(f"         Strict >=95.0% promotions (6): {', '.join(p2['promoted_strict_95'])}")
    print(f"         Floor->Strict >=95.0% upgrade (1): {', '.join(p2['floor_to_strict'])}")
    print(f"         Short-text floor promotions (3): {', '.join(p2['promoted_floor'])}")
    print(
        f"         Full target promoted to COMPLETE / read (>=95.0% on 6/6 wires): "
        f"sixteenth1916 (164/168 = {p2['sixteenth1916_share']*100:.2f}%)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())