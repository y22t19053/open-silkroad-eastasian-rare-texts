# Official Cataloguing & Codicological Errata Report: Chinese Printed Works Mislabelled as Manuscripts and Chronomantic Table Collation in Wellcome Collection

**Submitted to:** Collections Information & Library Enquiries Team, Wellcome Collection (`collections@wellcomecollection.org`, `library@wellcomecollection.org`)
**Permanent Open-Access Archive:** `https://github.com/y22t19053/open-silkroad-eastasian-rare-texts` (Zenodo Concept DOI: `10.5281/zenodo.25128423`)  
**Author:** Jason Yao (Independent Researcher)  
**Date:** 2026-12-13  
**Dataset & Verification Script License:** CC BY 4.0 (Data & Report) / MIT (Verification Code)  
**Companion Machine-Readable Dataset:** `wellcome_walravens_chinese_errata_full.csv` (78 Verified Records)

## 1. Executive Summary

A systematic cross-audit of the Wellcome Collection Catalogue API v2 (`query=Walravens`, `ORIENTAL COLLECTIONS: CHINESE`, `Chinese manuscript`, and `Chinese MS`) against Hartmut Walravens's *Catalogue of Chinese Books and Manuscripts in the Library of the Wellcome Institute for the History of Medicine* (London, 1994; Wellcome `b20086040`) and live IIIF high-resolution images (`CC BY 4.0`) identified **78 actionable metadata, orientation, and textual collation errata**:

1. **74 Printed or Rubbing Records Falsely Titled as Manuscripts (`71` titled `Chinese manuscript ...` + `3` titled `Chinese MS ...` / `Chinese map MS ...`)**:
   - Out of **82** Catalogue API records whose main title begins with `Chinese manuscript ...`, **71 (`86.6%`)** are not manuscripts. Direct inspection of center-fold fish-tails (*yuwei* 魚尾), carved publisher colophons, movable-type/lithographic frames, and Walravens (1994) confirms that a legacy Miro image-import script mechanically prepended `"Chinese manuscript "` to romanized titles across the Oriental Chinese sequence (`L0020651`–`L0020887` and `L0050516`–`L0050541`).
   - An additional **3** Miro records (`xhrx3zyq` / `L0050710`, `mugxatgn` / `L0050711`, and `p885ayp5` / `L0025691`) carry `"Chinese MS 11 (i)"` and `"Chinese map MS 98"` in their titles despite being Qing woodblock prints (*T'u-chu pa-shih-i Nan-ching pien-chen* 圖註八十一難經辨真 and the 1842 woodblock reprint of Li Zhaoluo's *Huang-ch'ao i-t'ung yü-ti ch'üan-t'u* 皇朝一統輿地全圖).
   - Affected media span **Qing Chinese woodblock prints** (including two-colour red/black Canton almanacs), **Edo Japanese woodblock editions** (`nz6qqsrn` [1729], `xtfqnjmp` [1826]), **late-Qing Shanghai lithographs** (`bsw654c4` [1895], `j9mxwhwr`), **Hong Kong metallic movable-type printing** (`ehxpxevh` [1853]), **mounted stone stele rubbings** (`fs6z4udn`, `qvwpkpns`), and a **1911 typeset Manchurian pneumonic plague newspaper** (`qmufkzaf`, *Fang-i kuan-pao* 防疫官報).
2. **Missing Exact Imprint Dates on Digitized Canton Woodblock Almanacs**:
   - `b4968g8k` (`WALRAVENS NO. 126`, Miro `L0020845`, erroneously titled `Chinese manuscript Ta-ch'uan t'ung-shu`, online `production: []`): Identified as the **1854 (`咸豐四年甲寅`, intercalary 7th month)** Canton commercial woodblock almanac *Ta-ch'üan t'ung-shu* (大全通書) published by **Lien-kuei-t'ang** (粵東西湖街聯桂堂曆家字號, cover motto 一本萬利).
   - `mnx6a7k5` (`WALRAVENS NO. 123`, Miro `L0020844`, erroneously titled `Chinese manuscript Ju-i chi-hsiang`, online `production: []`): Identified as the **1861 (`咸豐十一年辛酉`)** Canton commercial woodblock almanac *Ju-i chi-hsiang* (如意吉祥) issued by **Hui-ching-t'ang / Kuei-hsien-t'ang** (center-fold on `L0020844` explicitly prints `羊城八景·三·桂賢堂真本`).
