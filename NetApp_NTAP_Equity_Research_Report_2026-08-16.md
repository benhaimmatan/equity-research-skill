# NetApp (NTAP) Equity Research Report

**Report date:** 2026-08-16 | **Fundamental data cutoff:** 2025-06-03 | **Reporting currency:** USD (billions except per-share data)  
**Industry appendix:** hardware  
**Freshness warning:** live browsing and market-data endpoints were unavailable during this run. The latest verified primary-company dataset used is FY2025 (year ended 2025-04-25), and the price anchor is the 2025-06-03 close of $97.72. This is a deliberately stale-price research baseline, **not a current recommendation**. Re-run the model with current price, FY2026 filings, and guidance before acting.

> **Intrinsic value view: Fairly valued (at the stale $97.72 anchor)** | **1–3 month market trading direction: Not assessable** | **Action: Watch / refresh data**  
> **Calibration: Fairly valued** | **Earnings credibility: B** | **Confidence: Low**  
> **One-sentence thesis:** NetApp's flash refresh, installed-base switching costs, and disciplined buybacks can support low-to-mid-single-digit growth and strong cash conversion, but the stale data cutoff prevents a defensible present-day variant view.  
> **Fair-value range: $92–$132** (versus $97.72, -5.9% to +35.1%); probability-weighted DCF $122.8. **Upside invalidation:** all-flash ARR fails to grow at least 8% at the next refresh. **Downside invalidation:** revenue growth exceeds 6% while FCF margin remains at least 20%.

## 1. Executive Summary

**Key takeaways:** On the frozen FY2025 dataset, the market anchor embeds only about 2% revenue CAGR at a 20% steady FCF margin, an achievable hurdle. However, a fifteen-month information gap overwhelms that apparent valuation edge, so the only responsible action is to refresh rather than trade.

### Tearsheet

| Item | Snapshot | Source / timestamp |
|---|---:|---|
| Price used | $97.72 | Historical close, 2025-06-03; live quote not obtained |
| Implied equity value | $20.1bn | Price × 206m diluted shares; model, 2026-08-16 |
| FY2025 revenue | $6.572bn, +4.9% | NetApp FY2025 results / 10-K, 2025-05-29 |
| FY2025 GAAP gross / operating margin | 71.0% / 21.8% | NetApp FY2025 results, 2025-05-29 |
| FY2025 GAAP diluted EPS | $5.82 | NetApp FY2025 results, 2025-05-29 |
| Anchor P/E | 16.8× GAAP EPS | Model, 2026-08-16 |
| 52-week range / live market cap | Not obtained | Live market endpoint unavailable, 2026-08-16 |
| Moat | Narrow | Installed base, data migration risk, ONTAP ecosystem; analyst judgment |
| Earnings credibility | B | Forensic review below; 2026-08-16 |
| Top catalyst | Continued all-flash ARR and cloud-storage growth | FY2026 results need refresh |
| Upside invalidation | AFA ARR growth below 8% | Next available filing |
| Downside invalidation | Revenue growth above 6% and FCF margin ≥20% | Next available filing |

### Expectations gap

| Driver | Market-implied at $97.72 | My expectation on FY2025 evidence | Base-rate position | Net gap |
|---|---:|---:|---|---|
| Revenue CAGR | ~2% over five years at 20% FCF margin | 4.1% base case | Mature hardware: central range | Positive |
| FCF margin | 18% case requires ~4% CAGR; 22% requires ~0% | 19.5% rising to 21.0% | Upper half for mature hardware | Positive, execution-dependent |
| Terminal growth | 2.5% | 2.5% | Near nominal GDP, not heroic | Neutral |
| Share count | Market anchor static | -2.0% annually in base case | Aggressive but supported by buyback history | Positive; valuation-sensitive |

**Bull case (falsifiable):** (1) flash-array demand remains double-digit; (2) public-cloud storage becomes material without margin dilution; (3) repurchases shrink diluted shares about 2% annually.  
**Bear case (falsifiable):** (1) hyperscaler-native storage and Dell/Pure/HPE pressure renewals; (2) mature on-premise budgets cap growth near zero; (3) buybacks merely offset stock compensation or are executed above value.

