# Open Silk Road & East Asian Rare Texts Corpus (v1.1.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25128423.svg)](https://doi.org/10.5281/zenodo.25128423)


**Author & Maintainer:** Jason Yao (Independent Researcher)  
**License:** CC BY 4.0 (Data & Editions) / MIT (OpenCV & IIIF Scripts)  
**Permanent DOI:** [10.5281/zenodo.25128423](https://doi.org/10.5281/zenodo.25128423) (Concept) / [10.5281/zenodo.25128424](https://doi.org/10.5281/zenodo.25128424) (v1.0.1)

## Overview
An open-source philological, codicological, and computer-vision forensics repository dedicated to first-hand discoveries, cross-shelfmark joins, and systematic metadata errata across five public international digital archives (no login required, 100% reproducible via IIIF / OpenAPI):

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

## Repository Structure
- `datasets/bl_idp_verified_errata_core.csv` — Machine-readable table of UUIDs, shelfmarks, bug categories, OpenCV measurements, and philological identifications.
- `scripts/idp_woodslip_ruler_cv.py` — Reproducible IIIF v3 metric ruler & slip bounding-box calibration script.
- `editions/Jiegenfang_Suanfa_Jieyao_Critical_Summary.md` — Critical guide & key transcriptions of *Jiegenfang Suanfa Jieyao*.
- `editions/ITKC_Rare_Ming_Qing_Fragments.md` — Critical edition & vernacular translation of rare Ming–Qing fragments in Korean collections.
- `datasets/kyoto_rb00023161_structural_and_textual_errata.csv` — 26-entry codicological, structural, and paleographic errata dataset for Kyoto University `RB00023161`.
- `editions/Kyoto_RB00023161_Qimen_Tongzong_Daquan_Full_12Juans.md` — Unabridged 264-page (12-*juan*) Simplified Chinese transcription, 1,062 `[校按]` notes, and modern vernacular decipherment.
- `editions/Kyoto_RB00023161_Non_Divination_Compendium.md` — Complete 36-section verbatim extraction of non-divination instrument craft, arsenical metallurgy, sonic mantras, and tactical protocols.
- `editions/Kyoto_RB00023161_Three_Way_Collation_Report.md` — Three-way internal and external philological cross-validation report.
- `scripts/qimen_wooden_astrolabe.html` — Interactive zero-dependency 4-layer coaxial wooden astrolabe and dual-sided red/black pieces simulator.
- `plates/` — 12 high-resolution multi-band forensic plates and 1:1 paleographic zoom crops (zero EXIF).
