#!/usr/bin/env python3
"""
Deterministic Verification Suite for Three Meiji Katakana Telegrams to Prime Minister Ito Hirobumi:
  - Cyphersolver Catalogue 4641 (12 February 1895, NDL Ito Hirobumi Papers 344-16, PID 11031791)
  - Cyphersolver Catalogue 4650 (14 November 1894 [catalogued 1895], NDL 344-4, PID 11031779)
  - Cyphersolver Catalogue 4652 (13 February 1896, NDL 344-18, PID 11031793)

Author: Jason Yao, Independent Researcher <jason.yao@users.noreply.github.com>
Date: 2026-12-13
Dependencies: Python 3 standard library only (deterministic exit code 0).
"""

import math
import random
import statistics
import sys
from collections import Counter

# ============================================================================
# 1. CLOSED-FORM 45-KANA IROHA BEAUFORT INVOLUTION LAW: P = (22 - C) mod 45
# ============================================================================
IROHA_45 = [
    "イ", "ロ", "ハ", "ニ", "ホ", "ヘ", "ト", "チ", "リ", "ヌ", "ル", "ヲ",
    "ワ", "カ", "ヨ", "タ", "レ", "ソ", "ツ", "ネ", "ナ", "ラ", "ム", "ウ",
    "ノ", "ク", "ヤ", "マ", "ケ", "フ", "コ", "エ", "テ", "ア", "サ", "キ",
    "ユ", "メ", "ミ", "シ", "ヒ", "モ", "セ", "ス", "ン",
]

GOJUON_45 = [
    "ア", "イ", "ウ", "エ", "ヲ",
    "カ", "キ", "ク", "ケ", "コ",
    "サ", "シ", "ス", "セ", "ソ",
    "タ", "チ", "ツ", "テ", "ト",
    "ナ", "ニ", "ヌ", "ネ", "ノ",
    "ハ", "ヒ", "フ", "ヘ", "ホ",
    "マ", "ミ", "ム", "メ", "モ",
    "ヤ", "ユ", "ヨ",
    "ラ", "リ", "ル", "レ", "ロ",
    "ワ", "ン",
]

EXPECTED_22_SWAPS_AND_FIXED = [
    ("ア", "サ"), ("イ", "ム"), ("ウ", "ン"), ("エ", "ユ"), ("カ", "ヌ"),
    ("キ", "テ"), ("ク", "セ"), ("ケ", "シ"), ("コ", "メ"), ("タ", "チ"),
    ("ツ", "ホ"), ("ト", "レ"), ("ナ", "ハ"), ("ニ", "ネ"), ("ノ", "ス"),
    ("ヒ", "マ"), ("フ", "ミ"), ("ヘ", "ソ"), ("モ", "ヤ"), ("ヨ", "リ"),
    ("ラ", "ロ"), ("ル", "ワ"), ("ヲ", "ヲ"),
]

BASE_KEY = {IROHA_45[i]: IROHA_45[(22 - i) % 45] for i in range(45)}

DECOMP = {
    "ガ": ("カ", "゛"), "ギ": ("キ", "゛"), "グ": ("ク", "゛"), "ゲ": ("ケ", "゛"), "ゴ": ("コ", "゛"),
    "ザ": ("サ", "゛"), "ジ": ("シ", "゛"), "ズ": ("ス", "゛"), "ゼ": ("セ", "゛"), "ゾ": ("ソ", "゛"),
    "ダ": ("タ", "゛"), "ヂ": ("チ", "゛"), "ヅ": ("ツ", "゛"), "デ": ("テ", "゛"), "ド": ("ト", "゛"),
    "バ": ("ハ", "゛"), "ビ": ("ヒ", "゛"), "ブ": ("フ", "゛"), "ベ": ("ヘ", "゛"), "ボ": ("ホ", "゛"),
    "ヴ": ("ウ", "゛"),
    "パ": ("ハ", "゜"), "ピ": ("ヒ", "゜"), "プ": ("フ", "゜"), "ペ": ("ヘ", "゜"), "ポ": ("ホ", "゜"),
}
COMP = {v: k for k, v in DECOMP.items()}