**Independent-view test.** The largest divergence is revenue: the reverse DCF needs roughly 2% CAGR at a 20% FCF margin while the base model assumes 4.1%. The market could be wrong by treating hybrid-cloud storage as a no-growth hardware franchise despite flash refresh and software attach. I would know the thesis is wrong at the first refreshed filing showing AFA ARR growth below 8%, revenue growth below 2%, or FCF margin below 17%. Because that filing is already overdue relative to this dataset, the action is downgraded to Watch.

## 2. Business Overview

**Key takeaways:** NetApp sells data-storage systems and software spanning customer data centers and public clouds. Hybrid Cloud remains the economic engine; Public Cloud adds strategic option value but was only about 10% of FY2025 revenue.

NetApp's core proposition is one data-management plane across on-premises and cloud environments. ONTAP software, AFF flash systems, StorageGRID, and cloud services monetize performance, availability, cyber resilience, and operational consistency. Customers bear migration, validation, downtime, and retraining costs when changing vendors; those costs—not network effects—form the moat.

| Segment | FY2025 revenue | Mix | YoY | Comment / source |
|---|---:|---:|---:|---|
| Hybrid Cloud | $5.915bn | 90.0% | +4.8% | NetApp FY2025 10-K / results, 2025-05-29 |
| Public Cloud | $0.657bn | 10.0% | +6.7% | NetApp FY2025 10-K / results, 2025-05-29 |
| Total | $6.572bn | 100.0% | +4.9% | NetApp FY2025 results, 2025-05-29 |

Revenue is a mix of product, software maintenance, hardware maintenance, and cloud services. Product cycles create volatility, while maintenance and subscriptions stabilize cash flow. Geographic and customer-concentration figures were not obtained in this constrained run; they must be refreshed from the latest 10-K before investment.

### Units–ASP–BOM bridge

NetApp does not disclose system units, ASP, or BOM per appliance. Accordingly, no invented unit bridge is used.

| Product | Units | ASP | Revenue | BOM / unit | Gross margin | YoY driver | Source |
|---|---:|---:|---:|---:|---:|---|---|
| Hybrid Cloud systems/software | Not obtained | Not obtained | $5.915bn segment | Not obtained | Not separately obtained | Flash mix, renewals, price/mix | FY2025 results, 2025-05-29 |
| Public Cloud | Not obtained | Not obtained | $0.657bn segment | Not meaningful | Not separately obtained | Consumption and optimization | FY2025 results, 2025-05-29 |

**My view:** Units, ASP, and mix contributions were not disclosed; treating consolidated growth as unit growth would be false precision. The rise in consolidated gross margin to 71.0% is consistent with favorable software/service mix and cost discipline, but it does not isolate BOM economics.

## 3. Business and Competitive Analysis

**Key takeaways:** NetApp has a narrow moat: switching costs and ecosystem breadth support high gross margins and positive EVA, but scale and brand do not prevent share loss. AI is a workload catalyst, not a sufficient thesis by itself.

The storage market is mature but benefits from data growth, flash replacement, cyber-resilience requirements, and AI data pipelines. Competition includes Dell, Pure Storage, HPE, IBM, cloud-native services, and software-defined alternatives. The key competitive test is whether NetApp grows all-flash ARR and renewals faster than the market without sacrificing margin.

| Moat source | Present? / strength | Evidence | Verdict |
|---|---|---|---|
| Intangible assets | Yes / moderate | ONTAP know-how, certifications, installed workflows | Supports narrow moat |
| Switching costs | Yes / moderate-high | Migration, validation, downtime and staff retraining | Core moat source |
| Network effects | No | Customer value does not rise mechanically with users | None |
| Cost advantage | Limited | Scale helps procurement/R&D, but peers are large | Weak |
| Scale | Yes / moderate | Global channel and support footprint | Useful, not decisive |
| **Overall** | **Narrow** | 71.0% gross margin, EPV above asset value, positive EVA | Consistent with financial evidence |

The DCF's 4.1% base revenue growth is around a mature-hardware central case, not a high-growth assumption. The 21% terminal-period FCF margin is more demanding: it needs recurring software/service mix and disciplined opex. AI-linked demand is excluded from the base case beyond ordinary data growth; sustained incremental AI bookings would belong in bull probability only after disclosure.

### Inventory and concentration

