# Cryptanalytic & Archival Audit Report: Wellington Koo's 24 July 1932 Moscow Cipher Telegram (`Catalogue 7141`, `R29`) and Primary JACAR Scan Promotions Across Six Sun Yat-sen Republican Condenser Targets (Batch B, 1914–1916)

**Author:** Jason Yao, Independent Researcher `<jason.yao@users.noreply.github.com>`  
**Date:** 2026-12-13  
**Repository Scope:** `cyphersolver` (`Catalogue 7141` & `targets/{laisaosang1915, newyork1915, thirtieth1915, thirteenth1916, sixteenth1916, seventeenth1916}`)  
**Verification Suite:** `verify_wellingtonkoo_and_batchB_condensers.py` (Python 3 standard library only, deterministic `exit code 0`)

## Executive Summary

1. **Part 1 — `Catalogue 7141` (`KOO-0023-015-0010`, Telegram `R29`, 24 July 1932, Harry Hussey Moscow $\to$ V. K. Wellington Koo Peiping):**
   - Direct inspection of the native `1100 x 1570` facsimile embedded in Volume 1 (PDF p. 20, left) of the Columbia Global Centers online Wellington Koo exhibition establishes a **100% letter-verified 150-letter ciphertext transcription** (`2` clear address words `PHONETTE PEIPING` + `15` ten-letter teleprinter groups = `17` charged words).
   - **Physical & Statistical Classification (`+13.17 sigma`):** Every 10-letter group on the original 1932 Peiping receiving form bears a **physical colored-pencil midpoint tick** (red pencil on Groups 1–2, blue pencil on Groups 3–15) placed by Koo's secretariat between letters 5 and 6, partitioning the payload into **`30` five-letter groups** opening with the unenciphered 5-letter codebook/key indicator **`#01 FRANK`** followed by **`29` five-letter codewords** (`27` distinct, with two exact 0-mod-5 repeats: `KHKJE` at `#07, #15` and `YEZOR` at `#10, #19`).
   - Across the `27` distinct payload codewords, leading 2-letter prefixes (`pos 1..2`) exhibit **`10` pairwise collisions** (`LB` $\times 4$, `KH` $\times 2$, `YE` $\times 2$, `NH` $\times 2$, `TU` $\times 2$) against a uniform expectation of $\mu = 351/676 = 0.519$ ($\sigma = 0.720$, **$z = +13.17\sigma$**, Poisson $p = 2.45 \times 10^{-10}$), while trailing 2-letter suffixes (`pos 4..5`) exhibit **`0` collisions** (`27/27` distinct), and pairwise Hamming distances across all `28` distinct 5-letter groups satisfy **`HD >= 2` (`0` pairs at `HD = 1`)**. These three invariants uniquely classify `R29` as an **unsuperenciphered (or monoalphabetically page-preserved) two-letter-differential 5-letter private diplomatic/codebook system** indexed under indicator `FRANK`.
   - **Proven Exclusions & Reviewer-#2 Status:** Unenciphered Brussels-1928 Category-A commercial phrase codes (Bentley's Complete/Second, Acme, ABC 5th/6th, Peterson's, Marconi, Western Union), column-superenciphered CV-syllable commercial codes, 2-letter (`00..99`) Chinese Telegraph Code syllable condensers, Playfair, Bifid, Four-Square, Vigenère/Beaufort/Autokey, Quagmire III, and columnar transpositions are **mathematically and computationally excluded**. Because recovering a 27-entry sample from a non-public 2-letter-differential codebook without the physical book is information-theoretically underdetermined, **no fabricated plaintext is claimed**; `Catalogue 7141` remains `open` pending retrieval of the `"FRANK"` private code sheet in Columbia RBML `V. K. Wellington Koo Papers` (`4078997`, Box 23, Folder 15).

2. **Part 2 — Primary JACAR Scan Audit & Promotions Across Six Sun Yat-sen Condenser Targets (Batch B, 1914–1916, `32` Telegrams):**
   - Visual inspection of all 8 primary JACAR Gaimushō (`1.6.1.4-2-1-2`) PDFs at 3.5x–6x upright magnification upgrades **`+69` previously `douteux` / `illisible` / `sans sens` code groups directly to `ok`**, raising aggregate sure-code coverage across all `32` wires from **`726 / 854 (85.01%)` to `795 / 855 (92.98%)`** (`+7.97` percentage points, restoring the omitted 26th code `raji = 4316 碼` on `seventeenth1916/0608a`).
   - **`6` partial (`read in part`) wires are promoted across the strict `>= 95.0%` sure-code bar to `COMPLETE / read`:** `laisaosang1915/00304f1` (`38/40 = 95.0%`), `newyork1915/0198` (`24/25 = 96.0%`), `thirtieth1915/0211` (`35/36 = 97.2%`), `thirteenth1916/0382` (`40/40 = 100.0%`), `sixteenth1916/0616` (`43/45 = 95.6%`), and `sixteenth1916/0629b` (`36/37 = 97.3%`), while `sixteenth1916/0592` also rises from floor-read (`27/29 = 93.1%`) to **`29/29 = 100.0%`** (and `sixteenth1916/0603` from `24/25` to **`25/25 = 100.0%`**).
   - **`3` additional partial (`read in part`) wires are promoted to `read` under the repository short-text floor (`< 40` codes, `<= 2` holes):** `laisaosang1915/0182` (`30/32 = 93.8%`, 2 holes), `newyork1915/0201` (`33/35 = 94.3%`, 2 holes), and `seventeenth1916/0608a` (`24/26 = 92.3%`, 2 holes) — yielding **`9` total `read in part -> read` document promotions** (`24 / 32` Batch B documents now `read`, up from `15 / 32`) and promoting the **entire `sixteenth1916` target (`6 / 6` wires strictly `>= 95.0%`, `164 / 168 = 97.62%`) to `COMPLETE / read`**.
   - **Four New Prosopographical Identifications:** Primary scan verification and Republican archival cross-referencing identify **`梓琴`** (`0382`) as **Tian Tong (`田桐`, 1879–1930)**, the mysterious naval commander **`統`** across all six `sixteenth1916` wires as **Wang Tong (`王統` / `王統一`, Tokyo alias `津田良夫`)**, **`"Yulangsie"` / `朗西借碼`** (`seventeenth1916`) as Shaanxi Hongmen leader **Xu Langxi (`徐朗西`, 1885–1961)** borrowing Sun Yat-sen's `"Seventeenth"` condenser table, and **`伯[英]`** (`0591`) as **Zhang Fang (`張鈁`, 1886–1966, `字伯英`)**, Commander-in-Chief of the Chinese Revolutionary Army Shaanxi-Henan Allied Forces.

## Part 1: Forensic & Cryptanalytic Dossier on `Catalogue 7141` (24 July 1932, Hussey Moscow $\to$ Wellington Koo Peiping, Telegram `R29`)

### 1.1 Archival Provenance, Form Metadata & Historical Context

- **Primary Facsimile Source:** Columbia Global Centers (Beijing), *V. K. Wellington Koo Online Exhibition* (*顧維鈞線上展覽*), Vol. 1, PDF p. 20 (left-hand facsimile), reproducing Columbia University Rare Book & Manuscript Library, V. K. Wellington Koo Papers (`4078997`), Box 23, Folder 15, item `KOO-0023-015-0010` (`https://globalcenters.columbia.edu/sites/globalcenters.columbia.edu/files/content/Beijing/Publications/V.K.%20Wellinton%20Koo%20Exhibition%20Onine/%E9%A1%BE%E7%BB%B4%E9%92%A7%E7%BA%BF%E4%B8%8A%E5%B1%95%E8%A7%88Vol.%201%200828.pdf#page=20`).
- **Diagnostic Image Crop:** `koo1932_or_jacar_batchB_zoom1_cat7141_r29_tape.png` (`2002 x 660` px, zero-EXIF PNG).
- **Receiving Form Header (`THE CHINESE TELEGRAPH ADMINISTRATION / PEIPING OFFICE`):**
  - Top archival numbering: `470`, `6411`; bottom-left archival stamp: `KOO-0023-015-0010`.
  - Peiping Office `JOURNAL NO.`: `0035`; `From`: `CFO. 24/JUL.`; `Time`: `22.18`; `By`: `HWANG.`; `REMARKS`: `ETAT NORTHERN` (routed via the Great Northern Telegraph Company cable circuit as a State telegram).
  - Origin line: `TELEGRAM NO.`: `R29`; `CLASS`: `S` (*State / État*, permitting unpronounceable Category-B 5-letter/10-letter code groups under the 1928 Brussels International Telegraph Regulations); `WORDS`: `17` (`2` clear address words + `15` ten-letter cipher words); `Office from`: `MOSCOU`; `Date`: `24` [July 1932]; `H`: `15`, `M`: `55` (15:55 Moscow filing time; 22:18 Peiping receipt).
