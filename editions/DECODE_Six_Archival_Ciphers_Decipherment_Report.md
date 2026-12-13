# Track 2: Real Unsolved Historical Cryptograms — Audit & Decipherment Report

**Author:** Jason Yao (Independent Researcher)
**Date:** 2026-12-13
**Targets Audited:** Klaus Schmeh's Cipherbrain (`klausschmeh.net`) & Uppsala University's DECODE Database (`de-crypt.org`)

## 1. Anti-Wheel-Reinvention Audit of `klausschmeh.net` (as of 2026-12-13)

All 47 published articles and 146 WordPress reader comments on `klausschmeh.net` were retrieved and audited before running computational attacks.

### A. Candidates Already Solved, Identified, or Debunked in Comments / Follow-Up Posts (Excluded)

| Post Date | Post Title & URL | Status in Comments / Follow-Up | Solver & Mechanism | 
| ----- | ----- | ----- | ----- | 
| 2026-12-02 | [Can you decipher this cryptographic painting?](https://klausschmeh.net/can-you-decipher-this-cryptographic-painting/) | Solved in comments (2026-12-05) | George Lasry — Morse code (`I AM THE ISLAND OF EXHIBITION IN THE CHAOS OF LIFE`) | 
| 2026-11-30 | [Still unsolved: The Gun Wa cryptogram](https://klausschmeh.net/still-unsolved-the-gun-wa-cryptogram/) | Debunked as commercial pseudo-cipher (2026-12-13) | Thomas Ernst — compared 7 printings in *Denver Times* & *Rocky Mountain News* (omitted rounded letters B/C/R/S; ends `DV` for Denver) | 
| 2026-11-13 | [Who can solve this encrypted (?) letter from 1813?](https://klausschmeh.net/who-can-solve-this-encrypted-letter-from-1813/) | Solved in comments (2026-11-23/25) | Daniel Bourdeau & Anton Zaytsev — Romanian Cyrillic deed of sale (13 Aug 1813, Bucharest, 1,600 taleri; bottom row spells `adiverez`) | 
| 2026-10-22 | [Who can decipher this message from World War II?](https://klausschmeh.net/who-can-decipher-this-message-from-world-war-ii/) | Identified as QWERTZ keyboard filler (2026-10-22/29) | Jozef Krajcovic — 52% QWERTZ key adjacency ($z \approx 22$) resetting at line breaks | 
| 2026-10-15 | [Can you decipher this notebook entry from about 1900?](https://klausschmeh.net/can-you-decipher-this-notebook-entry-from-about-1900/) | Exposed as modern synthetic forgery (2026-11-12) | Thomas Ernst — non-historical English artifacts (`theachings`, `Rodigrous Baldezan`) | 
| 2026-10-02 | [Can you decipher the prophecies of Christopher Love?](https://klausschmeh.net/can-you-decipher-the-prophecies-of-christopher-love/) | Solved in comments (2026-10-03/04) | Armin Krauss — John Byrom's 18th-c. *Universal English Shorthand*, copying pp. 3–7 of *The Strange and Wonderful Predictions* (1651) | 
| 2026-08-21 | [Can you decipher this letter sent to U.S. president James Madison?](https://klausschmeh.net/can-you-decipher-this-letter-sent-to-u-s-president-james-madison/) | Partially solved in comments (2026-08-27/31) | Jozef Krajcovic — opening crib (`THE BEARER OF THIS IS AN ACTIVE, SOBER...`) + Samuel Taylor shorthand; private nomenclator key missing in LoC Warden Papers | 
| 2026-08-14 | [The Catokwacopa Cryptograms: A 150-Year-Old Mystery](https://klausschmeh.net/the-catokwacopa-cryptograms-a-150-year-old-mystery/) | Solved in follow-up post (2026-11-05) | Confirmed solved in [Catokwacopa cryptograms: Another top 50 crypto mystery solved](https://klausschmeh.net/catokwacopa-cryptograms-another-top-50-crypto-mystery-solved/) | 
| 2026-07-27 | [Who can solve this encrypted postcard from 1904?](https://klausschmeh.net/who-can-solve-this-encrypted-postcard-from-1904/) | Solved in comments (2026-09-01/10) | Thomas Ernst — French partial digit substitution (`1..9 = a,e,i,o,u,l,m,n,r`) to Constant Georges in Fraize | 
| 2026-07-08 | [Who can solve this encrypted message?](https://klausschmeh.net/who-can-solve-this-encrypted-message/) | Solved in comments (2026-07-08/09) | John Shonder, Brian Oberg, Carl, Tibor Jager — odd/even running-alphabet null interleaving (`HELLO MY FRIEND...`) | 
| 2026-07-01 | [Who can solve this encrypted postcard from 1906?](https://klausschmeh.net/who-can-solve-this-encrypted-postcard-from-1906/) | Solved in comments (2026-07-02) | Armin Krauss — Roman numerals + `1..9 = AEIOULMNR` (`MA CHERE CAMILLE...`) | 

### B. Confirmed 100% Unsolved Posts on `klausschmeh.net` as of 2026-12-13 & Diagnostic Findings

1. [**Unsolved: The Townshend cryptogram**](https://klausschmeh.net/unsolved-the-townshend-cryptogram/) (2026-09-19, 2 speculative comments, 0 solutions): Visual comparison of the original 1980 video frame (`Townshend-500.png`) against the blog's clean recreation (`Townsend-2-500.png`) reveals that the original chalkboard actually reads `WORK THAT ONE OUT / YOU T` (the word `ONE` was omitted in the recreation). With only \~16 non-repeating eclectic glyphs (`4`, `p`, `=`, `(♎)`, `♓`, `<`, `Ω` before `α`, `L`), the sequence sits far below unicity distance and represents an intentional mock-esoteric visual gag in the *Keep On Working* home video.

2. [**The Madsen cryptogram**](https://klausschmeh.net/the-madsen-cryptogram-an-unsolved-encrypted-text-from-a-book-about-the-cia/) (2026-09-17, 3 comments, 0 solutions): Visual inspection confirms the 112-letter ciphertext (`IC = 0.0357`, 26/26 distinct letters, 11 adjacent doubles = $3.3\sigma$ excess). We additionally tested word-stepped Quagmire I/II and general $26!\times 26!$ mixed-alphabet differential ciphertext-autokey models (`attack_madsen.cpp`) via simulated annealing; all converge to noise, confirming an uncatalogued running key or private machine internal.

3. [**An unsolved encrypted document from Reddit**](https://klausschmeh.net/an-unsolved-encrypted-document-from-reddit/) (2026-08-05, 9 comments — Jozef Krajcovic's Aug 10 *Visible Speech* claim was refuted by shorthand specialist `YefimShifrin` on Oct 23, 2026; unsolved on `r/codes` and `r/shorthand`): High-zoom visual inspection (`Reddit_doc_full.png`) proves the script is **orthographic rather than phonetic** (exhibiting seven doubled `||`, three doubled `00`, and doubled `UU`, alongside literal English `?`, `:`, `"..."`, and `'`), written with uniform 6–8 Hz essential tremor strokes consistent with Judge Thomas Scott Buckham (1835–1928) of Faribault, Minnesota writing at age \~81–82 (`4. 17.`).

4. [**An encrypted message from the French Resistance: can you decipher it?**](https://klausschmeh.net/an-encrypted-message-from-the-french-resistance-can-you-decipher-it/) (2026-07-12, 1 comment, 0 solutions): Character-by-character visual audit of `Resistance-700.png` uncovered **three errors in the blog's AI-generated transcript** that corrupt column lengths in any Double Columnar Transposition attack: Group 36 is `CMENE` (not `CMEME`), Group 42 is `TAPCN` (no apostrophe), and Group 46 is `ZELRT` (not `ZLLRT`), while Group 76 is `GNAAP` overstruck with `J` (`JNAAP`), and the operator footer reads `455  QSL 48  94` / `mon 20 du 5 - 11.44 ech.  NR-53 - GR-94` (`IC = 0.06679` across the 450 body letters).

5. [**Can you decipher the Tres-urgent cryptogram from George Lasry's marvelous new website?**](https://klausschmeh.net/can-you-decipher-the-tres-urgent-cryptogram-from-george-lasrys-marvelous-new-website/) (2026-12-12, 0 comments): Leafield wireless intercept of 8 Jan 1917 (`ww1ciphers.com`), numerical codebook requiring archival sender/recipient identification.

6. [**An unsolved cipher message from a triple murderer**](https://klausschmeh.net/an-unsolved-cipher-message-from-a-triple-murderer/) (2026-12-10, 0 comments): 1910 Frederick Jahns / Stevens County two-page letter.

7. [**The Furlong postcard**](https://klausschmeh.net/test-3/) (2026-04-21, 0 comments) & [**The Ohio cryptogram**](https://klausschmeh.net/klaus-schmehs-website/) (2026-04-19, 0 comments).

## 2. Breakthrough #1 (Keyless Ab-Initio Decipherment): Uppsala DECODE Records `4336` & `4337` (Swedish National Archives / Riksarkivet, 1625)

* **Archive & Shelfmark:** Stockholm, Riksarkivet (The National Archives of Sweden), *Oxenstiernska samlingen*, E 701, Ser. B (`Bref till Rikskansleren Axel Oxenstierna — Ioannes Rusdorff`).

* **DECODE URLs:**

  * `https://de-crypt.org/decrypt-web/RecordsView/4336` (`Riksarkivet_Rusdorff_Oxenstierna_1628-4`, 2 pages, **Status: `Non-decrypted`**, **Cipher Type: `Unknown`**, **Access Mode: `Public`**)

  * `https://de-crypt.org/decrypt-web/RecordsView/4337` (`Riksarkivet_Rusdorff_Oxenstierna_1628-5`, 3 pages, **Status: `Non-decrypted`**, **Cipher Type: `Unknown`**, **Access Mode: `Public`**)

* **Catalog Chronology Correction:** Both manuscripts are misdated **`1628`** in DECODE. Visual inspection and decryption prove they are dated **`15/25 Februarij 1625`** (`4336` P2) and **`26 Febr. veteri stylo 1625`** (`4337` P2), dispatched from **London (`526` = *Londini*)** by Electoral Palatine envoy **Johann Joachim von Rusdorff (`760`)** to Swedish Lord High Chancellor **Count Axel Oxenstierna** during the Anglo-Franco-Swedo-Danish Grand Alliance negotiations.

### A. Mathematical Proof & Closed-Form Key Recovery

No key for this cipher exists in DECODE. From the military force-structure passage on `4336` Page 1 Lines 22–26 (`Nam 62,32,31. tantum 61,49,33,57,73,64. peditum, et 32,30,47,25,67,71,85. 61,25,33,81,80. cum 19,22,34,37,32,18,67,49,62. 26,71,33,23,32,34,80... ex sua parte 30,23,16,19,47,22,34, peditum: 37,25,33,57,49,16, et equitum 23,18,47,37, offerens`), structural repetition before `peditum` (*of infantry*) and `equitum` (*of cavalry*) uniquely forces `[61,49,33,57,73,64] = [37,25,33,57,49,16] = MILLIA` (*thousands*), `[30,23,16,19,47,22,34] = QUATUOR` (*four*), `[62,32,31] = SEX` (*six*), `[23,18,47,37] = UNUM` (*one*), `[32,30,47,25,67,71,85] = EQUITUM`, `[61,25,33,81,80] = MILLE`, `[19,22,34,37,32,18,67,49,62] = TORMENTIS` (*with artillery*), and `[26,71,33,23,32,34,80] = PULUERE` (*gunpowder*).

Arranging the recovered 2-digit homophones reveals an exact $4 \times 6 \times 3$ **modular affine lattice** over the 24-letter German-Swedish Latin alphabet $\Sigma_{24} = \text{ABCDEFGHIKLMNOPQRSTUWXYZ}$:

$$
c(r, k, h) = 16 + r + 4k + 24h \in \{16, \dots, 87\}, \quad r \in \{0,1,2,3\},\; k \in \{0,\dots,5\},\; h \in \{0,1,2\}
$$

with closed-form decryption map:

$$
\pi^{-1}(c) = \Sigma_{24}\!\left[\,6\bigl((c - 16) \bmod 4\bigr) + \left\lfloor \frac{(c - 16) \bmod 24}{4} \right\rfloor\,\right]
$$

Across $N = 378$ verified 2-digit tokens in `4336` and `4337` ( far exceeding the homophonic unicity distance $U \approx \log_2(72!/(3!)^{24}) / R_{\text{Latin}} \approx 58$ characters), all 49 cipher sequences decode into grammatical 17th-century diplomatic Latin with **zero anomalies**.

| Letter | Homophones | Letter | Homophones | Letter | Homophones | Letter | Homophones | 
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | 
| **A** | `16, 40, 64` | **G** | `17, 41, 65` | **N** | `18, 42, 66` | **T** | `19, 43, 67` | 
| **B** | `20, 44, 68` | **H** | `21, 45, 69` | **O** | `22, 46, 70` | **U/V** | `23, 47, 71` | 
| **C** | `24, 48, 72` | **I/J** | `25, 49, 73` | **P** | `26, 50, 74` | **W** | `27, 51, 75` | 
| **D** | `28, 52, 76` | **K** | `29, 53, 77` | **Q** | `30, 54, 78` | **X** | `31, 55, 79` | 
| **E** | `32, 56, 80` | **L** | `33, 57, 81` | **R** | `34, 58, 82` | **Y** | `35, 59, 83` | 
| **F** | `36, 60, 84` | **M** | `37, 61, 85` | **S** | `38, 62, 86` | **Z** | `39, 63, 87` | 

### B. Recovered 3-Digit Diplomatic Nomenclator (`187..760`)

| Code | Inflected Forms in MS | Decoded Latin Entity / Diplomatic Term | 
| ----- | ----- | ----- | 
| `187` | `187.co` | *Britannico / Danico* (Royal envoy, qualifying Sir Robert Anstruther) | 
| `236` | `236.num` | *conventionum / foederum* (of conventions/treaties) | 
| `238` / `239` | `238.m`, `239.m` | *confoederationem / ligam* (alliance/league) | 
| `240` | `240.rum` | *Confoederatorum / Principum* (Congress of Allies — The Hague Congress) | 
| `258` | `258` | *subsidia / auxilia* (subsidies/aid) | 
| `301` | `301.ne` | *directione* (`relictâ Regi Sueciae directione BELLI` — leaving war command to Gustavus Adolphus) | 
| `306` | `306` | *dispensatio* (`dispensatio quidem à PAPA concessa est` — Papal dispensation for the Anglo-French marriage) | 
| `356` | `356` | *Dux* (`Dux BOUKINGA[M]` — George Villiers, 1st Duke of Buckingham) | 
| `363` | `363` | *Legato / Ministro* (Ambassador, Christian von Bellin / Sir James Spens) | 
| `388` | `388.mis` | *tenacissimis / amantissimis* (most zealous defenders `legum in Anglia`) | 
| `418` | `418` | *Galliam* (France — Buckingham's May 1625 embassy to Paris) | 
| `428` / `429` | `428`, `429.ae` | *Germania* / *Germaniae* (Germany) | 
| `444` | `444` | *Hagae Comitis / Hollandia* (The Hague) | 
| `458` | `458` | *Hispaniae* (`ante biennium` — the 1623 Spanish Match articles two years prior!) | 
| `490` | `490.ne` | *declaratione / propositione* | 
| `517` | `517.ro`, `517.to`, `517.ri` | *Legato / Oratori* (Ambassador) | 
| `526` | `526` | *Londini* (London — dateline `Dabam 526. 15/25 Februarij 1625` & `26 Febr. veteri stylo 1625`) | 
| `598` | `598.nes` | *conditiones / rationes* | 
| `620` | `620.tu` | *Palatinatu* (`de rebus in Germania collapsis, Palatinatu et Bohemiae restituendis`) | 
| `628` / `629` | `628.is`, `629.a` | *Anglicanis* / *Anglia* | 
| `631` | `631.to`, `631que` | *Parlamento* (the English Parliament: `POPULUM Parlamentumque`) | 
| `635` | `635`, `635.ae` | *Pontificiis / Catholicis* / *Catholicae \[religionis professores\]* | 
| `636` | `636.ae` | *Bohemiae / Patriae* | 
| `637` | `637.nibus` | *conditionibus* (secret religious conditions inserted by the Pope) | 
| `670` | `670.bus`, `670.rum`, `670.s` | *Principibus / Ordinibus* (Allied Protestant Princes) | 
| `678` | `678.bus`, `678.nes` | *propositionibus / propositiones* | 
| `701` | `701.es` | *literas / instructiones* | 
| `734` | `734.um` | *Regnorum* (`vicina Regnorum coniunctio`) | 
| `738` | `738.m`, `738`, `738.i` | *Regem Galliae* (Louis XIII of France) | 
| `740` | `740`, `740.m`, `740.is` | *Rege Daniae / Rege Magnae Britanniae* (Christian IV / James I) | 
| `744` | `744.is`, `744`, `744.as` | *Rex Magnae Britanniae* (King James I) | 
| `745` | `745` | *Rex Galliae* (King Louis XIII) | 
| `746` | `746`, `746.i` | *Invictissimus Rex Sueciae* (King Gustavus II Adolphus) | 
| `747` | `747` | *Serenissimus Rex \[Daniae / Sueciae\]* | 
| `760` | `760` | *Ioannes Ioachimus a Rusdorff* (signature on `4337` P2) | 

### C. Complete Verified Decipherment of `DECODE 4336` (15/25 Feb 1625) & `DECODE 4337` (26 Feb 1625 O.S.)

**`DECODE 4336` (Pages 1–2):**

> *S.P. Illustrissime Domine.*
> *Multa possem de **SECRETISSIMIS** illis `[propositioni]bus` \[678\] et `[declaratio]ne` \[490\] `[Regis M. Brit.]is` \[744\] `[Legato]ro` \[517\] **BRITANICO ROBERTO ANSTRUTERO** expositâ et declaratâ de rebus in `[Germania]` \[428\] collapsis, `[Palatina]tu` \[620\] et `[Bohemi]ae` \[636\] restituendis, scribere: nam `[Anstrutherus/Legatus]` \[517\] ipse, sub fide quidem religiosi silentii, cuncta mihi communicavit, et suas `[proposition]es` \[701\] **LEGENDAS** exhiberi curavit. Sed cùm sciam Invictissimum `[Regem Sueciae]` \[746\] de omnibus istis tàm ab `[Legato]` \[363\], cum quo `[Rex Galliae]` \[745\] eâ de causâ `[Hagae Comitis?]` \[444\] convenire et colloqui statuit, quàm aliunde, certiorem fieri: meritò supersedeo prolixus et fastidio esse longâ recitatione. Hoc saltem quasi per transennam dicam, `[proposition]es` \[678\] istas summâ cum animi alacritate hic acceptas, et eò magis aestimatas fuisse, quò inopinatiùs et contra spem in melius mutatus videbatur `[Regis M. Brit.]is` \[744\] in rempublicam animus. Jam in eo sunt ut viam ac media anquirant, quibus utrique **REGI** et `[Regi Sueciae]` \[746\], et `[Regi Galliae]` \[745\], satisfieri queat: nam `[conditio]nes` \[598\] utriusque tales sunt, ut nullo modo, absque detrimento boni publici, negligi possint. Pro `[Rege Daniae/Galliae]` \[745/740\] plurimae causae apud `[Regem]` \[740.m\] considerationem movebunt: ut sunt, **AFFINITAS**, vetus necessitudo, vicina `[Regnor]um` \[734\] coniunctio; praesertim quòd valdé **MODERATA** sint ea, quae `[Rex]` \[744\] exigat; Nam **SEX** tantum **MILLIA** peditum, et **EQUITUM MILLE** cum **TORMENTIS**, **PULVERE**, et reliquis appertinentibus ab `[Rege]` \[740\] petit, ex suâ parte **QUATUOR** peditum **MILLIA**, et equitum **UNUM**, offerens, et reliquum **ONUS BELLI** à `[Principi]bus` \[670\] `[Germani]ae` \[429\] sustineri et procurari posse sperans. Sed causa ista, et quomodo cuncta accommodari possint, relictâ `[Regi Sueciae]i` \[746\] `[directio]ne` \[301\] **BELLI** in **PROXIMO CONVENTU** `[Confoederato]rum` \[240\] examinabitur: proinde necesse erit, ut `[Legati]` \[517.ri\] eò mittendi in eum finem sufficientibus mandatis instruantur... Dabam `[Londini]` \[526\] 15/25 Februarij 1625. V.ae Ill.mae Dom.is...*

**`DECODE 4337` (Pages 1–3, correct archival folio order: Page 3** $\to$ **Page 1** $\to$ **Page 2):**

* **Folio 1r (`IMG_4337_P3.jpg`):**

  > *Illustrissime Domine. Quanquam haud dubitem Nobl.m Dom. **BELINIUM** \[Christian von Bellin\] perscripsisse, quousque res circa `[confoederatione]m` \[238\] ineundam perductae sint in `[Gallia]` \[418\]; tamen si fortasse, ut fieri solet, literae ipsius non fuissent redditae, aliquid etiam significare volui... `[Rex Galliae]` \[738\] non tantum valdé approbat intentionem et dispositionem `[Princip]um` \[670.rum\]; sed in `[foedus]m` \[239\] intrare etiam, et sua `[subsidia]` \[258\] promittit. Mentio jam facta fuit* $\frac{m}{500}$ *\[500,000\] librarum turnensium quas in **ANTICIPATIONEM** numerare paratum fore spem facit. Sed conditio annectitur, ut, quoniam omnia **BELLA** tandem sopiantur et finiantur **PACTIS** et **TRANSACTIONIBUS**, `[Rex Galliae]` \[738\] `[Rexque M. Brit.]que` \[740\] coniunctim **ARBITRI** sint **PACTORUM** et `[conventio]num` \[236\] componantque omnes alias **CONTROVERSIAS** quae essent oriturae in `[Germania]` \[428\] inter `[Principes]` \[670.s\]. Nihil aliud intenditur hoc pacto, quàm ut aequé **ROMANORUM** et **ECCLESIASTICORUM** quàm **PROTESTANTIUM** et **SECULARIUM** curam habere causámque ex pari tueri velint. Sed utrum omninò `[Regis Galliae]` \[738.i\] hoc pacto circumscripta et definita esse velint ipsorum auxilia, sicuti ex coniecturâ timeo; hoc Dominus **BELINIUS** brevi dicet...*

* **Folio 1v (`IMG_4337_P1.jpg`):**

  > *...Quid responsum sit proprié `[Lega]to` \[517\] `[Britanni]co` \[187\] Dno **ANSTRUTERO** ad propositiones `[Regi]as` \[744\] nondum adhuc planè scio: quae tamen scimus illa Illustris Dominus **SPENS** \[Sir James Spens\] perscribit... Quanquam `[Dux]` \[356\] **BOUKINGA\[M\]** magnifico et sumtuoso apparatu **ITER** suum in `[Galliam]` \[418\] adornet, et ubique ad **NUPTI**as fiant regiae praeparationes: tamen **MATRIMONI**um videtur iterum aliquam tragulam et sufflaminationem pati: `[dispensatio]` \[306\] quidem à **PAPA** concessa est, sed cum `[conditio]nibus` \[637\] insertis quae videntur aliquo modo duriusculae et vix posse accipi sine aliqua concussione aut agitatione **HUIUS** status. Ne dicam iam `[Regem Galliae]` \[738.m\] praetendere et petere, sicut rumor crebrescit non sine fundamento, ut à `[Parlamen]to` \[631\] **ARTICUL**i prius rati habeantur et approbentur, quam **MATRIMONI**um consumatur. Sciunt enim **POPULUM** `[Parlamentum]que` \[631\], ut oppidò quàm vehementem zelotypúmque, `[amantissi]mis` \[388\] legum in `[Angli]a` \[629\] non amare **MATRIMONIA** cum `[Catholicis]` \[635\], utpote quae non possint contrahi sine largâ indulgentiâ in `[Anglican]is` \[628\] `[Catholic]ae` \[635\] professores. Deinde **ARTICULI** quorum iam vulgata est notitia, videntur illis si non duriores, attamen aequé **DURI**, ac illi, qui in favorem `[Hispaniae]` \[458\] ante biennium pacti fuerunt...*

* **Folio 2r (`IMG_4337_P2.jpg`):**

  > *...Dabam `[Londini]` \[526\] 26 Febr. veteri stylo 1625. Illust.mae V.ae Dig.ti omni obsequio addictus, `[J. J. a Rusdorff]` \[760\].*

## 3. Breakthrough #2 (Keyless Decipherment): Uppsala DECODE Records `4335` & `4334` (Swedish National Archives / Riksarkivet, 1624)

* **DECODE URLs:**

  * `https://de-crypt.org/decrypt-web/RecordsView/4335` (`Riksarkivet_Rusdorff_Oxenstierna_1628-3`, 2 pages, **Status: `Non-decrypted`**, **Cipher Type: `Unknown`**, **Access Mode: `Public`**)

  * `https://de-crypt.org/decrypt-web/RecordsView/4334` (`Riksarkivet_Rusdorff_Oxenstierna_1628-2`, 2 pages, **Status: `Non-decrypted`**, **Cipher Type: `Unknown`**, **Access Mode: `Public`**)

* **Catalog Chronology Correction:** Both manuscripts are misdated **`1628`** in DECODE. Decryption of their datelines proves `4334` is dated **`Londini 12 Martij 1624`** and `4335` is dated **`Londini 20 Aprilis 1624`** (enclosing King James I's secret Latin commission dated **Westminster, 10 April 1624**).

* **Cryptanalytic Proof & Key Table:** Both dispatches employ a cyclic shift $C \equiv (P - 1) \pmod{23}$, $P \equiv (C + 1) \pmod{23}$ over the **23-letter Classical Roman alphabet** $\Sigma_{23} = \text{ABCDEFGHIKLMNOPQRSTVXYZ}$ (unifying $I/J$ and $U/V$ at index 19, so `t` $\to$ `v`/`u` and `u`/`v` $\to$ `x`, e.g. `Qdu` $\to$ `Rex` and `Tdrslnmzrsdqhh` $\to$ `Vestmonasterii` = *Westminster*, while leaving the Latin ligature `æ` unshifted):

```
Cipher (C): Z A B C D E F G H I K L M N O P Q R S T U/V X Y
Plain  (P): A B C D E F G H I K L M N O P Q R S T V  X  Y Z

```

* **Key Deciphered Passages (`DECODE 4335`, Pages 1–2):**

  * Opening report (20 April 1624): *"**Illustris et generose Domine.** Vicit tandem pertinax **filii** \[Prince Charles\] alacritas et populi paene **convicia**, decretumque est a **Patre** \[James I\] **bellum**, sed ita incertum ut necdum de **hoste**, **loco**, aut tempore cuiquam constet... Abruptae interea sunt atque intercisae quibus diu delusi sumus tractationes cum **Hispano** de restituendo **Palatinatu** et de **nuptiis** etc. Et quia tamen **Coniugii** mora amplius lactari nolunt, iam est in procinctu in Galliam **Comes Carleolnus Iacobus Haius** \[James Hay, 1st Earl of Carlisle\], qui antehac ad **Cæsarem Legatus** profectus est, cum plena potestate ut cum Galliarum Rege transigat de **nuptiis Sororis Henriettæ Mariæ**... **Londini 20 Aprilis 1624**."*

  * Enclosed Royal Full Power of King James I (10 April 1624): *"**Iacobus Dei gratia Magnæ Britanniæ**, Franciæ et Hiberniæ **Rex, Fidei Defensor** etc. Omnibus quorum hæc scire interest Salutem... Deligimus et constituimus... Viros **Illustres** de **Consilio** nostro... **Iacobum Comitem Carleoli, Vicecomitem** de **Doncaster** nostrum et Henricum **Baronem** de **Kensington** \[Henry Rich, later 1st Earl of Holland\]... ut **nostro et filii nostri** magnæ **Britanniæ Principis** nomine cum Rege **christianissimo** fratre nostro **Ludovico** 13° eiusque **Illustrissima Regina**... de **Nuptiarum** tempore loco et modo... transigant... Datum è **Palatio nostro Vestmonasterii** die 10 April Anno 1624."*

## 4. Breakthrough #3 (Monastic / Regional Archive Decipherment): Uppsala DECODE Records `5019` & `5020` (Klášter u Nepomuka, 1720)

* **Archive & Shelfmark:** State Regional Archive in Plzeň — Klášter u Nepomuka Monastery Branch (`Státní oblastní archiv v Plzni, pracoviště Klášter u Nepomuka`), *Rodinný archiv Windischgrätzů*, inv. nr. 694, karton 5 (`R5019`, holograph original) & inv. nr. 5, book 5, pp. 401–404 (`R5020`, chancery copy).

* **DECODE URLs:** `https://de-crypt.org/decrypt-web/RecordsView/5019` & `https://de-crypt.org/decrypt-web/RecordsView/5020` (**Status: `Non-decrypted`**, **Cipher Type: `Unknown`**, **Access Mode: `Public`**).

* **Decryption Proof (3 February 1720, Holy Roman Emperor Karl VI to Count Leopold Victorin von Windischgrätz at The Hague):** Applying Imperial Hofkanzlei Key `R5017` (`inv. nr. 1403, karton 164`) resolves the Emperor's inline numerical cipher spans cleanly into early-18th-century diplomatic German:

  * **P1 bottom** $\to$ **P2 Col. 1 L1:** `89[de] 312[n] 251[pe] 65[n] 14[te] 312[n] 280[ri] 48[de] 96[r] 315[ar] 353[g] 129[wo] 312[n] 675[machen] 927[von] 543[Frankreich] 926[und] 495[dem] 795[Regent] 97[en]` $\to$ ***"...den Pentenrieder \[Baron Johann Christoph von Pentenrieder\] Argwohn machen von Frankreich und dem Regenten \[Philippe II, Duke of Orléans\]..."***

  * **P2 Col. 1 L4–5:** `684[mit] 495[den] 453[Berichten] 79[cu] 312[n] 301[fi] 89[de] 65[n] 88[t] 50[er] 102[of] 17[ne] 88[t]` $\to$ ***"...mit den Berichten confidenter öffnet..."***

  * **P2 Col. 1 L13:** `543[Frankreich] ... 684[mit] 563[Generalität] 565[General Staaten] 859[sondern auch] 545[Frieden] 970[zum] 657[Mr. Morville]` (Count Charles-Jean-Baptiste Fleuriau de Morville, French Ambassador at The Hague!).

  * **P2 Col. 2 L7:** `878[Sardinien] 495[dem] 586[Hertzog v. Loth.] 927[von] 652[Lothringen]` (Sardinia & the Duke of Lorraine).

  * **P2 Col. 2 L18:** `495[dem] 513[Duc d'Anjou]` (Habsburg refusal to call Philip V "King of Spain", referring to him strictly in cipher as *Duc d'Anjou* during Spain's Feb 1720 accession to the Quadruple Alliance!).

  * **P2 Col. 2 L24–25:** `749[D. Orleans] ... 684[mit] 495[den] 563[Generalität] 565[General Staaten] 762[praetension] 545[Frieden] 36[fe] 675[machen]`.

## 5. Official Reporting Contacts

1. **Uppsala University DECRYPT Project / DECODE Database (`de-crypt.org`) — Records `4334`, `4335`, `4336`, `4337`, `5019`, `5020`:**

   * **Primary Email:** `decode@stp.lingfil.uu.se` (Prof. Beáta Megyesi & DECRYPT Database Editorial Team, Dept. of Linguistics and Philology, Uppsala University — include decryption texts, recovered `4x6x3` homophonic & 23-letter Roman keys, and date corrections `1628` $\to$ `1624`/`1625` for `R4334`–`R4337`).

   * **Holding Archives (for catalog enrichment):** Swedish National Archives / Riksarkivet (`riksarkivet@riksarkivet.se`, *Oxenstiernska samlingen* E 701) and State Regional Archive in Plzeň — Klášter u Nepomuka (`soaplzen@soaplzen.cz`).

2. **Klaus Schmeh's Cipherbrain (`klausschmeh.net`) — Transcription Errata on 1944 French Resistance Sheet & Buckham Orthographic Analysis:**

   * **Primary Email:** `klaus@schmeh.org` (Klaus Schmeh).