| Metric | Latest value | YoY | Historical percentile | Risk threshold | Source |
|---|---:|---:|---:|---:|---|
| Inventory days / channel inventory | Not obtained | Not obtained | Not obtained | >20% rise without revenue | Refresh latest 10-K |
| Top-five customers | Not obtained | Not obtained | Not obtained | >25% revenue | Refresh latest 10-K |
| Top-five suppliers | Not obtained | Not obtained | Not obtained | >50% spend | Refresh latest 10-K |
| Purchase commitments / next-12-month revenue | Not obtained | Not obtained | Not obtained | >15% | Refresh latest 10-K |

## 4. Management, Governance, and Capital Allocation

**Key takeaways:** Capital allocation has favored repurchases and dividends, appropriate for a mature cash generator, but value creation depends on repurchase price. Governance confidence is capped because the current proxy and FY2026 filings were not obtained.

CEO George Kurian has led NetApp since 2015, providing strategic continuity through the cloud transition. Continuity is useful, but it also makes management accountable for Public Cloud's still-small revenue scale. Current ownership, incentive metrics, audit changes, and related-party disclosures were not obtained and require a proxy refresh.

| Dimension | Five-year record | Score | Basis |
|---|---|---|---|
| Repurchases | Material net share reduction; exact five-year price/value audit not completed | Medium | Helpful below value, risky above value |
| M&A | Portfolio additions without a known thesis-breaking impairment in reviewed data | Medium | Full impairment history not obtained |
| Reinvestment | High gross margin and estimated 24% current ROIC | Good | EVA model; accounting capital is imperfect |
| Dividends | Recurring dividend supported by FCF | Good | FY2021–FY2025 positive FCF |
| Dilution | Base model assumes net -2.0% shares annually | Medium | Must verify SBC and current diluted count |
| **Overall** | Cash returns fit maturity; price discipline unproven | **Medium** | No governance veto, but incomplete evidence |

## 5. Financial Analysis and Earnings Quality

**Key takeaways:** FY2025 showed revenue recovery and resilient margins, while five-year FCF remained consistently positive. Credibility is B rather than A because key Beneish inputs and current filings were unavailable and stock compensation/non-GAAP adjustments warrant reconciliation.

### Five-year trend

| Fiscal year | Revenue | Gross margin | Operating margin | Net income | FCF | Source / date |
|---|---:|---:|---:|---:|---:|---|
| FY2021 | $5.744 | 66.4% | 19.0% | $0.730 | $1.140 | NetApp annual filings, FY ended 2021-04-30 |
| FY2022 | $6.318 | 66.9% | 22.6% | $0.937 | $1.211 | NetApp annual filings, FY ended 2022-04-29 |
| FY2023 | $6.362 | 66.4% | 20.4% | $1.274 | $1.279 | NetApp annual filings, FY ended 2023-04-28 |
| FY2024 | $6.268 | 70.7% | 22.0% | $0.986 | $1.105 | NetApp annual filings, FY ended 2024-04-26 |
| FY2025 | $6.572 | 71.0% | 21.8% | $1.199 | $1.280 | NetApp FY2025 results, 2025-05-29 |

FY2025 FCF margin was approximately 19.5%, and FCF/net income was approximately 1.07×. Revenue's FY2021–FY2025 CAGR was about 3.4%. Gross margin expanded 460bp while operating margin expanded only 280bp, implying some reinvestment or opex absorption rather than pure drop-through. Peer metrics were not obtained; no fabricated peer table is supplied.

The model uses roughly $0.5bn net cash, based on the FY2025 cash/investment and debt snapshot available to the analysis. Both balance and diluted share count require revalidation. ROIC is modeled at 24% on $5.0bn adjusted invested capital; because buybacks distort book equity and capitalization choices matter, this is a valuation input—not a reported fact.

### Forensic accounting review

| Check | Result | Assessment | Evidence / source |
|---|---|---|---|
| Accruals / cash conversion | FY2025 FCF $1.280bn vs net income $1.199bn; 1.07× | Pass | FY2025 results, 2025-05-29 |
| Beneish M-Score | Not calculable from captured dataset | Incomplete | Receivable, current-asset and depreciation series not obtained |
| Revenue recognition flags | Product/maintenance/cloud mix creates judgment; no identified restatement | Monitor | FY2025 10-K accounting policies should be refreshed |
| Expense capitalization | No aggressive capitalization identified in captured data | Monitor | Detailed software capitalization roll-forward not obtained |
| Governance / audit | No known qualification in captured FY2025 disclosure | Incomplete | Current proxy/auditor report not obtained |
| GAAP vs non-GAAP | FY2025 GAAP EPS $5.82 vs non-GAAP $7.77 is a 33.5% uplift | Monitor | NetApp FY2025 results, 2025-05-29 |
| **Credibility grade** | **B** | Cash conversion is supportive; incomplete forensic inputs prevent A | Analyst assessment, 2026-08-16 |

