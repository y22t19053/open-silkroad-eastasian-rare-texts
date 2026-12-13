# Open Silk Road & East Asian Rare Texts Corpus (v1.3.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25128423.svg)](https://doi.org/10.5281/zenodo.25128423)


**Author & Maintainer:** Jason Yao (Independent Researcher)  
**License:** CC BY 4.0 (Data & Editions) / MIT (OpenCV & IIIF Scripts)  
**Permanent DOI:** [10.5281/zenodo.25128423](https://doi.org/10.5281/zenodo.25128423) (Concept — always resolves to latest release) / [10.5281/zenodo.25128424](https://doi.org/10.5281/zenodo.25128424) (v1.0.1) / [10.5281/zenodo.25130547](https://doi.org/10.5281/zenodo.25130547) (v1.1.0) / [10.5281/zenodo.25134280](https://doi.org/10.5281/zenodo.25134280) (v1.2.0)

## Overview
An open-source philological, codicological, and computer-vision forensics repository dedicated to first-hand discoveries, cross-shelfmark joins, and systematic metadata errata across eight public international digital archives (no login required, 100% reproducible via IIIF / OpenAPI):

1. **Track A — British Library & Berlin Turfan IDP Manuscripts & Blockprints (56 Verified Items):**
   - **3-Piece Khara-Khoto Woodblock Join:** `Or.12380/2722` + `Or.12380/686` + `Or.12380/2723` identified as a single double-bordered 13-character/line Song woodblock edition of Fatian's *T19n0937* (misclassified as unattributed handwritten manuscripts in IDP).
   - **Unrecorded Dunhuang & Khara-Khoto Texts:** `Or.8210/S.9945` (Lingtu Monastery *Poṣadha* ordination ritual), `Or.12380/3878` (*T32n1676* woodblock print with unrecorded Pure Land colophon verse + uncatalogued 7-character **Tangut** wooden roller tag on Canvas 2), `Or.8210/S.9987B` (180°-inverted Tang copy of *Zhuangzi* Ch. 21 preserving pre-Song variants without 者, plus red-punctuated *Physiognomy Manual* on verso), `Or.8212/720` (Mazar Tagh Tang ritual manual), `Or.12380/2734` (uncatalogued Yuan bilingual Chinese / Uyghur-script Mongolian grain tax fragment).
   - **Berlin Turfan Re-identifications:** `Ch 693` (Daoist *neidan* four-cell table misclassified as a personal name list) and `Ch 3506` (woodblock almanac astronomically dated to **1154 CE / Jiaxu year**).

2. **Track B — British Library `Or.8211/*` Han Dynasty Dunhuang Woodslips & Wood-Shavings (`xueyi` 削衣, 31 Verified IIIF Manifests):**
   - First complete 8-character paleographic transcription of `Or.8211/1827` (`顼、究、轫、宿、桧、庞、走、顼`), misclassified by BL as `ink on paper`.
   - Detection of systematic BL IDP metadata bugs: 20 Dunhuang Maquanwan (`T.VI.b`, Stein Second Expedition 1906–08) items misassigned to `Stein 1900-01`; `Or.8211/35` (23.25 cm Han calendar slip) truncated to `2 centimetres`; 11 slips with swapped Recto/Verso frames and duplicate `Recto` labels.
   - Automated OpenCV metric-ruler pixel calibration tool (`scripts/idp_woodslip_ruler_cv.py`).

3. **Track C — Institute for the Translation of Korean Classics (`db.itkc.or.kr`) Rare & Banned Ming–Qing Texts (14 Items):**
   - First punctuated simplified-Chinese critical edition of surviving fragments of Jie Xiuran's (*介休然*) *Yangjiaoyuan* (*羊角源*, gravity/center-of-earth & rotational axis philosophy hidden via staged fire during the Qianlong Inquisition), Liu Jie's banned prophetic *Wuyun Miji* (*五云秘记*), Jin Shengtan's lost three-fold *mohou* (*末后*) commentary on Li Ying, lost dialect glosses from *Fengyue Xuzhi* (*风月须知*), and the 1780 Beijing *Mingshengtang* bookstore catalogue (attesting Zhu Yizun's lost painting history *Fenmo Chunqiu*).

