# Parent Name Extractor — Test Report

## 1. Unit, Determinism, Web API & Performance Tests
- **Normalization, Master Reference Corpus & Status Rules**: **PASS**
- **Determinism**: **PASS**
- **51,250-Row Benchmark**: **PASS** in **0.244s**
- **Flask Web App End-to-End Tests** (default Needs Review filter, Accept all Standalone, inline edit, Excel download): **PASS**

## 2. Test 1 — `Unique_agent_names.xlsx` (Discovery Mode, No Master List)
- **Total rows:** 205
- **Exact string match rate (vs Column B raw strings):** 58.54%
- **Normalized match rate (ignoring punctuation/case differences):** 80.00% (164/205)

### Remaining Mismatches (41 rows)

| Row | Agent Name | Extracted Parent Name | Expected Group Name (Col B) | Status | Match Reason |
|---:|---|---|---|---|---|
| 13 | `ALL LINK LOGISTICS LTD` | `ALL LINK LOGISTICS` | `ALL LINK LOGISTICS LTD` | Family found | shared prefix: ALL LINK LOGISTICS |
| 14 | `ALL-LINK LOGISTICS (GUANGZHOU) CO.,LTD` | `ALL LINK LOGISTICS` | `ALL LINK LOGISTICS LTD` | Family found | shared prefix: ALL LINK LOGISTICS |
| 15 | `ALL-LINK LOGISTICS (JIANGSU)CO.,LTD` | `ALL LINK LOGISTICS` | `ALL LINK LOGISTICS LTD` | Family found | shared prefix: ALL LINK LOGISTICS |
| 17 | `AOF CARGO LOGISTICS CO.,LTD.` | `AOF CARGO LOGISTICS` | `AOF CARGO LOGISTICS CO.,LTD.` | Family found | shared prefix: AOF CARGO LOGISTICS |
| 18 | `AOF CARGO LOGISTICS NINGBO CO.,LTD.` | `AOF CARGO LOGISTICS` | `AOF CARGO LOGISTICS NINGBO CO.,LTD.` | Family found | shared prefix: AOF CARGO LOGISTICS |
| 24 | `BROEKMAN INTERNATIONAL FREIGHT FORWARDING (SHANGHAI) CO., LTD.` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 25 | `BROEKMAN LOGISTICS AMSTERDAM B.V.` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 26 | `BROEKMAN LOGISTICS BV` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 27 | `BROEKMAN LOGISTICS NV` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 28 | `BROEKMAN LOGISTICS ROTTERDAM B.V.` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 29 | `BROEKMAN LOGISTICS S.R.O` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 30 | `BROEKMAN LOGISTICS SP. Z O.O.` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 31 | `BROEKMAN LOJISTIK VE TASIMACILIK A.S.` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 32 | `BROEKMAN SHIPPING BV` | `BROEKMAN` | `BROEKMAN LOGISTICS GROUP` | Family found | shared prefix: BROEKMAN |
| 39 | `CTS INTERNATIONAL LOGISTICS CORPORATION` | `CTS INTERNATIONAL` | `CTS INTERNATIONAL LOGISTICS CORPORATION` | Family found | shared prefix: CTS INTERNATIONAL |
| 40 | `CTS INTERNATIONAL LOGISTICS CORPORATION LIMITED` | `CTS INTERNATIONAL` | `CTS INTERNATIONAL LOGISTICS CORPORATION` | Family found | shared prefix: CTS INTERNATIONAL |
| 41 | `CTS INTERNATIONAL LOGISTICS CORPORATION LIMITED HANGZHOU` | `CTS INTERNATIONAL` | `CTS INTERNATIONAL LOGISTICS CORPORATION` | Family found | shared prefix: CTS INTERNATIONAL |
| 42 | `CTS INTERNATIONAL TRANSPORTATION` | `CTS INTERNATIONAL` | `CTS INTERNATIONAL LOGISTICS CORPORATION` | Family found | shared prefix: CTS INTERNATIONAL |
| 47 | `EUROPEAN FREIGHT LIMITED` | `EUROPEAN FREIGHT` | `EUROPEAN FREIGHT LIMITED` | Standalone | country/city first word with no plausible existing group |
| 49 | `Express Consolidation Systems Corp` | `EXPRESS CONSOLIDATION SYSTEMS` | `Express Consolidation Systems Corp` | Standalone | country/city first word with no plausible existing group |
| 50 | `FALCON FREIGHT` | `FALCON` | `FALCON FREIGHT` | Family found | shared prefix: FALCON |
| 51 | `FALCON INTERNATIONAL LEGAULT VAN GENT INC.` | `FALCON` | `FALCON FREIGHT` | Family found | shared prefix: FALCON |
| 106 | `INTERNATIONAL AGENCIES CO. LTD.` | `INTERNATIONAL AGENCIES` | `INTERNATIONAL AGENCIES CO. LTD.` | Standalone | country/city first word with no plausible existing group |
| 107 | `INTERNATIONAL FORWARDING AGENT SRL` | `INTERNATIONAL FORWARDING AGENT` | `INTERNATIONAL FORWARDING AGENT SRL` | Standalone | country/city first word with no plausible existing group |
| 109 | `International Maritime and Aviation LLC` | `INTERNATIONAL MARITIME AND AVIATION` | `International Maritime and Aviation LLC` | Standalone | country/city first word with no plausible existing group |
| 111 | `ISRAEL CARGO LOGISTICS (ICL) LTD` | `ISRAEL CARGO LOGISTICS ICL` | `ISRAEL CARGO LOGISTICS (ICL) LTD` | Standalone | country/city first word with no plausible existing group |
| 118 | `LEADER MUTUAL FREIGHT SYSTEM (HK) LTD` | `LEADER MUTUAL FREIGHT` | `LEADER MUTUAL FREIGHT SYSTEM (HK) LTD` | Family found | shared prefix: LEADER MUTUAL FREIGHT |
| 119 | `LEADER MUTUAL FREIGHT SYSTEM INC. (LAX)` | `LEADER MUTUAL FREIGHT` | `LEADER MUTUAL FREIGHT SYSTEM (HK) LTD` | Family found | shared prefix: LEADER MUTUAL FREIGHT |
| 129 | `NET INTERNATIONAL CORP` | `NET INTERNATIONAL` | `NET INTERNATIONAL CORP` | Family found | shared prefix: NET INTERNATIONAL |
| 130 | `NET INTERNATIONAL CORP. (OSAKA` | `NET INTERNATIONAL` | `NET INTERNATIONAL CORP` | Family found | shared prefix: NET INTERNATIONAL |
| 131 | `NINGBO SEAMARCO INT'L LOGISTICS CO. LTD` | `NINGBO SEAMARCO INT L LOGISTICS` | `NINGBO SEAMARCO INT'L LOGISTICS CO. LTD` | Standalone | country/city first word with no plausible existing group |
| 135 | `PANDA AIR EXPRESS CO. LTD` | `PANDA` | `PANDA AIR EXPRESS CO. LTD` | Family found | shared prefix: PANDA |
| 136 | `PANDA GLOBAL (BEIJING) CO.,LTD.SHANGHAI BRANCH` | `PANDA` | `PANDA GLOBAL` | Family found | shared prefix: PANDA |
| 137 | `PANDA GLOBAL(BEIJING)CO. LTD` | `PANDA` | `PANDA GLOBAL` | Family found | shared prefix: PANDA |
| 153 | `SHANGHAI DEYI LOGISTICS CO.,LTD` | `SHANGHAI DEYI LOGISTICS` | `SHANGHAI DEYI LOGISTICS CO.,LTD` | Standalone | country/city first word with no plausible existing group |
| 154 | `SHANGHAI EASTERN INTERNATIONAL LOGISTICS CO.,LTD` | `SHANGHAI EASTERN INTERNATIONAL LOGISTICS` | `SHANGHAI EASTERN INTERNATIONAL LOGISTICS CO.,LTD` | Standalone | country/city first word with no plausible existing group |
| 155 | `SHANGHAI FENGYANG SUPPLY CHAIN MANAGEMENT SERVICE CO., LTD.` | `SHANGHAI FENGYANG SUPPLY CHAIN MANAGEMENT SERVICE` | `SHANGHAI FENGYANG SUPPLY CHAIN MANAGEMENT SERVICE CO., LTD.` | Standalone | country/city first word with no plausible existing group |
| 156 | `SHANGHAI SMART INTERNATIONAL LOGISTICS CO.,LTD` | `SHANGHAI SMART INTERNATIONAL LOGISTICS` | `SHANGHAI SMART INTERNATIONAL LOGISTICS CO.,LTD` | Standalone | country/city first word with no plausible existing group |
| 157 | `SHANGHAI SUNRISE INTERNATIONAL LOGISTICS CO. LTD` | `SHANGHAI SUNRISE INTERNATIONAL LOGISTICS` | `SHANGHAI SUNRISE INTERNATIONAL LOGISTICS CO. LTD` | Standalone | country/city first word with no plausible existing group |
| 158 | `SHANGHAI TOGETHER INTERNATIONAL LOGISTICS CO LTD` | `SHANGHAI TOGETHER INTERNATIONAL LOGISTICS` | `SHANGHAI TOGETHER INTERNATIONAL LOGISTICS CO LTD` | Standalone | country/city first word with no plausible existing group |
| 198 | `TRANSPORTS MAROCAINS SA` | `TRANSPORTS MAROCAINS` | `TRANSPORTS MAROCAINS SA` | Standalone | country/city first word with no plausible existing group |