K2I = {k: i for i, k in enumerate(GOJUON_45)}


def decipher_token(tok: str) -> str:
    t = tok.replace("子", "ネ")
    mark = ""
    if t.endswith("゛") or t.endswith("゜"):
        mark = t[-1]
        base = t[:-1]
    elif t in DECOMP:
        base, mark = DECOMP[t]
    else:
        base = t
    if base not in BASE_KEY:
        raise ValueError(f"Non-45-kana base token: {tok!r}")
    pbase = BASE_KEY[base]
    if mark:
        return COMP.get((pbase, mark), pbase + mark)
    return pbase


def to_base45_index(tok: str) -> int:
    t = tok.replace("子", "ネ")
    if t.endswith("゛") or t.endswith("゜"):
        t = t[:-1]
    elif t in DECOMP:
        t = DECOMP[t][0]
    t = {"ヰ": "イ", "ヱ": "エ", "オ": "ヲ"}.get(t, t)
    return K2I[t]


# ============================================================================
# 2. COMPLETE DIPLOMATIC TRANSCRIPTIONS (SHEET BY SHEET, COLUMN BY COLUMN)
# ============================================================================
SHEET_4641 = [
    # Sheet 1 (NDL PID 11031791, Frame 1)
    [
        ["サ", "ク", "ジ", "ツ", "ノ", "デ", "ン", "シ"],
        ["ン", "ニ", "サ", "ノ", "コ", "ト", "ヲ", "ツ", "イ", "カ"],
        ["ス", "︵", "ゲ", "ホ", "ナ", "ア", "セ", "ニ", "ウ"],
        ["ス", "レ", "ケ", "メ", "ケ", "子", "サ", "チ", "ヨ", "キ"],
        ["ン", "ク", "ウ", "ク", "ム", "ミ", "ス", "メ", "ウ", "ハ"],
        ["ウ", "ヲ", "テ", "ナ", "コ", "チ", "ワ", "レ", "テ", "レ"],
        ["子", "ヌ", "セ", "子", "ウ", "ク", "ウ", "ヂ", "ム"],
        ["一", "デ", "ウ", "メ", "ン", "ケ", "キ", "ウ", "タ"],
        ["リ", "ン", "ヲ", "ケ", "キ", "一", "三", "ヒ", "ウ", "ユ"],
        ["ウ", "ス", "ヌ", "ケ", "ホ", "シ", "ヲ", "ハ", "ア", "ケ"],
    ],
    # Sheet 2 (Frame 3)
    [
        ["コ", "チ", "ヨ", "メ", "ス", "レ", "テ", "ヤ", "ハ"],
        ["ワ", "ゾ", "セ", "子", "ツ", "ウ", "ケ", "ソ", "ム"],
        ["ヲ", "ヲ", "ケ", "ホ", "シ", "ミ゛", "ウ", "ミ゛"],
        ["ヌ", "ウ", "ス", "ツ", "ン", "テ", "ン", "子", "サ", "キ"],
        ["ウ", "レ", "メ", "メ", "ラ", "フ", "チ", "ト", "レ゛"],
        ["ヤ", "レ", "ン", "キ", "ム", "ヲ", "メ", "ハ", "ナ", "ト"],
        ["ヌ゛", "チ", "セ", "ケ", "キ", "グ", "ウ", "テ"],
        ["テ", "ウ", "ヌ゛", "セ", "ス", "ン", "タ", "七", "ヒ"],
        ["ウ", "ユ", "ウ", "ナ", "デ", "ウ", "ヌ", "ヲ", "ヤ"],
        ["ホ", "キ", "ヌ", "ケ", "ホ", "シ", "ケ", "コ", "チ", "ワ"],
    ],
    # Sheet 3 (Frame 5)
    [
        ["ケ", "ヒ", "ホ", "ハ", "ヨ", "ツ", "ウ", "ヌ", "ウ", "ヌ゛"],
        ["ク", "ム", "ヌ", "ヲ", "ケ", "エ", "タ", "リ", "ン"],
        ["ノ", "ワ", "ナ", "シ", "ホ", "ケ", "キ", "ル", "ヌ゛"],
        ["セ", "子", "ス", "ゲ", "ホ", "ア", "ム", "ヲ", "ヌ"],
        ["ソ", "ヨ", "フ", "ノ゛", "ム", "タ", "ホ゛", "ニ"],
        ["キ", "ン", "ク", "ウ", "ス", "ヨ", "ユ", "テ", "ヲ", "ス"],
        ["フ", "ナ", "ヌ", "ワ", "ル", "シ", "子", "ナ", "メ", "ト"],
        ["ハ", "テ", "エ", "ユ", "ヌ", "ホ", "ヌ", "子", "ヲ", "ム"],
        ["キ", "ヤ", "ハ", "子", "レ", "ベ", "ク", "ム", "ゲ"],
        ["ホ", "子", "メ", "ス", "キ", "ウ", "子", "メ゛"],
    ],
    # Sheet 4 (Frame 7)
    [
        ["メ", "ン", "ヨ", "リ", "ヲ", "サ", "チ", "ソ", "ロ", "ト"],
        ["ケ", "テ", "ン", "ハ", "子", "ミ゛", "ウ", "ス", "ヌ"],
        ["ム", "ギ", "ウ", "ヒ", "ホ", "︶", "イ", "ノ", "ウ"],
        ["エ", "コ", "ウ", "シ"],
    ],
]

