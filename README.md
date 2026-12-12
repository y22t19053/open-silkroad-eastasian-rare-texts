# Open Silk Road & East Asian Rare Texts Corpus (v1.0.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25128423.svg)](https://doi.org/10.5281/zenodo.25128423)


**Author & Maintainer:** Jason Yao (Independent Researcher)  
**License:** CC BY 4.0 (Data & Editions) / MIT (OpenCV & IIIF Scripts)  
**Permanent DOI:** [10.5281/zenodo.25128423](https://doi.org/10.5281/zenodo.25128423) (Concept) / [10.5281/zenodo.25128424](https://doi.org/10.5281/zenodo.25128424) (v1.0.1)

## Overview
An open-source philological, codicological, and computer-vision forensics repository dedicated to first-hand discoveries, cross-shelfmark joins, and systematic metadata errata across four public international digital archives (no login required, 100% reproducible via IIIF / OpenAPI):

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

## Repository Structure
- `datasets/bl_idp_verified_errata_core.csv` — Machine-readable table of UUIDs, shelfmarks, bug categories, OpenCV measurements, and philological identifications.
- `scripts/idp_woodslip_ruler_cv.py` — Reproducible IIIF v3 metric ruler & slip bounding-box calibration script.
- `editions/Jiegenfang_Suanfa_Jieyao_Critical_Summary.md` — Critical guide & key transcriptions of *Jiegenfang Suanfa Jieyao*.
- `editions/ITKC_Rare_Ming_Qing_Fragments.md` — Critical edition & vernacular translation of rare Ming–Qing fragments in Korean collections.
- `plates/` — 9 high-resolution multi-band forensic plates and 1:1 paleographic zoom crops.
