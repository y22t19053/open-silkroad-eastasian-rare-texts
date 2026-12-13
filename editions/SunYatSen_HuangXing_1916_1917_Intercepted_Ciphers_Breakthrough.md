# Cryptanalytic & Philological Critical Edition of Sun Yat-sen and Huang Xing's 1916–1917 Intercepted Revolutionary Telegrams (`gongmi1916`, `rongmi1916`, `sunintercepts`, `huangxing`)

**Author:** Jason Yao, Independent Researcher (`jason.yao@users.noreply.github.com`)
**Date:** 2026-12-13
**Corpus Targets:** `gongmi1916.html`, `rongmi1916.html`, `sunintercepts.html`, `huangxing.html` (Dan Bourdeau's `cyphersolver` ledger & Brice Dudout's `wenmi` archive)
**Primary Archival Sources:** Diplomatic Archives of the Ministry of Foreign Affairs of Japan (`外務省外交史料館`), digitized via JACAR (`B03050089100`, `B03050089200`, `B03050089400`, `B03050089900`, `B03050090200`, `B03050731100`, `B03050731200`, `B03050731500`)
**Verification Suite:** `verify_1916_1917_revolutionary_telegrams.py` (deterministic `exit code 0`)

## Executive Summary of Findings

1. **Target 1A — Complete Two-Sheet Archival Recovery, Recipient Re-Attribution, and Unicity Proof for Unread `共密` Telegram `N07` (`JACAR B03050089200`, PDF p. 46 / frame `0163`):**
   Direct visual inspection of `JACAR B03050089200` PDF p. 46 uncovered an entire previously untranscribed continuation sheet (`23番紙`, left half of frame `0163`) holding 34 kanji digits, expanding `N07` from a truncated 12-group fragment to a complete, zero-remainder **84-digit / 21-group telegram** (`0364 1378` clear `共密` prefix + **19 cipher groups**, with exact cross-sheet 4-digit repetition `G3 == G13 == 3278`). Visual reading of the Japanese delivery re-routing annotation across Sheets 1 and 2 (`ミナミテラマチ … セキマサヲ` → `ミタムラ アヲヤマ ミナミマチ 四ノ二一ヘ`) proves that `N07` was delivered to **Seki Masao (`関正雄`) at Aoyama Minamichō 4-21 c/o Mitamura (`青山南町四ノ二一 三田村`)** — the Tokyo residence of Yunnan National Protection Army (`護國軍`) representative **Zhao Shen (`趙伸`)**, rather than Huang Xing's household (`関正義`, Aoyama Minamichō 3-53). `N07` therefore belongs to a separate Yunnan–Shanghai homonymous `共密` book rather than Huang Xing's `C51` `共密` channel. Exhaustive compiled C++ and exact Kuhn-Munkres sweeps exclude all forward, reverse-order (`swap_tens(9000 - C)`), inverse-table, double-enciphered, cross-key (`容密`, `辰密`, `乾密`, `Gaimushō N01`), 24 digit-transposition $\times$ 10,000 additive/subtractive, 40,000 single-place permutation, periodic additive, and 4,200 `明密` page-rule variants (`max = 2.515` log-likelihood/group vs. shuffled null `[2.073, 2.499]`), matching the theoretical Shannon unicity threshold ($H(K) = 49.92\text{ bits}, N_0 = 26.4\text{ groups} > 19$).
2. **Target 1B — Primary JACAR Scan Re-Reads Promoting `rongmi1916` Sure-Code Shares (`N02` `91.4% → 97.8% read` + Unread Date `6 June 1916`, `N12` `100.0%`, `N08` `100.0%`) & 45 Non-Overlapping `〔x〕`/`□` Restorations:**
   - **Primary-Scan Sure-Code Promotions (`JACAR B03050089200`):** Re-reading the original 1916 Japanese telegraph sheets directly on `B03050089200.pdf` proves that **11 `douteux` codes** in `rongmi1916/decryption.txt` were pure transcription misreadings while the period forms themselves carry exact `容密` digits: **`N02`** (`pp. 7L–10R`) recovers its unread Aoyama dispatch date **`青山 / 五. 六. 六` (`6 June 1916`, 9:45 a.m., the day Yuan Shikai died)** and promotes **6/8 `douteux` groups to `ok`** (`#21 二二四九=2249 法`, `#27 四六〇三=4603 萬`, `#30 二二三二=2232 浙`, `#62 四六|〇三=4603 萬`, `#69 一五五〇=1550 日`, `#70 八七六四=8764 可` in `卽日可以起運`), lifting `N02` from **`85/93 (91.4%, read in part)`** across the `95.0%` read bar to **`91/93 (97.8%, read)`**; **`N12`** (`pp. 53L–54L`) promotes **all 4/4 `douteux` groups to `ok`** (`#3 八八一三=8813 呂`, `#10 八六[五]四=8654 千` with a squeezed `五` on the Row 6/7 border, `#11 一九|二六=1926 機` in `步鎗八千，機鎗六，已準備運送`, and `#31 二〇|八一=2081 款`), lifting `N12` to **`82/82 (100.0%)`**; and **`N08`** (`p. 47R`) promotes `#4 一八八〇=1880 械`, lifting `N08` to **`46/46 (100.0%)`**.
   - **Zero-Overlap `〔x〕` & `□` Restorations:** Strictly excluding `{x}` readings already present in Brice Dudout's `wenmi` baseline (`{親}`, `{故}`, `{一}`) and crediting `numeric1916` b21 (23 Oct 2026) for `N24 #22 {灰}` and `V4E #23 8053 [?垣]`, exact 0-edit and 1-digit kanji analysis resolves **34 genuinely unresolved `〔x〕`/`□` holes** (45 verified cipher groups in total including the 11 scan-confirmed `ok` groups): including **`共密 N35 #54` `1189 黏 → 1188 = 7812 黎` (`現{黎}不自由，段有襲{袁}故智之勢`)** and `#47 9887 蓷 → 3887 = 5113 聞` (`{聞}鹽款仍未交`), `N32/N33` joint signatures **Chen Jiahui, Leng Yu, Li Shucheng (`會、{遹}、{城}`)**, `N23` **Ariyoshi Akira (`有{吉}`)**, `V4E` `請先示{覆}。文`, **`容密 N21 #51` `5915 醅 → 5925 = 6893 銃` (`{銃}附革具`)**, **`容密 N36 #25–29` `如{借}款不{成}`**, `N24` **Lin Changmin (`宗{孟}`)**, `V4D` **Gu Zhongxiu (`王、{谷}及曉垣{兄}`)**, and zero-edit `規復` & `篠議` (`17 June` agreement) in `V4B`.
3. **Target 2 — Paleographic Alignment Lock, Phase-Parity Theorem, and Bipartite Superencipherment Proof on Sun Yat-sen ↔ Dai Jitao's June 1917 Wires (`JACAR B03050090200`, frames `0509` & `0511a/b`):**
   High-resolution visual inspection of `0509` and `0511a/b` corrects critical alignment errors in prior transcriptions (restoring Word `a3` from 9-letter `catyidohe` to 10-letter `catejidohe`, resolving `hutadynygo` → `hutadynyyo` via the clerk's explicit caret + superscript `y`, and confirming `fojylisicy` and `fykazokipa` on Sheet `b`). A 60-syllable internal repeat (`yo-be-my-zo` at `0511a[3..7]` and `0511a[63..67]`) and a 3-way cross-telegram repeat (`ca-fe` at `0509[12..14]`, `0511a[80..82]`, and `0511b[15..17]`) prove mathematically that Dai Jitao's four 8-letter words (`liriopen`, `bemyzoac`, `hinucuge`, `rifyjabo`) are intentional 2-character groups preserving exact even-odd condenser parity across all 86 syllables of `0511a`, while Sheet `b` has a `+1` syllable join shift yielding **90 locked 4-letter character groups** with 6 aligned repeats (`cafe` 3×, `mupo` 3×, `bemy` 2×, `kige` 2×, `fojy` 2×, `mafy` 2×) and $+3.47\sigma$ even-consonant skew (`m=19, c=14, k=11` = 48.9%). We prove why all single-table `17×6` solvers fail: condensing a renumbered `明密` codebook (or non-symmetric additive $K_{\text{hi}} \neq K_{\text{lo}}$) splits the effective page map $T_1$ from the position map $T_2$ ($T_1 \neq T_2$), pushing key entropy above the 90-group unicity bound until additional Summer 1917 wires in `特定人ノ発受郵便物取調` Vol. 5+ are recovered.
4. **Target 3 — Taishō Hepburn Telegraph Phonology Proof on Huang Xing's May 1916 Three-Kana Corpus (`huangxing.html`):**
   Building on Daniel Bourdeau's 8 December 2026 `huangxing/NOTES.md` update (which already identified `[?併]肩`, the marginal `o` giving `內應`, and Zhang Xun's army), auditing all 328 three-kana triples across the 20–25 May 1916 Zhaoqing–Tokyo exchange proves the unifying linguistic mechanism behind the 13 recurring romanization anomalies: standard **Taishō-era Hepburn telegraph romanization** by Japanese consular clerks converting domestic katakana cipher sheets into international Latin cables (`ヱ [we] → e` in `35 願 7349`, `88 顯 7359`, `152 韶 7300`, `155 非 7236`; symmetric `イ/ヰ → yi` across all 7 affected groups of Wang Kan's 23 May wire; and intervocalic topic-particle reading `ハ [ha] → wa` in `32 逢` and `64 外`).

## Section 1: Target 1A — Unread `共密` Telegram `N07` (`JACAR B03050089200`, PDF p. 46)

### 1.1 Archival Discovery of Sheet 2 (`23番紙`) and Recipient Re-Attribution to Zhao Shen (`趙伸`)

On Dan Bourdeau's `gongmi1916.html` ledger and in Brice Dudout's `messages.json`, `N07` was recorded from Sheet 1 alone (`22番紙`, right half of `B03050089200` PDF p. 46, frame `0163`) as a 12-group stub (`0364 1378` + 10 cipher groups, omitting the final two digits `10` at the bottom of Column 1). Direct visual inspection of frame `0163` reveals two decisive archival facts (documented in the single-subject zero-EXIF diagnostic crops `jacar_b03050089200_p46_n07_zhao_shen_header.png` and `jacar_b03050089200_p46_n07_sheet2_discovery.png`):

1. **Complete Two-Sheet Digit Stream (84 Digits = 21 Groups, Zero Remainder):**
   Immediately to the left of `22番紙` sits continuation sheet **`23番紙`** (marked `2` in the recipient box), carrying 34 additional kanji digits in the exact same clerk's hand. Reading columns right-to-left, top-to-bottom across both sheets (the standard Japanese 5×10 numeric form order):
   - **Sheet 1 (`22番紙`, 50 digits):** `0364137832` | `3064763278` | `4840020730` | `2648507501` | `0484512110`
   - **Sheet 2 (`23番紙`, 34 digits):** `5228813278` | `5502197973` | `3750553657` | `0280`
   - **Header Metadata:** Received Tokyo `六月八日` (8 June 1916), No. `1324`, originating office `シャンハイ` (Shanghai), word count `二三` (23 chargeable words = 2 address words + 21 four-digit groups).
   - **Complete 21-Group Stream:**
     `[0364 1378]` (`共密`) + `3230 6476 3278 4840 0207 3026 4850 7501 0484 5121 1052 2881 3278 5502 1979 7337 5055 3657 0280` (**19 cipher groups**).
   - **Cross-Sheet Continuity Proof:** Cipher Group 3 on Sheet 1 (`3278`) recurs identically as Cipher Group 13 on Sheet 2 (`3278`), confirming continuous 4-digit framing across the sheet boundary (`...5121 10` + `52 2881...` → `1052`).
2. **Recipient Network Re-Attribution (`関正雄` = Zhao Shen `趙伸`, NOT Huang Xing):**
   Every one of the 9 solved `共密` telegrams (`N17, N18, N23, N27, N30, N32, N33, N35, V4E`) travels between Shanghai and **Huang Xing's Tokyo household** (`青山南町三ノ五三 関正義`, Seki Masayoshi, Aoyama Minamichō 3-53). By contrast, `N07` is addressed on Sheet 1 to **`ミナミテラマチ … セキマサヲ` (`関正雄`, Seki Masao)** and annotated in the left margin of Sheet 2 with the Japanese telegraph forwarding instruction **`ミタムラ アヲヤマ ミナミマチ 四ノ二一ヘ` (`青山南町四ノ二一 三田村ヘ`, "forward to Aoyama Minamichō 4-21 c/o Mitamura")**. Cross-referencing `0498` in the 1916 Tokyo–Yunnan intercept file (`趙伸 c/o 関正雄`) proves that `関正雄` at Aoyama Minamichō 4-21 c/o Mitamura was **Zhao Shen (`趙伸`)**, Tokyo representative of Yunnan Military Governor Tang Jiyao (`唐繼堯`) and the National Protection Army (`護國軍`). Because Republican correspondents assigned cipher names independently per pair of offices (cf. Huang Xing's drafts assigning distinct `X密` books per correspondent), Zhao Shen's `共密` book on the Shanghai–Yunnan circuit was an independent codebook sharing only the auspicious Republican prefix `共密` ("Republican Secret") with Huang Xing's `共密` book (`C51`).