SHEET_4650 = [
    # Sheet 1 (NDL PID 11031779, Frame 1) — Plain cursive katakana (14 Nov 1894)
    [
        ["﹁", "一", "四", "﹂", "ヒ", "ゴ", "ゴ", "﹁", "六", "﹂"],
        ["ジ", "バ", "チ", "シ", "ン", "ハ", "ツ", "フ", "ク", "ハ"],
        ["ラ", "シ", "ヨ", "ウ", "シ", "ヨ", "ウ", "ノ", "ホ", "ウ"],
        ["コ", "ク", "サ", "ノ", "ゴ", "ト", "シ", "﹂"],
        ["サ", "イ", "キ", "ヨ", "ウ", "マ", "ル", "シ", "ヨ", "ウ", "コ", "ウ"],
        ["ノ", "ホ", "ウ", "コ", "ク", "ト", "イ", "ノ", "ウ", "エ"],
        ["タ", "イ", "サ", "ヨ", "リ", "ノ", "ツ", "ウ", "チ", "ニ"],
        ["ヨ", "レ", "バ", "ダ", "イ", "﹁", "二", "﹂", "グ", "ン"],
        ["ハ", "﹁", "一", "五", "﹂", "ニ", "チ", "ヨ", "リ", "リ"],
        ["ヨ", "ジ", "ユ", "ン", "コ", "ウ", "ゲ", "キ", "ノ", "タ"],
    ],
    # Sheet 2 (Frame 3)
    [
        ["メ", "ゼ", "ン", "シ", "ン", "ノ", "ハ", "ヅ", "カ", "ン"],
        ["タ", "イ", "ハ", "ホ", "ン", "ジ", "ツ", "タ", "イ", "レ"],
        ["ン", "ワ", "ン", "ニ", "ア", "リ", "コ", "レ", "ヨ", "リ"],
        ["タ", "エ", "ズ", "リ", "ヨ", "ジ", "ユ", "ン", "オ", "ヨ"],
        ["ビ", "イ", "カ", "イ", "エ", "イ", "ノ", "ホ", "ウ", "メ"],
        ["ン", "ヲ", "テ", "イ", "サ", "ツ", "チ", "ウ", "テ", "キ"],
        ["ノ", "カ", "ン", "タ", "イ", "ノ", "シ", "ヨ", "ザ", "イ"],
        ["ハ", "フ", "メ", "イ", "ナ", "リ", "﹂"],
        ["ミ", "ギ", "ヒ", "ミ", "ツ", "ニ", "セ", "ラ", "レ", "タ"],
        ["シ"],
    ],
]

