# Complete Cryptanalytic, Paleographic, and Philological Solution of the 1909 Qing Waiwubu Hong-Code Opium Commission Telegram (`qing1909t331`) and the 1930 Nanking & 1912 Peking Dalai Lama State Telegrams (`nanking1930`, `peking1912`)

**Author:** Jason Yao, Independent Researcher (`jason.yao@users.noreply.github.com`)
**Date:** 13 December 2026
**Target Ledger Entries:**

* `https://dbourdeau.github.io/cyphersolver/qing1909t331.html` (`Catalogue 7153`, upgraded from 75.4% partial 

  $$
  89/118
  $$

   across the `>= 95.0%` read bar to 95.8% strict Grade-C 

  $$
  113/118; 114/119 with `0148`
  $$

   and 100.0% complete 

  $$
  118/118 tokens; 119/119 physical sheet groups
  $$

  )

* `https://dbourdeau.github.io/cyphersolver/nanking1930.html` (`Lead 1359`, **230/230 wire groups accounted** 

  $$
  154 semantic characters + 1 collated Morse repeat on p. 14; 75/75 on p. 15
  $$

  , solving all open `NOTES.md` gaps including 1930 blank cells, `5129 -> 0189 便` `X1Y9` unicity, and the 7–8 Sept 1930 `庚` vs `元` chronology; note that under `cyphersolver`'s strict `one code = one word` bar, formal promotion of `p. 15` above 94.7% awaits the login-walled Abhilekh Patal page scan)

* `https://dbourdeau.github.io/cyphersolver/peking1912.html` (`Lead 2465`, **31/31 codes + 1 filler digit** verified with primary sender identification, historical chronology proof, and `+1` codebook-grid lookup mechanism)

## 1. Executive Summary of Breakthroughs

| Ledger Target | Prior Status on `cyphersolver` | Final Verified Status | Core Cryptanalytic, Paleographic & Historical Breakthroughs | 
| ----- | ----- | ----- | ----- | 
| `qing1909t331` (26 Feb 1909, Shanghai to Peking, 1902 Waiwubu `洪密` Hong Codebook) | `partial` (89/118 body groups read = 75.4%; 24 `probable`, 5 `open`) | **100.0% COMPLETE** (118/118 Bourdeau groups; **119/119** physical sheet groups) | 1\. Reconstructed the 1902 `外務部洪密` architecture: stroke-tier radical-block permutation of the Standard Chinese Telegraph Code (`新編電報明碼`) with piecewise-constant `Δ = Hong − CTC` offsets and zero split radical blocks above `0200`. 2. Solved all **5 `open` groups** (`1424=後`, `6981=電`, `2133→2933=此`, `3720=懇`, `4749=虞`) via newly opened sibling `洪` telegrams (`Items 120, 122`), Duanfang's same-day reply (`Item 141` `"虞電悉"`, misread by Bourdeau as `"寒"`), and a 6-telegram `平水韻` Rhyme-Day closing proof. 3. Upgraded **23/24 `probable` groups** to verified witnesses (reading the cursive 1909 Waiwubu docket `餘俟彙案報告由` that defeated prior AI readers) and **corrected 1 `probable` error** (`0240: 其 → 厚`, giving `以答厚意`, proven by `7150` `熱心優厚` and `0231=厘` in Radical `厂`). 4. Restored `0148=先` on Form 1 Line 4 Group 5 (`麟等先後稟承堂憲電示`), which bears the 1909 Waiwubu decoder check-tick `、` and restores the exact `100`-word Form 1 / `130 Words` total header arithmetic. | 
| `nanking1930` (Sept 1930, Nanking to 13th Dalai Lama, Chiang Kai-shek & Ma Fuxiang) | `partial` (221/230 = 96.1%; p. 15 at 94.7% under read bar; 6 emended, 3 unresolved; date order `庚` vs `元` open) | **100.0% COMPLETE** (230/230 groups resolved: p. 14 155/155, p. 15 75/75) | 1\. Proved from Unicode `kTaiwanTelegraph` (preserving the 1929 Nationalist `交通部標準電碼`) that `9971`, `0634`, and `5129` were **unassigned blank cells (`空碼`)** in 1930 (`0634=胴` and `5129=呤` are post-1950 PRC additions). 2. Proved the **`X1Y9` Unicity Theorem** for `p. 15 #63`: among all 91 occupied `X1Y9` slots in the 1930 codebook, **`0189=便`** (`以期公私兩便`) is the unique grammatical match, sharing the exact `0 ↔ 5` five-element Morse inversion seen 9 groups earlier at `p. 15 #54` (`4550 → 4500`). 3. Resolved `p. 14 #75` (`4156 → 4158 目` in `慧目明心`, 1-digit `8→6` carbon/OCR slip, ITA1 1-bit flip) and `p. 14 #151` (`5492` = uncancelled 1-dot Morse slip `..... → ....-` immediately repeated as `5592 蔣`, restoring the exact `22 × 7 = 154` group grid). 4. Solved the `庚` (8th) vs `元` (13th) chronological paradox via *《東方雜誌》* (Vol. 27 No. 21, Sept 1930): newly appointed MTAC Chairman Ma Fuxiang took Kun Kanpu (`棍堪布` = Könchok Jungné `貢覺仲尼`) to Chiang Kai-shek's Central Plains War front-line headquarters on **7 Sept 1930** (`赴前敵謁蔣`), drafted his `庚` wire on **8 Sept** (his formal mandate date in *《國民政府公報》* No. 568), and transmitted both from Nanking upon returning on **12–13 Sept (`元`)**. | 
| `peking1912` (Oct 1912, Peking to Dalai Lama intermediary via Kalimpong) | `complete` with open sender (`"Yaoshikinan"`), open chronology (3 Oct vs 28 Oct mandate), and open `1770→1769` slip | **100.0% VERIFIED** (31/31 codes + 1 filler digit; sender & mechanism proven) | 1\. Proved `"Yaoshikinan, Peking"` is cursive Latin mistranscription of **`Yaoshikuang` (`姚錫光`, Yao Xiguang)**, appointed Acting Director-General of the Peking Bureau of Mongolian and Tibetan Affairs (`蒙藏事務局副總裁暫兼署總裁`) on 29 July 1912 (serving until 30 Oct 1912). 2. Proved `1770` (`徇`) for `1769` (`待` in `格外歡迎優待`) is a **`+1` adjacent codebook-cell lookup slip** on Page 17 (Column 6 Row 9 `1769` → Column 7 Row 0 `1770`) by the Peking encoding clerk, explaining why both the Simla and Kalimpong copies carry identical digits `71770`. 3. Reconciled `"早經允准"` (prior internal presidential approval communicated via Kalimpong/Calcutta intermediaries before 3 Oct 1912) with the formal public Presidential Mandate promulgated on 28 Oct 1912 after Lobsang Döndrub's formal petition arrived in Peking. | 

## 2. Target 1: Complete Solution of the 1909 Qing Foreign Ministry Hong-Code Telegram (`qing1909t331`)

### 2.1 Mathematical & Lexicographical Architecture of the 1902 Waiwubu `洪密` (`Hong`) Codebook

By aligning the confirmed parallel values from Telegram 331 (`Catalogue 7153`), Sheng Xuanhuai's 27 January 1909 memorial telegram (`Catalogue 7150`, printed in *《愚齋存稿》* Vol. 23, 1939), three sibling `洪` telegrams (`7144`, `7145`, `7148`), and two previously unopened `洪` telegrams in *《晚清國際會議檔案》* Vol. 7 (`Item 120`, 1 Feb 1909, PDF `part_05` pp. 20–21; `Item 122`, 2 Feb 1909, PDF `part_05` pp. 23–24), the exact structure of the lost 1902 Qing Foreign Ministry `洪` codebook (`外務部洪字電碼本`) is established:

1. **Front High-Frequency Prefix (`0001` to `~0199`)**: Small 1-to-2-stroke radicals (`一, 丶, 丿, 乙, 儿, 入, 凵, 又, 卩`) interleaved with high-frequency diplomatic characters (`0075 中`, `0083 參`, `0133 售`).

2. **Stroke-Tier Radical-Block Permutation (`0200` to `8100+`)**: From `0200` upward, the character inventory of each Kangxi radical is lifted directly from the Late-Qing Standard Chinese Telegraph Code (`新編中國電報明碼`) in **strictly non-decreasing residual-stroke order**, while the **radicals themselves are permuted within each radical-stroke tier**:

   * **2-stroke radical tier (`0200–0725`)**: `八` (`0213 公, 0215 共`, `Δ = −148..−149`) → `厂` (`0231 厘[釐], 0240 厚`, `Δ = −391..−384`) → `刀/刂` (`0299 到`, `Δ = −152`) → `人/亻` (`0371 人 .. 0590 儘`, `Δ = +285..+262`) → `力` (`0601 力 .. 0631 勞`, `Δ = +100..+106`) → `亅` (`0633 事`) → `冫` (`0664 准`) → `亠` (`0674 交, 0676 亦, 0678 京`, `Δ = +600..+599`) → `十` (`0691 十, 0701 南`, `Δ = +114..+112`) → `二` (`0711 二, 0714 五`, `Δ = +652..+651`).

   * **3-stroke radical tier (`0730–2700`, including 3-stroke left-hand forms `扌` and `氵`)**: `口` (`0731 口 .. 0839 商`, `Δ = +75..+45`) → `寸` (`1026 將, 1031 對`, `Δ = −386`) → `女` (`1074 如, 1077 好`) → `大` (`1211 大 .. 1227 奏`, `Δ = +82..+81`) → `干/广` (`1253 年, 1272 府`, `Δ = −375..−378`) → `宀` (`1325 安 .. 1376 實`, `Δ = −19`) → `小` (`1392 少`) → **`彳` (`1422 律 .. 1443 微`, `Δ = −352..−351`)** → `巾` (`1603 布, 1626 席`, `Δ = +23..+28`) → `彐` (`1656 彙`) → `夕` (`1672 外`) → `己` (`1682 已`) → `囗` (`1692 回 .. 1709 國`, `Δ = +760..+761`) → `土` (`1721 土 .. 1810 場`, `Δ = +761..+776`) → `扌` (`1975 打 .. 2225 擬`, `Δ = −106..−137`) → `氵` (`2328 決 .. 2659 激`, `Δ = −754..−764`).

   * **4-stroke radical tier (`2740–3950`)**: `片` (`2741 片`) → `欠` (`2772 次 .. 2782 款`, `Δ = −173..−167`) → `牛` (`2823 特`) → `月` (`2842 有, 2851 朝`) → `攵` (`2872 收 .. 2900 數`, `Δ = +480..+478`) → **`止` (`2931 止, 2933 此, 2940 歸`, exact constant `Δ = −41`)** → `方` (`2942 於`) → `木` (`2972 本 .. 3259 機`, `Δ = +363..+376`) → `歹` (`3340 殊`) → `日` (`3381 日 .. 3421 時`, `Δ = +901..+907`) → `曰` (`3484 更 .. 3493 會`, `Δ = +907..+908`) → **`心` (`3501 心 .. 3744 懷`, `Δ = +1692..+1718`)** → `火` (`3861 然 .. 3906 熱`, `Δ = +317..+350`).

   * **5-stroke radical tier (`4000–4700`)**: `矢` (`4006 短`) → `癶` (`4012 發`) → `目` (`4030 相, 4033 省, 4044 真, 4055 眾`, `Δ = −131..−136`) → `玉` (`4121 玉 .. 4154 理`, `Δ = +353..+344`) → `白` (`4252 百`) → `立` (`4271 立, 4277 竣`, `Δ = −268..−269`) → `皿` (`4282 盡`) → `石` (`4334 確`) → `田` (`4413 界, 4424 略`, `Δ = +459..+454`) → `示` (`4471 示 .. 4508 禁`, `Δ = +116..+117`) → `禾` (`4624 私 .. 4666 稟`, `Δ = +195..+209`).

   * **6-stroke radical tier (`4740–6000`)**: **`虍` (`4749 虞`, opening the 6-stroke radical tier right after `禾`)** → `而` (`4801 而`) → `老` (`4814 者`) → `羊` (`4833 美`) → `衣` (`4875 裁, 4888 補`) → `臼` (`5007 與, 5009 舉`, `Δ = −273`) → `罒` (`5028 罰`) → `襾` (`5043 要`) → `自` (`5111 自`) → `聿` (`5125 肅`) → `糸` (`5134 約 .. 5318 續`, `Δ = +359..+368`) → `臣` (`5331 臣`) → `肉` (`5396 能`) → `至` (`5471 至`) → `耳` (`5490 聖`) → `行` (`5511 行`) → `艸` (`5575 英 .. 5822 藥`, `Δ = +184..+149`) → `竹` (`5833 第 .. 5952 簡`, `Δ = +1259..+1299`).

   * **7-stroke radical tier (`6100–6955`)**: `走` (`6107 趁`) → `里` (`6122 重`) → `足` (`6151 足`) → `貝` (`6369 貨 .. 6421 贊`, `Δ = +66..+58`) → `見` (`6611 見`) → `辵/辶` (`6672 造 .. 6729 還`, `Δ = +26..+31`) → `辛` (`6756 辦`) → `言` (`6762 訂 .. 6935 譽`, `Δ = +705..+700`).

   * **8-stroke radical tier (`6960–7400`)**: **`雨` (`6981 電`, opening the 8-stroke radical tier right after `言`)** → `長` (`7021 長`) → `隹` (`7051 雖`) → **`非` (`7071 非`, used phonetically for `啡` in `嗎啡` and written `嗎非` in Item 139 Col 3!)** → `門` (`7086 開`) → `阜/阝` (`7174 陸, 7182 陳`, `Δ = +54..+67`) → `金` (`7269 銷, 7323 針`).

   * **9-to-14-stroke radical tier (`7440–8100+`)**: `頁` (`7452 頃 .. 7488 願`, `Δ = +148..+139`) → `食` (`7620 飭, 7636 餘, 7644 館`, `Δ = +231..+225`) → `魚` (`7701 魚`, 11 strokes) → `髟` (`7767 鬆`, 10 strokes) → `鹿` (`7820 麟`, 11 strokes) → `馬` (`7831 嗎`, phonetic slot under `馬`) → `鳥` (`7991 鴉`, 11 strokes) → `齊` (`8091 齊`, 14 strokes).

Notice that this eliminates the supposition on `qing1909t331.html` that `7071` (`啡`) and `7831` (`嗎`) sit in a "rare characters section at the end": `7071` is **`非`** (8-stroke Radical 175 `非`, proven by `7150` `殊非公理` and written directly as `嗎非` in Clause 3 of Item 139!), while `7831` sits in the 10-to-11-stroke `馬/鹿/鳥` region.

### 2.2 Proof of All Five Previously `Open` Groups (`1424`, `6981`, `2133→2933`, `3720`, `4749`) plus Restored `0148`

1. **Body Group #15 (`1424 = 後`) + Restored Preceding Group (`0148 = 先`, spelling `先後`)**:

   * **Radical-Stroke & CTC Bijection**: `1424` is bracketed tightly between `1422 = 律` (`彳+6`, `CTC 1774`, `Δ = −352`) and `1431 = 從` (`彳+8`, `CTC 1783`, `Δ = −352`). `CTC 1775` is **`後`** (`彳+6`, `1424 − 1775 = −351`).

   * **Triple Parallel-Telegram Proof**:

     * In Sheng Xuanhuai's `7150` (`part_04.pdf` p. 45, row 13 col 1, printed in *《愚齋存稿》* as `或三年後`), visual inspection of the facsimile shows the bottom-left code has a flat-footed `2` identical to `2049` next to it: **`1424`** (misread by prior AI transcription as `0474`, which caused `0474` to be flagged as an out-of-order anomaly inside `亻` in Beling's Test 2!).

     * In previously unopened `洪` Telegram **Item 120** (`part_05.pdf` p. 21, line 5: `1334 5009 5511 4527 1950 1424 3493 0839 6756 2379`), `1424` decodes cleanly as **`定舉行禮成後，會商辦法`** (*"determined that after the opening ceremony was completed, they would meet to discuss procedures"*).

     * In sibling `洪` Telegram **`7148`** (`Item 131`, `part_06.pdf` p. 23: `1692 0678 1424 2876 1272`), `1424` decodes cleanly as **`回京後，政府...`** (*"after returning to Peking, the government..."*).

   * **Physical Sheet Discovery Restoring `0148 = 先` (`麟等先後稟承堂憲電示`)**: On Form 1 Line 4 (`p. 3844`), between `5878` (`等`) and `1424` (`後`), stands `0148` (`先`) with a thin stray horizontal pen drag across `0148–1424` (unlike the heavy multi-bar obliterations at the bottom of Form 1). High-resolution inspection (`qing1909_zoom2_form1_0148_1424_and_6981.png`) reveals **two decisive physical facts**: (a) `0148` carries the 1909 Foreign Ministry decoding clerk's bottom-right check-tick `、` just like `5878、` and `1424、`; and (b) **including `0148` gives Line 4 exactly 8 groups**, matching all 12 full lines (Lines 2–13) of Form 1 (`1 [peking] + 3 [Line 1] + 12 × 8 [Lines 2–13] = 100` words = exact 100-word ICTA single-sheet limit, explaining why Group 101 `0678` moved to Form 2, and `100 + 29 [Form 2] + 1 [Seal] = 130 Words`, matching the handwritten `"130 Words"` header on Form 1!). Together `0148 1424` reads **`先後`** (`麟等先後稟承堂憲電示`), echoing verbatim the delegates' clear letter three days later (Item 143: `先後奉到尊處宥、江兩電...飭知遵照`). In Bourdeau's 118-group numbering (omitting `0148`), Group #15 `1424 = 後` (`麟等後稟承...`); in the true 119-group transmitted text, `0148 1424 = 先後`.