4. **Track D — Japanese Public IIIF Rare Scientific & Medical Texts:**
   - **Tohoku University (`BID 100238506`, CC BY):** First digital critical edition of the Kangxi Jesuit algebra treatise *Jiegenfang Suanfa Jieyao* (*借根方算法节要*, 93 folios), preserving pre-1723 Cossic power nomenclature (`二平方` $x^4$, `上立方` $x^5$, `二上立方` $x^7$), printed Western `+`, `—`, `=` operators, and citations of the palace *Suanfa Yuanben*.
   - **National Archives of Japan (`303-0282`):** Multi-band optical penetration of the ink-censored copyist signature (`常陆〔弟子〕饭岛博长文`), cinnabar seal separation (`多纪氏藏书印`, `聿修堂印`, `绍翁`), and full transcription of Taki Mototane's (*柳沜*) 1820 autograph colophon on Lü Xiance's *Douzhen Youyou Xinshu* (*痘疹幼幼心书*).


5. **Track E — Kyoto University Kawai Bunko (`RB00023161`, Public Domain) Qing Military Manuscript *Qimen Tongzong Daquan* (《奇門統宗大全》, 8 Vols., 12 *Juan*, 264 Pages):**
   - **First Unabridged Full-Text Digital Edition (242,887 chars, 1,062 Paleographic Notes):** Uncovers an exclusive 1705–1790 Qing western-frontier military provenance (`代空野人 → 醉鶴老人 [1705] → 聖可王公 → 年羹堯 → 岳鍾琪 → 阿桂 [1764 Ili / 1771 Second Jinchuan Campaign with 溫福 / 1790 Preface]`) absent from printed *Siku*, *Gujin Tushu Jicheng*, and *Gugong* witnesses.
   - **Discrete Mathematical State Compression & Evolutionary Seam:** Reconstructs *Juan 1*'s 4-layer coaxial $\bmod\ 8$ rotating wooden astrolabe ($x \mapsto -x \pmod 8$ front/back inversion + 1-bit Boolean red/black Six-Jia/Six-Yi pieces) alongside *Juans 2–3 & 8–9*'s 1751 Center-5 Nine-Palace Flying (`中五通飛九宮`) system—documenting the incorporation of Six-Ren's *Taichang* (`太常`) as the 9th Flying Deception God (`九詐`, `p. 43`) and the transitional emergence of the 9th Central Gate (`九門` / `中五`, `p. 188`).
   - **Codicological Forensics:** Proves via continuous center-fold foliation (`卷九 四 → 五` on `p. 189`) and Vol. 6's cover TOC (`p. 169`) that 19 missing marriage/commerce items in *Juan 9* were lost in the Chinese exemplar prior to Joseon transcription; restores a 16-character column transposition (`p. 179`, cols. 7–8); decodes `p. 201b`'s cursive corruption (`東生魁欲 → 宮來克雖欲`) via `p. 202a`'s accidental eye-skip recopy; and extracts all 36 non-divination technical, metallurgical, and ritual sections verbatim.

6. **Track F — Wellcome Collection (`CC BY 4.0`) Chinese Printed-vs-Manuscript Batch Errata & *Shixian-li* Ephemeris Audit (78 Verified Items):**
   - **Systematic Miro Batch-Import Bug Resolved (74 Printed/Rubbing Records Mislabelled as Manuscripts):** Cross-auditing the Wellcome Catalogue API v2 against Hartmut Walravens (1994) and high-resolution IIIF scans proves that **71 out of 82 (`86.6%`)** works titled `Chinese manuscript ...` (plus **3** additional woodblock records titled `Chinese MS 11 (i)` / `Chinese map MS 98`) are printed Qing woodblock editions, Edo Japanese blockprints, late-Qing Shanghai lithographs (`bsw654c4`), Hong Kong movable-type imprints (`ehxpxevh`), typeset newspapers (`qmufkzaf`), or stone rubbings (`fs6z4udn`, `qvwpkpns`), while isolating the **11** genuine manuscripts (`ad3ygayb`, `nycrtg8a`, `mmwvgdq5`, `fzyw6u4c`, `kh9uehes`/`swj6a3b2`/`tn4npda2`, `buz8wxmf`, `rvzy8ekz` [mounted 180° upside-down on `L0020679`], `nszkhs7f`, `f7u5hcak`).
   - **Qing *Shixian-li* (`時憲曆`) Astronomical Dating & Modular Group ($\mathbb{Z}_{60}, \mathbb{Z}_{12}$) Bug-Hunting:** Dates undated online Canton two-colour woodblock almanacs `b4968g8k` (*Ta-ch'üan t'ung-shu*, *Lianguitang*) to **1854 CE (`咸豐四年甲寅`, leap 7th month)** and `mnx6a7k5` (*Ju-i chi-hsiang*, *Guixiantang*) to **1861 CE (`咸豐十一年辛酉`)**; uniquely locks `ezj9hexh` (`b20283520`) to **1856 CE (`1/601` years across `1500–2100 CE`)** while catching 3 printed solar-term errors on p. 4 (*Xiaohan*, *Lixia*, and impossible `Aug. 6` *Liqiu*); exposes block-cutter omission of Earthly Branch `未` ($S_{\text{text}} \setminus S_{\text{fig}} = \{\text{未}\}$) and squeezed `[4, 5, 7, 6]` month sequence on `b4968g8k` (`L0020845`), and catches 3-character stem-branch haplography `戊己亥` (omitting `戌` from `戊戌己亥`) at *Lidong* on `ru2wgufk` (`L0034736`).