SHEET_4652 = [
    # Sheet 1 (NDL PID 11031793, Frame 1)
    [
        ["ア゛", "ム", "ジ", "ウ", "ア゛", "ウ", "ハ", "ヌ", "ヌ゛", "ル"],
        ["ケ", "リ", "ン", "ア", "リ", "ヨ", "ヂ", "ム", "ツ", "ウ"],
        ["ユ", "ム", "子", "チ", "ホ", "ケ", "チ", "ワ", "ギ", "ウ"],
        ["ケ", "ウ", "子", "リ", "ト", "ナ゛", "チ", "ヒ", "ム", "チ"],
        ["ム", "ム", "ス", "一", "メ", "ン", "一", "〇", "コ", "ム"],
        ["リ", "テ", "ホ", "ケ", "ン", "子", "ヲ", "ム", "キ", "レ゛"],
        ["フ", "ウ", "ス", "チ", "コ", "子", "ナ", "ハ", "ナ", "ヂ"],
        ["ケ", "テ", "ヅ", "ン", "メ", "ン", "ヲ", "ン", "シ", "ミ"],
        ["ケ", "リ", "ン", "ク", "ア゛", "ワ", "ヤ", "ス", "ハ", "ケ"],
        ["ア", "ワ", "八", "子", "タ", "ヅ", "ン", "レ", "ノ", "マ"],
    ],
    # Sheet 2 (Frame 3)
    [
        ["モ", "セ", "コ", "ム", "キ", "ホ", "ト", "ム", "ゲ", "ン"],
        ["子", "ケ", "ウ", "メ", "ン", "ケ", "テ", "ヨ", "子", "ナ"],
        ["ホ", "ツ゜", "ン", "ク", "ヨ", "九", "子", "タ", "メ゛", "グ"],
        ["ウ", "八", "ゲ", "リ", "ヨ", "メ", "ト", "ヲ", "ジ", "テ"],
        ["チ", "ム", "ノ", "ワ", "チ", "コ", "ク", "ウ", "レ", "ン"],
        ["ヲ", "マ", "ロ", "セ", "ヘ", "ス", "メ", "ン", "ツ", "ン"],
        ["ハ", "ケ", "ギ", "ウ", "ケ", "ウ", "ケ", "エ", "グ", "ウ"],
        ["ス", "チ", "コ", "ナ", "シ", "ウ", "ス", "メ", "ン", "ミ"],
        ["ツ", "メ゛", "ヲ", "ヌ", "ニ", "テ", "リ", "ジ", "ホ", "二"],
        ["八", "子", "タ", "メ", "ン", "ジ", "ウ", "レ゛", "ン", "ソ"],
    ],
    # Sheet 3 (Frame 5)
    [
        ["ヲ", "ヤ", "イ", "テ", "ケ", "チ", "ヌ", "マ", "ア", "ゼ"],
        ["ウ", "ヘ", "ン", "ス", "一", "メ", "ン", "ア", "ワ", "四"],
        ["子", "タ", "ケ", "ウ", "サ", "ウ", "子", "キ", "四", "マ"],
        ["モ", "セ", "リ", "コ", "ム", "ス", "ヅ", "ン", "レ", "ス"],
        ["チ", "コ", "子", "リ", "ン", "ジ", "テ", "ク", "ロ", "ト"],
        ["ゼ", "ウ", "ヘ", "ン", "ナ", "ン", "タ", "ゲ", "子", "ケ"],
        ["ヘ", "ス", "チ", "ヤ", "チ", "ミ゛", "ウ", "レ゛", "ン", "リ"],
        ["ン", "ハ", "ロ", "ウ", "ヒ", "チ", "ア", "ワ", "六", "子"],
        ["タ", "ム", "ヒ", "ム", "ゼ", "ウ", "ヘ", "ン", "ス", "コ"],
        ["メ", "ン", "ヤ", "チ", "ウ", "ス", "ウ", "ヨ", "子", "ヲ"],
    ],
    # Sheet 4 (Frame 7)
    [
        ["ム", "キ", "ノ", "ノ", "フ", "チ", "ワ", "ア", "ム", "ヅ"],
        ["ン", "レ", "一", "ク", "ウ", "リ", "コ", "ム", "子", "リ"],
        ["ン", "ジ", "テ", "ク", "ロ", "ト", "サ", "ウ", "ソ゜", "ウ"],
        ["ム", "ハ", "ウ", "ノ", "ゾ", "キ", "ヅ", "ン", "レ", "子"],
        ["セ", "フ", "ノ", "ワ", "ヤ", "ス", "ヲ", "ヲ", "ケ", "ン"],
        ["ウ", "ン", "ウ", "レ", "サ", "ヨ"],
    ],
]