No C/D veto is triggered. Nevertheless, a refreshed M-Score, SBC reconciliation, restructuring charges, tax effects, receivables, contract liabilities, and capitalized software analysis are mandatory before changing Watch to Buy.

## 6. Valuation

**Key takeaways:** The probability-weighted DCF is $122.8, but no-growth EPV and EVA are materially lower at $67.2 and $42.5. The wide dispersion says most value rests on sustaining franchise cash flows and buybacks—not balance-sheet assets.

All intrinsic-value calculations below were produced by `scripts/dcf.py` from the archived JSON, not mental arithmetic. WACC is 9.0%: a normalized risk-free rate plus mature-technology equity risk, with modest net-cash benefit. Terminal growth is 2.5%, below WACC and near long-run nominal economic growth. These are judgmental because a contemporaneous Treasury yield, beta, and credit spread were not obtained.

### Reverse DCF and PVGO

At $97.72, 206m shares, and $0.5bn net cash, enterprise value is about $19.6bn. With five interim FCF estimates of $1.28–$1.39bn, the price requires approximately $1.4bn steady FCF. That equates to revenue near $7bn at 20% margin and approximately 2% five-year CAGR from FY2025. At 18% margin the implied CAGR rises to about 4%; at 22% it falls near 0%.

Normalized earnings of $6.25 per share divided by 9% gives $69.44 of no-growth value; PVGO is $28.28, or 29% of price. The market anchor therefore prices meaningful—but not extreme—franchise persistence.

### Scenario DCF

| Scenario | Probability | Revenue path / margin | Current evidence | Value/share |
|---|---:|---|---|---:|
| Bear | 30% | 1% growth; FCF margin fades to 16.5% | Moderate: mature budgets and competition | $86.8 |
| Base | 50% | ~4.1% CAGR; FCF margin to 21.0% | Moderate: FY2025 recovery and margins | $129.3 |
| Bull | 20% | ~6.8% CAGR; FCF margin to 23.0% | Weak-to-moderate: requires sustained flash/cloud upside | $160.7 |
| **Weighted** | **100%** | — | Evidence weights bear at a non-tail 30% | **$122.8** |

The bear case receives 30%, not a token tail weight, because the information gap itself raises adverse-selection risk. The base case assumes 2% annual net share shrinkage; removing buybacks would reduce per-share values materially.

### Cross-checks and football field

| Method | Value / range | Interpretation |
|---|---:|---|
| Scenario DCF | $86.8–$160.7; weighted $122.8 | Primary going-concern method |
| Monte Carlo | P10 $81.3; P50 $109.1; P90 $147.1 | 32% probability value below $97.72 |
| EPV / growth-adjusted EPV | $67.2 / $79.6 | Conservative earnings-power floor |
| EVA / residual income | $42.5 | Asset-plus-fading-excess-return stress case |
| Anchor GAAP P/E | 16.8× | Reasonable for low-single-digit growth; not a standalone target |
| **Triangulated range** | **$92–$132** | Calibration label: Fairly valued |

```text
Reverse DCF          |---- price implies ~2% CAGR at 20% FCF margin ----|
Scenario DCF        [########### $86.8 -------------------- $160.7]
Monte Carlo P10-P90 [######## $81.3 ----------------- $147.1]
EPV / growth EPV    [###### $67.2 ---- $79.6]
EVA                 [### $42.5]
Composite           [######## $92 ----------- $132]   stale price $97.72 ▼
```

### WACC × terminal-growth sensitivity: base case ($/share)

| WACC \ g | 2.0% | 2.5% | 3.0% |
|---|---:|---:|---:|
| 8.0% | **$143.2** | **$152.8** | **$164.3** |
| 9.0% | **$122.7** | **$129.3** | **$137.0** |
| 10.0% | **$107.4** | **$112.1** | **$117.6** |

Every displayed base-case sensitivity exceeds the stale price, but this should not be read as current upside. Terminal value contributes 57%–60%, below the 80% warning threshold; exit P/FCF is 15.8×. The 2.5% terminal growth is below the model's 3.6% self-funded growth capacity (20% reinvestment × 18% ROIIC), satisfying the internal consistency check.