## 3. Test 2 — `Agent_Group_Fuzzy_Match_Review.xlsx` (`All_Matches` with Master Reference Corpus)
- **Total unmapped agent variants:** 163
- **Matched to master:** 88
- **Matched to auto-created group:** 0
- **Family found:** 10
- **Needs Review:** 3
- **Standalone:** 62

### Key Validation Checks

- [PASS] FALCON INTERNATIONAL matches FALCON FREIGHT via master corpus (NOT BEACON)
- [PASS] HEPPNER GROUPE matches HEPPNER OVERSEAS via master brand prefix
- [PASS] PANDA LOGISTICS CO. LTD. hits tie (PANDA GLOBAL vs PANDA AIR EXPRESS) -> Needs Review
- [PASS] TRANSVALASIA SDN BHD (87% vs TRANSVALAIR) -> Needs Review
- [PASS] SHANGHAI GLORY variants share one Family found group, not SHANGHAI SMART
- [PASS] BEST GLOBAL must NOT match MN GLOBAL & -> Standalone (distinctive singleton)
- [PASS] GEBRUEDER WEISS CHINA -> GEBRUDER WEISS (Matched to master)
- [PASS] RED-LINE SPEDITION -> REDLINE SPEDITION & LOGISTIK GMBH (Matched to master)
- [PASS] TRANSCAR PROJECT -> TRANSCAR PROJECTS LTD (Matched to master)
- [PASS] BROEKMAN LOGISTICS B.V. -> BROEKMAN LOGISTICS GROUP (Matched to master)
- [PASS] RL GLOBAL LOGISTICS -> R+L Global Logistics (Matched to master)
- [PASS] TROPI SEA & AIR variants -> auto-created group
- [PASS] IMPERATIVE / MPERATIVE -> auto-created group
- [PASS] PETROBELL DMCC (distinctive singleton) -> Standalone
- [PASS] MILAHA (distinctive singleton) -> Standalone
- [PASS] PT. MATS INTERNASIONAL INDONESIA (generic PT 1st word) -> Needs Review