3. **180° Inverted IIIF Scan & Missing 1837 Date on Genuine Geomancy Manuscript**:
   - `rvzy8ekz` (`WALRAVENS NO. 173`, Miro `L0020679`, *Yü-chi-ching t'ung-han-ching chen-cheng hsü* 玉尺經通函經真正序): Confirmed genuine handwritten *fengshui* (*yangji* 陽基) manuscript with postface dated **1837 (`道光丁酉`)**, but **IIIF image `L0020679` is mounted 180° upside-down** (all architectural plan labels `前堂/天井/中堂/後堂` and caption `天罡瀉大王函成法陽基剪作之圖` are inverted).
4. **11 Confirmed Genuine Manuscripts Retained (`Do Not Reclassify as Prints`)**:
   - To prevent over-correction during batch updates, our audit explicitly isolates the **11** `Chinese manuscript ...` records that are authentic handwritten or hand-painted works and should retain manuscript status: `ad3ygayb` (`Wal. 13`), `nycrtg8a` (`Wal. 14`), `mmwvgdq5` (`Wal. 48`), `fzyw6u4c` (`Wal. 66`), `kh9uehes` / `swj6a3b2` / `tn4npda2` (`Wal. 103`, *Yün-nan ying-chih Miao-Man t'u-ts'e*), `buz8wxmf` (`Wal. 144`, Daoist liturgical MS *K'ai-ch'i fa-tsou chin-k'o*), `rvzy8ekz` (`Wal. 173`, geomancy MS — rotate 180°), `nszkhs7f` (`Wal. 182`, 1721 coin album), and `f7u5hcak` (`L0001143`, hand-painted Spleen Meridian chart).

## 2. Representative High-Priority Cases

| Work ID | Miro / Sierra ID | Current Online Title | Verified Physical Medium & Imprint | Key Visual / Codicological Proof on Wellcome IIIF |
| :--- | :--- | :--- | :--- | :--- |
| `b4968g8k` | `L0020845` | `Chinese manuscript Ta-ch'uan t'ung-shu` | 1854 (`咸豐四年`) Canton woodblock almanac (*Lien-kuei-t'ang*) | Carved woodblock borders, center-fold `掌中·一`, printed talismans & modular branch tables |
| `mnx6a7k5` | `L0020844` | `Chinese manuscript Ju-i chi-hsiang` | 1861 (`咸豐十一年`) Canton woodblock almanac (*Kuei-hsien-t'ang*) | Center-fold explicitly carved `羊城八景 [魚尾] 三 桂賢堂真本` (*Authentic Edition of Guixiantang*) |
| `haum3e3b` | `L0020652` | `Chinese manuscript Yu-t'ien Wang Ch'ing-jen chu.` | 1849 (`道光二十九年`) *Chin-ling Wen-ying-t'ang* woodblock print of Wang Qingren's *I-lin kai-ts'o* (醫林改錯) | Woodblock anatomical plates (`胃府禮頁`), double borders, carved Song-style script |
| `cfa5zhut` | `L0020839` | `Chinese manuscript Chin-hua miao` | Woodblock leporello temple-oracle prescription book (金華廟仙方) | Every slip carries carved block-cutter colophon `賈詠笙敬刊` (*Respectfully carved by Jia Yongsheng*) |
| `bsw654c4` | `L0020817` | `Chinese manuscript Pi-ts'ang I-shu chu-yu shih-san k'o` | 1895 (`光緒乙未`) *Shang-hai shu-chü* pocket lithograph (石印本) | Uniform lithographic border, fish-tail center-fold `祝由科·十二` |
| `pwbhcjyn` (+6) | `L0050531`–`537` | `Chinese manuscript, number 45` (7 records) | Qing *Erh-yu-t'ang* woodblock edition of *Yin-hai ching-wei* (銀海精微) | Yellow woodblock cover (`L0050531`) explicitly carved `二酉堂藏板` (*Woodblocks held by Eryoutang*) |
| `cbfssnzc` (+6) | `L0050516`–`521`, `612` | `Chinese manuscript, number 10i` (7 records) | 1867 (`同治六年`) *Hai-ch'ing-lou* woodblock edition of *T'u-chu Mai-chüeh pien-chen* | Center-fold on `L0050516` carved `圖註脉訣序 [魚尾] 一 海青樓` |
| `xhrx3zyq` (+1) | `L0050710`–`711` | `Page 1 of Chinese MS 11 (i)` (2 records) | Qing woodblock edition of *T'u-chu pa-shih-i Nan-ching pien-chen* | Center-fold on `L0050710` carved `圖註難經 [魚尾] 卷之一 一` |
| `rvzy8ekz` | `L0020679` | `Chinese manuscript Yu-chi-ching t'ung-han-ching...` | Genuine 1837 (`道光丁酉`) handwritten geomancy manuscript | Authentic MS, **mounted 180° upside-down** on IIIF `L0020679`; online record omits 1837 date |

## 3. Mathematical & Astronomical Collation Notes on Digitized Almanacs and Chronomancy Charts

Programmatic verification using Qing *Shixian-li* (時憲曆) true-solar-longitude ($\lambda_\odot = 15^\circ k$) and true-conjunction ($\lambda_{\text{moon}} = \lambda_\odot$) ephemerides alongside $\mathbb{Z}_{60} / \mathbb{Z}_{12}$ modular group checks uncovered three original woodblock/typeset defects valuable for scholarly collation notes:

1. **`b4968g8k` (`L0020845`, 1854 *Ta-ch'üan t'ung-shu*, leaf `掌中·一`)**:
   - In the 3rd-month column (`三月生人`), the bottom directional-taboo formula specifies **5** afflicted Earthly Branches (`子、寅、午、未、申方位`), whereas the woodblock human-body diagram directly above carves only **4** branch labels (`午` at head, `子` at hip, `申、寅` at right leg), **omitting `未`** ($S_{\text{text}} \setminus S_{\text{fig}} = \{\text{未}\}$) and leaving the figure's anatomical left arm unlabelled.
   - In the adjacent 2nd-month column (`二月生人`), the block-cutter carved `係四五七月修造`, omitted `六`, and squeezed a half-height `六` beneath `七`, yielding the non-monotonic sequence `四、五、七、﹝六﹞月`.
2. **`ru2wgufk` (`L0034736`, circular chronomancy chart *Chen-chiu pi-chi chih t'u* 針灸避忌之圖)**:
   - On the inner Eight-Solar-Term *Taiyi* (太一徙宮) ring, whereas *Lichun* (`戊寅己丑`), *Lixia* (`戊辰己巳`), and *Liqiu* (`戊申己未`) each print 4 characters forming two valid $\mathbb{Z}_{60}$ stem-branch days, *Lidong* (NW / *Qian* palace) prints only **3 stem-branch characters** (`戊己亥`) across the three radial columns `右足應 / 立冬其日 / 戊己亥`, omitting `戌` by orthographic haplography after `戊` (corrupted from `戊戌己亥`) and leaving the Yang stem `戊` unattached to any branch.
3. **`ezj9hexh` (`b20283520`, *An Anglo-Chinese Calendar for 1856*, Canton, Benjamin Hobson's annotated copy)**:
   - Blind lunisolar matching of its printed new-moon dates (`M12=Jan 8 [29d]`, `M1=Feb 6 [30d]`, `M2=Mar 7 [29d]`, `M3=Apr 5 [29d]`, `M4=May 4`) uniquely locks the almanac to **1856 CE (`咸豐六年丙辰`)** out of all 601 years in `1500–2100 CE`.
   - True *Shixian-li* solar-longitude computation exposes **3 erroneous solar-term dates** on p. 4 (canvas 5): *Xiaohan* (`小寒`, $285^\circ$) printed `Jan. 5` vs. true `Jan. 6 09:39`; *Lixia* (`立夏`, $45^\circ$) printed `May 6` vs. true `May 5 16:25` (leap-year Feb 29 shift omitted); and *Liqiu* (`立秋`, $135^\circ$) printed `Aug. 6` vs. true `Aug. 7 17:29` (*Liqiu* never falls on August 6 in any year between 1800 and 1900).