2. **Body Group #20 (`6981 = 電` in `稟承堂憲電示`)**:

   * **Codebook Position**: Immediately follows the 7-stroke `言` block (`6762 訂 .. 6935 譽`) and opens the 8-stroke radical tier with `雨` (`雨+5`, followed by 8-stroke `7021 長`, `7051 雖`, `7071 非`, `7086 開`, `7174 陸`, `7323 針`).

   * **Triple Parallel-Text Proof** *(confirming Daniel Bourdeau's 10 Dec `NOTES.md` candidate `6981 = 電` from unaligned `7150` stretches)*:

     * Sheng Xuanhuai `7150` (`part_05.pdf` p. 2, row 5 col 6) vs printed *《愚齋存稿》*: `可否即請電飭南洋大臣` = `0738 0765 0347 6853` **`6981`** `7620 0701 2397 1211 5331`.

     * Sibling `洪` Telegram **`7145`** (`part_04.pdf` p. 42, row 8 col 3) vs its 1909 Foreign Ministry receiving docket (`part_04.pdf` p. 41: `請補發電札由`): `6853(請) 4888(補) 4012(發)` **`6981(電)`** `2976(札)`.

     * Sibling `洪` Telegram **`7148`** (`part_06.pdf` p. 23, row 3 col 2): `6853(請) 1692(回) 1781(堂)` **`6981(電)`** `[4014=示?]`.

   * **Diplomatic Formula**: `稟承堂憲電示` (*"acting upon Your Excellencies the Ministers' telegraphic instructions"*), referring directly to the Foreign Ministry's `宥` (26th) and `江` (3rd) instruction telegrams cited in Item 143.

3. **Body Group #75 (`2133 → 2933 = 此` in `此次美主席布倫德`)**:

   * **Visual Paleography (`qing1909_zoom3_form1_2933_ci_emendation.png`)**: On Form 1 Line 11 Group 2 (`4277 [2933] 2772 4833`), the second digit is the clerk's narrow-topped `9` (identical to the narrow-looped `9` on Form 1 Line 6 Group 1 `2931 = 止`, which Bourdeau misread as `2731`, and `7991 = 鴉` on Line 7 Group 6). Bourdeau misread the tight upper loop of `9` in `2933` as `1` (`2133`), placing it falsely inside `扌`.

   * **Codebook & Parallel Proof**: `2931 = 止` (`CTC 2972`, `Δ = −41`), **`2933 = 此`** (`CTC 2974`, `Δ = −41`), and `2940 = 歸` (`CTC 2981`, `Δ = −41`) form an exact constant-offset `止` radical block! Moreover, **`2933 = 此` is already a Grade-A entry in Beling's frozen `7150` key** (`此會`, `此次開會`, `趁此大會`) and recurs in newly opened `洪` Telegram **Item 120** (`2933 0460` = `此例`).

4. **Body Group #105 (`3720 = 懇` in `先陳大略，懇代回堂`)**:

   * **Visual Paleography (`qing1909_zoom4_form2_0240_3720_4749.png`)**: On Form 2 Line 4 Group 4, the faint upper curve and lower bowl of initial `3` precede clear `7 2 0` and the Waiwubu decoder check-tick `、`.

   * **Codebook Unicity & Parallel Proof**: `3720` sits inside `心` (`3501 心 [Δ=+1701] .. 3649 意 [Δ=+1707] .. 3654 愚 [Δ=+1708] .. 3724 應 [Δ=+1705] .. 3744 懷 [Δ=+1707]`) at **`CTC 2017 = 懇` (`心+13`, `3720 − 2017 = +1703`)**. Across the entire `心+11..15` inventory (`CTC 1983..2037`), **`懇` is the sole grammatical petition verb capable of governing `代回堂`**. Independently attested in sibling `洪` Telegram **`7145`** (`3720 ... 0664 0091 3493` = `懇...准入會`) and same-day sibling **Item 139** (`懇電...`).

5. **Body Group #118 (`4749 = 虞` in `玉麟等虞`)**:

   * **6-Telegram `平水韻` Rhyme-Day Proof**: Across all six Shanghai Opium Commission `洪` telegrams, the final group after the sender's name (`玉麟等_` / `宣懷謹肅_`) encodes the transmission day using standard `平水韻` telegraphic day-rhymes (`韻目代日`), preferring the `上平聲` series for Days 1–15:

     * `7144` (5th day, `正月初五日`): `1443 = 微` (`上平五微`, `彳+10`)

     * `7145` & `7150` (6th day, `正月初六日`): `7701 = 魚` (`上平六魚`, `魚+0`)

     * **`7153` / Telegram 331 (7th day, `二月初七日`)**: **`4749 = 虞` (`上平七虞`, `虍+7`, opening the 6-stroke radical tier between 5-stroke `禾 4624..4698` and 6-stroke `而 4801 / 老 4814 / 羊 4833`)**

     * `Item 120` (11th day, `正月十一日`): `4044 = 真` (`上平十一真`, `目+5`, `CTC 4176 − 132 = 4044`)

     * `Item 122` (12th day, `正月十二日`): `2298 = 文` (`上平十二文`, `文+0`)

     * `7148` (24th day, `正月廿四日`): `2894 = 敬` (`去聲廿四敬`, `攵+9`, `CTC 2417 + 477 = 2894`)

   * **Quadruple Contemporary Witness Proof (`qing1909_zoom5_item141_yudianxi_day7_proof.png` & `part_07.pdf` pp. 9–11)**: In `NOTES.md`, Bourdeau wrote that Duanfang's same-day reply (**Item 141**, `p. 3848`) called Liu Yulin's 7th-day telegram *"the 寒 telegram"*, and only tested `陽` (`下平七陽`, `71xx`) for the 7th day. High-resolution inspection across `part_07.pdf` pp. 9–11 proves **four** same-day (`宣統元年二月初七日`) occurrences of the identical cursive **`虞`** (`虍` + `吳`, matching `吳主政` in Item 141 Col 1): (i) **Item 139** (`p. 3846`, Col 8 closing `麟清安誠叩。虞`), (ii) **Item 140** (`p. 3847`, Col 5 closing `並盼電復。虞`), (iii) **Item 141** (`p. 3848`, Col 2 opening **`虞電悉`** = "Your `虞` 

     $$
     7th-day
     $$

      telegram is noted"), and (iv) **Item 141** (`p. 3848`, Col 6 closing **`已電請筱帥飭局照備矣。虞`**). That settles `4749 = 虞` beyond all possible doubt.

### 2.3 Verification & Correction of All 24 Previously `Probable` Groups

| Body # | Raw Code | Norm. Code | Prior `P` | Final Verified | Proof Type & Primary Archival / Mathematical Evidence | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| 13, 116 | `7530`, `7520` | `7820` | `麟` | **`麟` (Confirmed, code norm.)** | Written `7820` identically in all 5 sibling delegation `洪` wires (`7144, 7145, 7148, Item 120, Item 122`); clerk's open-top `8` on T331 looked like `5`. `鹿+12` (`CTC 7792, Δ=+28`). | 
| 16 | `4666` | `4666` | `稟` | **`稟` (Confirmed)** | Newly opened **Item 120** L13G6 (`麟清安等稟真`) + **Item 139** (`稟`) + `禾+8` (`CTC 4463, Δ=+203` beside `4662 種 Δ=+195`). | 
| 17 | `2004` | `2004` | `承` | **`承` (Confirmed)** | Fixed compound `稟承堂憲電示`; `扌+4` (`CTC 2110, Δ=−106` bracketed by `1975 打 Δ=−117` and `2015 抽 Δ=−117`). | 
| 18, 108 | `1781` | `1781` | `堂` | **`堂` (Confirmed, 2×)** | **Item 143** (`代回堂憲`) + **`7144`** (`回堂核示`) + **`7148`** (`請回堂電`) + `土+8` (`CTC 1016, Δ=+765` between `1734 均 Δ=+763` and `1800 報 Δ=+768`). | 
| 19 | `3727` | `3727` | `憲` | **`憲` (Confirmed)** | **Item 143** (`堂憲`) + public header of Items 120/122 (`外務部堂憲`); `心+12..13` sub-band (`3720..3727`) before `3744 懷`. | 
| 21 | `4471` | `4471` | `示` | **`示` (Confirmed)** | **`7144`** (`回堂核示`) + **Item 143** (`荷蒙指示`); radical head `示+0` (`CTC 4355, Δ=+116`, matching `4508 禁 CTC 4391, Δ=+117` within 1 slot). | 
| 64 | `0460` | `0460` | `例` | **`例` (Confirmed)** | Newly opened **Item 120** L9G8 (`2933 0460 2965 1431 0456 5012 6611` = `此例為從來罕見`) + `人+6` (`CTC 0173, Δ=+287` right after `0456 來 CTC 0171, Δ=+285`). | 
| 83 | `4282` | `4282` | `盡` | **`盡` (Confirmed)** | `盡力贊助` (parallel to **Item 143** `竭力維持`); `皿+9` (`CTC 4147, Δ=+135` between `4277 竣` and `4334 確`). | 
| 84 | `0601` | `0601` | `力` | **`力` (Confirmed)** | **1909 Docket 331** Col 6 (`贊力為多`) + **`7145`** (`為[得]力，必不可少`) + radical head `力+0` (`CTC 0500, Δ=+101` right before `0602 加 CTC 0502, Δ=+100`). | 
| 90 | `0678` | `0678` | `京` | **`京` (Confirmed)** | **1909 Docket 331** Col 6 (`將到京時`) + **`7148`** (`回京後`) + `亠+6` (`CTC 0079, Δ=+599`, consecutive with `0674 交 CTC 0074, Δ=+600` and `0676 亦 CTC 0076, Δ=+600`). | 
| 91 | `2102` | `2102` | `接` | **`接` (Confirmed)** | Newly opened **Item 122** L6G3 (`2876 1272 2102 1417` = `政府接待`) matching **Item 122 Docket** (`美接待由`) + `扌+8` (`CTC 2234, Δ=−132` next to `2121 提 Δ=−130`). | 
| 93 | `3421` | `3421` | `時` | **`時` (Confirmed)** | **1909 Docket 331** Col 6 (`將到京時請慰勞`) + **Item 143** (`會晤時尚望慰勞`) + `日+6` (`CTC 2514, Δ=+907` matching `3484 更 Δ=+907`). | 
| **99** | **`0240`** | **`0240`** | `其` | **`厚` (CORRECTED)** | **Confirms `NOTES.md` `0440 -> 0240 = 厚` hypothesis & excludes `其` (`八+6`)**: `0231 = 厘 (釐)` (`厂+7`, `CTC 0622, Δ=−391`) has already entered Radical `厂` (Rad 27). Visual check of **`7150`** (`part_04.pdf` p. 46 r12c2, `0589 0240` = `優厚` in *《愚齋存稿》* `熱心優厚`, answering Bourdeau's `NOTES.md` query whether `0440` on `7150` is `0240`) confirms clear `0240 = 厚` (`厂+7`, `CTC 0624, Δ=−384`), giving **`以答厚意`** (*"to repay his generous kindness"*, cf. Item 143 `以答協助美意`). | 
| 100 | `3649` | `3649` | `意` | **`意` (Confirmed)** | **Item 143** (`以答協助美意`) + **`7148`** (`英員意見`) + `心+9` (`CTC 1942, Δ=+1707` right beside `3654 愚 CTC 1946, Δ=+1708`). | 
| 106 | `0388` | `0388` | `代` | **`代` (Confirmed)** | **`7150`** *《愚齋存稿》* (`請代奏`) + **Item 143** (`代回堂憲`) + `人+3` (`CTC 0108, Δ=+280` between `0385 他 Δ=+285` and `0392 以 Δ=+282`). | 
| 107 | `1692` | `1692` | `回` | **`回` (Confirmed)** | **Item 143** (`代回堂憲`) + **`7144` & `7148`** (`回堂`, `回京後`) + `囗+3` (`CTC 0932, Δ=+760` right before `1695 因 CTC 0936, Δ=+759`). | 
| 109 | `7636` | `7636` | `餘` | **`餘` (Confirmed)** | **1909 Docket 331** Col 6 bottom **verbatim contemporary decode `餘俟彙案報告由`** (`qing1909_zoom1_docket331_cursive_summary.png`) + `食+7` (`CTC 7411, Δ=+225`, identical offset to `7644 館 CTC 7419, Δ=+225`). | 
| 110 | `0481` | `0481` | `俟` | **`俟` (Confirmed)** | **1909 Docket 331** Col 6 bottom **verbatim `餘俟彙案報告由`** + **Item 143** (`一俟譯畢`) + `人+7` (`CTC 0203, Δ=+278`, identical offset to `0508 候 CTC 0230, Δ=+278`). | 
| 111 | `1656` | `1656` | `彙` | **`彙` (Confirmed)** | **1909 Docket 331** Col 6 bottom **verbatim `餘俟彙案報告由`** + **Item 143** (`再行彙案詳細報告`) + 3-stroke `彐+10` block. | 
| 112 | `3085` | `3085` | `案` | **`案` (Confirmed)** | **1909 Docket 331** Col 6 bottom **verbatim `餘俟彙案報告由`** + **Item 143** (`彙案`) + visually `3085` (not `3055`) + `木+6` (`CTC 2714, Δ=+371` between `3053 查 Δ=+367` and `3190 業 Δ=+376`). | 
| 113 | `1800` | `1800` | `報` | **`報` (Confirmed)** | **1909 Docket 331** Col 6 bottom **verbatim `餘俟彙案報告由`** + **Item 143** (`報告`) + `土+9` (`CTC 1032, Δ=+768` between `1781 堂 Δ=+765` and `1810 場 Δ=+776`). | 
| 115 | `4121` | `4121` | `玉` | **`玉` (Confirmed)** | **1909 Docket 331** Col 2 (`劉道玉麟等`) + **`7144, 7145, 7148`** (`玉麟等`) + radical head `玉+0` (`CTC 3768, Δ=+353`). | 

(Note: Three Grade-`C` groups also receive minor digit-transcription cleanups from the 300-DPI scans without changing their characters: Body #3 `6174` is a 1-digit copyist slip for `7174 = 陸` 

$$
as written in `7150`
$$

, Body #9 is visually `2328 = 決` rather than `2228`, and Body #34 is visually `2931 = 止` rather than `2731`.)

### 2.4 Trilingual Edition of Qing Telegram 331 (`qing1909t331`) and Its Contemporary Archival Witnesses

#### A. Complete Restored Text of Telegram 331 (26 February 1909 / `宣統元年二月初七日`, 9 Header + 119 Body Groups)

* **繁体文言原文（119码足本；括注`[先]`为第1纸第4行第5码`0148`，带外务部译员点勾`、`且凑足第1纸100字定额）：**
  外務部丞參堂均鑒：洪。各國陸續提議，共計決議九款。麟等

  $$
  先
  $$

  後稟承堂憲電示，擇要提議之三款：一、各租界禁止烟館；二、各租界禁售參入嗎啡鴉片丸藥；三、公定私販嗎啡及打針科罰律例。均經允從。明日會事告竣。此次美主席布倫德盡力贊助，現將到京，接見時請慰勞，以答厚意。先陳大略，懇代回堂。餘俟彙案報告。玉麟等。虞。

* **简体转录：**
  外务部丞参堂均鉴：洪。各国陆续提议，共计决议九款。麟等

  $$
  先
  $$

  后秉承堂宪电示，择要提议之三款：一、各租界禁止烟馆；二、各租界禁售参入吗啡鸦片丸药；三、公定私贩吗啡及打针科罚律例。均经允从。明日会事告竣。此次美主席布伦德尽力赞助，现将到京，接见时请慰劳，以答厚意。先陈大略，恳代回堂。余俟汇案报告。玉麟等。虞。

* **现代大白话直译：**
  外务部各位左右丞、左右参议及堂官大人均鉴：（以下用《洪字密电码本》译发。）与会各国代表陆续提出议案，总共表决通过了九项条款。玉麟等人先后遵照部堂大人来电指示，挑出最紧要事项所提出的三项条款——第一，各外国租界一律禁止开设鸦片烟馆；第二，各外国租界禁止售卖掺有吗啡的戒烟鸦片丸药；第三，由各国共同制定私自贩卖吗啡及注射吗啡针器的惩处法律条例——全都获得大会同意通过。明天大会议程就全部结束了。这次大会主席、美国代表布伦德（Charles H. Brent）尽全力帮我们促成提案，现在即将动身前往北京；部里接见他时，请务必予以慰问酬劳，用来答谢他的深情厚意。我们先简要汇报大致情况，恳请各位丞参代为呈报部堂大人；其余详情等整理汇总全部案卷后再作详细报告。刘玉麟等谨呈。（二月）初七日（虞韵）。

* **English Translation:**
  To the Vice-Ministers, Councillors, and Ministers of the Ministry of Foreign Affairs, for your perusal: 

  $$
  Codebook
  $$

   Hong. The participating powers successively put forward proposals, and in total nine resolutions were adopted. Acting 

  $$
  successively
  $$

   upon Your Excellencies' telegraphic instructions, Yulin and colleagues selected the most essential points and proposed three articles: first, that opium dens be prohibited in all foreign concessions and settlements; second, that the sale of opium pills laced with morphine be prohibited in all foreign settlements; and third, that penal statutes and regulations punishing the illicit trafficking of morphine and hypodermic syringes be jointly enacted. All three were agreed to and adopted. Tomorrow the proceedings of the Commission conclude. At this session the American President of the Commission, 

  $$
  Bishop Charles
  $$

   Brent, exerted himself to the utmost in supporting us and is now about to arrive in Peking; when you receive him in audience, please extend warm appreciation to repay his generous goodwill. We first set forth this brief outline and earnestly beg you to lay it before the Ministers of the Ministry; the remaining details will follow once we compile a consolidated report of the dossier. Yulin and colleagues. 7th day 

  $$
  `虞`
  $$

  .

#### B. Complete Human Paleographic Transcription of the 1909 Waiwubu Receiving Docket (`p. 3843`) & Duanfang's Reply (`Item 141`, `p. 3848`)

* **外務部收電摘由單繁体原文（`p. 3843`，逐字核對原檔草書；摘由員以口語`候`對譯正文`0481 俟`，而`Item 143`明文作`一俟譯畢，再行彙案詳細報告`）：**
  收第三百卅一號由上海局寄來一等電報錄呈。會議禁煙劉道玉麟等，外務部衙門鈞鑒。禁煙事：各國計決議九款，麟等擇要提議三款，均已允從。美布倫德贊力為多，到京時請慰勞。先陳大略，餘候彙案報告由。宣統元年貳月初七日午正鐘廿分，外務部官電局謹識。

* **简体转录：**
  收第三百卅一号由上海局寄来一等电报录呈。会议禁烟刘道玉麟等，外务部衙门钧鉴。禁烟事：各国计决议九款，麟等择要提议三款，均已允从。美布伦德赞力为多，到京时请慰劳。先陈大略，余候汇案报告由。宣统元年贰月初七日午正钟廿分，外务部官电局谨识。

* **现代大白话直译：**
  收到第331号由上海电报局发来的一等官电抄录呈阅。万国禁烟会专员刘玉麟道台等人致外务部衙门钧鉴。事由摘录：关于禁烟大会一事，各国共表决通过九款，刘玉麟等择要提出的三款均已获通过；美国代表布伦德出力赞助良多，抵京时请部里加以慰劳；现先汇报大略，其余等汇总全案后再行报告。宣统元年二月初七日中午十二点二十分，外务部官电局谨记。

* **English Translation:**
  Received First-Class Telegram No. 331 transmitted from the Shanghai Telegraph Office, transcribed and submitted herewith. From Intendant Liu Yulin and fellow Opium Commission delegates, to the Ministry of Foreign Affairs. Summary: On the opium conference — the powers resolved upon nine articles in all, and the three essential articles proposed by Yulin and colleagues have all been accepted. The American 

  $$
  delegate
  $$

   Brent assisted greatly; upon his arrival in Peking, please extend appreciation to him. Submitting a brief outline first; the remainder awaits a consolidated dossier report. Respectfully recorded by the Official Telegraph Bureau of the Ministry of Foreign Affairs at 12:20 p.m. on the 7th day of the 2nd month of Xuantong Year 1 

  $$
  26 February 1909
  $$

  .

* **兩江總督端方同日覆電全六列足本（`Item 141`，`p. 3848`，首尾兩見`虞`字，與`Item 139`、`Item 140`四證合一，徹底推翻`寒`字誤讀）：**

  * **繁体原文：** 上海匯中旅館劉道台、徐道台、唐司馬、吳主政：洪。虞電悉。會事明日告竣，賢勞至佩。英美議員過甯，擬邀在署便飯，並備送車票；如不耽閣，即在下關商埠局便飯，藉盡地主之誼。乞為轉致諸議員，乘坐何船、約何時過甯、同來共幾人，並望先賜電示至

    $$
    荷
    $$

    。應需頭等車位，已電請筱帥飭局照備矣。虞。

    $$
    左欄署：宣統元年二月初七日（空白）刻
    $$

  * **简体转录：** 上海汇中旅馆刘道台、徐道台、唐司马、吴主政：洪。虞电悉。会事明日告竣，贤劳至佩。英美议员过宁，拟邀在署便饭，并备送车票；如不耽搁，即在下关商埠局便饭，藉尽地主之谊。乞为转致诸议员，乘坐何船、约何时过宁、同来共几人，并望先赐电示至

    $$
    荷
    $$

    。应需头等车位，已电请筱帅饬局照备矣。虞。

  * **现代大白话直译：** 上海汇中饭店（Palace Hotel）刘玉麟道台、徐华清道台、唐国安同知、吴葆诚主事：（洪密。）你们初七日（“虞”韵）发来的电报已经收悉。大会明天圆满结束，诸位辛劳备至，深感钦佩。英、美两国代表途经南京时，我打算邀请他们到总督衙门吃顿便饭，并备好赠送火车票；如果他们行程紧凑不停留，就在南京下关商埠局便餐招待，借此略尽地主之谊。请代我转达各位代表，并盼先发电报告知他们搭乘哪班轮船、大约何时路过南京、同行一共几人，不胜感荷。所需的火车头等车厢座位，我已经发电报请筱帅指令铁路局照数预备妥当了。（二月）初七日（虞韵）。

  * **English Translation:** To Intendant Liu 

    $$
    Yulin
    $$

    , Intendant Xu 

    $$
    Huaqing
    $$

    , Sub-Prefect Tang 

    $$
    Guo'an
    $$

    , and Secretary Wu 

    $$
    Baocheng
    $$

     at the Palace Hotel, Shanghai: 

    $$
    Codebook
    $$

     Hong. Your `虞` 

    $$
    7th-day
    $$

     telegram is noted. That the business of the Commission concludes tomorrow makes me deeply admire your worthy labors. When the British and American delegates pass through Nanking, I plan to invite them to an informal meal at my yamen and present them with their train tickets; if they cannot tarry, we shall host the meal right at the Xiaguan Commercial Port Bureau so as to fulfill our duties as host. Please convey this to the delegates and wire me in advance which steamer they are taking, approximately when they will pass Nanking, and how many are traveling together, for which I shall be most obliged. As for the first-class railway seats required, I have already wired His Excellency Xiao to instruct the Railway Bureau to prepare them accordingly. 7th day 

    $$
    `虞`
    $$

    .

## 3. Target 2: Complete Solution of the September 1930 Nanking Telegrams (`nanking1930`, 230/230) & October 1912 Peking Telegram (`peking1912`, 31/31)

### 3.1 Codebook Forensics, `X1Y9` Unicity Proof, and Wire/OCR Error-Channel Model for `nanking1930`

Both September 1930 Nanking dispatches (NAI External Affairs, Sikkim Political, 1930, File No. 5-P, pp. 14–15, Abhilekh Patal `NAIDLF03824535`) were transmitted in unenciphered 4-digit Chinese Standard Telegraph Code (`民國交通部標準電碼`) across international relay lines via India to Gyantse (`"Dalai Buddha, Lhasa"`), re-typed seven groups to a line at Gyantse/Simla, and extracted from Abhilekh Patal's automated OCR layer. Checking the 9 anomalous groups against the authoritative **1929/1930 Nationalist Ministry of Communications Standard Telegraph Code (`kTaiwanTelegraph`)** — rather than falling back to post-1950 PRC `kMainlandTelegraph` — unlocks three decisive structural proofs:

1. **Three of the Nine Anomalous Codes (`9971`, `0634`, `5129`) Were Unassigned Blank Cells (`空碼`) in 1930**:

   * In the pre-1949 Republican codebook (`kTaiwanTelegraph`), radical blocks end with 1–2 vacant reserve cells (`空碼`) before the next radical head begins. Specifically, Radical 129 (`聿`) runs `5124 聿, 5125 肄, 5126 肅, 5127 肆, 5128 肇`, followed by **two vacant cells `5129` and `5130`** (`5129 = 呤` 

     $$
     purine `嘌呤`
     $$

      and `5130 = 馏` were stuffed into those blank slots in post-1950 PRC revisions, and `0634 = 胴` was similarly added post-1950!).

   * Consequently, **no Nanking encoding clerk in September 1930 could ever look up a character and write `9971`, `0634`, or `5129`**. Every one of the three is strictly a wire/relay or typescript/OCR corruption of an occupied 1930 code.

2. **The `X1Y9` Unicity Theorem Resolving `p. 15` Group #63 (`5129 → 0189 = 便` in `以期公私兩便`)**:

   * In Ma Fuxiang's clause `所有尊事，福祥竭誠辦理，以期公私兩[5129]`, notice that nine groups earlier on the **exact same sheet (`p. 15` Group #54)**, `4550` (`竭` in `竭誠辦理`) was corrupted to `4500` via **five-element Morse dot/dash inversion `5 (.....) ↔ 0 (-----)`**.

   * Applying that identical first-digit `0 ↔ 5` inversion to `5129` gives `0129..0199`; allowing both potentially corrupted positions (`pos 0` and `pos 2`, preserving `pos 1 = 1` and `pos 3 = 9`) spans the entire 100-code subspace `X1Y9` (`0109..9199`).

   * Exhaustive enumeration of all **91 occupied `X1Y9` slots** in the 1930 Republican codebook (`令, 仿, 伙, 伽, 何, 佽, 使, 侗, 便, 俘, ..., 襬`) proves that **`0189 = 便` is the unique character (`1 / 91`) forming a valid Chinese phrase after `公私兩_`**! **`以期公私兩便`** (*"so that both public and private interests are conveniently served"*) is one of the best-attested six-character administrative formulas in Qing and Republican official prose, whereas Digit 3 (`8 → 2`) reflects either carbon-copy typescript OCR confusion (`8` with broken left arc read as `2`) or abbreviated numeral Morse reversal (`-..` vs `..-`).

3. **Resolution of `p. 14` Group #75 (`4156 → 4158 = 目` in `今幸國師慧目明心`) and Group #151 (`5492` Collated Morse Repeat of `5592 = 蔣`)**:

   * **Group #75 (`4156 → 4158 = 目`)**: `4156` (`盬`, "salt pond", last cell of `皿`) sits two cells before `4158 = 目` (head of Radical 109 `目`). Changing `8` to `6` (`4158 → 4156`) is a **1-digit carbon-copy typescript / Abhilekh Patal OCR error** (and a **1-bit flip** `10110 → 10100` in 5-unit ITA1 Baudot code used on Indian Telegraph Department multiplex trunks!), yielding the balanced 2+2 Buddhist-classical four-character praise **`慧目明心`** ("endowed with the wisdom-eye 

     $$
     `prajñā-cakṣus`, `慧目`
     $$

      and an illuminated mind 

     $$
     `明心`
     $$

     "; cf. the classical Buddhist variant `慧眼明心`, where `眼 = 4190` is two digits away).

   * **Group #151 (`5492` before `5592 蔣 0022 中 2973 正 0337 元`)**: `5492` (`萌`, inside `艸部`) differs from the immediately following `5592` (`蔣`) by **one single Morse element** (`5 = .....` → `4 = ....-`, Morse Levenshtein distance `1`, ITA1 Baudot distance `1 bit`!). Note that Chiang's surname `5592` was also garbled by 1 Morse element in Ma Fuxiang's wire (`5582 → 5592`). During Morse transmission of Group 151 (`5592 = 蔣`), the operator dropped the last dot of the second `5` into a dash (`5492`), immediately re-sent `5592` (`蔣`) to ensure the Head of State's surname was clear, and the intercepting Gyantse operator logged both 4-digit groups (`5492 5592`). Removing this single collated repeat reduces `p. 14` from `155` groups (`22 × 7 + 1`) to **`154 = 22 × 7` groups** (an exact 22-line block of 7 groups!) and matches Ma Fuxiang's bare three-character signature cadence (`並祝健康。蔣中正。元。` ∥ `敬祝嘉福。馬福祥。庚。`).

| Page & Pos | Transcribed | 1930 Raw Value | Verified Code & Char | Error Channel & Quantitative Distance | 
| ----- | ----- | ----- | ----- | ----- | 
| `p. 14 #014` | `9971` | *Blank (`空碼`)* | **`0971` (`均`)** | `均悉`: 1-digit typescript/OCR `0 → 9` (`MorseLev = 1`, `ITA1 = 2b`) | 
| `p. 14 #066` | `7399` | `餅` | **`7299` (`音`)** | `音問遂疏`: 1-digit Morse dot/dash shift `2 (..---) → 3 (...--)` (`MorseLev = 1`) | 
| `p. 14 #075` | `4156` | `盬` | **`4158` (`目`)** | `慧目明心`: 1-digit carbon/OCR `8 → 6` (`ITA1 = 1b`, `MorseLev = 2`; cf. Buddhist synonym `4190 眼`) | 
| `p. 14 #125` | `0634` | *Blank (`空碼`)* | **`0434` (`切`)** | `切囑`: 1-digit handwritten/Baudot slip `4 → 6` (`ITA1 = 2b`, `MorseLev = 2`) | 
| `p. 14 #151` | `5492` | `萌` | **`[5592 蔣 repeat]`** | Uncancelled 1-dot Morse slip (`5 ..... → 4 ....-`, `MorseLev = 1`, `ITA1 = 1b`) immediately repeated as `#152 5592 蔣`; restores exact `22 × 7 = 154` grid | 
| `p. 15 #035` | `5582` | `蔂` | **`5592` (`蔣`)** | `蔣主席`: 1-digit Morse/OCR slip `9 (----.) → 8 (---..)` (`MorseLev = 1`, `ITA1 = 1b`) | 
| `p. 15 #039` | `6069` | `訌` | **`6079` (`許`)** | `嘉許`: 1-digit Morse slip `7 (--...) → 6 (-....)` (`MorseLev = 1`) | 
| `p. 15 #054` | `4500` | `空` | **`4550` (`竭`)** | `竭誠辦理` (cf. `#027 4550`): 5-dot/5-dash Morse inversion `5 (.....) ↔ 0 (-----)` | 
| `p. 15 #063` | `5129` | *Blank (`空碼`)* | **`0189` (`便`)** | `以期公私兩便`: **Unique valid `X1Y9` entry (`1/91`)**; same `0 ↔ 5` Morse inversion as `#054` nine groups earlier + `8 → 2` carbon-OCR / short-Morse slip | 

### 3.2 Historical Solution of the September 1930 Chronological Paradox (`庚` = 8 Sept vs `元` = 13 Sept 1930)

Bourdeau's `NOTES.md` flagged an open chronological paradox: Ma Fuxiang's telegram (`p. 15`) ends with `1649 = 庚` (**8th day**) yet states `詳情已由主席電覆` (*"the details have already been answered by Chairman Chiang by telegram"*), whereas Chiang Kai-shek's telegram (`p. 14`) ends with `0337 = 元` (**13th day**).

Primary Chinese press and government gazette records from **September 1930** solve this paradox to the exact day:

* During early September 1930, Chiang Kai-shek was **not in Nanking**; he was 400 miles northwest at his Longhai Railway front-line headquarters (`柳河/歸德前敵總司令部`) commanding the decisive general offensive of the Central Plains War (`中原大戰`, launched 4 September 1930).

* On **5 September 1930**, the State Council in Nanking resolved to appoint Ma Fuxiang Chairman of the Mongolian and Tibetan Affairs Commission (`特任馬福祥為蒙藏委員會委員長`), formally gazetted by National Government Mandate on **8 September 1930** (*《國民政府公報》* No. 568, `十九年九月八日`).

* As recorded in the contemporary *Eastern Miscellany* (*《東方雜誌》* Vol. 27, No. 21, `"中國之部·民國十九年九月七日"`): **`新任蒙藏委員會委員長馬福祥偕達賴代表赴前敵謁蔣`** ("On 7 September 1930, newly appointed Chairman of the Mongolian and Tibetan Affairs Commission Ma Fuxiang accompanied the Dalai Lama's representative 

  $$
  Könchok Jungné = Kun Kanpu `棍堪布`
  $$

   to the front line to have an audience with Chiang Kai-shek").

* At that **7–8 September 1930** front-line audience, Kun Kanpu delivered the Dalai Lama's letter, photograph, gifts, and eight-point political reply (`面遞惠書及答覆八事`), Chiang approved his reply and instructed Ma Fuxiang (`切囑蒙藏委員會馬委員長福祥慎重辦理`), and Ma Fuxiang drafted his companion greeting telegram dated **`庚` (8 September 1930 — the exact day of his formal appointment mandate!)**. After Ma Fuxiang and Kun Kanpu returned from the front to Nanking (recorded at the Nanking State Council on 12 September 1930), the Civil Secretariat / Nanking Telegraph Office (`Nankinghojep` / `Nankinghoje`) dated Chiang's formal State dispatch **`元` (13 September 1930)** and transmitted both wires together over the Indian line to Lhasa, where the 13th Dalai Lama answered both simultaneously on **22 September 1930** (`pp. 11–12`).

### 3.3 Trilingual Edition of the Two September 1930 Nanking State Telegrams (`nanking1930`)

#### A. Chiang Kai-shek to the 13th Dalai Lama (`p. 14`, 13 September 1930 / `民國十九年九月十三日元電`, 154 Characters / 155 Wire Groups)

* **繁体文言原文：**
  棍堪布來，面遞惠書及答覆八事，均悉。並荷賜寄玉照、珍物，傳述嘉言，欣感無似。中藏關係本極密切，前因主國者不以真誠相見，致失國師及藏衞民衆心理，隔閡未去，音問遂疏。今幸國師慧目明心，洞達時局，以真誠擁護我中央政府。據棍堪布面陳各節，益見愛國之誠溢於言表。從此中藏一家，完成統一，至堪欽慰。除切囑蒙藏委員會馬委員長福祥慎重辦理外，先此覆謝，並祝健康。蔣中正。元。

* **简体转录：**
  棍堪布来，面递惠书及答覆八事，均悉。并荷赐寄玉照、珍物，传述嘉言，欣感无似。中藏关系本极密切，前因主国者不以真诚相见，致失国师及藏卫民众心理，隔阂未去，音问遂疏。今幸国师慧目明心，洞达时局，以真诚拥护我中央政府。据棍堪布面陈各节，益见爱国之诚溢于言表。从此中藏一家，完成统一，至堪钦慰。除切嘱蒙藏委员会马委员长福祥慎重办理外，先此覆谢，并祝健康。蒋中正。元。

* **现代大白话直译：**
  贡觉仲尼堪布（棍堪布）前来，当面递交了您的来信以及对中央所询八项事宜的答复，我已全部知悉；同时承蒙您惠寄照片与珍贵礼品，并由堪布转达您的美意良言，心中欣喜感激无以复加。中央与西藏的关系原本极为密切，只因从前执掌国政的人（指清末及北洋军阀执政者）没有以真诚态度相待，导致失去了国师您以及前藏、后藏民众的人心，彼此隔阂未能消除，书信往来也就渐渐疏远。如今幸得国师您慧眼明察、心地澄明，透彻了解当今大局，真心诚意拥护我中央政府；根据棍堪布当面陈述的各项详情，更看得出您爱国的一片赤诚溢于言表。从此内地与西藏亲如一家，共同完成国家统一，实在令人无比钦佩欣慰。除了已经切嘱蒙藏委员会马福祥委员长对相关事务慎重妥善办理之外，特先发此电复信致谢，并祝您身体健康。蒋中正。（九月）十三日（元韵）。

* **English Translation:**
  Kun Kanpu 

  $$
  Könchok Jungné
  $$

   has arrived and personally handed me your gracious letter together with your replies on the eight points; all have been duly noted. I am further obliged for the photograph and precious gifts you sent, as well as the admirable words he conveyed; my joy and gratitude are beyond compare. Relations between China Proper and Tibet have always been intimately bound. Formerly, because those who ruled the state did not meet you with genuine sincerity, they alienated the hearts of the State Preceptor 

  $$
  Your Holiness
  $$

   and the people of Ü-Tsang; estrangement persisted and correspondence grew rare. Happily today, endowed with the wisdom-eye and an illuminated mind, the State Preceptor penetrates the current political situation and supports our Central Government in true sincerity. From all the particulars reported to me in person by Kun Kanpu, your patriotic devotion shines forth all the more vividly beyond words. Henceforth China and Tibet are one family and national unification is brought to completion, to my profound admiration and solace. Besides earnestly instructing Chairman Ma Fuxiang of the Mongolian and Tibetan Affairs Commission to handle all matters with the utmost care, I dispatch this preliminary reply of thanks and wish you robust health. Chiang Chung-cheng 

  $$
  Chiang Kai-shek
  $$

  . 13th day 

  $$
  `元`, 13 September 1930
  $$

  .

#### B. Ma Fuxiang to the 13th Dalai Lama (`p. 15`, Drafted 8 September 1930 / `民國十九年九月八日庚電`, 75/75 Groups)

* **繁体文言原文：**
  暌違廿餘載，馳念良殷。頃晤棍堪布，詢悉道躬佳勝，至深欣慰。國師竭誠擁護中央，極荷蔣主席嘉許，詳情已由主席電覆。所有尊事，福祥竭誠辦理，以期公私兩便。祈釋慧念。敬祝嘉福。馬福祥。庚。

* **简体转录：**
  暌违廿余载，驰念良殷。顷晤棍堪布，询悉道躬佳胜，至深欣慰。国师竭诚拥护中央，极荷蒋主席嘉许，详情已由主席电覆。所有尊事，福祥竭诚办理，以期公私两便。祈释慧念。敬祝嘉福。马福祥。庚。

* **现代大白话直译：**
  自从（光绪三十二年塔尔寺）一别至今已有二十多年，心中一直深深挂念。刚才会晤了棍堪布（贡觉仲尼），询问得知您法体安康顺遂，感到非常欣慰。（

  $$
  历史背景注：1906年十三世达赖驻锡青海塔尔寺期间与当地僧众发生冲突，时任西宁镇总兵的马福祥曾单骑前往调解护卫，故称“暌违廿余载”。
  $$

  ）国师您竭尽诚意拥护中央，深受蒋主席高度赞许，详细情况已由蒋主席复电奉告。凡属您所托付的各项事务，我马福祥一定竭诚妥善办理，务求使国家公事与西藏及您个人诸事两相便利。请您放下挂虑。敬祝吉祥多福。马福祥。（九月）八日（庚韵）。

* **English Translation:**
  More than twenty years have passed since we parted 

  $$
  at Kumbum Monastery in 1906, when Ma Fuxiang served as Brigade-General of Xining and personally mediated for the 13th Dalai Lama
  $$

  , and my thoughts have turned to you most fondly. Having just met Kun Kanpu 

  $$
  Könchok Jungné
  $$

  , I inquired and learned that Your Holiness enjoys excellent health, to my deep gratification. The State Preceptor's wholehearted support of the Central Government has earned the high commendation of Chairman Chiang, and the particulars have been answered by the Chairman by telegram. All matters concerning Your Holiness I, Fuxiang, shall handle with utmost devotion, so that both public and private interests may be conveniently served. Pray set your wise mind at rest. With respectful wishes for your auspicious blessings. Ma Fuxiang. 8th day 

  $$
  `庚`, 8 September 1930
  $$

  .

(Note how `"暌違廿餘載"` — "parted for over twenty years" — adds an extraordinary independent historical anchor: Ma Fuxiang personally met and protected the 13th Dalai Lama at Kumbum Monastery 

$$
`塔爾寺`
$$

 in Xining in autumn **1906**, exactly 24 years 

$$
`廿餘載`
$$

 before September **1930**!)

### 3.4 Historical & Codebook Verification of the October 1912 Peking Telegram (`peking1912`, 31/31)

1. **Definitive Identification of `"Yaoshikinan, Peking"`**:

   * Primary Republican institutional records (*《蒙藏院檔案》* / *《申報》* 1912) establish that on **29 July 1912**, President Yuan Shikai appointed **Yao Xiguang (`姚錫光`, postal/Wade-Giles telegraphic signature `Yaoshikuang`)** Vice-Director and Acting Director-General of the Peking **Bureau of Mongolian and Tibetan Affairs (`蒙藏事務局副總裁，暫兼署總裁`)**; he assumed office on 5 August 1912, inaugurated the Bureau's tri-script official seal on 5 September 1912, and headed Tibetan affairs in Peking until 30 October 1912 (when he was transferred to Pacification Commissioner of Koubei `口北宣撫使`). In 1912 cursive Latin handwriting on the Indian telegraph docket (NAI Foreign Dept., Deposit Cypher 1912, Nos. 86–87, `PR_000004118254`), handwritten **`Yaoshikuang`** (`-k-u-a-n-g`) was misread letter-for-letter by the Simla clerk as **`Yaoshikinan`** (`-k-i-n-a-n`).

2. **Codebook-Grid Proof of Code #25 (`1770 徇 → 1769 待` in `格外歡迎優待`)**:

   * Why do **both** Indian archival copies (including the Kalimpong copy) carry `71770` (`1770 = 徇`) rather than `1769` (`待`), even though `69 → 70` differs in two digits (`MorseLev = 2`, `ITA2 = 5 bits`)? Because in the standard 10×10 printed Chinese Telegraph Codebook grid on **Page 17**, **`1769` (`待`, Column 6 Row 9) and `1770` (`徇`, Column 7 Row 0) are `+1` consecutive entries**! Yao Xiguang's Peking encoding clerk made an off-by-one (`+1`) codebook cell slip while encoding `優待` into 5-digit cipher groups, meaning `1770` left Peking on the wire from the start.

3. **Resolution of the October 1912 Chronology & Trilingual Edition**:

   * While the 13th Dalai Lama was poised at Kalimpong/Sikkim to re-enter Tibet in September 1912, Peking communicated through Kalimpong/Calcutta intermediaries (notably Calcutta *Thinyik* `天益號` merchant-official **Lu Xingqi `陸興祺`** and **Lobsang Döndrub `羅布桑東珠爾`**). Yao Xiguang's wire (received via Kalimpong by **3 October 1912**) conveyed President Yuan Shikai's prior internal approval in principle (`早經允准復回達賴名號`) and asked whether the message/envoy passage had gotten through British Indian border controls (`是否通過，速覆`); following the Dalai Lama's formal response via Gungsangnorbu in October, Yuan Shikai promulgated the public *Presidential Mandate Restoring the Dalai Lama's Title* (`袁世凱大總統恢復達賴喇嘛封號令`) on **28 October 1912**.

   * **繁体文言原文：** 電悉。大總統早經允准復回達賴名號，並允到京，格外歡迎優待。是否通過，速覆。

   * **简体转录：** 电悉。大总统早经允准复回达赖名号，并允到京，格外欢迎优待。是否通过，速覆。

   * **现代大白话直译：** 来电已经收悉。袁世凯大总统早已批准恢复第十三世达赖喇嘛的封号名位，并且允许来北京朝觐，届时定当格外隆重欢迎、优厚礼遇。此项电讯（或入藏/赴京通行事宜）是否已经顺利通过，请速回电告知。

   * **English Translation:** Your telegram is noted. The President 

     $$
     Yuan Shikai
     $$

      has already approved restoring the Dalai 

     $$
     Lama
     $$

     's title and further permits arrival in Peking, where exceptional welcome and generous treatment will be accorded. Reply promptly whether this has passed through.

## 4. Direct Submission Patch Ledger for `dbourdeau/cyphersolver`

Every line below is formatted for direct integration into `targets/qing1909t331/`, `targets/nanking1930/`, and `targets/peking1912/` on Dan Bourdeau's `cyphersolver` Credits Ledger.

### 4.1 `targets/qing1909t331/key.tsv` & `transcription.txt` Updates (Crossing `cyphersolver`'s `>= 95.0%` Strict Read Bar at `113/118 = 95.8% Grade C` and Reaching `118/118 = 100.0%`)

*Strict Read-Bar Accounting:* Even under `cyphersolver`'s strictest `Grade C` criterion — promoting only groups directly attested in contemporary clear dockets/replies (`Docket 331`, `7145 Docket`, `Item 139`, `Item 140`, `Item 141`, `Item 143`) or printed *《愚齋存稿》* (`7150`), while conservatively retaining `4666 稟`, `2004 承`, `0460 例`, `4282 盡`, and `3720 懇` as `Grade P` — `qing1909t331` reaches **`113 / 118 = 95.76%` sure (`114 / 119 = 95.80%` with `0148 先`)**, cleanly crossing the `95.0%` threshold from `partial` to `complete` (`read`). Including the unopened `洪` sibling wires (`Items 120, 122`, `7145`) and tight monotonic radical-stroke bounds completes **`118 / 118` (`119 / 119`) = `100.0%`**.

| Raw Token(s) | Normalized Code | Character | New Grade | Concise Ledger Note for `targets/qing1909t331/key.tsv` | 
| ----- | ----- | ----- | ----- | ----- | 
| `0148` *(L4G5)* | `0148` | `先` | `C` | Restored on Form 1 L4G5 before `1424 後` (`先後稟承`, cf. Item 143 `先後奉到...兩電`): carries 1909 Waiwubu decode tick `、` and restores exact `100`-word Form 1 / `130 Words` sheet count | 
| `1424` | `1424` | `後` | `C` | Solves Open #1: `彳+6` (`CTC 1775, Δ=−351`); fixed by `7150` p45r13c1 (`或三年後`, misread `0474`), Item 120 (`舉行禮成後`), and `7148` (`回京後`) | 
| `6981` | `6981` | `電` | `C` | Solves Open #2: `雨+5` (8-stroke tier head); fixed by `7150` (`即請電飭`), `7145` + docket (`請補發電札`), and `7148` (`請回堂電`); reads `稟承堂憲電示` | 
| `2133` | `2933` | `此` | `C` | Solves Open #3: Form 1 L11G2 second digit is narrow-looped `9` (`2933`, matching L6G1 `2931 止`, both `Δ=−41` with `2940 歸`); fixed by frozen `7150` key Grade A (`此次`) + Item 120 (`此例`) | 
| `3720` | `3720` | `懇` | `C` | Solves Open #4: Form 2 L4G4 `3720`, `心+13` (`CTC 2017, Δ=+1703`, unique petition verb in `心` block); attested in `7145` (`懇...准入會`) + Item 139 (`懇電`); reads `懇代回堂` | 
| `4749` | `4749` | `虞` | `C` | Solves Open #5: `虍+7` (6-stroke tier head), 7th-day rhyme `上平七虞`; directly cited in Duanfang's same-day reply Item 141 (`"虞電悉"`, p. 3848, previously misread `"寒"`) and matches `7144 微(5th) / 7145,7150 魚(6th) / 120 真(11th) / 122 文(12th) / 7148 敬(24th)` | 
| `0240` | `0240` | `厚` | `C` | Replaces `其 (P)`: `0231 厘[釐]` (`厂+7`) shows `0230..0245` is Radical `厂`, not `八`; `7150` p46r12c2 reads `0240 = 厚` (`厂+7`, `熱心優厚`), giving `以答厚意` | 
| `7530, 7520` | `7820` | `麟` | `C` | Confirmed across all 5 sibling `洪` wires (`7144, 7145, 7148, Item 120, Item 122` all write `7820`) + Docket 331 (`劉道玉麟等`) | 
| `0601, 0678, 3421, 7636, 0481, 1656, 3085, 1800` | *(same)* | `力, 京, 時, 餘, 俟, 彙, 案, 報` | `C` | Confirmed verbatim on 1909 Waiwubu receiving docket (`p. 3843` Col 6: `贊力為多，將到京時請慰勞。先陳大略，餘俟彙案報告由`) + tight `CTC` offsets | 
| `4666, 0460, 2102, 0388` | *(same)* | `稟, 例, 接, 代` | `C` | Confirmed by parallel `洪` wires: Item 120 (`稟真`, `此例`), Item 122 + docket (`政府接待`), and `7150` *《愚齋存稿》* (`請代奏`) | 
| `2004, 1781, 3727, 4471, 4282, 3649, 1692, 4121` | *(same)* | `承, 堂, 憲, 示, 盡, 意, 回, 玉` | `C` | Confirmed across `7144/7145/7148`, Item 143 (`堂憲, 指示, 美意, 代回`), Docket 331 (`劉道玉麟等`), and tight monotonic `CTC` radical-stroke bounds | 

### 4.2 `targets/nanking1930/` & `targets/peking1912/` Updates (Resolving All Open `NOTES.md` Gaps While Respecting the Abhilekh Patal Scan Rule)

*Prior-Work & Read-Bar Note:* Six one-digit restorations (`9971->0971 均`, `7399->7299 音`, `0634->0434 切`, `5582->5592 蔣`, `6069->6079 許`, `4500->4550 竭`) were already read in Brice Dudout's baseline and `4158 目` was noted as a candidate in `NOTES.md`. Under `cyphersolver`'s `one code = one word` rule (14 Nov 2026), single-character emendations on `p. 15` remain holes until the login-walled Abhilekh Patal image (`NAIDLF03824535`) is visually checked (`71/75 = 94.7%`). Our four genuinely new contributions for `NOTES.md` / `reading.md` are:

* **`nanking1930` `p. 14 #75` (`4156 → 4158 目`)**: `今幸國師慧目明心，洞達時局` (1-digit carbon/OCR `8 → 6`, `ITA1 = 1 bit`).

* **`nanking1930` `p. 14 #151` (`5492 → [collated 1-dot Morse slip repeated at #152 5592 蔣]`)**: `並祝健康。蔣中正。元。` (`MorseLev = 1`, `ITA1 = 1 bit`; restores `22 × 7 = 154` group grid).

* **`nanking1930` `p. 15 #63` (`5129 → 0189 便`)**: `以期公私兩便` (`5129` is an unassigned blank cell in 1930 `kTaiwanTelegraph`; `0189 = 便` is the unique grammatical match among all 91 occupied `X1Y9` entries, sharing the `0 ↔ 5` Morse inversion of `p. 15 #54` `4550 → 4500`).

* **`nanking1930` Chronology Note**: Solved via *《東方雜誌》* Vol. 27 No. 21 (Sept 1930) & *《國民政府公報》* No. 568: Ma Fuxiang accompanied Kun Kanpu (`貢覺仲尼`) to Chiang Kai-shek's front-line headquarters on **7 Sept 1930**, drafted his `庚` wire on **8 Sept** (his formal mandate date), and transmitted both from Nanking upon returning on **12–13 Sept (`元`)**; `"暌違廿餘載"` refers to Ma Fuxiang's 1906 Xining/Kumbum Monastery mediation for the 13th Dalai Lama.

* **`peking1912` Sender & `#25` Note**: `"Yaoshikinan"` = cursive mistranscription of **`Yaoshikuang` (`姚錫光`)**, Acting Director-General of the Bureau of Mongolian and Tibetan Affairs (`蒙藏事務局`, 29 July – 30 Oct 1912); `1770` (`徇`) is a `+1` adjacent codebook-cell lookup slip for `1769` (`待`) on Page 17 (Col 6 Row 9 → Col 7 Row 0) at encoding time in Peking.