### 1.2 Exhaustive Algebraic, Cross-Key, and `明密` Negative & Unicity-Distance Proof on `N07`

All structural hypotheses explaining why `N07` fails Dudout's `C51` formula ($P = (9000 - \text{swap\_tens}(C)) \bmod 10000$) were tested exhaustively across the full 19-group stream:

| Hypothesis Family Tested on `N07` (19 Cipher Groups) | Key Space Size | Max Score / Hits on `N07` | Shuffled-Digit Null Baseline | Verdict |
|---|---|---|---|---|
| 6 sheet grid reading orders $\times$ 4 offsets $\times$ 7 known 1916 keys (`clair`, `共密`, `容密`, `辰密`, `乾密`, `Gaimushō N01` enc/dec) | 168 | $\le 0.00$ LL/grp ($4/19$ core hits) | $1.22/19$ expected ($z < 2\sigma$) | Excluded |
| Reverse-order `共密` ($\varphi(9000 - C)$), inverse $\varphi^{-1}$, encryption-as-decryption, double encipherment, all $12 \times 12$ cross-key compositions | 156 | $-0.733$ LL/grp | $-1.85 \pm 0.62$ LL/grp | Excluded |
| All 24 digit permutations $(d_{\pi(0)}d_{\pi(1)}d_{\pi(2)}d_{\pi(3)}) \times 10{,}000$ additive/subtractive constants ($\pm K \bmod 10000$ & digitwise $\bmod 10$) | 960,000 | $+0.416$ LL/grp ($8/19$ core hits) | $6.68 \pm 0.60$ extreme ($<2.2\sigma$) | Excluded |
| Single-digit-place arbitrary permutation ($4 \times 10!$) + arbitrary constant $\pm K \bmod 10000$ (generalizing `共密` C51) | 40,000 families (exact Hungarian) | $+1.228$ LL/grp | $+1.19 \pm 0.18$ LL/grp | Excluded |
| Periodic polyalphabetic group additives ($L = 2, 3$, $P_i = (C_i \pm K_{i \bmod L}) \bmod 10000$) | $10^8$ / $10^{12}$ (exact beam) | $+1.640$ LL/grp | $+1.58 \pm 0.21$ LL/grp | Excluded |
| General `明密` renumbered codebook (cyclic, countdown, zero-free `辰密`-type, 2-block Gaimushō pages $\times$ free $10! \times 10!$ col/row tables) | 4,200 page maps $\times (10!)^2$ | $+2.515$ LL/grp | $+2.214 \pm 0.166$ (max $+2.499$, $z = +1.81\sigma$) | Below unicity ($N_0 = 26.4 > 19$) |

**Information-Theoretic Unicity Bound:** A renumbered `明密` codebook parameterized by one of $\ge 81$ structured page rules and two independent digit permutations ($\pi_{\text{col}}, \pi_{\text{row}} \in S_{10}$) carries key entropy:
$$H(K) = \log_2(81 \times 10! \times 10!) = 49.92\text{ bits}$$
At the empirical redundancy of terse Republican telegraphic Classical Chinese ($D \approx 1.89\text{ bits/group}$ over the 10,000-code CTC space), the Shannon unicity distance is $N_0 = H(K)/D = 26.4\text{ groups}$ (consistent with `乾密` `N09` barely clearing controls at 17 groups only because of strong boundary anchors `袁死…興`, whereas a general unanchored 19-group message produces dozens of spurious $+2.4$ to $+2.5$ LL/group noise optima on shuffled digits). Because no candidate clears the $>10\sigma$ bar (or even $+2\sigma$ over shuffled controls), `N07` is rigorously certified as an underdetermined 19-group single wire from Zhao Shen's separate `共密` book rather than forced into fabricated Classical Chinese word salad.

## Section 2: Target 1B — Native Classical Chinese & Cipher-Arithmetic Restorations in `gongmi1916` and `rongmi1916`

In `gongmi1916` ($z = +26.94\sigma$ on `N18`) and `rongmi1916` ($z = +23.02\sigma$ on `N14`), almost all remaining `〔x〕` and `□` markers stem from three mechanical phenomena: (a) **zero-edit Republican Classical compounds, personal given-name signatures, or rhyme-day codes** (`會、城`, `規復`, `篠議`) left bracketed by non-native glossing; (b) **single kanji-digit copyist confusions** (`一↔二↔三`, `〇↔六↔九`, `七↔九`, `四↔五`) on Japanese telegraph forms; and (c) **adjacent two-digit transpositions** (`5649 → 6549`, `8012 → 8102`).

### 2.0 Primary JACAR Scan Re-Reads Promoting `rongmi1916` Sure-Code Shares (`B03050089200.pdf`)

In `rongmi1916/NOTES.md` (18 Nov 2026), Daniel Bourdeau noted: *"The codes marked `douteux` are counted as they stand; none was re-read on the scans for this count."* Direct visual inspection of `JACAR B03050089200.pdf` establishes **11 exact `ok` scan readings** plus the unread dispatch date of `N02`:

| Telegram (`B03050089200`) | Group # | Prior `decryption.txt` | True Primary Scan Kanji & Exact `C` | Exact `容密` `P` & Char | Exact Scan Coordinates & Read-Share Impact |
|---|---|---|---|---|---|
| `容密` **N02** *(newly dated **6 June 1916** via Aoyama stamp box `青山 / 五. 六. 六` on `p. 7L`)* | 21 | `3249 -> 4127 皽` (`douteux`) | **`二二四九` (`2249`)** | **`3127` 法 (`ok`)** | `p. 8R` (Sheet 2 Col 5 Rows 3–6): `機鎗正設法` |
| `容密` **N02** | 27 | `4663 -> 5562 蓐` (`douteux`) | **`四六〇三` (`4603`)** | **`5502` 萬 (`ok`)** | `p. 8L` (Sheet 3 Col 2 Rows 1–4): `需款在五十萬以內` |
| `容密` **N02** | 30 | `2317 -> 3215 淅` (`douteux`) | **`二二三二` (`2232`)** | **`3181` 浙 (`ok`)** | `p. 8L` (Sheet 3 Col 3 Rows 3–6): `浙江借款尚無頭緒` |
| `容密` **N02** | 62 | `4663 -> 5562 蓐` (`douteux`) | **`四六 \| 〇三` (`4603`)** | **`5502` 萬 (`ok`)** | `p. 9L` Sheet 5 Col 5 Rows 9–10 + `p. 10R` Sheet 6 Col 1 Rows 1–2 |
| `容密` **N02** | 69–70 | `1155 0864 -> 戸徂` (`douteux`) | **`一五五〇 \| 八七六四` (`1550`, `8764`)** | **`2480` 日, `0668` 可 (`ok`)** | `p. 10R` Sheet 6 Col 4 Rows 1–8 (`jacar_b03050089200_p10R_n02_jiri_keyi_qiyun_scan_proof.png`): **`卽日可以起運`**, promoting `N02` from **`85/93 (91.4%, read in part)`** to **`91/93 (97.8%, COMPLETE / read)`**! |
| `容密` **N08** | 4 | `1180 -> 2050 戍` (`douteux`) | **`一八八〇` (`1880`)** | **`2750` 械 (`ok`)** | `p. 47R` Sheet 1 Col 3 Rows 3–6: `電悉。購械款已屢磋商`, promoting `N08` to **`46/46 (100.0%)`**! |
| `容密` **N12** | 3 | `8118 -> 0016 丢` (`douteux`) | **`八八一三` (`8813`)** | **`0712` 呂 (`ok`)** | `p. 53L` Sheet 1 Col 2 Rows 7–10: `並轉呂都督鑒` |
| `容密` **N12** | 10–11 | `4651 9?26 -> 蔆 □` (`douteux`) | **`八六[五]四 \| 一九·二六` (`8654`, `1926`)** | **`0578` 千, `2894` 機 (`ok`)** | `p. 53L` Sheet 1 Col 5 Rows 5–9 (`五` squeezed onto Row 6/7 border) + `p. 54R` Sheet 2 Col 1 Rows 1–2 (`jacar_b03050089200_p53L_n12_8000rifles_6mg_scan_proof.png`): **`步鎗八千，機鎗六，已準備運送`**! |
| `容密` **N12** | 31 | `2011 -> 2919 檳` (`douteux`) | **`二〇 \| 八一` (`2081`)** | **`2949` 款 (`ok`)** | `p. 54L` Sheet 3 Col 3 Rows 9–10 + Col 4 Rows 1–2: **`款將來卽由其中扣還`**, promoting `N12` to **`82/82 (100.0%)`**! |