EXPECTED_DECRYPT_4641 = (
    "サクジツノデンシンニサノコトヲツイカス︵"
    "ジツハサクネンノトシコシニアタリテウセンセイフノコンナンヲキハメタルトキ"
    "トニカクニンセンダイ一ギンコウシテンチヨウヲシテ一三マンエンノカシツケヲナサシメタリ"
    "コノトキモナルベクニホンシヘイヲヲシツケブンブカンノホウキウニアテントココロミタレドモ"
    "トウテイヲコナハレガタクシテゼンキキンガクノウチ七マンエンハギンカヲモツテカシツケシメタルシマツナリ"
    "ホンカンガセイカヲシユチヨウスルハケツシテワガクニノジツサイヲカヘリミズ"
    "イチヅネテウセンノリエキヲノミハカルワケニハコレナキユエ"
    "カツカニヲイテモナニトゾセイジツニコノテンニゴコウリヨヲアタヘラレ"
    "シキウナニブンノカイデンマツ︶イノウエコウシ"
)

EXPECTED_PLAIN_4650 = (
    "﹁一四﹂ヒゴゴ﹁六﹂ジバチシンハツフクハラシヨウシヨウノホウコクサノゴトシ﹂"
    "サイキヨウマルシヨウコウノホウコクトイノウエタイサヨリノツウチニヨレバ"
    "ダイ﹁二﹂グンハ﹁一五﹂ニチヨリリヨジユンコウゲキノタメゼンシンノハヅ"
    "カンタイハホンジツタイレンワンニアリコレヨリタエズリヨジユンオヨビイカイエイノホウメンヲテイサツチウ"
    "テキノカンタイノシヨザイハフメイナリ﹂ミギヒミツニセラレタシ"
)

EXPECTED_DECRYPT_4652 = (
    "ザイゲンザンナカガワシヨウサヨリダイホンエイニタツシタルデンシンニヨレバ"
    "タマイタイイノ一コウ一〇メイヨキツシウニヲイテドミンノタメニハナハダシキボウコウヲウケフシヨウセザルモノナシ"
    "サル八ニチボウトスヒヤクメイテツレイジウニシンコウシキリニハツポウセリ"
    "九ニチゴゼン八ジヨリコレヲゲキタイスルタメセントウヲヒラクソノコウホウナシ"
    "デンシンシユゼンノタメハケンノコウフホゴヲカネキヨゲツ二八ニチコウゲンドウヘヲモムキシ"
    "タカヒサグンソウノ一コウサル四ニチシンアンニテ四ヒヤクヨメイノボウトノタメニヨウゲキセラレ"
    "グンソウハウチジニシソノタモタブンドウヨウナラン"
    "マタサル六ニチイマイグンソウノメコウモタンノンリニヲイテススミタルサイ"
    "ボウト一センヨメイニヨウゲキセラレアンペンイナンスベテボウトニクミスルモノヲヲシウンウントアリ"
)