7. **Track G — Early-Qing Missionary Mandarin Phonology (1703 Canton Woodblock) & Kangxi-Court Lexica/Astronomy Concordance (100 Verified Entries):**
   - **Bavarian State Library Munich (`Cod.sin. 29` / `bsb00074389`, Open IIIF):** Machine-readable phonological and colloquial grammar dataset (`55` entries) from Francisco Varo's 1703 Canton woodblock *Arte de la lengua Mandarina*, encoding the 5-tone diacritic system (`ù īn` 五音 with glottal-stop entering tone `[-ʔ]`), the earliest explicit Mandarin 3rd-tone & 4th-tone sandhi rules (`mài pìng` 買餅 `3+3 -> quasi 1+3` vs. `mài mái` 買賣 `3+4`), sharp-vs-rounded (`尖團分立`) minimal pairs (`kīun` 軍 vs. `sîun` 巡, `kiúen` 卷 vs. `ç'hiûen` 全), preserved velar nasal initial `*[ŋ-]`, and early-Qing colloquial sentences.
   - **Vatican Library Pure-Text Concordance (`Borg.cin.359`, `Borg.cin.503`, `Borg.cin.439` — Zero Image Redistribution):** 100% copyright-compliant pure-text concordance (`45` entries, zero image slices) covering the post-1705 unpublished *Chinese-Spanish Dictionary* (`Borg.cin.359`, including trans-Pacific Mexican Spanish gloss `atole` for `米粥`), *Lexicon Sinicum* (`Borg.cin.503` `P.a hablar` colloquial register items), and `Borg.cin.439` (`p. 5` French Jesuit Kangxi-court memorial documenting bilateral scientific exchange with the Paris *Académie Royale des Sciences*, resolving `紀訓` as Pierre Frapperie `樊繼訓` alongside Bouvet, Foucquet, Rhodes, Gollet, Parrenin, and Régis, plus the bound vernacular courtroom tale *Sima Mao Judging Cases in Yama's Court* `司馬貌斷獄` on `p. 91`).

8. **Track H — Uppsala University Library (`O okat. 86` & `O Rosén X:14`, Public Domain):**
   - Identifies Uppsala's uncatalogued and undated `"Chinesisk botanik och zoologie [O okat. 86]"` as a c. 1800–Dec 1847 Canton-export polychrome abridged album of Li Shizhen's *Bencao gangmu* 《本草綱目》 (consecutive Juan 18 entries 18.9–18.12 `番木鼈`, `馬兜鈴`, `榼藤子`, `預知子` with `乃仙棗之訛`, and Juan 43 `龍` & `鼉` *Alligator sinensis*), and supplies missing Manchu/Mongolian titles and *Svenska Mongolmissionen* provenance for `O Rosén X:14` (*Meng wen zhiyao* 蒙文指要).

9. **Track I — Cambridge University Library Unidentified Sanskrit Palm-Leaf Manuscripts (Pure-Text Identifications & Canvas Collation):**
   - Definitively identifies `MS Or.2354.6` (*Taittirīya Garbhiṇī-saṃskāra / Pitṛmedha Ājyahoma* manual per *Āgniveśyagṛhyasūtra* 3.10.3 & *Smṛtimuktāphala* p. 684), `MS Or.157.3` (**unreported 3rd extant Sanskrit witness of the Buddhist *Karmavibhaṅgasūtra*** matching `T. 81` 《分別善惡報應經》 + restoring misplaced Canvases 3–4 [Fol. 32]), and `MS Add.2249` (**unedited 28-*adhyāya* Nepalese Śaiva *Dhanurveda* redacted by the son of Babhruvarman**, Fol. `110v1–5`).

10. **Track J — NYPL `MssCol 948` Unidentified Medieval Estonian / Reval Parchments (`1331 – c. 1546`, Public Domain):**
    - Transcribes and identifies all 9 previously `"unidentified"` charters from the dispersed medieval *Revaler Ratsarchiv* (Tallinn), extending the collection's chronological span from `1345–1493` to `1331 – c. 1546`—anchored by `OversizeXX4 (1)`, the original sealed **3 March 1428 Roman Pantheon Definitive Sentence of the Papal Rota** closing the *Reval School Dispute* (*Der Revaler Schulstreit*), plus resolving the 1345 `"Bishop Godfredus"` joint-issuer reading on `58939896`.

11. **Track K — European Undeciphered Archival Ciphers (`DECODE 4334–4337 & 5019–5020`) & WWII `Sticky T52A` Verifier:**
    - Keyless *ab-initio* decipherment of Swedish National Archives (*Riksarkivet* E 701) `DECODE 4336 & 4337` ($4\times 6\times 3$ modular affine homophonic lattice + nomenclator, correcting `1628` misdating to **Feb 1625** London dispatches from J. J. von Rusdorff to Axel Oxenstierna) and `DECODE 4334 & 4335` ($\Sigma_{23}$ Classical Roman shift, correcting `1628` to **Mar–Apr 1624**, enclosing James I's secret Westminster marriage commission), plus Klášter u Nepomuka Monastery Archive (`SOA Plzeň`) `DECODE 5019 & 5020` (**3 Feb 1720** cipher instructions of Emperor Karl VI), with standalone Python verifiers.

## Repository Structure
- `datasets/bl_idp_verified_errata_core.csv` and `datasets/BL_IDP_Official_Submission.txt` (official 88-item BL IDP submission archive) — Machine-readable table of UUIDs, shelfmarks, bug categories, OpenCV measurements, and philological identifications.
- `scripts/idp_woodslip_ruler_cv.py` — Reproducible IIIF v3 metric ruler & slip bounding-box calibration script.
- `editions/Jiegenfang_Suanfa_Jieyao_Critical_Summary.md` — Critical guide & key transcriptions of *Jiegenfang Suanfa Jieyao*.
- `editions/ITKC_Rare_Ming_Qing_Fragments.md` — Critical edition & vernacular translation of rare Ming–Qing fragments in Korean collections.
- `datasets/kyoto_rb00023161_structural_and_textual_errata.csv` — 26-entry codicological, structural, and paleographic errata dataset for Kyoto University `RB00023161`.
- `editions/Kyoto_RB00023161_Qimen_Tongzong_Daquan_Full_12Juans.md` — Unabridged 264-page (12-*juan*) Simplified Chinese transcription, 1,062 `[校按]` notes, and modern vernacular decipherment.
- `editions/Kyoto_RB00023161_Non_Divination_Compendium.md` — Complete 36-section verbatim extraction of non-divination instrument craft, arsenical metallurgy, sonic mantras, and tactical protocols.
- `editions/Kyoto_RB00023161_Three_Way_Collation_Report.md` — Three-way internal and external philological cross-validation report.
- `scripts/qimen_wooden_astrolabe.html` — Interactive zero-dependency 4-layer coaxial wooden astrolabe and dual-sided red/black pieces simulator.
- `datasets/wellcome_walravens_chinese_errata_full.csv` — 78-item metadata, orientation, and astronomical collation errata dataset for Wellcome Collection Chinese holdings.
- `editions/Wellcome_Collection_Official_Errata_Report_EN.md` — Official English cataloguing & codicological errata report for Wellcome Collection.
- `scripts/wellcome_almanac_ephemeris_and_divination_audit.py` — Zero-dependency Python 3 Qing *Shixian-li* (`定朔`/`定氣`) ephemeris & $\mathbb{Z}_{60}/\mathbb{Z}_{12}$ modular group verifier.
- `datasets/1703_Mandarin_Phonology_and_Lexicon.csv` — 55-entry machine-readable phonology, tone-sandhi, and colloquial syntax dataset from Munich BSB `Cod.sin. 29` (1703 Canton woodblock).
- `datasets/Vatican_BorgCin359_503_439_PureText_Concordance.csv` — 45-entry pure-text bilingual lexical & Kangxi-court astronomical concordance (`Borg.cin.359`, `Borg.cin.503`, `Borg.cin.439`; zero image redistribution).
- `plates/` — 15 high-resolution multi-band forensic plates and 1:1 paleographic/woodblock zoom crops (zero EXIF; strictly open-IIIF / CC BY 4.0 / Public Domain sources).