- **Chinese Secretariat Annotations on `KOO-0023-015-0010` (Quadri-Register Pairing):**
  - **Vertical Receipt Stamp:**
    - **繁體原文：** 中華民國廿一年七月廿四日收到
    - **简体对照：** 中华民国廿一年七月廿四日收到
    - **现代大白话直译：** 中华民国二十一年（1932年）7月24日收到。
    - **English Translation:** Received on the 24th day of the 7th month of the 21st year of the Republic of China [24 July 1932].
  - **Bottom Brush Attribution:**
    - **繁體原文：** 莫斯科何士來電
    - **简体对照：** 莫斯科何士来电
    - **现代大白话直译：** 从莫斯科何士（哈里·赫西）发来的电报。
    - **English Translation:** Incoming telegram from Hussey [Harry Hussey] in Moscow.
- **Historical Context & Adjacent Exhibition Documents:** Canadian architect Harry Hussey (`何士`, 1881–1961), confidant of V. K. Wellington Koo (`顧維鈞`) during the 1932 Lytton Commission inquiry into Manchuria, traveled quietly to Moscow in July 1932 as Koo's private back-channel emissary regarding Sino-Soviet diplomatic restoration and the Noulens (`牛蘭`) espionage case. On PDF p. 21 (left, `KOO-0023-015-0017`), Koo wired Foreign Minister Lo Wen-kan (`羅文幹`) in Nanking on 29 June 1932 that expediting the Noulens decision *"will help Sino-Russian relations especially Hs [Hussey's] mission."* Three days after receiving `R29` (`24 July 1932`), Koo drafted an English plaintext recall cable (`KOO-0023-015-0011`, PDF p. 21 right & p. 20 right, dated `27th` [July 1932]): *"Hussey Moscow / Yours four received. Under such circumstances your further stay in Moscow will embarass you rather than serve good purpose Nanking and I both think you had better return either directly or via Geneva to suit your own convenience. In latter case you might hand copy of personal instructions to W. W. Yen for his information. Please date departure. Koo - 27th."* Thus `R29` (24 July 1932) is Hussey's fourth Moscow report (`"Yours four received"`), reporting the impasse or embarrassment encountered in his informal Moscow soundings.

### 1.2 Verified 150-Letter Ciphertext Transcription & 1932 Colored-Pencil Midpoint Ticks