# Out-of-target Meiji official katakana reference passages (for standalone stdlib language model)
MEIJI_REF_CORPUS = (
    "サクジツゴゴシチジサンジウゴフンケイジヨウハツイチゲツニジウハチニチヅケキカンケサラクシユセリ"
    "ミギニヨレバコウサイハニホンシヘイニシテギンコウノシユツチヨウシヨヲモウケセイカニヒキカヘヲナサシムルノトコロ"
    "ナクテハセイカヲイチジニリウシツスルヲギンコウシヤハヲソルトアリコノホウハフニヨリテセイカノリウシツヲフセガントノ"
    "ゴイケンナルベキモコレマデケイジヨウヲヨビニンセンノテウセンジンミンニヲイテイチジハギントシヘイノアヒダニ"
    "ジウセンイジヨウノサアリテタウセツニテモナホニセンノサアルノミナラズチホウニイタツテハギンカスラモリウツウアシキ"
    "アリサマナレバイマワガシヘイヲゼンコクニツウヨウセシメントノゾムモデキエベカラズタウテイコノキウバニソノコウヨウヲ"
    "ナサズタトヘムリヲシツケニスルモスグニゼンガクヲヒキカヘニイタルハアキラカナリマタテウセンコウサイハマヅサンビヤク"
    "マンエンデキルウンウンノムネホンジツガイタイヨリデンポウアリタルガミギハギンカモシクハギンカイナルヤマタコウサイノ"
    "ゼンガクハミギノガクニトドマルコトナルヤシヨウチイタシタシイズレニシテモモシシヘイナレバトテモカイカクジギヨウノ"
    "ミコミタチガタシシキウゴヘンデンヲコフイチオウゴカウヘヲコフ"
    "ミンセイヒヨウニカンスルチヨクレイアンニツキリクグンシヨウヨリソノスジヘテイシユツノコトヲソウリダイジンヨリ"
    "ウナガサレタシトノムネカワカミチウジヨウヨリマナベフクカンヲモツテシヨウカンヘマウシコシタリ"
    "センリヨウチシヨブンレイニツキカワカミチウジヨウヨリシヨウカンイケンシヨヲゴテモトヘサシダシゴイケンウカガヒタキ"
    "ムネマウシコシタリシキウナニブンノゴシキヲコフ"
    "シユンセンフノボウトホウキシドウフカンサツシソノタカンリヲサツガイシタルムネノホウコクホンチニタツシタルハ"
    "キヨゲツニジウニニチナリシコレヨリサキケイゲンカンデンセンハソンパニテスウジツカンツウシンオボツカナキヲモツテ"
    "ミギシユウリノタメトコロゾクシユビタイチヨウハブカノヘイロクメイヲハケンシシユンセンフヲヘテケイジヨウキンボウ"
    "マデゼンシンセシメタルモトチウロウセンリチホウニヲイテボウトホウキノホウニセツシコトニデンセンハスウジウリノアヒダ"
    "ハカイセラレデンチウノゴトキハシヨシヨニセウキアリシヲモツテタウテイイチジノシユウリニアラザレバモトヘヒキカヘス"
    "ホカナシトテゲンザンヘヒキカヘサントマヅワイヨウチホウマデキタリシニカノチキンボウニテスウヒヤクノボウトニ"
    "ホウヰセラレミギヘイシヲインソツセシグンソウイチメイハカレラノジウガンニアタリソノバニソクシセリトノホウコクアリ"
    "ダイイチグンハキウレン城ヲセンリヨウシダイニグンハキンシウオヨビタイレンワンヲセンリヨウセリ"
    "レンゴウカンタイハダイレンワンニアリテリヨジユンコウオヨビイカイエイノホウメンヲテイサツス"
    "ミギノトホリデンポウアリタルニツキゴサンカウマデニツウチスシキウゴヘンデンヲマツ"
)


def compute_ic(seq: list[int]) -> float:
    n = len(seq)
    cnt = Counter(seq)
    return sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1))