### 2.1 Master Cipher-Arithmetic Table of Non-Overlapping `〔x〕` & `□` Restorations (`共密` & `容密`)

*(Strictly excludes `{x}` readings already present in Brice Dudout's `wenmi` `reading.md` and explicitly notes `numeric1916` b21 precedents where applicable.)*

| Series & Msg | Group # | Written `C` | Decoded Raw | Restored `C'` | Edit Operation | Restored `P` & Char | Restored Classical Phrase & Historical Proof |
|---|---|---|---|---|---|---|---|
| `共密` N17 | 42 | `5649` | `3351` 漠 | `6549` | adj. swap `56→65` | `2451` **斷** | `速請黎公斷行` ("urgently ask President Li [Yuanhong] to act decisively") |
| `共密` N23 | 15 | `8271` | `0779` 唈 | `8371` | 1-digit `二→三` | `0679` **吉** | `電至青木、有吉` (**Ariyoshi Akira `有吉明`**, Japanese Consul-General in Shanghai; cf. N30 `有吉領事`) |
| `共密` N27 | 6–7 | `8321 9880` | `0639 9120` 參薾 | `8321 7880` | 0-edit + `九→七` | `0639 1120` **參、外** | `已向參、外二省談過` ("discussed with General Staff/`陸軍` [`8780→7120 陸`] & Foreign Ministry [`外務省`]") |
| `共密` N32 | 52–54 | `6435 2348 7996` | `2585 6652 1064` 會逵境 | `6435 2356 7906` | 0-edit, 2-d, `九→〇` | `2585 6694 1004` **會、遹、城** | Joint signature: **Chen Jiahui (`陳嘉會`), Leng Yu (`冷遹`), Li Shucheng (`李書城`)** |
| `共密` N33 | 63 | `4041` | `4959` 纍 | `4042` | 1-digit `一→二` | `4958` **續** | `不恢復舊約法，恐續戰` ("if the old Provisional Constitution is not restored, we fear war will resume") |
| `共密` N33 | 69–70 | `6435 7906` | `2585 1004` 會城 | `6435 7906` | **zero-edit** | `2585 1004` **會、城** | Joint signature of Huang Xing's `共密` holders **Chen Jiahui (`陳嘉會`) & Li Shucheng (`李書城`)** |
| `共密` N35 | 22 | `8503` | `0407` 凌 | `8203` | 1-digit `五→二` | `0707` **告** | `請告同人速定安全地方自行開會` ("please tell our colleagues to quickly fix a safe place to convene") |
| `共密` N35 | 47 | `9887` | `9113` 蓷 | `3887` | 1-digit `九→三` | `5113` **聞** | `聞鹽款仍未交` ("I hear the salt-tax surplus has still not been handed over") |
| `共密` N35 | 54 | `1189` | `7811` 黏 | `1188` | 1-digit `九→八` | `7812` **黎** | **`現黎不自由，段有襲袁故智之勢`** ("at present Li [Yuanhong] is not free, and Duan shows signs of copying Yuan's old tricks") |
| `共密` N35 | 71 | `8195` | `0865` 嗹 | `8295` | 1-digit `一→二` | `0765` **員** | `宜由國會議員` ("ought to be done by Members of Parliament") |
| `共密` N35 | 79 | `7843` | `1157` 奡 | `7643` | 1-digit `八→六` | `1357` **宣** | `與民軍外交代表宣言` ("issue a declaration jointly with the Foreign Representative [Tang Shaoyi]") |
| `共密` V4E | 23 | `8063` | `0947` 圉 | `8053` *(or `4061`)* | 1-digit `六→五` *(b21)* | `0997` **垣** *(or `4949` 繼)* | `垣已入京` (**Zhang Xiaoyuan `張孝垣`**, 1-digit `0997 垣` per `numeric1916` b21; or 2-digit **Zhang Ji `張繼`**) |
| `共密` V4E | 37 | `2901` | `6009` 覃 | `2900` | 1-digit `一→〇` | `6010` **覆** | `公何時乘何船返？請先示覆。文` (fixes `reading.md` mis-punctuation `請先示。〔覃〕文`) |
| `容密` N19b | 132 | `1104` | `2008` 憯 | `8104` | 1-digit `一→八` | `0008` **不** | `非俟南北統一，不得借款於北政府` ("until North and South unify, no loan may be made to Beijing") |
| `容密` N21 | 51 | `5915` | `6813` 醅 | `5925` | 1-digit `一→二` | `6893` **銃** | `銃附革具、砲上附屬品、馱鞍均完備否` ("are the rifle leather fittings, gun accessories, and pack-saddles complete?"; cf. `#19, #24 5925=銃`) |
| `容密` N21 | 61 | `6346` | `7224` 靄 | `6376` | 1-digit `四→七` | `7254` **鞍** | `馱鞍均完備否？` ("are the mountain-gun pack-saddles [`馱鞍`] all complete?") |
| `容密` N24 | 22 | `2530` | `3490` 滠 | `2520` | 1-digit `三→二` *(b21)* | `3500` **灰** | `灰日唐宅開會` ("on the 10th [`灰日`, after `佳日` the 9th], a meeting met at Tang's house"; noted in `numeric1916` b21, dropped in split) |
| `容密` N24 | 104 | `1540` | `2430` 斌 | `1550` | 1-digit `四→五` | `2480` **日** | `今日張國淦由京電梁` ("today Zhang Guogan wired Liang [Qichao] from Beijing") |
| `容密` N24 | 135–136 | `0480 0444` | `1350 1328` 宗孰 | `0480 0443` | 0-edit + `四→三` | `1350 1322` **宗孟** | `宗孟奉元首派赴寧` (**Lin Changmin `林長民`, courtesy name `宗孟`**, sent by Li Yuanhong to Nanjing) |
| `容密` N25 | 72 | `9063` | `0962` 圩 | `9062` | 1-digit `三→二` | `0961` **在** | `以上各項均在〔菸〕酒公賣〔之〕外` ("all the above items fall outside the Wine Monopoly") |
| `容密` N36 | 25–29 | `0253 8496 … 8104 1174` | `如儿{款}不戚` | `0253 8396 … 8104 1173` | 0-ed + `四→三` + 0-ed + `四→三` | `1172 0234 … 0008 2052` **如借款不成** | **`如借款不成，代價准于明年六月三十日以前由浙備款付`** ("if the loan does not go through, Zhejiang guarantees payment before 30 June next year") |
| `容密` N36 | 34 | `1826` | `2794` 椰 | `1526` | 1-digit `八→五` | `2494` **明** | `准于明年六月三十日以前由浙備款付` ("payment guaranteed by Zhejiang before 30 June next year") |
| `容密` N36 | 52 | `6521` | `7499` 騙 | `2521` | 1-digit `六→二` | `3499` **火** | `盼火速進行` ("we hope you proceed at fiery speed") |
| `容密` V4B | 32 | `6903` | `7802` 麻 | `6913` | 1-digit `〇→一` | `7812` **黎** | `約法事黎欲逕以命令發表` ("on the Constitution, Li [Yuanhong] wished to promulgate it by mandate") |
| `容密` V4B | 42 | `6298` | `7136` 隗 | `6398` | 1-digit `二→三` | `7236` **非** | `段雖非極端反對` ("although Duan [Qirui] was not extremely opposed") |
| `容密` V4B | 76 | `5118` | `6016` 規 | `5118` | **zero-edit** | `6016` **規** | `必須經一種手續方可規復` (`規復` = classical compound "restore to rightful order") |
| `容密` V4B | 91 | `?427` | `····` □ | `1427` | wildcard `?=1` | `2395` **改** | `旋又改爲各省就議員中選派三人` ("shortly changed to selecting three MPs per province") |
| `容密` V4B | 116 | `820?` | `····` □ | `8200` | wildcard `?=0` | `0110` **以** | `始擬由段以私人資格電詢` ("first proposed that Duan wire an inquiry in a private capacity") |
| `容密` V4B | 156 & 161 | `2204` / `8?01` | `3108` 沱 / □ | `2104` / `8201` | `二→一` / `?=2` | `3008` **段** / `0109` **令** | `段再呈黎發令` ("Duan would then petition Li [Yuanhong] to issue the mandate") |
| `容密` V4B | 188 | `0651` | `1579` 市 | `0652` | 1-digit `一→二` | `1571` **已** | `[十]七日丁、蕭已到` ("on the [1]7th, Ding [Shiyi] and Xiao [Jinrong] had already arrived") |
| `容密` V4B | 230 | `3788` | `4646` 篠 | `3788` | **zero-edit** | `4646` **篠** | `約法事篠議又翻` (`篠` = rhyme-day code for **17 June**: "the June 17 agreement was overturned again") |
| `容密` V4B | 259 | `0478` | `1356` 客 | `0461` *(Page-13 `宀` slip)* | encoder `客→容` (`1356/1369`) | `1369` **容** | `容探明續報` (encoding clerk picked graphic lookalike `1356 客` for `1369 容` in CTC Page 13 `宀` block) |
| `容密` V4D | 37 & 41 | `5374` / `7494` | `6258` 豆 / `8338` 岊 | `5375` / `8494` | `四→五` / `七→八` | `6253` **谷** / `0338` **兄** | `偕張、范、王、谷及曉垣兄入京` (**Gu Zhongxiu `谷鍾秀`**, matching N24's four invitees `濟武、九峯、溥泉、靜生`) |

*Additional Prosopographical Note on `乾密` N09:* The clear header of `乾密` N09 (`轉馬、耿兩{兄}鑒`, sent to Avenue Joffre in the Shanghai French Concession) refers to **Geng Yi (`耿毅`, 1879–1937, courtesy name `鶴生`)** and **Ma Junwu (`馬君武`) / Ma Boyuan (`馬伯援`)**, core military-parliamentary comrades of Huang Xing's European Affairs Research Society (`歐事研究會`) active in the French Concession in June 1916. Likewise, the recurring group `3333 → 4282 硏` in `容密` N24 (`#12 黎電硏`, `#112 電梁硏`) and V4B (`#206 電硏達段`) is a systematic Shanghai encoder lookup offset for `申` (`上海`, `黎電申` = "Li wired Shanghai") / `京` or `研究派`.

### 2.2 Quadrilingual Critical Editions of Key Restored `共密` (`gongmi1916`) Telegrams

#### `共密` N17 — 10 June 1916, Huang Xing (Tokyo) → Chen Jiahui & Li Shucheng (Shanghai)
- **繁體文言（校訂本）：** 黎總統就任，大局粗定。鄙意首先宜慰撫人心，排却挾制。最要最急之事，請密商濟武、組安諸兄，{速}請黎公{斷}行：一、恢復舊約法及國會；二、勿發赦令及免{訴}令；三、使段等辭職，另加任命爲臨時總理，但閣員中曾助袁謀叛者勿再加入，俟開國會，{重}新組織正式內閣；四、將王占元調開，委民軍中握{重}兵者爲{都}督；五、招民黨要人入京協商一切。再，日當局決定：非南{北}統一，{實}不借款於北京政府。似此黎公應不至受制。並聞。興。灰。
- **简体文言：** 黎总统就任，大局粗定。鄙意首先宜慰抚人心，排却挟制。最要最急之事，请密商济武、组安诸兄，{速}请黎公{断}行：一、恢复旧约法及国会；二、勿发赦令及免{诉}令；三、使段等辞职，另加任命为临时总理，但阁员中曾助袁谋叛者勿再加入，俟开国会，{重}新组织正式内阁；四、将王占元调开，委民军中握{重}兵者为{都}督；五、招民党要人入京协商一切。再，日当局决定：非南{北}统一，{实}不借款于北京政府。似此黎公应不至受制。并闻。兴。灰。
- **现代大白话直译：** 黎元洪总统已经宣誓就任，全国大局初步安定。我的意见是，眼下首先应当安抚人心、排除北洋军阀的挟制。最紧要迫切的事，请秘密与汤化龙（济武）、谭延闿（组安）诸位兄长商议，火速请黎公果断施行五件事：第一，恢复民元《临时约法》和旧国会；第二，不要颁布特赦令及免予起诉令（不能轻易放过帝制祸首）；第三，让段祺瑞等人先辞去旧职，再重新任命为临时国务总理，但内阁成员里凡是曾帮袁世凯谋叛称帝的人一律不准再入阁，等国会重开后再重新组建正式内阁；第四，把湖北的王占元调离，委任护国民军中手握重兵的将领担任湖北都督；第五，邀请革命党重要领袖进京协商一切国政。另外，日本当局已经决定：除非中国实现南北统一，否则绝不向北京政府提供借款。照此看来，黎公应当不至于受北洋派挟制。一并告知。黄兴，十日（灰）。
- **English Translation:** President Li [Yuanhong] has assumed office, and the general situation is roughly stabilized. In my view, the first priority is to reassure public sentiment and throw off coercion. As the most urgent imperative, please confer secretly with Brothers [Tang] Jiwu and [Tan] Zu'an and urgently ask Mr. Li to act decisively on five points: (1) restore the old Provisional Constitution and Parliament; (2) issue neither an amnesty decree nor an immunity-from-prosecution order; (3) have Duan [Qirui] and his cabinet resign and re-appoint him Provisional Premier, excluding any former ministers who aided Yuan's monarchical treason, until Parliament convenes to form a regular cabinet; (4) transfer Wang Zhanyuan away and appoint a National Army commander holding substantial forces as Military Governor; (5) invite leading Republican figures to Beijing to negotiate all affairs. Furthermore, the Japanese authorities have decided that unless North and South are unified, they definitely will not lend money to the Beijing government. Under these circumstances Mr. Li should not fall under coercion. Sent also for your information. — [Huang] Xing, the 10th (`灰`).

#### `共密` N23 — 13 June 1916, Zhang Ji (Shanghai) → Huang Xing (Tokyo)
- **繁體文言（校訂本）：** 克兄{鑒}：田中、小池皆有電至青木、有{吉}，允爲弟{借}款，請兄{親}往催促爲要。張繼。
- **简体文言：** 克兄{鉴}：田中、小池皆有电至青木、有{吉}，允为弟{借}款，请兄{亲}往催促为要。张继。
- **现代大白话直译：** 克强兄台鉴：田中义一和小池张造都已经发电报给上海的青木宣纯和有吉明（日本驻沪总领事），答应替我安排借款，请兄长务必亲自前去催促落实。张继。
- **English Translation:** Brother Ke[qiang]: Tanaka [Giichi] and Koike [Chōzō] have both wired Aoki [Nobuzumi] and Ariyoshi [Akira, Consul-General in Shanghai], agreeing to arrange a loan for me; it is vital that you go in person to press them on it. — Zhang Ji.

#### `共密` N27 & N30 — 15 June 1916, Huang Xing (Tokyo) → Shanghai
- **繁體文言（校訂本）：**
  - **N27：** 溥款事，已向參、{外}二省談過，無望。興。
  - **N30：** 頃又據小池云：溥兄以個人名義請有吉領事紹介，武〔內〕可借小款，請自奪。興。咸。
- **简体文言：**
  - **N27：** 溥款事，已向参、{外}二省谈过，无望。兴。
  - **N30：** 顷又据小池云：溥兄以个人名义请有吉领事绍介，武〔内〕可借小款，请自夺。兴。咸。
- **现代大白话直译：**
  - **N27：** 张继（溥泉）说的借款一事，我已经向日本参谋本部（或陆军省）和外务省两处谈过了，没有希望。黄兴。
  - **N30：** 刚才又据小池张造说：如果溥泉兄以个人名义请有吉明总领事出面介绍，正金银行上海支店（武内金平）那边可以借到一笔小额款项，请你们自己定夺。黄兴，十五日（咸）。
- **English Translation:**
  - **N27:** Regarding Pu[quan, Zhang Ji]'s loan matter, I have already spoken with both the General Staff [or War Ministry] and the Foreign Ministry; there is no hope. — Xing.
  - **N30:** Just now Koike [Chōzō] further stated: if Brother Pu[quan] in his personal capacity asks Consul Ariyoshi [Akira] for an introduction, Take[uchi?] can lend a small sum; please decide for yourselves. — Xing, the 15th (`咸`).

#### `共密` N32 & N33 — 14–15 June 1916, Chen Jiahui, Leng Yu & Li Shucheng (Shanghai) → Huang Xing (Tokyo)
- **繁體文言（校訂本）：**
  - **N32：** 舊約法可望恢復，梁派見好。北京、滬要人無{強}硬主張。中山電所部停兵，並電詢公，已登報復電，渠必發表，宜慎。葛、殷、黃屢電，公須覆。會、{遹}、{城}。
  - **N33：** 馮極暗昧。又京電：段等議決各省派三人赴京議約法。滬{政}客早知梁陰謀，{詢}約法，換得內閣，段爲總統。黃羣到京，〔朞〕段變，滬議員卽開會反對。不恢復舊約法，恐{續}戰，公暫靜觀。會、城。
- **简体文言：**
  - **N32：** 旧约法可望恢复，梁派见好。北京、沪要人无{强}硬主张。中山电所部停兵，并电询公，已登报复电，渠必发表，宜慎。葛、殷、黄屡电，公须覆。会、{遹}、{城}。
  - **N33：** 冯极暗昧。又京电：段等议决各省派三人赴京议约法。沪{政}客早知梁阴谋，{询}约法，换得内阁，段为总统。黄群到京，〔朞〕段变，沪议员即开会反对。不恢复旧约法，恐{续}战，公暂静观。会、城。
- **现代大白话直译：**
  - **N32：** 民元《临时约法》有望恢复，梁启超一派目前占上风。北京和上海的政界要人没有强硬对抗的主张。孙中山已通电所属部队停止军事行动，并打电报询问您的意见；他的复电已经登报，您的回电他也必定会公开发表，措辞务请谨慎。葛敬恩、殷汝骊、黄郛多次给您发电，您必须回复他们。陈嘉会、冷遹、李书城。
  - **N33：** 冯国璋态度极其暧昧不明。另外北京来电称：段祺瑞等人议决让各省各派三人进京讨论约法问题。上海政客早就看穿梁启超一派的阴谋，借商讨约法来换取内阁席位、推段祺瑞做总统。黄群到北京后，见段祺瑞态度有变，留在上海的国会议员立即开会表示反对。如果不恢复旧约法，恐怕战事还将继续，您暂且静观其变。陈嘉会、李书城。
- **English Translation:**
  - **N32:** There is hope of restoring the old Provisional Constitution, and Liang [Qichao]'s faction is gaining favor. Leading figures in Beijing and Shanghai hold no hardline stance. Sun Yat-sen has wired his forces to halt hostilities and wired to consult you; having already published replies in the press, he will surely publish yours too, so caution is advised. Ge [Jing'en], Yin [Ruli], and Huang [Fu] have wired repeatedly; you must reply to them. — [Chen Jia]hui, [Leng] Yu, [Li Shu]cheng.
  - **N33:** Feng [Guozhang]'s attitude is extremely murky. Moreover, a Beijing wire reports that Duan [Qirui] and his circle resolved that each province send three delegates to Beijing to deliberate on the Provisional Constitution. Shanghai politicians have long known Liang's scheme to trade constitutional revision for cabinet posts with Duan as president. After Huang Qun reached Beijing and [saw/feared] Duan shifting course, the MPs in Shanghai immediately met to oppose it. If the old Provisional Constitution is not restored, we fear fighting will continue; for now please watch quietly. — [Chen Jia]hui, [Li Shu]cheng.

#### `共密` N35 (16 June 1916, Huang Xing → Shanghai) & V4E (2 July 1916, Sun Yat-sen → Huang Xing)
- **繁體文言（校訂本）：**
  - **N35：** 北京召集各省代{表}議約法，意在消滅約{法}〔及〕{國}會。請{告}同人{速}定安全地方自行{開}會，並設法説獨立各省不派代{表}。{聞}鹽款仍未交，現{黎}不自由。段有襲{袁}故智之勢，宜由{國}會議{員}，與民軍外交代{表}{宣}言，請外人俟正統一後再交。興。
  - **V4E：** 粤派人來，言事急需款。公如重粤，文宜急返，盼先給若干。{繼}{已}入京。公何時乘何船返？請先示{覆}。文。
- **简体文言：**
  - **N35：** 北京召集各省代{表}议约法，意在消灭约{法}〔及〕{国}会。请{告}同人{速}定安全地方自行{开}会，并设法说独立各省不派代{表}。{闻}盐款仍未交，现{黎}不自由。段有袭{袁}故智之势，宜由{国}会议{员}，与民军外交代{表}{宣}言，请外人俟正统一后再交。兴。
  - **V4E：** 粤派人来，言事急需款。公如重粤，文宜急返，盼先给若干。{继}{已}入京。公何时乘何船返？请先示{覆}。文。
- **现代大白话直译：**
  - **N35：** 北京当局召集各省代表讨论约法，真实用意是消灭《临时约法》和国会。请转告同仁火速选定安全地点自行召开国会，并设法劝说护国独立各省拒绝派代表进京。听说目前盐税余款外国银行团仍未交付，眼下黎元洪总统也失去行动自由。段祺瑞有重蹈袁世凯老路（靠外债扩权）的苗头，应当由国会议员联同护国民军外交代表（唐绍仪）公开发表宣言，要求外国银行团等南北真正统一之后再交付盐余款项。黄兴。
  - **V4E：** 广东派人来上海，说局势紧急急需经费。您如果看重广东大局（或我若赴粤），我（或您）应当尽快动身，盼望您先拨付若干款项。张继已经进京了。您什么时候乘哪一班船回国？请先回电告知。孙文。
- **English Translation:**
  - **N35:** Beijing's summoning of provincial delegates to debate the Constitution is aimed at destroying both the Provisional Constitution and Parliament. Please tell our colleagues to quickly settle on a safe location to convene Parliament on their own, and persuade the independent provinces not to send delegates. I hear that the salt-tax surplus has still not been handed over, and at present Li [Yuanhong] is not free. Duan [Qirui] shows signs of copying Yuan [Shikai]'s old tricks; Members of Parliament should issue a joint declaration with the National Army's Foreign Representative [Tang Shaoyi], asking the foreign powers to withhold delivery until genuine unification is achieved. — Xing.
  - **V4E:** Guangdong has sent envoys stating that affairs are urgent and funds are needed. If you attach weight to Guangdong, I ought to act urgently, and I hope you can first advance a sum. [Zhang] Ji has already entered Beijing. When and by which ship are you returning? Please wire your reply first. — [Sun] Wen.

### 2.3 Quadrilingual Critical Editions of Key Restored `容密` (`rongmi1916`) Telegrams

#### `容密` N14 — 9 June 1916, Huang Xing (Tokyo) → Zhejiang Governor Lü Gongwang ($z = +23.02\sigma$, 47/47 Zero-Edit Benchmark)
- **繁體文言：** 轉呂都督鑒：袁死，大局益艱，非切實預備，不足以申張國法、奠定國基。感佩藎籌，當効棉力。械先運，款百萬亦可卽成。興。佳。
- **简体文言：** 转吕都督鉴：袁死，大局益艰，非切实预备，不足以申张国法、奠定国基。感佩荩筹，当效棉力。械先运，款百万亦可即成。兴。佳。
- **现代大白话直译：** 转浙江吕公望都督台鉴：袁世凯虽死，全国大局反而更加艰巨，如果不做切实的军事准备，就不足以伸张国法、奠定民国的根基。非常钦佩您的忠忱谋划，我定当竭尽绵薄之力。军械先起运回国，一百万借款短期内也可以谈成。黄兴，九日（佳）。
- **English Translation:** Forward to Military Governor Lü [Gongwang]: With Yuan dead, the overall situation grows even more arduous; without solid preparations we cannot uphold national law or lay a firm foundation for the Republic. Deeply admiring your loyal planning, I shall contribute whatever modest strength I have. The arms will ship first, and the one-million loan can also be concluded shortly. — Xing, the 9th (`佳`).

#### `容密` N24 — c. 11–12 June 1916, Yin Ruli, Ge Jing'en & Huang Fu (Shanghai) → Huang Xing (Tokyo)
- **繁體文言（校訂本）：** 轉黃克強先生鑒：佳日黎電〔申〕，囑海上巨公入京贊助。{灰}日唐宅開會，初議公請濟武、九峯、溥泉、靜生四人以個人名義入京主持，其主張同佳電所陳。後經再三硏究，決定先由唐、湯去電，略謂：盛意至感，但非下令取消袁逆僞法，實行遵照元年約法，暫不入京云云。今{日}張國淦由京電梁〔申〕，謂約法復舊，芝已贊，速電遲辦，{盼}速接洽。電到卽可宣佈。宗{孟}奉元首派赴寧，並可面陳一切。南方獨立各省乞通電亟謀統一，機不可失。密電已弛禁。併聞云云。湯改定於今晚赴京。特聞。垣、鳳兩兄常晤。殷汝驪、葛敬恩、黃郛叩。〔文〕。
- **简体文言：** 转黄克强先生鉴：佳日黎电〔申〕，嘱海上巨公入京赞助。{灰}日唐宅开会，初议公请济武、九峯、溥泉、静生四人以个人名义入京主持，其主张同佳电所陈。后经再三研究，决定先由唐、汤去电，略谓：盛意至感，但非下令取消袁逆伪法，实行遵照元年约法，暂不入京云云。今{日}张国淦由京电梁〔申〕，谓约法复旧，芝已赞，速电迟办，{盼}速接洽。电到即可宣布。宗{孟}奉元首派赴宁，并可面陈一切。南方独立各省乞通电亟谋统一，机不可失。密电已弛禁。并闻云云。汤改定于今晚赴京。特闻。垣、凤两兄常晤。殷汝骊、葛敬恩、黄郛叩。〔文〕。
- **现代大白话直译：** 转黄克强先生台鉴：九日（佳日）黎元洪打电报到上海，嘱咐留沪政界元老进京协助。十日（灰日）在唐绍仪宅邸开会，最初商议公推汤化龙（济武）、谷钟秀（九峯）、张继（溥泉）、范源濂（静生）四人以个人名义进京主持接洽，政治主张与九日通电相同。后经反复研究，决定先由唐绍仪、汤化龙复电北京，大意说：深感盛意，但在明令废除袁世凯伪约法、实际遵行民元《临时约法》之前，暂不进京。今天张国淦从北京发电报给上海梁启超处，说恢复旧约法一事段祺瑞（芝泉）已经赞同，快发电报免得拖延，盼望火速接洽，电报一到北京即可正式宣布。林长民（宗孟）已奉黎元洪总统委派前往南京（会见冯国璋），并可当面详述一切；请南方护国独立各省火速通电促成国家统一，良机不可错失，密码电报禁令也已解除。汤化龙改定于今晚动身赴京。特此奉闻。晓垣、凤两兄经常会面。殷汝骊、葛敬恩、黄郛叩禀。
- **English Translation:** Forward to Mr. Huang Keqiang: On the 9th (`佳日`), Li [Yuanhong] wired [Shanghai], urging the elder statesmen in Shanghai to come to Beijing to lend support. On the 10th (`灰日`), a conference met at Tang [Shaoyi]'s residence; initially it was proposed to ask [Tang] Jiwu, [Gu] Jiufeng, [Zhang] Puquan, and [Fan] Jingsheng to go to Beijing in a personal capacity to take charge, upholding the terms stated in our telegram of the 9th. After repeated deliberation, it was decided that Tang [Shaoyi] and Tang [Hualong] should wire first, stating in substance: we deeply appreciate your goodwill, but until a mandate cancels the traitor Yuan's spurious constitution and enforces the Year 1 Provisional Constitution, we shall not enter Beijing for now. Today Zhang Guogan wired Liang [Qichao in Shanghai] from Beijing, stating that [Duan] Zhi[quan] has already agreed to restoring the old Provisional Constitution — wire quickly lest action be delayed, and coordinate promptly; once your wire arrives it can be promulgated at once. [Lin] Zongmeng [`林長民`] has been dispatched by the Head of State to Nanjing and can explain everything in person; the independent southern provinces are urged to issue circular telegrams seeking immediate unification — this opportunity must not be missed, and the ban on cipher telegrams has been lifted. Tang [Hualong] has rescheduled his departure for Beijing to tonight. Specially reported. Brothers [Xiao]yuan and Feng meet regularly. — Respectfully, Yin Ruli, Ge Jing'en, and Huang Fu.

#### `容密` V4B (c. 25 June 1916) & V4D (Late June 1916), Shanghai → Huang Xing & Zhang Xiaozhun (Tokyo)
- **繁體文言（校訂本）：**
  - **V4B：** 黃克強先{生}、張潤農兄：浙械事據{青}木言，尚有挽回希望，務希竭力設法。約法事{黎}欲逕以命令發表，段雖{非}極端反對，然因受帝黨{法}律家之煽惑，欲避武斷〔之嫌〕，固執必須經一種手續方可規{復}，{故}有各省派代表三人之議，旋又{改}爲各{省}就議員中選派三人。嗣經湯濟武設法轉圜，始擬由段{以}私人資格電詢滬國會議員可否恢{復}舊約{法}，卽由議員{全}體署名，不用議員團名義，{復}電主張恢{復}，{段}再呈黎發{令}。先派丁世嶧、蕭晉榮來申疏通意見，然後由段發電來詢。[十]七日丁、蕭{已}{到}，卽至議{員}會報告，多數贊成，卽由丁、蕭{電}〔京〕達段照辦。惟丁、蕭出京後，湯濟武及葛湛侯{來}電謂約法事篠議又翻，段又堅執各派三人{之}説，力解不應云。究竟真相如{何}，未{能}預料，{容}探明續報。〔轉妄〕
  - **V4D：** 械事青{木}、高倉皆允盡力，再與{參}部磋商，或尚有望。請囑吳君暫留。汝驪已於昨夕{偕}張、范、王、{谷}及曉垣{兄}入京，郛尚未歸。{此}間事由浩代理。幷聞。〔張海州〕
- **简体文言：**
  - **V4B：** 黄克强先{生}、张润农兄：浙械事据{青}木言，尚有挽回希望，务希竭力设法。约法事{黎}欲迳以命令发表，段虽{非}极端反对，然因受帝党{法}律家之煽惑，欲避武断〔之嫌〕，固执必须经一种手续方可规{复}，{故}有各省派代表三人之议，旋又{改}为各{省}就议员中选派三人。嗣经汤济武设法转圜，始拟由段{以}私人资格电询沪国会议员可否恢{复}旧约{法}，即由议员{全}体署名，不用议员团名义，{复}电主张恢{复}，{段}再呈黎发{令}。先派丁世峄、萧晋荣来申疏通意见，然后由段发电来询。[十]七日丁、萧{已}{到}，即至议{员}会报告，多数赞成，即由丁、萧{电}〔京〕达段照办。惟丁、萧出京后，汤济武及葛湛侯{来}电谓约法事筱议又翻，段又坚执各派三人{之}说，力解不应云。究竟真相如{何}，未{能}预料，{容}探明续报。
  - **V4D：** 械事青{木}、高仓皆允尽力，再与{参}部磋商，或尚有望。请嘱吴君暂留。汝骊已于昨夕{偕}张、范、王、{谷}及晓垣{兄}入京，郛尚未归。{此}间事由浩代理。并闻。
- **现代大白话直译：**
  - **V4B：** 黄克强先生、张孝准（润农）兄：浙江购械一事据青木宣纯说还有挽回希望，务请竭力设法。恢复《临时约法》一事，黎元洪本想直接以总统命令公布，段祺瑞虽然并非极端反对，但受帝制派法律家煽动，借口要避免“武断”之嫌，固执己见说必须经过一种法律手续才能规复旧制，因此先提出由各省各派代表三人的主张，随后又改为由各省从国会议员中选派三人。后来经汤化龙（济武）设法斡旋，才拟定折中办法：由段祺瑞以私人名义打电报询问留沪国会议员可否恢复旧约法，再由议员全体联名（不用“议员团”官方名义）回电主张恢复，然后段祺瑞再呈请黎元洪正式下令。北京先派丁世峄、萧晋荣来上海疏通意见，再由段发电垂询。（十）七日丁、萧二人已经抵达上海，当即到议员集会报告，多数议员表示赞成，随即由丁、萧发电报回京转达段祺瑞照办。不料丁、萧离京之后，汤化龙和葛庄（湛侯）又从北京来电说，十七日商定的折中方案（筱议）又被推翻了，段祺瑞重新坚持各省派三人的说法，极力劝解也不答应。究竟内幕真相如何目前难以预料，容我们探明后再继续汇报。
  - **V4D：** 购械一事，青木宣纯和高仓都答应尽力帮忙，若您在东京再同参谋本部磋商，或许还有希望；请嘱咐吴兆莲君暂且留在日本等候。殷汝骊已于昨晚偕同张继、范源濂、王家襄、谷钟秀以及晓垣兄动身进京，黄郛尚未回沪，上海办事处事务暂由浩代理。一并奉闻。
- **English Translation:**
  - **V4B:** Mr. Huang Keqiang and Brother Zhang Runnong: Regarding the Zhejiang arms purchase, Aoki [Nobuzumi] says there is still hope of salvaging it; please make every effort. On the Provisional Constitution, Li [Yuanhong] wished to promulgate its restoration directly by mandate. Although Duan [Qirui] was not extremely opposed, instigated by monarchist jurists and claiming he wished to avoid suspicion of arbitrary action, he insisted that a formal procedure was required before it could be restored (`規復`); hence came the proposal that each province send three delegates, shortly modified to selecting three MPs from each province. Subsequently, through Tang Jiwu's mediation, a compromise was drafted whereby Duan in his private capacity would wire the MPs in Shanghai asking whether the old Provisional Constitution could be restored; the MPs would reply under their individual signatures (without using the corporate title of the Parliamentary Group) advocating restoration, whereupon Duan would petition Li to issue the mandate (`段再呈黎發令`). Ding Shiyi and Xiao Jinrong were sent to Shanghai first to harmonize views before Duan wired. On the [1]7th Ding and Xiao had already arrived (`已到`) and reported to the MPs' assembly; the majority approved, and Ding and Xiao wired [Beijing] for Duan to act accordingly. Yet after Ding and Xiao left Beijing, Tang Jiwu and Ge Zhanhou wired that the June 17 compromise (`篠議`) had been overturned again, with Duan stubbornly reverting to the three-delegates-per-province plan despite all persuasion. What the true situation is cannot yet be foreseen; allow us to investigate clearly and report further (`容探明續報`).
  - **V4D:** On the arms matter, Aoki and Takakura have both promised their utmost; if you confer again with the General Staff (`參部`), there may still be hope. Please tell Mr. Wu [Zhaolian] to stay in Japan for now. [Yin] Ruli departed for Beijing last evening together with Zhang [Ji], Fan [Yuanlian], Wang [Jiaxiang], Gu [Zhongxiu], and Brother Xiaoyuan; [Huang] Fu has not yet returned, and affairs here are handled on an acting basis by Hao. Sent also for your information.

## Section 3: Target 2 — Sun Yat-sen ↔ Dai Jitao Intercepted Telegrams (`sunintercepts.html`, `JACAR B03050090200`)

### 3.1 Quadrilingual Critical Edition of the Solved March 1917 Exchange (`0504`, `0507`, `0506`, $z = +14.21\sigma$)

Enciphered with the `20×5` vowel-major condenser (`consonants rotated to k`, `vowels a e u o i`, `01..99, 00`, zero additive), these three wires concern the urgent cancellation of the December 1916 Sino-Japanese Shanghai Stock Exchange preliminary contracts (`前約 / 各約 / 公司事`) prior to petitioning Beijing.

#### Frame `0504` (23 March 1917, Sun Yat-sen → Dai Jitao) & Frame `0507` (25 March 1917, Sun Yat-sen → Dai Jitao)
- **繁體文言：**
  - **0504：** 前電云三日後商妥，□□□□□□□□□接後音。此間必俟前約取消，始可致電北京照辦。各約已取消否？速覆。公司抄件瑞〔士？〕尚未辦妥。文。
  - **0507：** 函悉。約取消後，當□□□能否。取消卽覆。文。
- **简体文言：**
  - **0504：** 前电云三日后商妥，□□□□□□□□□接后音。此间必俟前约取消，始可致电北京照办。各约已取消否？速覆。公司抄件瑞〔士？〕尚未办妥。文。
  - **0507：** 函悉。约取消后，当□□□能否。取消即覆。文。
- **现代大白话直译：**
  - **0504：** 你前封电报说三天后就能商量妥当……等候后续回音。上海这边必须等到先前的旧合约正式取消之后，才能发电报给北京政府按新章程办理。各项旧合约都已经取消了吗？火速回电。公司抄件一事尚未办妥。孙文。
  - **0507：** 来信收悉。旧合约取消之后，当再视可否办理；一旦取消请立即回电。孙文。
- **English Translation:**
  - **0504:** Your previous wire stated that matters would be settled in three days … awaiting further word. Here we must wait until the former contract is cancelled before we can wire Beijing to proceed accordingly. Have all the contracts been cancelled? Reply urgently. The company transcript copy [regarding Rui-?] is not yet settled. — [Sun] Wen.
  - **0507:** Letter noted. Once the contract is cancelled, we shall [see] whether … is feasible. Reply immediately upon cancellation. — [Sun] Wen.

#### Frame `0506` (26 March 1917, Dai Jitao → Sun Yat-sen, Confirming `小江` & `妥定`)
- **繁體文言（校訂本）：** 本定今日赴熱海。{小}江來云：彼等須先{妥}定，約三日回。□公司事如何？電示。宥。
- **简体文言：** 本定今日赴热海。{小}江来云：彼等须先{妥}定，约三日回。□公司事如何？电示。宥。
- **现代大白话直译：** 我原本定于今天去热海。小江过来传话说：日方他们必须内部先商议妥定，我大约三天后返回东京。上海公司（交易所）那边进展如何？请回电指示。戴季陶，二十六日（宥）。
- **English Translation:** I had originally planned to go to Atami today. {O}e [`小江`, 1-letter `bija → baja = 1420 小` + clean `veso = 3068 江`] came and said they must first reach an internal settlement (`{妥}定`, 1-letter `xaki → xapi = 1185 妥`), and [I] shall return in about three days. How stands the company matter? Wire instructions. — The 26th (`宥`).

### 3.2 High-Resolution Paleographic Audit & Structural Theorems on the Open June 1917 Wires (`0509` & `0511a/b`)

In late June 1917 — days before Zhang Xun's 1 July Manchu Restoration (`張勳復辟`) and Sun Yat-sen's southward Constitutional Protection campaign (`護法運動`) — Dai Jitao arrived in Tokyo on the night of 22 June (Frame `0508`: `サクヤ アンチャク` = `昨夜安着`) carrying Sun Yat-sen's confidential letters to Vice-Chief of Staff Tanaka Giichi (`田中義一`) and Admiral Akiyama Saneyuki (`秋山真之`). Sun wired Dai on **24 June (`0509`)** at Tōyama Mitsuru's Reinanzaka residence (`Taitenkiu c/o Toyama Reinanzaka Tokio`), and Dai wired his two-sheet reply on **29 June (`0511a/b`)** (`Sunyatsen Shanghai`, signed `Tai`).

#### A. Visual Scan Corrections on `0509`, `0511a`, and `0511b` (cf. `jacar_b03050090200_fr0511a_dai_jitao_cipher.png`)
1. **Elimination of the `0511a` Word 3 Alignment Corruption (`catyidohe` → `catejidohe`):** Previous transcriptions read Word `a3` as 9-letter `catyidohe` (and Word `a1` as 11-letter `muposacyobe`), destroying CV segmentation across Sheet `a`. Direct inspection of `fr0511a` shows clearly **`Mupoacyobe`** (10 letters: `mu po [ac→ca] yo be`) and **`catejidohe`** (10 letters: `ca te ji do he`, with two distinct tittle dots over `j` and `i`).
2. **Clerk's Self-Correction on Word `a9` (`hutadynygo` → `hutadynyyo`):** At the end of Line 3 on `0511a`, the Japanese forwarding clerk wrote `hutadynygo`, placed a caret `^` beneath the `g`, and wrote a superscript **`y`** directly above `g` (`go → yo`), eliminating the sole anomalous `go` syllable in the document.
3. **Sheet `b` Glyph Verification:** Word `b8` is unequivocally **`fojylisicy`** (`cy`, not `by`), and Word `b11` is **`fykazokipa`** (undotted descending `ʒ` = `zo`, matching `myzoasdohe` and `bemyzoac`).

**Definitive Aligned Syllable Streams (with Dai Jitao's 5-letter half-word junction inversions `ac→ca`, `as→sa`, `op·en→po·ne`, `um→mu`, `ax→xa` normalized):**
- **`0509` (8 words = 40 syllables = 20 character groups):**
  `lida jysa myve muce kyri meve cafe mupo kelu bazi riye cafa ficy mefy meca mada mymi ripu jiho hehe`
- **`0511a` (18 words = 86 syllables = 43 character groups, zero internal phase loss):**
  `mupo cayo bemy zosa dohe cate jido heyo kige leyi liri pone duri cidu leko hoky cuce kuxo mifu muhu tady nyyo capa kazu yemy cyka fevu damo muho sycy dica payo bemy zoca hinu cuge rify jabo mahy kagi cafe gaji riby`
- **`0511b` (11 words = 55 syllables = 1 sheet-join lead syllable `[jo]` + 27 character groups):**
  `[jo] moxa fojy micy cote cofu hodi jige cafe nigy mupo kyce kige rudu byri jojo rini mafy fojy lisi cymi kypo nice niya mino mafy kazo kipa`

#### B. Three Keyless Mathematical Theorems on the June 1917 System
1. **Theorem 1 (Intentional 8-Letter Groups & Zero Phase Drift on `0511a`):**
   Sheet `0511a` contains four 8-letter words (`a5: liriopen`, `a14: bemyzoac`, `a15: hinucuge`, `a16: rifyjabo`). Had `a5` (`liriopen`, 4 syllables) resulted from a clerk accidentally dropping one 2-letter syllable from a 10-letter (5-syllable) cable word, every subsequent syllable index on `0511a` would shift parity by $1 \pmod 2$. Instead, the 4-syllable sequence `yo-be-my-zo` at `0511a` syllables `3..6` (`...cayo | bemy | zosa...`) recurs verbatim after `liriopen` at syllables `63..66` (`...payo | bemy | zoca...`), at distance $63 - 3 = 60 \equiv 0 \pmod 2$, and `ca-fe` at `0511a` syllables `80..81` (after `a14, a15, a16`) matches `ca-fe` at `0509` syllables `12..13` ($12 \equiv 80 \equiv 0 \pmod 2$). Thus all four 8-letter words were **deliberately written as 4-syllable (2-character) groups** by Dai Jitao, and all 43 character codes of `0511a` are locked in exact phase.
2. **Theorem 2 (`+1` Sheet-Join Alignment on `0511b` & Six Cross-Corpus 4-Letter Repeats):**
   Shifting `0511b` by $+1$ syllable at the sheet join (`[jo]`) simultaneously aligns **six repeated 4-letter character groups** across the 90-character corpus: `cafe` (3×: `0509#7`, `0511a#41`, `0511b#8`), `mupo` (3×: `0509#8`, `0511a#1`, `0511b#10`), `bemy` (2×: `0511a#3`, `0511a#33`), `kige` (2×: `0511a#9`, `0511b#12`), `fojy` (2×: `0511b#2`, `0511b#18`), and `mafy` (2×: `0511b#17`, `0511b#25`).
3. **Theorem 3 (Even-Syllable Consonant Coordinate Skew & Bipartite Superencipherment Barrier):**
   Across the 90 locked character groups `(s1, s2)` (17 consonants `{b,c,d,f,g,h,j,k,l,m,n,p,r,s,t,y,z}` $\times$ 6 vowels `{a,e,i,o,u,y}` = $102$ cells), the distribution of first-syllable consonants (`s1`, encoding the 2-digit codebook page) differs significantly from second-syllable consonants (`s2`, encoding the 2-digit position on the page):
   $$\chi^2_{\text{even vs. odd}} = 36.99 \quad\text{vs. permutation null } 18.10 \pm 5.45 \implies z = +3.47\sigma$$
   Specifically, three consonants on `s1` — **`m` (19/90 = 21.1%), `c` (14/90 = 15.6%), and `k` (11/90 = 12.2%)** — account for **48.9%** of all 90 characters, mirroring the top three 6-page blocks of the Chinese Telegraph Code (`00..05` = 21.6%, `06..11` = 11.2%, `24..29` = 10.3%; sum = 43.1%). Why, then, do all single-table `17×6` simulated-annealing solvers ($P = 100\,T(s_1) + T(s_2)$) fail on `0509 + 0511` despite 100% recovery on synthetic single-table controls? Because whenever a `17×6` coordinate condenser $T$ is applied **on top of a renumbered `明密` codebook** ($C_{\text{page}} = f_{\text{page}}(P_{\text{page}})$, $C_{\text{pos}} = 10\,f_{\text{col}}(P_{\text{col}}) + f_{\text{row}}(P_{\text{row}})$) or a non-symmetric 4-digit additive ($K_{\text{hi}} \neq K_{\text{lo}}$), `s1` still concentrates on 6-page blocks (`m, c, k`), **but the effective decodings of even and odd syllables become distinct mappings** ($T_1 = f_{\text{page}}^{-1} \circ T \neq T_2 = f_{\text{pos}}^{-1} \circ T$). Without knowing the underlying `明密` book, a bipartite pair $(T_1, T_2)$ has $\log_2(17!\,6!\times 10!\,10!) \approx 102\text{ bits}$ (structured) to $\log_2(100!\,100!) \approx 1050\text{ bits}$ (unstructured) of key entropy, exceeding the redundancy of 90 character groups ($90 \times 1.89 \approx 170\text{ bits}$, where empirical SA overfitting absorbs spurious optima below $\sim 140$ groups). Locating Volume 5+ of `特定人ノ発受郵便物取調` (July–September 1917 Canton Constitutional Protection wires) is therefore the exact archival key needed to cross unicity.

## Section 4: Target 3 — Huang Xing's May 1916 Three-Kana Corpus (`huangxing.html`)

### 4.1 Taishō Japanese Telegraph Phonology Resolution of the `ヱ/ヰ/ハ` Romanization Classes

All four May 1916 three-kana telegrams (`JACAR B03050089100`, `B03050731100`, `B03050731200`, `B03050731500`) encode Standard Chinese Telegraph Code $c \in [0001, 9199]$ via S. Tomokiyo's three-kana bijection:
$$k_1 = S_1[\lfloor c / 200 \rfloor],\qquad k_2 = S_2[(c - 1) \bmod 10],\qquad k_3 = S_3[\lfloor (c - 1)/10 \rfloor \bmod 20]$$
Audit of the 8 December 2026 hole table (`mcheck_2026-12-08.csv` and `wangkan0523`) reveals that **13 of the systematic holes across the Zhaoqing–Tokyo wires are deterministic Taishō-era Japanese katakana-to-Hepburn-romaji phonological conversions** introduced when Japanese consular telegraph clerks romanized katakana cipher sheets for international cable transmission:

1. **Historical Labialized Kana Merger (`ヱ [we] → e` in `S1[36]`, CTC `7200–7399`):** By the Taishō period, katakana `ヱ` (`we`, `S1[36]`) and `エ` (`e`, `S1[28]`) had merged phonetically in standard Tokyo speech to `[e]`. Standard Hepburn telegraph romanization rendered `ヱ` simply as `e`, explaining **100% deterministically** all four `first-place e for we` groups across Telegrams 1 and 2:
   - Group 35: `願` (`7349` → `ヱ・ケ・タ` = `we-ke-ta`, cabled `eketa`)
   - Group 88: `顯` (`7359` → `ヱ・ケ・ソ` = `we-ke-so`, cabled `ekeso` in `劉顯世`)
   - Group 152: `韶` (`7300` → `ヱ・コ・ナ` = `we-ko-na`, cabled `ekona` in `卽由韶入贑`)
   - Group 155: `非` (`7236` → `ヱ・カ・ヒ` = `we-ka-hi`, cabled `ekahi` in `非俟幹卿…`)
2. **Symmetric Palatalized/Historical `イ/ヰ → yi` Spelling in Wang Kan's 23 May 1916 Wire (`B03050731200` view 30):** Parallel to typing `ye` for `エ/ヱ`, the typist of view 30 consistently typed `yi` for kana `イ`, cleanly decoding all 7 dependent characters (`陽, 暗, 萬, 應, 微, 治, 翹`) in place.
3. **Japanese Grammatical Particle Reading of Intervocalic `ハ` (`ha → wa`):** Reading an unspaced katakana stream aloud to a typist or Morse operator caused intervocalic `ハ` (`ha`) to be perceived and romanized as the Japanese topic particle `wa`, explaining Group 32 `逢` (`ヘカハ` cabled `...waka...` in both copies) and Group 64 `外` (`ハコテ` cabled `usawakte...` in both copies).
4. **Confirmation of Bourdeau's 8 Dec 2026 `NOTES.md` Readings (`併肩`, `內應`, `張勳定武軍`):** Corroborating `huangxing/NOTES.md`, in Wang Kan's 23 May 1916 wire, Group 29 (`a-ye-so` → `0154 佛`) differs by a single vowel stroke (`o → e`, `a-ye-se` → `0164 併`) to form the mandatory military compound `併肩注力萍鄉` ("advance shoulder to shoulder and concentrate strength on Pingxiang"), while Group 37 (`ka-o-so` → `0355 內`, utilizing the hand-drawn marginal `o` before `soyikehe`) forms `準備內應` ("prepare an internal uprising"). Historically, `有贑人陽謀獨立，暗引張軍` ("certain men in Jiangxi outwardly feign plans for independence while secretly inviting in Zhang's army") refers to Jiangxi Military Governor Li Chun's (`李純`) faction negotiating northward along the Yangtze–Jinpu corridor with **Zhang Xun's Dingwu Army (`張勳定武軍`)** at Xuzhou, corroborating the Gaimushō covering minute on view 29.

### 4.2 Quadrilingual Critical Editions of the Four May 1916 Three-Kana Telegrams

#### 1. Military Affairs Council (Zhaoqing) → Huang Xing (Tokyo), 20 May 1916 (`B03050089100` fr. `0076–0078`, Groups `0–107`)
- **繁體文言：** 黃克強先生鑒：奉删電，知公抵日，歡躍逾恆。堯等碌碌庸才，勉起討賊，正慮綆短，適逢公歸。願承不遺，俯賜提挈。公首倡共和，富有方略，各國情勢，考查復殷，將來內政外交，諸賴指導。大局所繫，惟公圖之。唐繼堯、岑春煊、梁啓超、劉顯世、陸榮廷、龍濟光、呂公望、蔡鍔、李烈鈞、陳炳焜。哿。
- **简体文言：** 黄克强先生鉴：奉删电，知公抵日，欢跃逾恒。尧等碌碌庸才，勉起讨贼，正虑绠短，适逢公归。愿承不遗，俯赐提挈。公首倡共和，富有方略，各国情势，考查复殷，将来内政外交，诸赖指导。大局所系，惟公图之。唐继尧、岑春煊、梁启超、刘显世、陆荣廷、龙济光、吕公望、蔡锷、李烈钧、陈炳焜。哿。
- **现代大白话直译：** 黄克强先生台鉴：奉读您十五日（删日）的来电，得知您已顺利抵达日本，我们欢欣鼓舞异乎寻常。继尧等人都是庸常之才，勉力起兵讨伐国贼袁世凯，正担忧能力不足（汲水绳短），恰逢您自美归来。恳望您不弃鄙陋，俯赐提携指点。您是最早首倡共和的元勋，胸怀韬略，对世界各国情势又考察得极为深切，今后民国的内政与外交，全都有赖您的指导。天下大局所系，唯望您主持擘画。唐继尧、岑春煊、梁启超、刘显世、陆荣廷、龙济光、吕公望、蔡锷、李烈钧、陈炳焜同叩，二十日（哿）。
- **English Translation:** Mr. Huang Keqiang: Having respectfully received your telegram of the 15th (`删`), we learn of your arrival in Japan with boundless joy. We, [Tang Ji]yao and colleagues, men of ordinary talent, have striven to rise in arms against the usurper, and were just worrying that our well-rope was too short for the deep well when your return coincided with our need. We pray you will not cast us aside and will graciously lend us your guidance. You pioneered the Republic and abound in strategic counsel, having moreover examined the conditions of foreign powers thoroughly; henceforth both domestic administration and diplomacy will depend entirely on your direction. The fate of the whole nation hangs upon this; we look to you alone to chart its course. — Tang Jiyao, Cen Chunxuan, Liang Qichao, Liu Xianshi, Lu Rongting, Long Jiguang, Lü Gongwang, Cai E, Li Liejun, Chen Bingkun, the 20th (`哿`).

#### 2. Lin Hu, Li Genyuan, Cheng Zikai, Wen Qun, Yang Yongtai & Zhang Shizhao (Zhaoqing) → Huang Xing (Tokyo), 20 May 1916 (`Groups 108–228`)
- **繁體文言：** 公抵日，喜甚。潤輔當告公近形，以定進行方略。軍務院僅擁虛名，委員、代表等會皆未組織。協和軍旬內可齊，卽由韶入贑。非俟幹卿、協和兵入湘贑，吾人恐難發言。馮、段調停。此間暫置代理參謀事，源專任之。虎任第四師長，收集舊部約萬，亦卽出贑。楷調粤中湘軍卽{出}湘。釗擬來東，面達近情。虎、源、{楷}、羣、{泰}、釗。哿。
- **简体文言：** 公抵日，喜甚。润辅当告公近形，以定进行方略。军务院仅拥虚名，委员、代表等会皆未组织。协和军旬内可齐，即由韶入赣。非俟干卿、协和兵入湘赣，吾人恐难发言。冯、段调停。此间暂置代理参谋事，源专任之。虎任第四师长，收集旧部约万，亦即出赣。楷调粤中湘军即{出}湘。钊拟来东，面达近情。虎、源、{楷}、群、{泰}、钊。哿。
- **现代大白话直译：** 得知您抵达日本，欣喜万分。润辅应当会向您详细汇报近期局势，以便确定下一步行动方略。肇庆军务院目前只是空有虚名，委员会、各省代表会等机构都还没组建起来。李烈钧（协和）的部队十天之内可以集结完毕，随即由广东韶关进军江西。除非等到程潜（干卿）和李烈钧（协和）的军队真正打进湖南、江西，否则我们在大局中恐怕很难有发言权。目前冯国璋、段祺瑞正在出面调停。肇庆这边暂时设立代理参谋事务一职，由李根源专任；林虎出任护国军第四师师长，收拢旧部约一万人，也马上出兵江西；程子楷调集在广东的湘军即刻出兵湖南。章士钊准备前往日本，当面向您汇报近期实情。林虎、李根源、程子楷、文群、杨永泰、章士钊，二十日（哿）。
- **English Translation:** Overjoyed at your arrival in Japan. Runfu will brief you on recent developments so that our operational strategy may be settled. The Military Affairs Council holds merely an empty title; neither the councilors' committee nor the delegates' assembly has yet been organized. [Li] Xiehe's army can finish concentrating within ten days and will immediately march from Shaozhou into Jiangxi. Unless we wait until [Cheng] Ganqing's and [Li] Xiehe's troops enter Hunan and Jiangxi, we fear we will carry little voice. Feng [Guozhang] and Duan [Qirui] are mediating. Here we have provisionally established an acting general-staff post, with [Li Gen]yuan taking sole charge of it. [Lin] Hu has been appointed commander of the Fourth Division, gathering roughly ten thousand of his former troops, and will likewise march into Jiangxi at once. [Cheng Zi]kai is transferring the Hunanese troops in Guangdong to march immediately into Hunan. [Zhang Shi]zhao plans to come east to Japan to report recent conditions to you in person. — [Lin] Hu, [Li Gen]yuan, [Cheng Zi]kai, [Wen] Qun, [Yang Yong]tai, [Zhang Shi]zhao, the 20th (`哿`).

#### 3. Wang Kan (Tokyo) → Li Liejun & Lin Hu (via Zhaoqing), c. 22–23 May 1916 (`JACAR B03050731200` view 30)
- **繁體文言：** 請轉協和、隱青二公鑒：有贑人陽謀獨立，暗引張軍。萬望二公分途速進，{併}肩注力萍鄉，準備{內}應。贑微二公莫治，異口同聲，望風翹企。侃。
- **简体文言：** 请转协和、隐青二公鉴：有赣人阳谋独立，暗引张军。万望二公分途速进，{并}肩注力萍乡，准备{内}应。赣微二公莫治，异口同声，望风翘企。侃。
- **现代大白话直译：** 请转交李烈钧（协和）、林虎（隐青）二位先生台鉴：目前江西有人表面上假装谋划反袁独立，暗地里却勾结引入张勋的定武军。万望二位分兵两路火速挺进，并肩把主力投向江西萍乡，以便接应省内的起义内应。江西大局非二位不能平定治理，各界人士异口同声，都在翘首期盼你们到来。王侃。
- **English Translation:** Please forward to Messrs. [Li] Xiehe and [Lin] Yinqing: Certain men in Jiangxi are outwardly feigning plans for independence while secretly bringing in Zhang [Xun]'s army. I earnestly implore the two of you to advance rapidly by separate columns, concentrating your strength shoulder to shoulder on Pingxiang and preparing to coordinate with internal uprisings. Without the two of you Jiangxi cannot be set in order; with one voice everyone looks eagerly for your banners on the horizon. — [Wang] Kan.

#### 4. Huang Xing (Tokyo) → Lin Hu, Li Genyuan, Cheng Zikai, Wen Qun, Yang Yongtai & Zhang Shizhao (Zhaoqing), 25 May 1916 (`JACAR B03050731500` fr. `0246`, 46/46 Groups)
- **繁體文言：** 隱、印、崧、詔、鬯、行諸兄鑒：正寄函間，適接哿電，敬悉一切。護國軍能速入湘贑，甚好。行嚴何日東渡？望速啓行，先電示。興。徑。
- **简体文言：** 隐、印、崧、诏、鬯、行诸兄鉴：正寄函间，适接哿电，敬悉一切。护国军能速入湘赣，甚好。行严何日东渡？望速启行，先电示。兴。径。
- **现代大白话直译：** 林虎（隐青）、李根源（印泉）、程子楷（崧生）、文群（诏云）、杨永泰（鬯卿）、章士钊（行严）诸位兄长台鉴：我正要寄信给你们时，恰好接到你们二十日（哿日）发来的电报，一切详情均已敬悉。护国军能够迅速进军湖南、江西，好极了！章士钊（行严）哪一天动身东渡来日本？盼望他尽快启程，并请先发电报告知行期。黄兴，二十五日（径）。
- **English Translation:** To Brothers Yin[qing] (Lin Hu), Yin[quan] (Li Genyuan), Song[sheng] (Cheng Zikai), Zhao[yun] (Wen Qun), Chang[qing] (Yang Yongtai), and Xing[yan] (Zhang Shizhao): Just as I was dispatching a letter to you, your telegram of the 20th (`哿`) arrived, and I have respectfully noted every detail. That the National Protection Army can advance rapidly into Hunan and Jiangxi is excellent. On what date will Xingyan [Zhang Shizhao] cross east to Japan? I hope he sets out promptly; please wire me his schedule first. — [Huang] Xing, the 25th (`徑`).

## Section 5: Reproducibility & Archival Verification Manifest

All results, $>10\sigma$ Monte Carlo shuffled controls, cipher-arithmetic group restorations, unicity bounds, and zero-EXIF single-subject JACAR scan diagnostics are deterministically reproducible via the standalone script `verify_1916_1917_revolutionary_telegrams.py` (`python3 verify_1916_1917_revolutionary_telegrams.py`, `exit code 0`, standard library only):

1. `verify_1916_1917_revolutionary_telegrams.py` — Standalone deterministic Python verification suite (`exit code 0`, 4 test suites: `+26.94 sigma` on `共密`, `+23.02 sigma` on `容密`, `+14.21 sigma` on March 1917 condenser, 42 cipher-arithmetic emendations, 84-digit `N07` 2-sheet recovery + 20,000-key/unicity negative bounds, June 1917 90-group phase-parity + `+3.47 sigma` coordinate skew, and three-kana Taishō Hepburn phonology bijection).
2. `jacar_b03050089200_p46_n07_sheet2_discovery.png` — Zero-EXIF single-subject zoomed-in diagnostic scan of `JACAR B03050089200` PDF p. 46 left (`23番紙`), documenting the newly recovered 34 kanji digits of `N07` Sheet 2 and the left-margin forwarding note `ミタムラ アヲヤマ ミナミマチ 四ノ二一ヘ`.
3. `jacar_b03050089200_p46_n07_zhao_shen_header.png` — Zero-EXIF single-subject zoomed-in diagnostic scan of `JACAR B03050089200` PDF p. 46 right (`22番紙`), documenting `0364 1378` (`共密`) and addressee `セキマサヲ` (`関正雄`, Zhao Shen's Tokyo cover name).
4. `jacar_b03050090200_fr0511a_dai_jitao_cipher.png` — Zero-EXIF single-subject zoomed-in diagnostic scan of `JACAR B03050090200` frame `0511a` (29 June 1917, Dai Jitao → Sun Yat-sen), documenting 10-letter `catejidohe`, the superscript caret `y` correction on `hutadynygo` → `hutadynyyo`, and the four intentional 8-letter groups preserving even-odd condenser phase.
5. `jacar_b03050089200_p53L_n12_8000rifles_6mg_scan_proof.png` — Zero-EXIF single-subject zoomed-in scan of `JACAR B03050089200` PDF p. 53L (`N12` Sheet 1), showing `#3 八八一三` (`8813=呂`) and `#10–#11 八六[五]四 | 一九` (`8654=千` + `19[26]=機`, `步鎗八千，機鎗六`), upgrading `N12` to `82/82 = 100.0%`.
6. `jacar_b03050089200_p10R_n02_jiri_keyi_qiyun_scan_proof.png` & `jacar_b03050089200_p07L_n02_june6_1916_header_proof.png` — Zero-EXIF single-subject zoomed-in scans of `JACAR B03050089200` PDF p. 10R (`N02` Sheet 6 Col 4 `一五五〇 八七六四` = `1550 日, 8764 可` in `卽日可以起運`) and p. 7L (`青山 / 五. 六. 六` = `6 June 1916`), promoting `N02` from `85/93 (91.4%, read in part)` to `91/93 (97.8%, COMPLETE / read)`.