Visual verification of the pasted teleprinter tape on `KOO-0023-015-0010` confirms `2` clear address words (`PHONETTE PEIPING`, Koo's registered Peiping cable address) followed by `15` ten-letter groups (`150` letters total, zero ambiguous characters). Crucially, high-resolution inspection reveals **hand-drawn colored-pencil ticks placed directly between letters 5 and 6 of every 10-letter group** (red pencil under `FRANK|LCIOY` and `ORWTM|JLXOU`; blue pencil under Groups 3–15), proving that Koo's deciphering clerk split each 10-letter chargeable cable word into two 5-letter codewords (`30` five-letter groups):

| 10-Letter Cable Group | Teleprinter String | Split 5-Letter Half-Words (`#01..#30`) | Midpoint Pencil Tick & Structural Notes |
| :-- | :-- | :-- | :-- |
| Address | `PHONETTE PEIPING` | (2 clear routing words) | Registered Peiping cable address for V. K. Wellington Koo |
| Group 01 | `FRANKLCIOY` | `#01 FRANK` / `#02 LCIOY` | Red pencil tick after `FRANK` (clear 5-letter codebook indicator) |
| Group 02 | `ORWTMJLXOU` | `#03 ORWTM` / `#04 JLXOU` | Red pencil tick between `M` and `J` |
| Group 03 | `ZTQXELBNOA` | `#05 ZTQXE` / `#06 LBNOA` | Blue pencil tick between `E` and `L`; `LB-` prefix #1 |
| Group 04 | `KHKJEYLXQE` | `#07 KHKJE` / `#08 YLXQE` | Blue pencil tick; `KHKJE` repeat #1 (`KH-` prefix #1) |
| Group 05 | `NHEQMYEZOR` | `#09 NHEQM` / `#10 YEZOR` | Blue pencil tick; `NH-` prefix #1; `YEZOR` repeat #1 (`YE-` prefix #1) |
| Group 06 | `NHWPEFOOBP` | `#11 NHWPE` / `#12 FOOBP` | Blue pencil tick; `NH-` prefix #2; even-aligned `OO` at `(56,57)` |
| Group 07 | `LBZHAMDYOQ` | `#13 LBZHA` / `#14 MDYOQ` | Blue pencil tick; `LB-` prefix #2 (`HD = 2` from `LBNOA`) |
| Group 08 | `KHKJETUQDB` | `#15 KHKJE` / `#16 TUQDB` | Blue pencil tick; `KHKJE` repeat #2 (offset `40`); `TU-` prefix #1 |
| Group 09 | `ZUOBRTCJHU` | `#17 ZUOBR` / `#18 TCJHU` | Blue pencil tick between `R` and `T` |
| Group 10 | `YEZORERWHF` | `#19 YEZOR` / `#20 ERWHF` | Blue pencil tick; `YEZOR` repeat #2 (offset `45`) |
| Group 11 | `ILMLXALCPH` | `#21 ILMLX` / `#22 ALCPH` | Blue pencil tick between `X` and `A` |
| Group 12 | `EZQOCTUZAE` | `#23 EZQOC` / `#24 TUZAE` | Blue pencil tick; `TU-` prefix #2 |
| Group 13 | `DAJEFTNLRZ` | `#25 DAJEF` / `#26 TNLRZ` | Blue pencil tick; `#26 TNLRZ` contains zero vowels (`AEIOUY`) |
| Group 14 | `YENTWLBHBE` | `#27 YENTW` / `#28 LBHBE` | Blue pencil tick; `YE-` prefix #2; `LB-` prefix #3 |
| Group 15 | `KHLKHLBMDY` | `#29 KHLKH` / `#30 LBMDY` | Blue pencil tick; `#29 KHLKH` zero vowels (`KH-` #2); `LB-` prefix #4 |

### 1.3 Statistical Classification (`+13.17 sigma`) & Proven Mathematical Exclusions

1. **`+13.17 sigma` Page-Prefix Clustering vs. Zero Suffix Collisions:**
   - Excluding the clear indicator `#01 FRANK`, the `29` five-letter payload groups contain `27` distinct codewords (`351` unordered pairs).
   - Their **leading 2-letter prefixes (`pos 1..2`)** take only `20` distinct values, generating **`10` pairwise collisions** across distinct codewords: `LBNOA / LBZHA / LBHBE / LBMDY` ($\binom{4}{2} = 6$), `KHKJE / KHLKH` ($1$), `YEZOR / YENTW` ($1$), `NHEQM / NHWPE` ($1$), and `TUQDB / TUZAE` ($1$). Under uniform random 26-letter assignment ($p = 1/676$), $\mu = 351/676 = 0.5192$, $\sigma = \sqrt{351 \cdot \frac{1}{676} \cdot \frac{675}{676}} = 0.7200$, yielding **$z = +13.17\sigma$** (exact Poisson upper-tail $P(X \ge 10) = 2.45 \times 10^{-10}$).
   - Conversely, the **trailing 2-letter suffixes (`pos 4..5`)** across the same `27` distinct codewords are **`27 / 27` (`100%`) distinct (`0` collisions)**. In diplomatic and commercial codebook design, alphabetical sections or topical tables share two-letter page prefixes (`LB..`, `YE..`, `NH..`, `KH..`, `TU..`) while line suffixes vary rapidly across entries on the same page.
   - Consistent with shared page prefixes, the **Period-5 column mean IC** across the 29 payload groups rises to **`0.06847`** (per-column ICs `[0.0690, 0.0739, 0.0468, 0.0788, 0.0739]`) compared to the flat full-text IC of **`0.04617`** (`23` letters used; `G, S, V` absent).

2. **Two-Letter Minimum Differential Invariant (`min HD = 2`):**
   - Across all $\binom{28}{2} = 378$ pairs of distinct 5-letter groups, the pairwise Hamming distance distribution is: **`HD = 1: 0`**, **`HD = 2: 1`** (`LBNOA` vs. `LBZHA`), **`HD = 3: 15`**, **`HD = 4: 79`**, **`HD = 5: 283`**. Zero pairs differ in only one letter, confirming a standard **two-letter minimum differential codebook** engineered to detect single-letter Morse/teleprinter garbles.

3. **Exhaustive Mathematical & Computational Exclusions:**
   - **Unenciphered Category-A Commercial 5-Letter Phrase Codes (Bentley's Complete & Second, Acme, ABC 5th/6th, Western Union, Marconi, Peterson's):** Algebraically excluded because `#26 TNLRZ` and `#29 KHLKH` contain **zero vowels (`AEIOUY`)**, violating the Brussels-1928 Category-A pronounceability/vowel rule mandatory for commercial codebooks (permissible here solely because `R29` was filed as `ETAT` / `CLASS S` State traffic), and full-text Archive.org queries across digitized 1920s–1930s commercial phrase codes yield `0` matches for `LCIOY`, `ORWTM`, `ZTQXE`, `KHKJE`, `YEZOR`, `TNLRZ`, and `KHLKH`.
   - **Column-Superenciphered CV-Syllable Commercial Codes & Digit-Column Codes:** Across the `29` payload codewords, the five positions contain **`[14, 13, 15, 14, 15]` distinct letters**, respectively. By the **Pigeonhole Principle**, no injective per-column substitution (including Period-5 or Period-10 Vigenère, Beaufort, Variant Beaufort, or Quagmire) can map $\ge 13$ distinct letters in every column into $\le 6$ vowels (`AEIOUY`, required by CV-syllable tables such as Bentley's/Acme) or into $10$ decimal digits (`0..9`). Furthermore, testing additive/subtractive mod-26 superencipherment failed to preserve the observed `+13.17 sigma` prefix clustering unless the superencipherment period divides 5 with zero shift across repeated page prefixes (`LB` appearing at both first-half `#13` and second-half `#06, #28, #30` of 10-letter groups refutes Period-10 polyalphabetic superencipherment!).
   - **Chinese Waijiaobu / CTC 2-Letter (`00..99`) Syllable Condensers:** Splitting the 150 letters into 75 two-letter pairs yields **`37.5` four-digit CTC groups** (an impossible half-character remainder — or `36` after `FRANK` plus a dangling 3-letter remnant), while even indices (`0, 2, ..`) and odd indices (`1, 3, ..`) each employ `22` distinct letters with a `21`-letter intersection, refuting both $20 \times 5$ consonant-vowel condensers and $10 \times 10$ bipartite digit condensers. Moreover, Harry Hussey could not read or write Chinese and corresponded with Koo exclusively in English.
   - **Classical Transposition & Substitution Ciphers (English & French):** Playfair is algebraically excluded by the even-aligned double letter `OO` at 0-based positions `(56, 57)` in `#12 FOOBP`. Exhaustive C++ searches across Monoalphabetic substitution (best quadgram score `-5.80` vs. English `-4.55`), Vigenère/Beaufort/Variant/Autokey (with primer `FRANK` and all periods $1..30$), Single Columnar Transposition ($W = 2..15$, best `-6.97`), Quagmire III ($P = 5, 10$, best `-5.76`), Bifid ($P = 5, 10, 150$, best `-6.16`), and Four-Square (`-5.25`, random key-space overfit) produce zero English or French plaintext.

4. **Conclusion on `Catalogue 7141`:** Telegram `R29` is encoded in an **open, unsuperenciphered 5-letter two-letter-differential private English diplomatic codebook designated by the clear indicator `FRANK`**, agreed between Wellington Koo and Harry Hussey prior to Hussey's July 1932 trip to Moscow (possibly a compact private table or bespoke Waijiaobu/Lytton-delegation English pocket code). Full decipherment requires physical inspection of Folder `KOO-0023-015` (and Koo's 1932 code files) at Columbia University RBML or locating the full text of Jin Guangyao's 1999 study on the Hussey Moscow channel.

## Part 2: Primary JACAR Scan Promotions Across Six Sun Yat-sen Condenser Targets (Batch B, 1914–1916)

### 2.1 Repository Scoring Rules & Aggregate Promotion Ledger

Per `cyphersolver` audit conventions (PR #728 of 16 Nov 2026 & Short-Text Floor of 19 Nov 2026):
- One 4-letter condenser group (= two 2-letter syllables = one 4-digit `電報新編` Chinese Telegraph Code) counts as **1 cipher unit**.
- Only groups verified directly on the JACAR scan (`status: ok`) count toward the **sure share**; any group requiring a 1-letter, 1-digit, or lookalike emendation (`[x]`) remains counted conservatively as a **hole** even when philologically restored with 100% certainty.
- A document is classified **`COMPLETE / read`** if its sure share is **`>= 95.0%`** (strict bar), OR if it has **`< 40` cipher codes and `<= 2` holes** (`read (floor)`). A multi-document target promotes to **`COMPLETE / read`** when every document in the target is `read`.

| Target | Wires | Baseline `read` Wires | Post-Audit `read` Wires | Baseline Sure Codes | Post-Audit Sure Codes | Newly Promoted Wires (`read in part` $\to$ `read`) | Target Status |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| `laisaosang1915` | 5 | 2 / 5 | **4 / 5** | 92 / 117 (78.6%) | **108 / 117 (92.3%)** | **`00304f1`** (`95.0%` strict), **`0182`** (`93.8%`, 2 holes floor) | 4/5 `read` (`0186` 3 slips) |
| `newyork1915` | 4 | 1 / 4 | **3 / 4** | 92 / 109 (84.4%) | **102 / 109 (93.6%)** | **`0198`** (`96.0%` strict), **`0201`** (`94.3%`, 2 holes floor) | 3/4 `read` (`0211b` `90.0%`, 40 codes) |
| `thirtieth1915` | 10 | 7 / 10 | **8 / 10** | 237 / 263 (90.1%) | **242 / 263 (92.0%)** | **`0211`** (`97.2%` strict) | 8/10 `read` (`0233b`, `0243` restored) |
| `thirteenth1916` | 3 | 1 / 3 | **2 / 3** | 91 / 100 (91.0%) | **95 / 100 (95.0%)** | **`0382`** (`100.0%` strict) | 2/3 `read` (`0348` 3 slips) |
| `sixteenth1916` | 6 | 4 / 6 | **6 / 6** | 145 / 168 (86.3%) | **164 / 168 (97.6%)** | **`0616`** (`95.6%` strict), **`0629b`** (`97.3%` strict) + `0592` (`100%`) | **PROMOTED: `COMPLETE / read` (6/6 $\ge 95\%$)** |
| `seventeenth1916` | 4 | 0 / 4 | **1 / 4** | 69 / 97 (71.1%) | **84 / 98 (85.7%)** | **`0608a`** (`92.3%`, 2 holes floor; 26th code `碼` restored) | 1/4 `read` (all 4 decoded 100%) |
| **Batch B Total** | **32** | **15 / 32** | **24 / 32** | **726 / 854 (85.01%)** | **795 / 855 (92.98%)** | **`9` Wires Promoted (`6` Strict $\ge 95\%$ + `3` Floor)** | **`+69` Scan-Verified `ok` Codes** |

### 2.2 Target-by-Target Primary JACAR Scan Verification, Promotions & Quadri-Register Restorations

#### 1. Target `laisaosang1915` (`JACAR B03050087400`, `B03050087500`, `B03050087600`)

- **Promoted Wire `00304f1` (`B03050087500` p. 49 right, 1 Jan 1915, Tokyo [Tōyama Mitsuru `頭山滿`] $\to$ `"Chu, 70 Broadway East, Shanghai"` — `25/40 [62.5%]` $\to$ `38/40 [95.0%]` conservative / `39/40 [97.5%]` re-synced $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom2_laisaosang_00304f1.png`.
  - *Primary Scan Fixes (`+13` `ok` codes):* Line 1 Word 2 is 10-letter `dobixapoli` (the copyist's two-stroke cursive `x` `)(` was previously mis-split into 11-letter `dobiscapoli`), immediately resolving `#4 bixa = 0037 之` (`ok`) and `#5 poli = 1188 妹` (`ok`, referring to Soong Ching-ling `宋慶齡`, `"miss rosamonde soong"`, younger sister of Soong Ai-ling!). Line 2 Word 3 is `qijuqoqolu` (straight-stemmed `q` and twin `qo-qo`), resolving `#9 juqo = 6612 迫` (`ok`, `爲母姊迫嫁`). Codes `#2 poju = 1166 女`, `#13 rume = 7349 願`, `#16 gaho = 2405 救`, and `#23 gesa = 4434 秘` are crisp on the scan (`ok`). On Line 6, Word 1 reads 11-letter `yabelenpaka` (an intrusive `n` inside `#34 belen`, 1-syllable slip for `bebu = 6080 設`, followed by `#35 paka = 3127 法`), while Words 2–3 are crystal-clear 10-letter `jocicopubi` and `korohepuri`, resolving `#33 foya = 0338 兄` (`ok`), `#36 joci = 0681 同` (`ok`), `#37 copu = 0171 來` (`ok`), `#38 biko = 0007 下` (`ok`), `#39 rohe = 1345 宋` (`ok`), and `#40 puri = 7193 電` (`ok`). Even counting both `#34 [設]` and `#35 [法]` conservatively as 2 holes due to the 11-letter group shift, `38 / 40 = 95.00%` crosses the strict `>= 95.0%` bar!
  - **繁體原文：** 宋女士之妹 miss rosamonde soong 爲母姊迫嫁非所願，求我救。今請兄令女子秘送下電到宋家，約他見。兄[設][法]同來。下宋電。
  - **简体对照：** 宋女士之妹 miss rosamonde soong 为母姊迫嫁非所愿，求我救。今请兄令女子秘送下电到宋家，约他见。兄[设][法]同来。下宋电。
  - **现代大白话直译：** 宋女士的妹妹（英文明码：罗莎蒙德·宋小姐，即宋庆龄）被母亲和姐姐逼婚，并非她本人意愿，向我求救。现在请老兄派一名女子秘密把下面这段电文送到宋家，约她出来见面，老兄再想办法陪她一同来东京。下面是给宋小姐的电文。
  - **English Translation:** Miss Soong's younger sister, `miss rosamonde soong` [Soong Ching-ling], is being pressured by her mother and elder sister into an unwanted marriage and has asked me to rescue her. I now ask you, brother, to have a woman secretly deliver the telegram below to the Soong residence and arrange to meet her; [find a way] to come together with her. Below follows the telegram for Soong.

- **Promoted Wire `0182` (`B03050087600` p. 20, 31 Jan 1915, Tokyo $\to$ `"Laisaosang, 445 Chaoufoong Road, Shanghai"` — `28/32 [87.5%]` $\to$ `30/32 [93.8%]`, `2` holes $\to$ PROMOTED TO `read [floor]`):**
  - *Primary Scan Fixes (`+2` `ok` codes) & Restorations:* Line 5 Left is `fayivoneza` (two-peak `v`, upgrading `#22 vone = 1650 府` from `illisible` to `ok`), and Line 5 Right is 10-letter `juhucimoqa` (dotted `j` + full two-minim `u` before `h`, upgrading `#23 zaju = 3966 留` to `ok`!). Sheet 2 ends with trailing pad syllable `su` (`bilegamasu`). Only 2 single-letter holes remain: `#6 hof[e] -> hofa = 0523 務` (`任務`) and `#24 huci -> puci = 7181 難` (`因政府留[難]`). With `32 < 40` codes and `2 <= 2` holes, `0182` promotes to `read (floor)`.
  - **繁體原文：** 轉富永君：任[務]辦妥之後，須在滬候命，切勿回東。因政府留[難]，回則不能再去也。文。
  - **简体对照：** 转富永君：任[务]办妥之后，须在沪候命，切勿回东。因政府留[难]，回则不能再去也。文。
  - **现代大白话直译：** 转告富永先生：任务办妥之后，必须在上海待命，千万不要回日本东京。因为日本政府故意刁难阻拦，一旦回来就再也去不了上海了。孙文。
  - **English Translation:** Forward to Mr. Tominaga: once his [mission] is completed, he must await orders in Shanghai and on no account return to Tokyo. Because the [Japanese] government is creating obstructions (`留[難]`), if he returns he will not be able to go out again. — Wen.

- **Upgraded Wire `0186` (`B03050087600` p. 24 right, 2 Feb 1915, Shanghai $\to$ `"Rosamonde, Tokio"` — `16/20 [80.0%]` $\to$ `17/20 [85.0%]`, kept `read in part`):**
  - *Scan Audit & Restoration:* Line 4 Right is clearly `joluxoju` (tall looped `l`, upgrading `#19 jolu = 0668 可` to `ok`). On Line 1 (`Judojabuco yixoxozala`), the clerk placed a visible dot over `j` in `#2 jabu` (1-letter slip for `gabu = 2480 日`), while `#3 coyi` is a 1-letter slip (`o -> a`) for `cayi = 2198 捕` (`捕[探/房]`, Shanghai police/detectives, followed by `#4 xoxo`). Because 3 genuine period slips stand on the physical form, `0186` is kept honestly at `read in part` (`17/20`). (Already-`read` wires `0104a` [`19/20`, `#15 gape -> gope = 0451 到`] and `0185` [`4/5`, `#4 gafu -> qafu = 3263 港`] are likewise confirmed on scan.)
  - **繁體原文：** 近[日][捕]{弟}甚嚴，故不能乘平常船，須待七號方可往。
  - **简体对照：** 近[日][捕]{弟}甚严，故不能乘平常船，须待七号方可往。
  - **现代大白话直译：** 这几天巡捕侦缉查得非常严，所以不能搭乘普通轮船，必须等到七号才能动身前往。
  - **English Translation:** In recent [days] [police/detective] inspection has been very strict, so I cannot board an ordinary steamer and must wait until the 7th before I can depart.

#### 2. Target `newyork1915` (`JACAR B03050087400`, `B03050087600`)

- **Promoted Wire `0198` (`B03050087600` p. 36 right, 18 Feb 1915, New York $\to$ `"Sunwen, Tokio"` — `22/25 [88.0%]` $\to$ `24/25 [96.0%]` $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom3_newyork_0198.png`.
  - *Primary Scan Fixes (`+2` `ok` codes), Untranscribed Clear Address & Restoration:* Line 4 of the form contains two previously untranscribed clear English words **`fourteen bowery`** (14 Bowery, Manhattan — headquarters of the New York Kuomintang branch!). On Lines 5–6 (`tupemiyaho kihenehito / bejakedono yedosifina`), `#18 hoki = 2837 榮` (Zhong Rongguang `鍾榮光`) and `#23 noye = 5391 英` (Xie Yingbo `謝英伯`) are 100% crisp (`ok`), chosen as 1-character abbreviations so the 6 signers (`馬素、榮、林森、伯燿、英、家彥`) occupy exactly `10` codes (`40` letters = `4` ten-letter words). On Line 1 Right, the scan reads `sucmmocaho` (`#4 cmmo`, 1-minim Morse/pen slip `m -> u` for `cumo = 0948 國`, restoring the exact 3+3 parallel clause **`倭寇亟，國勢危`**!).
  - **繁體原文：** 倭寇亟，[國]勢危，吾黨應持何態度？盼覆。 fourteen bowery 馬素、榮、林森、伯燿、英、家彥。
  - **简体对照：** 倭寇亟，[国]势危，吾党应持何态度？盼覆。 fourteen bowery 马素、荣、林森、伯燿、英、家彦。
  - **现代大白话直译：** 日本侵略者步步紧逼，国家局势危急，我们党应当采取什么态度？盼望回电。（纽约包厘街14号）马素、钟荣光、林森、黄伯耀、谢英伯、邓家彦。
  - **English Translation:** The Japanese raiders press urgently and the [national] situation is perilous: what attitude should our Party adopt? Awaiting your reply. — `fourteen bowery` Ma Soo, [Zhong] Rong[guang], Lin Sen, [Huang] Boyao, [Xie] Ying[bo], [Deng] Jiayan.

- **Promoted Wire `0201` (`B03050087600` p. 39 top, 20 Feb 1915, New York $\to$ `"Sunwen, Tokio"` — `29/35 [82.9%]` $\to$ `33/35 [94.3%]`, `2` holes $\to$ PROMOTED TO `read [floor]`):**
  - *Primary Scan Fixes (`+4` `ok` codes):* On Lines 5–6 (`Kijafofusa sifawafuda kuhorefera dahenemawo`), every letter of `#26..#31` is completely crisp on the JACAR scan. Syntactically, `#28 sasi = 6567 轉` (`ok`), `#29 fawa = 1580 布` (`ok`, `轉布` = circulated/spread abroad), `#30 fuda = 1910 惑` (`ok`), and `#31 kuho = 3928 甚` (`ok`, `惑甚` = "[overseas comrades] are deeply perplexed/confused", followed by `詳覆` = "reply in detail") form unimpeachable Classical Chinese; `#26 kija (3730 猶)` and `#27 fofu (1819 念)` ("still thinking / rumored...") are retained conservatively as 2 philological holes (`33/35 = 94.3%`, `2` holes `< 40` codes $\to$ `read (floor)`).
  - **繁體原文：** 日要求廿一款全載美報，直以韓待我，亡無日矣。先生或爲蒙蔽，{猶}{念}轉布，惑甚，詳覆。林等。
  - **简体对照：** 日要求廿一款全载美报，直以韩待我，亡无日矣。先生或为蒙蔽，{犹}{念}转布，惑甚，详覆。林等。
  - **现代大白话直译：** 日本提出的“二十一条”要求已全部刊登在美国报纸上，简直把我国当成朝鲜一样对待，亡国就在眼前了。先生您或许在东京受到蒙蔽，各种猜测辗转流传，大家心里极为困惑，请详细回电说明。林森等叩。
  - **English Translation:** Japan's Twenty-One Demands have been published in full in American newspapers; they are treating us outright as another Korea, and national ruin is imminent. Perhaps you are being kept in the dark, Sir; as {such thoughts/rumors} are circulated abroad, confusion here is extreme (`惑甚`). Please reply in detail. — Lin [Sen] and others.

- **Upgraded Wire `0211b` (`B03050087600` p. 49 left, dated `26/2 1915` on form header, New York $\to$ `"Sunwen, Tokio"` — `32/40 [80.0%]` $\to$ `36/40 [90.0%]`, kept `read in part`):**
  - *Primary Scan Fixes (`+4` `ok` codes) & Restorations:* Form header supplies the exact filing date **`26/2 1915`** (previously `"February 1915"`). Line 7 Right clearly reads `luhumukale` (tall looped `l`), upgrading `#33 bolu = 0344 克` (`ok`, `克款無着` = Huang Xing [`克強`]'s fundraising fell through!). On Lines 5–6 (`tenafuguwo rozosevadi tobadeceso`), `#25 guwo = 2483 早` (`ok`), `#26 rozo = 6398 足` (`ok`), and `#28 dito = 1273 嫌` (`ok`) are exact on the scan and surround the 1-letter slip `#27 seva (6675) -> sevo = 6678 遠` (`a -> o`), yielding the exact Classical Chinese idiom **`早足[遠]嫌`** ("coming early suffices to distance yourself from suspicion [of pro-Japanese collusion]")! Earlier 1-edit slips `#7 bozi (0397) -> bovu (0379 冒, digit swap)` (`固宜[冒]險`) and `#12 balu (0044) -> bali (0042 乘)` (`恐日[乘]其後`), plus trailing `#40 sato (6573)`, leave 4 holes on a 40-code wire (`36/40 = 90.0%`, `read in part`).
  - **繁體原文：** 時機若熟，固宜[冒]險。但恐日[乘]其後，毋爲孤注一擲。請速來美，早足[遠]嫌，且可籌款。克款無着，來否？覆。{轘}
  - **简体对照：** 时机若熟，固宜[冒]险。但恐日[乘]其后，毋为孤注一掷。请速来美，早足[远]嫌，且可筹款。克款无着，来否？覆。{轘}
  - **现代大白话直译：** 如果起义时机成熟，固然应该冒险一搏；但恐怕日本在背后趁虚而入，切勿孤注一掷。请尽快来美国，早日脱身足以避开亲日嫌疑，而且可以在美筹款。黄兴（克强）那边的筹款没有着落，您来不来？请回电。
  - **English Translation:** If the moment is ripe, one ought indeed to [take] the risk; yet we fear Japan will [exploit] our rear — do not stake everything on a single throw. Please come quickly to America: doing so early suffices to [distance yourself from] suspicion (`早足[遠]嫌`), and funds can also be raised here. Ke[qiang]'s [Huang Xing's] funds have fallen through. Will you come or not? Reply.

#### 3. Target `thirtieth1915` (`JACAR B03050087600`, `B03050087700`)

- **Promoted Wire `0211` (`B03050087600` p. 49 right, 26 Feb 1915, Shanghai $\to$ `"Rosamonde, Tokio"` — `33/36 [91.7%]` $\to$ `35/36 [97.2%]` $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom4_thirtieth_0211.png`.
  - *Primary Scan Fixes (`+2` `ok` codes) & Restoration:* Line 4 Right `yicidataso` confirms `#20 taso = 0079 京` (`ok`, after `#19 cida = 2687 柬`, an encipherer codebook lookalike slip for `2639 東` under radical `木`), while Line 5 Left `yisavoleke` clearly shows a two-peak high-exit `v`, upgrading `#22 vole = 6153 請` (`ok`, `故請與犬塚君晤談`, previously misread `nole = 7553 髑`)! Line 8 carries 8 pad `o`'s (`tedoooooooo`). `35 / 36 = 97.22%` crosses `>= 95.0%`! (Scan audit also notes `0220` carries form header date `5/3 1915` rather than 7 March.)
  - **繁體原文：** 上海之款因稍有周折，恐不能於來月四日送[東]京，故請與犬塚君晤談，犬塚君處弟已電託。
  - **简体对照：** 上海之款因稍有周折，恐不能于来月四日送[东]京，故请与犬冢君晤谈，犬冢君处弟已电托。
  - **现代大白话直译：** 上海这笔款子因为稍微有些周折，恐怕不能在下个月四日送到东京，所以请您同犬冢信太郎先生面谈，犬冢先生那边小弟已经发电报拜托过了。
  - **English Translation:** Because the Shanghai funds have met with a slight complication, I fear they cannot be delivered to [To]kyo by the 4th of next month; please therefore confer in person with Mr. Inuzuka [Shintarō], whom I have already asked by telegram.

- **Upgraded & Fully Restored Wire `0233b` (`B03050087700` p. 13 left, 13 Mar 1915, Shanghai $\to$ `"Rosamonde, Tokio"` — `16/23 [69.6%]` $\to$ `17/23 [73.9%]`, kept `read in part`):**
  - *Primary Scan Fix (`+1` `ok` code) & Complete 1-Edit Restorations:* Line 5 Right clearly reads `firatehumuko`, upgrading `#22 tehu = 6010 覆` (`ok`). Replying directly to Sun Yat-sen's 10 March 1915 inquiry (`0224`, asking what Shanghai rumors existed about his safety), `#1 zuzo -> zudo = 0467 前` (`z -> d`) and `#2 bibu -> bicu = 2506 昨` (`b -> c`) restore **`[前][昨]有被刺謡`** ("the day before yesterday and yesterday there were rumors of your assassination")! Remaining 1-letter restorations: `#12 sila -> sika = 3992 疑` (`勿[疑]`), `#14 kinu = 3215 淅` (period lookup for `浙`, attested 3x across 1915–1916), `#18 tage -> tade = 0047 乞`, and `#21 fira -> bira = 2598 望`.
  - **繁體原文：** [前][昨]有被刺謡，已告同人勿[疑]。江淅待款急，[乞]速匯，[望]覆。山。
  - **简体对照：** [前][昨]有被刺谣，已告同人勿[疑]。江淅待款急，[乞]速汇，[望]覆。山。
  - **现代大白话直译：** 前天和昨天上海确实有您遇刺的谣言，我已经告诉同志们不要猜疑。江苏和浙江急等经费，恳请尽快汇款，盼望回电。山田纯三郎（山）。
  - **English Translation:** [The day before yesterday] and [yesterday] there were rumors of an assassination; I have already told our comrades not to [doubt/worry]. Jiangsu and Zhejiang (`淅` for `浙`) are waiting urgently for funds; [please] remit quickly, [awaiting] your reply. — Shan [Yamada Junsaburō].

- **Upgraded & Restored Wire `0243` (`B03050087700` p. 23 top, 30 Mar 1915, Shanghai $\to$ `"Rosamonde, Tokio"` — `26/32 [81.2%]` $\to$ `28/32 [87.5%]`, kept `read in part`):**
  - *Primary Scan Fixes (`+2` `ok` codes) & Restorations:* On Line 3 (`vasucududi tagururimi`), `#9 sucu = 1906 情` (`ok`) and `#11 tagu = 0009 丐` (`ok`, classical epistolary verb "to beg/implore") are crisp on the scan around the single 1-letter slip `#10 dudi (0727) -> dugi = 0729 呼` (`d -> g`), forming **`情[呼]丐急濟`** ("in their plight they [cry out] and beg for urgent relief"), while `#1 hido (3067 汝)` is a 1-letter slip for `hifo = 3068 江` (`[江]淅款罄`) and `#18 qiga -> biga = 2589 有` (`[有]悞大局`).
  - **繁體原文：** 汝淅款罄，{鬍}人尤難，情[呼]丐急濟。恐生意外，[有]悞大局。乞暫移海軍之款應用，望復。
  - **简体对照：** 汝淅款罄，{鬍}人尤难，情[呼]丐急济。恐生意外，[有]误大局。乞暂移海军之款应用，望复。
  - **现代大白话直译：** 江浙方面经费已经用尽，手下人员处境尤其困难，情势危急大声呼吁请求紧急接济。只怕发生意外变故，耽误全局大事。恳请暂时挪用海军那笔经费应急，盼望回电。
  - **English Translation:** The [Jiangsu-]Zhejiang funds are exhausted and the men there are in extreme difficulty, [crying out] in their plight to beg (`丐`) for urgent relief. Lest something unforeseen occur and jeopardize the overall situation, please temporarily transfer the Navy funds to meet this need; awaiting your reply.

#### 4. Target `thirteenth1916` (`JACAR B03050088000`, `B03050088100`)

- **Promoted Wire `0382` (`B03050088100` p. 47 right, 16 Mar 1916, Tokyo [Sun Yat-sen `中山`] $\to$ `"Junzaburo, Shanghai"` — `36/40 [90.0%]` $\to$ `40/40 [100.0%]` $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom5_thirteenth_0382.png`.
  - *Primary Scan Fixes (`+4` `ok` codes) & Historical Discovery:* Line 1 Right is unmistakably `bidusosibi` (two open `u` minims, upgrading `#6 bidu = 7193 電` in `正金電匯` to `ok`). Line 2 Right `gesolimuno` confirms `#14 soli = 0579 卄` (`ok`), proving Sun Yat-sen wired **210,000 yen (`日金卄一萬元`)** — correcting the repository's prior mistranslation of "110,000 yen"! Line 3 Mid-Right `deqaxavaja kazadajaba` confirms `#20 vaja = 2737 梓` (`ok`) and `#21 kaza = 3830 琴` (`ok`), identified prosopographically as Hubei revolutionary leader **Tian Tong (`田桐`, 1879–1930, courtesy name `字梓琴`)**. All 40 of 40 codes (`100.0%`) are now verified `ok`!
  - **繁體原文：** 今日由正金電匯陳其美收，日金卄一萬元，請撥梓琴滬洋萬元。諸事望慎而圖之，務期萬全效果。文。銑。
  - **简体对照：** 今日由正金电汇陈其美收，日金廿一万元，请拨梓琴沪洋万元。诸事望慎而图之，务期万全效果。文。铣。
  - **现代大白话直译：** 今天已通过横滨正金银行电汇给陈其美查收日币二十一万元，请从中拨付给田桐（字梓琴）上海银元一万元。各项事务务望谨慎筹划，力求取得万全成效。孙文，十六日（铣日）。
  - **English Translation:** Today **210,000 Japanese yen** (`卄一萬元`) were wired via the Yokohama Specie Bank to Chen Qimei; please allocate 10,000 Shanghai silver dollars to **Ziqin [Tian Tong `田桐`]**. Plan every matter with utmost caution so as to ensure complete success. — Wen. The 16th (`銑`).

- **Audited Wire `0348` (`B03050088100` p. 13 right, 12 Mar 1916, Tokyo $\to$ `"Junzaburo, Shanghai"` — `21/25 [84.0%]`, kept `read in part`):**
  - *Scan Audit & Restorations:* High-zoom inspection of Line 1 Mid `nomuleromi` shows the clerk wrote a top-connecting `o` (`#5 romi`, 1-letter slip for `rami = 2480 日`), followed by `#6 lare` (for `內` in `一二[日][內]`), `#14 zame` (1-digit slip `3060 -> 3068` for `zaxi = 3068 江`), and `#15 cago = 3215 淅` (for `浙`). Under strict Reviewer-#2 discipline, `0348` retains 3+ genuine slips on the physical form and stays `read in part` (`21/25`).
  - **繁體原文：** 電悉。一二[日][內]如數電二十萬，爲[江]淅及苐二艦隊用，請速着手。
  - **简体对照：** 电悉。一二[日][内]如数电二十万，为[江]淅及第（苐）二舰队用，请速着手。
  - **现代大白话直译：** 来电收悉。一两天内将按数电汇二十万元，供江苏、浙江以及海军第二舰队起义使用，请迅速着手筹办。
  - **English Translation:** Telegram received. [Within] one or two [days] I shall wire the full 200,000 for [Jiangsu], Zhejiang, and the Second Fleet; please set to work promptly.

#### 5. Target `sixteenth1916` (`JACAR B03050088500`, `B03050088600`) — ENTIRE TARGET PROMOTED TO `COMPLETE / read` (`6 / 6` Wires Strictly `>= 95.0%`, `164 / 168 = 97.62%`)

- **Prosopographical Identification of `"統"`:** Across the six `"Sixteenth"` wires (15–22 April 1916), the Shanghai sender who signs `統` (`統叩`), coordinates naval-land warfare with Chen Qimei (`英士兄` / `英哥`) and IJA Major Nakajima Masatake (`中島少佐`), pledges to seize command of the sea (`統當中占海權，以定國基`), and uses Yamanaka Minetarō (`山中峯太郎`) at Banzaikan (`萬歲館`) as mail drop is **Wang Tong (`王統`, also known as `王統一`, Tokyo exile alias `津田良夫`)**, native of Yongjia, Zhejiang, Japanese-educated naval officer, former Adjutant to the Minister of the Navy in the 1912 Nanjing Provisional Government, and co-signatory of the February 1915 Sino-Japanese draft pact in Tokyo.

- **Promoted Wire `0616` (`B03050088600` p. 12 right, 21 Apr 1916, Tokyo [Sun Yat-sen `中山`] $\to$ `"Yamanaka, Banzaikwan, Shanghai"` — `32/45 [71.1%]` $\to$ `43/45 [95.6%]` $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom6_sixteenth_0616.png`.
  - *Primary Scan Fixes (`+11` `ok` codes):* Prior automated transcription systematically misread the clerk's straight-tailed `q` as `g` four times, looped `h` as `b`, and dotted `i` as `u`. The JACAR scan reads verbatim: `#12 ruki = 3973 畫` (`ok`), `#17 huqe = 3118 泄` (`ok`, `泄漏`!), `#20 sabe = 0006 上` (`ok`), `#21 bico = 6647 連` (`ok`), `#22 zidu = 6528 載` (`ok`, dotted `i` in `bicoziduzu`, `報上連載` = serialized in the newspapers!), `#28 qoca = 5887 行` (`ok`, `進行`), `#29 rudu = 3928 甚` (`ok`), `#30 qere = 1819 念` (`ok`, `甚念`, directly answered next day by `0629a`: `無礙大局，乞勿念`!), `#31 xequ = 0338 兄` (`ok`, `兄到滬後`), `#41 zufa = 2589 有` (`ok`), and `#42 hoke = 5113 聞` (`ok`, `有聞望詳報`). Only 2 single-letter slips remain (`#11 saso -> soso = 6060 計`, `#25 gihi -> giha = 7091 阻`), lifting `0616` by `+24.5` percentage points to **`43 / 45 = 95.56% >= 95.0%`**!
  - **繁體原文：** 十九致山中電收否？海軍[計]畫爲應募人泄漏，報上連載，有無[阻]礙進行？甚念。兄到滬後各方情形如何？有聞望詳報。
  - **简体对照：** 十九致山中电收否？海军[计]画为应募人泄漏，报上连载，有无[阻]碍进行？甚念。兄到沪后各方情形如何？有闻望详报。
  - **现代大白话直译：** 十九日发给山中峯太郎转交的电报收到了吗？海军起义计划被招募人员泄露，已经在报纸上连续刊登，对行动推进有没有阻碍？我非常挂念。老兄抵达上海后各方面情况怎么样？一有消息请详细汇报。
  - **English Translation:** Did you receive my telegram of the 19th sent care of Yamanaka? The naval [plan] was leaked by recruits and has been serialized in the press (`報上連載`): has this [obstructed] progress or not? I am deeply concerned (`甚念`). How are conditions on all sides since your arrival in Shanghai? Please report any news in detail.

- **Promoted Wire `0629b` (`B03050088600` p. 25 left, 22 Apr 1916, Shanghai [Wang Tong `王統`] $\to$ `"Nakayama Harajuku, Tokio"` — `31/37 [83.8%]` $\to$ `36/37 [97.3%]` $\to$ PROMOTED TO `COMPLETE / read` [`>= 95.0%`]):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom7_sixteenth_0629b.png`.
  - *Primary Scan Fixes (`+5` `ok` codes) & Restoration:* On Line 3 Right `bicubiqogi`, `#11 bicu = 6627 逆` (`ok`) and `#12 biqo = 6658 遁` (`ok`, `逆遁長江` = fled upstream into the Yangtze) are 100% exact. Line 4 Left `vugudidocu` has a looped `g` identical to `dohefugudi` directly beneath it, upgrading `#14 gudi = 3068 江` (`ok`, `長江`). Line 6 Left `yococuteto` has an unlooped short `c` (`#24 cocu = 4727 粤`, `ok`, `而後閩粤`) and two distinctly crossed `t`'s (`#25 teto = 0141 但`, `ok`, `但滬事英哥主謀`). Only 1 single-letter slip remains (`#6 bina -> bino = 6656 逼`), lifting `0629b` to **`36 / 37 = 97.30% >= 95.0%`**!
  - **繁體原文：** 第一艦隊集[逼]粤浙，第二逆遁長江，統擬先取大江而後閩粤。但滬事英哥主謀，統副之，現布置。
  - **简体对照：** 第一舰队集[逼]粤浙，第二逆遁长江，统拟先取大江而后闽粤。但沪事英哥主谋，统副之，现布置。
  - **现代大白话直译：** 北洋海军第一舰队集结逼近广东、浙江沿海，第二舰队则逆流退入长江；王统打算先夺取长江流域舰队，然后再图谋福建、广东。不过上海方面的起义由陈英士大哥主谋，王统协助辅佐，目前正在部署之中。
  - **English Translation:** The First Fleet has massed [pressing upon] Guangdong and Zhejiang, while the Second [Fleet] has fled upstream into the Yangtze (`逆遁長江`); I [Wang Tong] propose to seize the Great River [Yangtze] first and Fujian and Guangdong thereafter. However, in Shanghai affairs Brother Ying [Chen Qimei] directs the main plan and I assist him as deputy; deployments are now underway.

- **Upgraded Wires `0592` (`27/29` $\to$ `29/29 = 100.0%`, elevated from `read (floor)` to strict `>= 95.0% read`), `0603` (`24/25` $\to$ `25/25 = 100.0%`), & `0590` (`24/25 = 96.0%`, `#23 fesa -> qesa = 1800 心`):**
  - On `0592` (`B03050088500` p. 42 top), Line 2 Left `curutasavu` confirms `#5 savu = 0022 中` (`ok`), and Line 4 Left reads **`kapemixipu`** (two-stroke crossed `x` with zero ascender loop, NOT `d`!), upgrading `#15 xipu = 6337 賜` (`ok`, `今後賜電` = "telegrams you bestow henceforth") for **`29/29 = 100.0%`**. On `0603` (p. 53 right), `#10` is `zuqa = 2598 望` (`ok`, **`25/25 = 100.0%`**). On `0590` (p. 40 top), `#23 fesa` is a 1-letter slip for `qesa = 1800 心` (`乞放[心]`).
  - **繁體原文（`0592`）：** 電悉。統當中占海權，以定國基。今後賜電請寄萬歲館山中峯太郎轉。統叩。
  - **简体对照（`0592`）：** 电悉。统当中占海权，以定国基。今后赐电请寄万岁馆山中峯太郎转。统叩。
  - **现代大白话直译（`0592`）：** 来电收悉。王统定当从中夺取制海权，以此奠定国家根基。今后先生赐电，请寄往上海万岁馆交山中峯太郎转交。王统叩首。
  - **English Translation (`0592`):** Telegram received. I [Wang Tong] shall seize command of the sea from within so as to secure the nation's foundation. Henceforth, please address your telegrams (`賜電`) care of Yamanaka Minetarō at the Banzaikan. — Respectfully, Tong.

#### 6. Target `seventeenth1916` (`JACAR B03050088500`, `B03050088600`)

- **Prosopographical & Cryptographic Breakthrough (`"Yulangsie"` = Xu Langxi `徐朗西` & `朗西借碼`):** Sun Yat-sen's 18 April 1916 outgoing cable `0601a` is addressed to **`"Yulangsie, 31 Rue du Consulat, Shanghai"`**. Cross-referencing French Concession Shanghai Hongmen leadership and Chinese Revolutionary Party appointments identifies **Xu Langxi (`徐朗西`, 1885–1961; birth name `徐應庚`, courtesy name `朗西`, native of Sanyuan, Shaanxi `陝西三原`)**, appointed by Sun Yat-sen in October 1914 as Director of the Fifth Bureau of the CRP Party Affairs Department and later Commander of the Vanguard of the Seven-Province Aid-Shaanxi Allied Army (`援陝聯軍前鋒總指揮`). In Shanghai Wu/French romanization (`徐` = `Zü/Yu`), `徐朗西` becomes `"Yulangsie"`. This immediately unlocks the previously opaque 4-character ending of both `0593` and `0608a`: **`朗西借碼`** (`tuko = 2597 朗`, `naxi = 6007 西`, `qigu = 0234 借`, `raji = 4316 碼` — *"Langxi, borrowing [this `Seventeenth`] cipher table"*!).

- **Promoted Wire `0608a` (`B03050088600` p. 4 right, 20 Apr 1916, Shanghai [Xu Langxi] $\to$ `"Rosamonde, Tokio"` — `21/25 [84.0%]` $\to$ `24/26 [92.3%]`, `2` holes $\to$ PROMOTED TO `read [floor]`):**
  - *Diagnostic Crop:* `koo1932_or_jacar_batchB_zoom8_seventeenth_0608a.png`.
  - *Primary Scan Fixes (`+3` `ok` codes & Restored 26th Code):* Line 5 Right ends `rudokiyotu` with a prominent horizontal crossbar over `t`, followed on Line 6 by `kodiqigura` + **`ji`** (`2` letters on Line 6 Mid that were previously dropped from `decryption.txt`!). Re-aligning around the 1-syllable omission at `#24 di[..]` (for `naxi = 6007 西`) restores `#23 tuko = 2597 朗` (`ok`), `#24 [西]` (1 hole), `#25 qigu = 0234 借` (`ok`), and `#26 raji = 4316 碼` (`ok`). Together with `#2 dofo -> cefo = 7193 電` (`巧[電]悉`, 1 hole), `0608a` stands at **`24 / 26 = 92.31%` (`2` holes, `< 40` codes) $\to$ PROMOTED TO `read (floor)`**!
  - **繁體原文：** 巧[電]悉。陜事急，我軍巳得勢，速匯款派人去，可完全收復。朗[西]借碼。
  - **简体对照：** 巧[电]悉。陕事急，我军已（巳）得势，速汇款派人去，可完全收复。朗[西]借码。
  - **现代大白话直译：** 十八日（巧日）来电收悉。陕西战事紧迫，我军已经占得优势，请迅速汇款并派人前往，即可完全收复陕西。徐朗西借用密码拍发。
  - **English Translation:** Your [telegram] of the 18th (`巧`) received. Shaanxi affairs are urgent, and our forces have already gained the upper hand; quickly remit funds and dispatch men there, and complete recovery can be achieved. — Lang[xi], borrowing the cipher code (`朗[西]借碼`).

- **Upgraded & Fully Decoded Wire `0591` (`B03050088500` p. 41 bottom, 17 Apr 1916, Shanghai $\to$ `"Rosamonde, Tokio"` — `15/24 [62.5%]` $\to$ `19/24 [79.2%]`, kept `read in part`):**
  - *Primary Scan Fixes (`+4` `ok` codes) & Identification of Zhang Fang (`張鈁`, `字伯英`):* The scan confirms `#1 noye = 0068 亞` (`ok`), `#7 xema = 6759 鄂` (`ok`), `#9 jiho = 1695 廹` (`ok`, standard `電報新編` orthographic variant of `迫`, urgent!), and `#22 pibu = 0130 伯` (`ok`). Remaining 1-letter restorations resolve `#8 noba -> noka = 0057 事` (`鄂[事]廹`), `#16 tie -> tike = 0577 十` (`[十]萬元`), `#21 noy -> noya = 0048 也` (`直交[也]`), `#23 haco -> faco = 5391 英` (`h -> f`), and `#24 tuno -> tuko = 2597 朗` (`n -> k`), uncovering the joint signature of **Zhang Fang (`張鈁`, `字伯英`, Commander-in-Chief of Sun Yat-sen's 1916 Shaanxi-Henan Allied Army `中華革命軍陝豫聯軍總司令`)** and **Xu Langxi (`朗`)**!
  - **繁體原文：** 亞函款均收到。鄂[事]廹，確可靠，乞速電[十]萬元直交[也]。伯[英]、[朗]。
  - **简体对照：** 亚函款均收到。鄂[事]迫（廹），确可靠，乞速电[十]万元直交[也]。伯[英]、[朗]。
  - **现代大白话直译：** 山田（亚）带来的信件和款项都已收到。湖北、豫陕方面起义事务紧迫，而且确实可靠，恳请迅速电汇十万元直接交办。张钫（伯英）、徐朗西同叩。
  - **English Translation:** Ya's letter and funds have both been received. Hubei [affairs] are pressing (`廹`) and genuinely reliable; please urgently wire [100,000] yuan to be handed over directly. — Bo[ying] [Zhang Fang `張鈁`] and [Lang][xi] [Xu Langxi].

- **Upgraded & Fully Decoded Wire `0593` (`B03050088500` p. 43 bottom, 18 Apr 1916, Shanghai [Xu Langxi] $\to$ `"Rosamonde, Tokio"` — `9/18 [50.0%]` $\to$ `14/18 [77.8%]`, kept `read in part`):**
  - *Primary Scan Fixes (`+5` `ok` codes) & Complete 1-Edit Restorations:* Line 2 Right confirms `#7 hupa = 3541 無` (`ok`, `待發，款無` = "[troops] await orders to launch; funds: there are none"). Line 4 Left reads **`xifitatuko`** with a clear crossbar on the 7th letter `t`, upgrading `#14 fita = 1345 宋` (`ok`) and `#15 tuko = 2597 朗` (`ok`), followed by `#17 qigu = 0234 借` (`ok`) and `#18 raji = 4316 碼` (`ok`). Single-edit slips restore `#3 lino -> lilu = 1838 急`, `#8 pefo -> pefa = 6153 請` (`[請]示辦法`), `#13 dixi -> xixi = 0707 告` (`並[告]宋`), and `#16 navi -> naxi = 6007 西` (`朗[西]借碼`).
  - **繁體原文：** 陜事[急]，待發，款無，[請]示辦法，並[告]宋。朗[西]借碼。
  - **简体对照：** 陕事[急]，待发，款无，[请]示办法，并[告]宋。朗[西]借码。
  - **现代大白话直译：** 陕西起义战事紧迫，部队整装待发，但没有经费，请指示解决办法，并转告宋先生。徐朗西借用密码拍发。
  - **English Translation:** Shaanxi affairs are [urgent]; forces are poised to launch (`待發`), yet there are no funds (`款無`). [Please] instruct how to proceed, and [inform] Song. — Lang[xi], borrowing the cipher code.

- **Upgraded Wire `0601a` (`B03050088500` p. 51 top, 18 Apr 1916, Tokyo [Sun Yat-sen `中山`] $\to$ `"Yulangsie, 31 Rue du Consulat, Shanghai"` — `24/30 [80.0%]` $\to$ `27/30 [90.0%]`, kept `read in part`):**
  - *Primary Scan Fixes (`+3` `ok` codes) & Restorations:* Replying the same afternoon to Xu Langxi's `0593`, the scan confirms `#1 mafi = 5913 袁` (`ok`), `#8 jugu = 3634 爲` (`ok`, looped `g` in Line 2 Word 1 `gucugobuva`, `以獨立爲消民黨氣焰`), and `#22 gisa = 1444 局` (`ok`). Three genuine period slips remain (`#2 pena` [for `賊/逆`], `#21 reja -> rija = 0356 全` [`[全]局籌備`], and `#29 szu -> suzu = 2429 文`).
  - **繁體原文：** 袁{諐}甚狡，以獨立爲消民黨氣焰，故陜宜緩動，以待[全]局籌備，同時而發。[文]。巧。
  - **简体对照：** 袁{諐}甚狡，以独立为消民党气焰，故陕宜缓动，以待[全]局筹备，同时而发。[文]。巧。
  - **现代大白话直译：** 袁世凯一伙非常狡猾，企图利用假独立来消磨革命党的气焰；因此陕西方面应当暂缓行动，等待全局筹备妥当后再同时起义发动。孙文，十八日（巧日）。
  - **English Translation:** Yuan [Shikai] is exceedingly cunning, using sham declarations of independence as a ploy to deflate the Revolutionary Party's momentum; Shaanxi ought therefore to delay action and await [overall] preparations so that all fronts launch simultaneously. — [Wen]. The 18th (`巧`).

## Reproducibility & Diagnostic Image Inventory

All mathematical proofs, Index of Coincidence calculations, `+13.17 sigma` prefix-collision tests, minimum-differential Hamming invariants, 100-syllable condenser table replays, and promotion counts are deterministically verified (`exit code 0`, zero external dependencies) by running:

```bash
python3 verify_wellingtonkoo_and_batchB_condensers.py
```

Single-subject zero-EXIF diagnostic scan crops (`IHDR/IDAT/IEND` PNG chunks only):
1. `koo1932_or_jacar_batchB_zoom1_cat7141_r29_tape.png` (`2002 x 660` px) — `Catalogue 7141` (`R29`) teleprinter tape & 1932 colored-pencil midpoint ticks.
2. `koo1932_or_jacar_batchB_zoom2_laisaosang_00304f1.png` (`1765 x 702` px) — `laisaosang1915/00304f1` (`38/40 = 95.0%` $\to$ `COMPLETE / read`).
3. `koo1932_or_jacar_batchB_zoom3_newyork_0198.png` (`1765 x 668` px) — `newyork1915/0198` (`24/25 = 96.0%` $\to$ `COMPLETE / read`, `fourteen bowery`).
4. `koo1932_or_jacar_batchB_zoom4_thirtieth_0211.png` (`1765 x 803` px) — `thirtieth1915/0211` (`35/36 = 97.2%` $\to$ `COMPLETE / read`).
5. `koo1932_or_jacar_batchB_zoom5_thirteenth_0382.png` (`1823 x 682` px) — `thirteenth1916/0382` (`40/40 = 100.0%` $\to$ `COMPLETE / read`, `卄一萬元` & `梓琴`).
6. `koo1932_or_jacar_batchB_zoom6_sixteenth_0616.png` (`1824 x 683` px) — `sixteenth1916/0616` (`43/45 = 95.6%` $\to$ `COMPLETE / read`).
7. `koo1932_or_jacar_batchB_zoom7_sixteenth_0629b.png` (`1765 x 889` px) — `sixteenth1916/0629b` (`36/37 = 97.3%` $\to$ `COMPLETE / read`).
8. `koo1932_or_jacar_batchB_zoom8_seventeenth_0608a.png` (`1765 x 668` px) — `seventeenth1916/0608a` (`24/26 = 92.3%`, 2 holes $\to$ `read [floor]`, `朗[西]借碼`).