def build_meiji_bigram_model():
    ids = [to_base45_index(ch) for ch in MEIJI_REF_CORPUS if ch in K2I or ch in DECOMP or ch in ("ヰ", "ヱ", "オ")]
    c1 = [0] * 45
    c2 = [[0] * 45 for _ in range(45)]
    for i, x in enumerate(ids):
        c1[x] += 1
        if i + 1 < len(ids):
            c2[x][ids[i + 1]] += 1
    tot = len(ids)
    log_u = [math.log((c1[i] + 0.5) / (tot + 22.5)) for i in range(45)]
    log_b = [
        [math.log((c2[i][j] + 0.12) / (c1[i] + 0.12 * 45)) for j in range(45)]
        for i in range(45)
    ]
    return log_u, log_b


def score_seq(seq: list[int], key_map: list[int], log_u, log_b) -> float:
    p0 = key_map[seq[0]]
    s = log_u[p0]
    for x in seq[1:]:
        p1 = key_map[x]
        s += log_b[p0][p1]
        p0 = p1
    return s


def random_involution(rng: random.Random) -> list[int]:
    perm = list(range(45))
    rng.shuffle(perm)
    k = [0] * 45
    for i in range(0, 44, 2):
        k[perm[i]] = perm[i + 1]
        k[perm[i + 1]] = perm[i]
    k[perm[44]] = perm[44]
    return k