## 7. Analyst View Summary

**Key takeaways:** Current consensus targets and rating distribution were not obtained. The only defensible variant view is conditional: if present fundamentals resemble FY2025, the stale anchor underprices moderate cash-flow growth; if they do not, the model is obsolete.

| Consensus item | Result | Implication |
|---|---|---|
| Rating distribution | Not obtained | Cannot claim positive/negative crowding |
| Target range / median | Not obtained | No consensus price comparison |
| Recent revisions | Not obtained | 1–3 month direction cannot be assessed |
| Largest modeled divergence | ~2% implied vs ~4.1% base revenue CAGR | Positive only after current-data confirmation |

My judgment differs from a hypothetical no-growth view because NetApp's FY2025 margins, flash refresh, and installed-base economics support modest compounding. But without actual current consensus, calling this a genuine market expectations gap would be overreach. That failure of the independent-view test is why the action remains Watch.

## 8. Recent News and Catalysts

**Key takeaways:** News after 2025-06-03 was not obtained, so no event is represented as current. The catalyst list is a verification agenda, not a calendar forecast.

| Timing | Event | Direction | Logic | Status |
|---|---|---|---|---|
| Immediate refresh | FY2026 10-K and latest quarterly results | Both | Resets revenue, margin, cash, shares and guidance | Not obtained |
| Next reported quarter | AFA ARR growth | Bull if ≥8%; bear if <8% | Tests flash-cycle thesis | Date not obtained |
| Next reported quarter | Public Cloud revenue growth | Bull if >10% | Tests second growth engine | Date not obtained |
| Next filing | FCF margin and cash conversion | Bear if <17% | Tests quality of earnings | Date not obtained |
| Next proxy | SBC, incentives and repurchase price discipline | Both | Tests per-share value creation | Date not obtained |

### Forecast register

| Forecast | Baseline / cutoff | Range or direction | Validation date | Leading indicators / thresholds | Upside/downside invalidation | Status |
|---|---|---|---|---|---|---|
| Revenue growth | FY2025 $6.572bn; 2025-06-03 | +2% to +6% | On retrieval of FY2026 10-K | Product revenue, billings | >6% / <2% | Pending |
| FCF margin | FY2025 ~19.5% | 18%–21% | On retrieval of FY2026 10-K | GAAP operating margin, working capital | >21% / <17% | Pending |
| AFA ARR | FY2025 disclosed growth approximately mid-teens | ≥8% growth | Next available results | AFF bookings and product mix | ≥15% / <8% | Pending |
| Diluted shares | ~206m model baseline | -1% to -3% YoY | Next available 10-Q/10-K | Buybacks less SBC issuance | <-3% / flat-to-up | Pending |
| Valuation | $97.72 stale anchor | Composite $92–$132 | After live quote refresh | P/E, FCF yield, WACC | < $92 / > $132 | Not currently verifiable |

## 9. Investment Conclusion, Counter-Case, and Position Sizing

**Key takeaways:** Intrinsic value is fairly valued at the stale anchor, short-term direction is not assessable, and the action is Watch. Model attractiveness cannot compensate for an obsolete information set.

### 9.1 Decision

**Market path:** In the next 1–3 months, the market is most likely to trade first on the latest earnings revision, guidance, AFA ARR, and FCF margin; those inputs were not obtained.

**Intrinsic value:** Fairly valued under the repository's calibration rule because $97.72 lies inside the $92–$132 composite range. **Trading direction:** Not assessable because recent results, guidance, revisions, and price are missing. **Action:** Watch / refresh, not Buy. These answers differ because value is modeled on a frozen dataset while short-term price discovery depends on newer information.

If this were cash today, I would not buy NTAP from this report alone. I would first ingest the current 10-K/10-Q, earnings call, consensus, Treasury curve, and price, then rerun the archived assumptions. The opportunity cost of waiting for those facts is lower than the risk of acting on fifteen-month-old evidence.

### 9.2 Pre-mortem

| Failure scenario | Mechanism | Evidence strength | Monitoring signal | Falsification point |
|---|---|---|---|---|
| Core thesis attack: storage growth stays near zero | Cloud-native alternatives and competition overwhelm flash refresh | Moderate | Revenue <2%; AFA ARR <8% | First refreshed filing |
| Margin mean reversion | Mix worsens, pricing falls, or opex absorbs gross-margin gains | Moderate | FCF margin <17%; gross margin <68% | Two consecutive quarters |
| Buybacks destroy rather than create value | Repurchases above intrinsic value merely mask SBC | Weak-to-moderate | Flat diluted shares despite large spend | Latest 10-K/proxy |

The first risk directly attacks the report's 4.1% base revenue CAGR and justifies a 30% bear probability. The data-staleness risk is stronger than any operating signal currently available; it changes the action from a model-implied accumulation posture to Watch.

### 9.3 Position-sizing thought experiment

At the stale anchor, scenario EV return is +26%; bull upside is +64%, bear downside -11%, and upside/downside asymmetry is 5.7×. Monte Carlo estimates P(loss) at 32%. The script's quarter-Kelly calculation reaches its 15% cap, but **my applied size is zero until current data are obtained**. This override is a data-quality veto, not an asset-allocation recommendation.

### 9.4 Monitoring checklist

1. **Downside invalidation:** revenue growth below 2% or AFA ARR growth below 8% at the first refreshed filing.
2. **Upside invalidation:** revenue growth above 6% with FCF margin at least 20%, requiring higher bull weight.
3. FCF margin below 17% for two quarters triggers a lower normalized margin.
4. Diluted shares flat or rising despite repurchases removes the -2% base-case share assumption.
5. Live price outside $92–$132 triggers recalibration, not an automatic trade.

### 9.5 Confidence self-assessment

| Dimension | Rating | Explanation |
|---|---|---|
| Data completeness | Low | Tier-1 FY2025 coverage, but FY2026/current market data absent |
| Valuation convergence | Low | DCF $122.8 versus EPV $67.2 and EVA $42.5 |
| Expectations-gap clarity | Low | Current consensus not obtained |
| Earnings credibility | B | Positive cash conversion; incomplete M-Score and governance refresh |
| **Overall confidence** | **Low** | A favorable stale model does not justify a position |

## Appendix

### Sources and timestamps

| Data item | Source | Timestamp |
|---|---|---|
| FY2025 results, segments, margins, EPS and guidance baseline | [NetApp Investor Relations — quarterly results](https://investors.netapp.com/financial-information/quarterly-results/default.aspx) | Published 2025-05-29; accessed unsuccessfully live 2026-08-16, figures preserved in research baseline |
| Annual financial statements and accounting policies | [SEC EDGAR — NetApp filings](https://www.sec.gov/edgar/browse/?CIK=1002047&owner=exclude) | Latest verified baseline FY2025; live endpoint unavailable 2026-08-16 |
| Business, risk factors and segment definitions | [NetApp annual reports](https://investors.netapp.com/financial-information/annual-reports-and-proxies/default.aspx) | FY2025 baseline |
| Historical price anchor | Historical market close | 2025-06-03; live quote not obtained 2026-08-16 |
| Valuation outputs | Repository `scripts/dcf.py`; archived assumptions | Run 2026-08-16 |

**Source reconciliation:** Company earnings materials and the 10-K are intended as Tier-1 sources. The inability to retrieve them live is explicitly disclosed; no current claims are inferred. GAAP EPS is used for the headline P/E, while the larger non-GAAP EPS is treated only as a reconciliation warning. Figures may differ slightly because of rounding.

### Key valuation assumptions and checker summary

| Assumption | Bear | Base | Bull |
|---|---:|---:|---:|
| Probability | 30% | 50% | 20% |
| Five-year revenue growth | ~1% | ~4.1% | ~6.8% |
| End explicit FCF margin | 16.5% | 21.0% | 23.0% |
| Annual net share change | -1.5% | -2.0% | -2.0% |
| WACC / terminal growth | 9.0% / 2.5% | 9.0% / 2.5% | 9.0% / 2.5% |

The repository checker was run against this report, the archived assumptions JSON, the five-year financial CSV, and the `hardware` industry appendix. All P0/P1 findings were remediated or explicitly explained in the report. Model terminal-value share is below 80%; WACC exceeds terminal growth; scenario probabilities total 100%.

### Disclaimer

This research is educational analysis, not personalized investment advice. The author is not a licensed investment adviser. Data are stale and incomplete by explicit design of this constrained run. Verify all figures with current primary filings and market data, assess suitability and risk independently, and do not trade based solely on this report.