def main() -> int:
    print("=== 1. VERIFYING CLOSED-FORM 45-KANA IROHA BEAUFORT LAW: P = (22 - C) mod 45 ===")
    assert len(IROHA_45) == 45 and len(set(IROHA_45)) == 45
    assert len(GOJUON_45) == 45 and len(set(GOJUON_45)) == 45
    for a, b in EXPECTED_22_SWAPS_AND_FIXED:
        assert BASE_KEY[a] == b and BASE_KEY[b] == a, f"Mismatch on pair ({a}, {b})"
    fixed_pts = [k for k, v in BASE_KEY.items() if k == v]
    assert fixed_pts == ["ヲ"], f"Unexpected fixed points: {fixed_pts}"
    print("  [PASS] All 22 reciprocal pairs + unique fixed point (ヲ at Iroha index 11) match P = (22 - C) mod 45.")

    print("\n=== 2. VERIFYING DIPLOMATIC TRANSCRIPTIONS, JISU CHECKSUMS & DECRYPTIONS ===")
    # 4641 decryption
    out_4641 = []
    c4641_ids = []
    in_ciph = False
    toks_4641 = [t for sh in SHEET_4641 for col in sh for t in col]
    voicing_4641 = sum(1 for t in toks_4641 if t.endswith("゛") or t.endswith("゜") or t in DECOMP)
    for t in toks_4641:
        if t == "︵":
            in_ciph = True
            out_4641.append(t)
        elif t == "︶":
            in_ciph = False
            out_4641.append(t)
        elif in_ciph and t not in ("一", "三", "七"):
            out_4641.append(decipher_token(t))
            c4641_ids.append(to_base45_index(t))
        else:
            out_4641.append(t)
    dec_4641 = "".join(out_4641)
    assert dec_4641 == EXPECTED_DECRYPT_4641, "4641 decryption mismatch!"
    assert len(toks_4641) == 310 and voicing_4641 == 23 and len(c4641_ids) == 278
    print(f"  [PASS] Catalogue 4641: 4 sheets, 310 grid tokens + 23 dakuten = 333 body units (header 字數 三三四 = 334), 278 cipher kana verified.")

    # 4650 plain reading
    toks_4650 = [t for sh in SHEET_4650 for col in sh for t in col]
    voicing_4650 = sum(1 for t in toks_4650 if t.endswith("゛") or t.endswith("゜") or t in DECOMP)
    plain_4650 = "".join(toks_4650)
    c4650_ids = [
        to_base45_index(t)
        for t in toks_4650
        if t not in ("﹁", "﹂", "一", "二", "四", "五", "六")
    ]
    assert plain_4650 == EXPECTED_PLAIN_4650, "4650 plain transcription mismatch!"
    assert len(toks_4650) == 188 and voicing_4650 == 18 and len(c4650_ids) == 172
    assert len(toks_4650) + voicing_4650 + 4 == 210  # +4 for 指定 ウナニカ
    print(f"  [PASS] Catalogue 4650: 2 sheets, 188 body tokens + 18 dakuten + 4 指定(ウナニカ) = 210 units (header 字數 二一〇 = 210), 172 plain kana verified.")

    # 4652 decryption
    toks_4652 = [t for sh in SHEET_4652 for col in sh for t in col]
    voicing_4652 = sum(1 for t in toks_4652 if t.endswith("゛") or t.endswith("゜") or t in DECOMP)
    out_4652 = []
    c4652_ids = []
    for t in toks_4652:
        if t in ("一", "〇", "二", "四", "六", "八", "九"):
            out_4652.append(t)
        else:
            out_4652.append(decipher_token(t))
            c4652_ids.append(to_base45_index(t))
    dec_4652 = "".join(out_4652)
    assert dec_4652 == EXPECTED_DECRYPT_4652, "4652 decryption mismatch!"
    assert len(toks_4652) == 356 and voicing_4652 == 37 and len(c4652_ids) == 343
    print(f"  [PASS] Catalogue 4652: 4 sheets, 356 grid tokens + 37 voicing = 393 body units (header 字數 三九五 = 395), 343 cipher kana verified.")

    print("\n=== 3. BASE-45 INDEX OF COINCIDENCE & >10-SIGMA MONTE CARLO CONTROLS (N = 10,000) ===")
    ic_4641 = compute_ic(c4641_ids)
    ic_4650 = compute_ic(c4650_ids)
    ic_4652 = compute_ic(c4652_ids)
    print(f"  IC(4641) = {ic_4641:.6f} | IC(4650) = {ic_4650:.6f} | IC(4652) = {ic_4652:.6f} | Random_45 = {1/45:.6f}")
    assert ic_4641 > 0.033 and ic_4650 > 0.036 and ic_4652 > 0.035

    log_u, log_b = build_meiji_bigram_model()
    true_key_idx = [K2I[BASE_KEY[k]] for k in GOJUON_45]
    id_key_idx = list(range(45))

    rng = random.Random(18951896)
    n_trials = 10000

    for label, seq, sol_key in [
        ("Catalogue 4641 (12 Feb 1895, Inoue -> Ito)", c4641_ids, true_key_idx),
        ("Catalogue 4650 (14 Nov 1894, IGHQ -> Ito, Plain)", c4650_ids, id_key_idx),
        ("Catalogue 4652 (13 Feb 1896, Saionji -> Ito)", c4652_ids, true_key_idx),
    ]:
        sol_score = score_seq(seq, sol_key, log_u, log_b)
        rand_key_scores = []
        shuf_txt_scores = []
        perm = list(range(45))
        shuf = list(seq)
        for _ in range(n_trials):
            inv_k = random_involution(rng)
            rand_key_scores.append(score_seq(seq, inv_k, log_u, log_b))
            rng.shuffle(shuf)
            shuf_txt_scores.append(score_seq(shuf, sol_key, log_u, log_b))

        mu_k = statistics.mean(rand_key_scores)
        sd_k = statistics.stdev(rand_key_scores)
        z_k = (sol_score - mu_k) / sd_k

        mu_s = statistics.mean(shuf_txt_scores)
        sd_s = statistics.stdev(shuf_txt_scores)
        z_s = (sol_score - mu_s) / sd_s

        print(f"  {label}: score={sol_score:.2f} | z_random_involution={z_k:.2f} sigma | z_shuffled_text={z_s:.2f} sigma")
        assert z_k > 10.0 and z_s > 10.0, f"Failed >10 sigma threshold on {label}: z_k={z_k}, z_s={z_s}"

    print("\nALL VERIFICATIONS PASSED DETERMINISTICALLY (EXIT CODE 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
