QA gate 1 (v2): PASS

## Re-check (v2)

- Date: 2026-12-10. Same independent QA agent.
- Files checked:
  - `script.md` (v2; line numbers below refer to v2)
  - `fact_sheet.json` (F003 and F019 rewritten; F020 and F021 new)
  - `charts/fy2016_money.json`
  - the rendered `visuals/chart_fy2016_money.mp4` (last frame inspected)
  - `make_thumbnails.py` and `visuals/thumbs_sheet.png`
  - `description_draft.md` (read for consistency)
- `pipeline/validate.py episodes/001-toys-r-us`: OK.
- **Why it passes:** all 11 required fixes from v1 are resolved in the script and the fact sheet. All 21 facts now match their sources.
- **What it does not cover:** the title (left to the owner), thumbnails B and C, and the description draft. These are packaging items. They must be fixed before stage 7 (see "Required before packaging"), but they do not block gate 1.

### New and changed facts

| Fact | Status | Note |
| --- | --- | --- |
| F003 | verified | The new claim matches Ex. 99.1 (July 21, 2005): the acquisition was completed and the three investors hold equal stakes. |
| F019 | verified | The new claim matches Doc 2050, footnote 13: "approximately 30,000 employees" in stores and distribution centres, and "over 1,100" at the Global Resource Center. AP (about 30,000) agrees. |
| F020 | verified | FY2005 10-K, MD&A, Interest Expense ("Toys "R" Us Consolidated"): $394M in 2005 (3.5% of net sales), $130M in 2004 (1.2%), $142M in 2003. The increase of $264M is attributed mainly to substantially increased borrowings from the Merger Transaction, and partly to higher short-term rates on floating-rate debt. Fiscal 2005 is the full 52 weeks ended Jan 28, 2006 (the merger was accounted for as a recapitalization). Context: 2005 expense includes $90M of deferred financing cost amortization on merger borrowings. Line 50's "mainly to the borrowing for the merger" is accurate. |
| F021 | verified | FY2016 10-K, Item 1: "We are the leading global specialty retailer of toys and baby products as measured by Net sales." Line 35 paraphrases it correctly. |

- `verified_by_qa` is now true for all 21 facts. QA set it for F020 and F021 in this pass.
- Process note: F003 and F019 already had `verified_by_qa: true` when QA received v2. Someone other than QA set it. QA has now confirmed both against their sources, so the flags stand. In future, only QA should set this field.

### v1 required fixes: status

| # | v1 issue | v2 status |
| --- | --- | --- |
| 1 | "paid" interest | Resolved. Lines 15, 16, 58 and 62 say "interest bill" or "interest expense". |
| 2 | store-level profit | Resolved. Lines 14, 24, 63 and 108 say "operating profit". |
| 3 | "competition shrank the profit" | Resolved. Line 74 gives the rising FY2014–16 operating earnings, which match F006: 191 → 378 → 460. The unsourced share claim is gone. |
| 4 | counterfactual premise | Resolved. F020 baseline. Arithmetic: 457 − 130 = 327; 252 + 327 = 579 ("about five hundred and eighty million"); 579 / 252 = 2.30x ("more than doubled"). The visual reads "$579M", labelled "Hypothetical" with a footnote. |
| 5 | job number | Resolved. Line 99 uses about 30,000 store and warehouse workers "at stake", matching F019. |
| 6 | "stopped being a public company" | Resolved. Line 47 now says the three investors owned it in equal shares. |
| 7 | owners "loaded it with debt" / "handed away its online future" | Resolved. Lines 89–90 use neutral, source-based wording. |
| 8 | title | Left to the owner. Assessment below. |
| 9 | 6.5% vs -6.6% | Resolved. Line 36 says "six point six percent", matching the visual (6.64%). |
| 10 | store counter | Resolved. Line 100: 879 → 735 → 0, captioned "Plan: liquidate all 735". |
| 11 | "same decade" bridge | Resolved. Line 110 no longer contains an unsourced factual claim. |

### Other v2 checks

- Every number in the narration carries a fact id that exists in the fact sheet.
- Every "our arithmetic" claim recomputes correctly:
  - 99% = 457 / 460
  - $3M gap
  - $2.8B = 2,783
  - "almost twice" = 1.81x
  - 6.6%
  - the $579M model
- Line 98: the holiday sentence matches Doc 2050 ("2017 U.S. holiday sales came in well below worst case projections"). The quote is now in F018's locator.
- Line 87: "during the dot-com era" is fine.
- Bain, KKR and Vornado: named only in neutral terms (lines 45, 89). No intent or wrongdoing is implied.
- Line 106: the balancing sentence on private equity is kept.
- Channel rules all pass:
  - no investment advice;
  - the narrator never claims to be a person;
  - no third-party footage in any visual note;
  - no jingle;
  - the myth-vs-number segment is present;
  - a chart appears in the first 10 seconds.
- Length: 1,378 narration words, about 9.5 minutes at 145 wpm. That fits the header (about 10 minutes, "about 1,350 words") and the timestamps (the last scene starts at 9:30).

### Chart: `charts/fy2016_money.json` and the rendered mp4

- **Values and labels:** all correct.
  - 460 is labelled "Operating earnings" (F006).
  - 457 is labelled "Interest expense", not "paid" (F007).
  - 252 is labelled capex (F009).
  - The "$3M gap" label is correct.
  - The callout "Interest expense = 99% of operating earnings" is correct (99.3%).
  - Bar lengths are proportional: 252/460 = 0.548, and the rendered bar ratio is about 0.549.
  - The source line names the FY2016 10-K.
- **Advisory points:**
  - The label "(stores, technology)" adds an unsourced breakdown of capex. Either drop it or source it from the 10-K's capex discussion.
  - The prototype has a third capex bar, but the Scene 01 visual note (line 18) describes two bars. Either show the capex bar only in Scene 05, or update the visual note.
  - Blue `#378ADD` is not one of the four colours in the bible palette. That is a brand decision, not a fact issue.

### Thumbnails: `make_thumbnails.py`

- **A, "MADE $460M / INTEREST $457M":** the numbers are correct.
  - Optional: "MADE" can be read as revenue or net profit, when it means operating profit. "PROFIT $460M" is clearer.
- **B, "AMAZON?" crossed out, then "THE DEBT.":** not supported by the script.
  - Crossing out Amazon makes the same single-cause claim as the v1 title.
  - The script says "Amazon hurt it" (line 17), says the Amazon deal "mattered too" (line 26), and makes "both at once" its lesson (line 107).
  - Required before packaging: reword, for example "NOT JUST AMAZON." over "THE DEBT.", or drop variant B.
- **C, "99% interest vs. profit":** the 99% is correct (457/460) and the bar lengths are proportional.
  - "profit" must say "operating profit". The company reported a net *loss* of $36M (F008), so an unqualified "profit" is misleading.
  - Required before packaging: "99% / interest vs. operating profit", with the bar label "OPERATING PROFIT".
- **Brand (advisory):** the docstring's own "Max 4 words" rule is exceeded by A and C once the tag and labels are counted. No logos or third-party imagery are used; the company name appears as text only.

### Description draft (`description_draft.md`): required before packaging

Line 6 still has v1 errors:
- "paid $457 million in interest" should be "had a $457 million interest bill".
- "still profitable at the store level" should be "still made an operating profit".
- "the 2005 buyout that put that bill on the company" overstates; fiscal 2004 interest was already $130M. Suggest "that more than tripled its interest bill" (130 → 394, F020; 394/130 = 3.03x).

Other points:
- Line 27: "The 'without the interest' scenario" should be "The 'pre-buyout interest level' scenario".
- Line 3 still shows the old title.
- The FY2005 10-K link is already listed, so no new source is needed for F020.

### Title options the v2 script fairly supports

| Title | Supported? | Why |
| --- | --- | --- |
| "Toys R Us Made $460 Million. Its Interest Bill Was $457 Million." | Yes (best) | Pure F006/F007. "Made" is the script's own shorthand for operating profit (line 14). |
| "Amazon Didn't Kill Toys R Us Alone. This Number Did the Rest." | Yes | Matches lines 17 and 107. |
| "It Wasn't Just Amazon: The Number That Sank Toys R Us" | Yes | Myth-vs-number variant; matches the script's thesis. |
| "The $457 Million Bill Behind the Fall of Toys R Us" | Yes | Bible-style "$X" title, X = F007. It says "behind the fall", not "killed". |
| "Amazon Didn't Kill Toys R Us. This Number Did." | No | A single-cause claim that lines 17, 26, 98 and 107 contradict. |
| "The $6.6 Billion Deal That Killed Toys R Us" | No | Single cause, and it pins the death on the deal and its named buyers. $6.6B is the deal value, not the debt or the bill. |
| Bible formula "The $X Mistake That Killed Toys R Us" | No (as worded) | "Mistake" is a judgment about named parties, and "killed" is single-cause. |

Thumbnails must pair with the chosen title. B (in either form) pairs only with an Amazon-themed title.

### Optional (v2)

1. Line 61: "new stores, renovations, technology, its website" is a generic description of capex. Either source the categories from the FY2016 10-K or shorten to "investment in its stores and systems".
2. Line 64: a footnote could add that the model ignores tax effects and any debt changes after 2004. It is already labelled "Hypothetical".
3. Line 74: "Competition squeezed sales" is an inference; the 10-K does not attribute the sales decline to competition alone. It is acceptable as framing.

---

QA gate 1: FAIL

# QA report: 001-toys-r-us

- QA agent: independent (did not write the script). Date: 2026-12-10.
- Inputs checked: `script.md` (lines cited below are `script.md` line numbers), `fact_sheet.json`, `topic_brief.md`, `docs/channel-bible.md`, `CLAUDE.md`.
- Every source URL in the fact sheet was opened with WebFetch. All were reachable, including the Doc 2050 PDF.
- `pipeline/validate.py episodes/001-toys-r-us`: OK, before and after QA's edits to `fact_sheet.json`.
- Why it fails: four accuracy problems in the narration (fixes 1 to 4) and one fact that is wrong against its primary source (F019, fix 5). Every source number is correct apart from F019. The problems are in how the script words and frames those numbers.

## A. Facts (gate 1)

- [ ] Every number in `script.md` carries a fact id that exists in `fact_sheet.json`. Mostly yes. Exceptions: line 110 ("same decade") and line 73 (a market-share claim with no source).
- [ ] Each fact's value matches its source at the stated locator. 17 of 19 are exact. F003's wording goes beyond its source. F019 is contradicted by the primary filing.
- [x] Facts sourced only from news or "other" have a second source (F016, F017, F019).
- [ ] No claim of wrongdoing about a named person beyond what sources state. Line 89 ("its new owners had loaded it with debt") needs neutral wording (fix 7).
- [x] No investment advice; no "buy", "sell" or price-target language.

## B. Originality and policy (gate 1)

- [x] Angle, thesis and structure differ from the previous two episodes. This is episode 001, so there is nothing to compare against. It uses "The fork in the road" from the bible, adapted.
- [x] Contains a myth-vs-number segment based on real data (Scene 06).
- [x] Narrator does not present itself as a human expert. "Brian" is an AI voice. The narration only says "we" for the channel and never claims to be a person, adviser or insider. "Ehsan" is the real owner and is credited as editor, as `docs/strategy-review-2026-12-10.md` says.
- [x] Altered or synthetic realistic visuals are flagged. None are planned: only stylised illustrations, charts, maps and timelines. Packaging must still disclose the AI narration.

Other channel rules:
- No third-party footage in any visual note: pass.
- The old jingle is not used or referenced: pass.
- The company logo is not specified anywhere. If it is used, it may only identify the company (bible).

## Fact verification table

| Fact | Status | Note |
| --- | --- | --- |
| F001 | verified | 8-K Ex. 99.1 (Mar 17, 2005): affiliates of KKR, Bain Capital Partners and Vornado; "a transaction value of $6.6 billion plus the assumption of debt"; $26.75 per share in the headline. |
| F002 | verified | 8-K Item 1.01: each share "converted into the right to receive $26.75 per share in cash"; agreement announced Mar 17, 2005. |
| F003 | verified (date only) | Ex. 99.1 dated July 21, 2005 confirms the acquisition was completed and the three investors hold equal stakes. It does **not** say the company "became private" or was delisted. Claim wording must change or get a source (fix 6). `verified_by_qa` left false. |
| F004 | verified | Ex. 99.2 is the Offer to Purchase for the 8¾% Debentures, dated May 27, 2005: "As a result of the contemplated financing of the Merger ... Parent has advised us that ... Toys "R" Us and Toys "R" Us-Delaware, Inc. will increase substantially the amount of their debt." The phrase comes from the buyer ("Parent"), as reported in the company's filing. The claim wording matches. |
| F005 | verified | FY2016 10-K, Statements of Operations: Net sales $11,540M (FY2016), $11,802M (FY2015), $12,361M (FY2014). The FY2016 column is headed "Fiscal Years Ended January 28, 2017". |
| F006 | verified | Operating earnings 460 / 378 / 191 (FY2016 / FY2015 / FY2014). This is a company-wide figure that includes the international segment and corporate costs. It is not a store-level figure (fix 2). |
| F007 | verified | Interest expense (457) / (429) / (451). This is an accrual expense. Cash "Interest paid" (supplemental cash-flow disclosure) was $385M / $393M / $380M, and FY2016 expense includes $40M "Amortization and write-off of debt issuance costs and debt discount" (fix 1). |
| F008 | verified | Item 1 Overview: "Net loss attributable to Toys "R" Us, Inc. of $36 million". Statements of Operations: (36) / (130) / (292). |
| F009 | verified | Cash flows: Capital expenditures (252) / (219) / (207). |
| F010 | verified | Balance sheet at Jan 28, 2017: Long-term debt 4,642; Current portion 119; total 4,761. Item 6 "Total debt" is also 4,761. |
| F011 | verified | Item 7 Contractual Obligations. Columns: "Fiscal 2017", "Fiscals 2018 & 2019", "Fiscals 2020 & 2021", "Fiscals 2022 and thereafter", "Total". Long-term debt row: 109 / **2,148** / 2,402 / — / 4,659. Footnote: excludes finance obligations for capital projects and capital lease obligations. Context: the risk factors give "approximately $446 million of final debt maturities within two years", so most of the 2,148 falls in fiscal 2019. That agrees with F017's "$1.7 billion due in 2019". |
| F012 | verified | Item 1: "operated 1,691 stores and licensed an additional 257 stores"; Domestic 879; International 812 operated plus 257 licensed in 37 countries and jurisdictions. Item 1 also says "the leading global specialty retailer of toys and baby products as measured by Net sales" (supports line 35). |
| F013 | verified | **Column order confirmed:** Exhibit 12 puts the most recent year first: Jan 30, 2016 (FY2015) 429; Jan 31, 2015 (FY2014) 451; Feb 1, 2014 (FY2013) 524; Feb 2, 2013 (FY2012) 480; Jan 28, 2012 (FY2011) 442. The fact's chronological order (442, 480, 524, 451, 429 for FY2011 to FY2015) is correct. Cross-check: FY2014 = 451 and FY2015 = 429 match the FY2016 10-K income statement, so the two series use the same definition. FY2012 was a 53-week year. |
| F014 | verified | FY2005 10-K Item 1: "In 2000, we entered into a strategic alliance agreement with Amazon.com, Inc." The company launched a co-branded toy store. By 2006 Toysrus.com ran three co-branded stores under the agreement. |
| F015 | verified | Suit filed May 21, 2004 in the Superior Court of New Jersey, Chancery Division, Passaic County. Opinion issued Mar 1, 2006. Final order of Mar 31, 2006 terminated the agreement as of that date, with a wind-down to June 30, 2006. Amazon appealed. |
| F016 | verified | TechCrunch quotes Amazon's SEC filing: "On June 11, 2009, Amazon.com entered into a settlement agreement ... a one-time payment from Amazon.com of $51 million". Courthouse News agrees on $51M. The quoted primary text makes this effectively filing-sourced. |
| F017 | verified | CNBC (Sept 18, 2017, "announced Monday"; Sept 18, 2017 was a Monday): "$4.9 billion in debt ... $1.7 billion of which is due in 2019". Fortune (Sept 19) gives a "$5 billion debt burden" and "Another $1.7 billion in debt falls due in 2019". The two agree, allowing for rounding. |
| F018 | verified | Doc 2050 PDF reached. Case 17-34665 (KLP), Bankr. E.D. Va., filed 03/15/18. Quote: "liquidate the existing inventory in all of the Debtors' 735 remaining U.S. stores" and "begin an orderly wind-down of the U.S. operations". It also says "2017 U.S. holiday sales came in well below worst case projections", which supports "after a weak holiday season" on line 98. |
| F019 | corrected (disputed) | The primary source, Doc 2050 footnote 13, says: "The stores and distribution centers currently employ approximately 30,000 employees" and "The Global Resource Center currently has over 1,100 employees." AP/ABC6 says "eliminating the jobs of some 30,000 employees". Entrepreneur (citing USA Today) gives "33,000 workers ... across its stores and Wayne, N.J., headquarters". The two sources disagree, and the court filing supports about 30,000 store and distribution-centre jobs. None of the sources records completed job losses; they describe the workforce at the time of the motion (fix 5). `verified_by_qa` left false. |

`verified_by_qa: true` was set for F001, F002, F004 to F018 (17 facts). The JSON is still valid and the validator passes.

## Arithmetic check ("our arithmetic")

| Line | Claim | Recomputed | Result |
| --- | --- | --- | --- |
| 15 | 99 cents of every operating dollar | 457 / 460 = 0.9935 | Arithmetic OK. The wording "went straight to its lenders" is wrong (fix 1). |
| 17 | $3M gap | 460 − 457 = 3 | OK |
| 36 / 38 | "about six and a half percent" / "-6.6%" | (12,361 − 11,540) / 12,361 = 6.64% | The narration and the on-screen label disagree (fix 9). |
| 59 | about $2.8B over six years | 442 + 480 + 524 + 451 + 429 + 457 = 2,783 | OK |
| 62 | interest "almost twice" capex | 457 / 252 = 1.81x | OK |
| 64 / 65 | capex "almost tripled", to about $700M; "$709M" | 252 + 457 = 709; 709 / 252 = 2.81x | Arithmetic OK. The premise is flawed (fix 4). |
| 76 | "about $4.8B" long-term debt; "more than $2B" due FY2018–19 | 4,761; 2,148 | OK |
| 90 | "Two decisions, five years apart" | 2000 → 2005 | OK |

## Required fixes

1. **Lines 14, 15, 58 and 62: interest expense described as cash "paid" to lenders.**
   - The $457M (F007) and the F013 series are interest *expense*.
   - Cash interest actually paid in FY2016 was $385M (FY2016 10-K, Supplemental Disclosures of Cash Flow Information). The expense includes $40M of non-cash amortization of debt issuance costs and discount.
   - Note: the topic brief's "corrected: interest was paid, not owed" is itself wrong.
   - Proposed replacements:
     - Line 14: "That same year, its interest bill came to four hundred and fifty-seven million dollars [F007]."
     - Line 15: "Its interest expense equalled ninety-nine cents of every dollar it earned from operations. (Our arithmetic from [F006] and [F007].)"
     - Line 58: "In fiscal 2011, Toys "R" Us booked four hundred and forty-two million dollars of interest expense [F013]. …"
     - Line 62: "Its interest bill was almost twice what it invested in its own future."
   - Optional: add a new fact for cash interest paid ($385M). It still equals 84 cents of every operating dollar, so the thesis holds.

2. **Lines 13, 23 and 74: operating earnings described as store-level profit.**
   - F006 is company-wide operating earnings. It includes the international segment and is after corporate costs. It is not "from running its stores" or "at the store level".
   - Proposed replacements:
     - Line 13: "...made four hundred and sixty million dollars in operating profit [F006]."
     - Line 23: "...a company that still made an operating profit ran out of road."
     - Line 74: "...the business still produced four hundred and sixty million dollars of operating earnings [F006]."

3. **Lines 73 and 74: "Competition shrank the profit" is contradicted by the cited fact.**
   - F006 shows operating earnings *rising*: $191M (FY2014), $378M (FY2015), $460M (FY2016).
   - "Competitors, online and in big-box stores, were taking share" has no source.
   - Proposed replacement for lines 73 and 74: "Part of that is true. Sales were falling [F005]. But here is the number. Over those same two years, operating earnings didn't fall. They rose, from one hundred and ninety-one million to four hundred and sixty million dollars [F006]. Competition squeezed sales. It didn't erase the profit."
   - The share claim must either be deleted or get a new sourced fact (for example the competition risk factor in the FY2016 10-K).

4. **Lines 24, 50 and 64 to 65 (counterfactual): all interest is attributed to the 2005 buyout.**
   - Toys "R" Us already had debt before the deal. F001 itself says "plus the assumption of debt", and line 46 repeats it.
   - The FY2005 10-K MD&A gives consolidated interest expense of $130M in fiscal 2004 (the last year before the buyout) and $394M in fiscal 2005. "Without that bill" therefore cannot mean zero interest.
   - Proposed fix: add a new fact, F020: "Interest expense was $130 million in fiscal 2004 and $394 million in fiscal 2005" (source: FY2005 10-K, https://www.sec.gov/Archives/edgar/data/0001005414/000119312506093096/d10k.htm, MD&A, Interest expense). Then model only the increase.
   - Line 64 replacement: "Now imagine the same business, but with the interest bill it carried before the buyout, about one hundred and thirty million dollars a year [F020]. This is our model, not history. The extra three hundred and twenty-seven million could have more than doubled its investment that year, from two hundred and fifty-two million to about five hundred and eighty million. (Our arithmetic from [F007], [F009] and [F020].)"
   - Check: 457 − 130 = 327; 252 + 327 = 579; 579 / 252 = 2.3x.
   - Line 65 visual: change "Our model: $709M" to "Our model: $579M", keep the "Hypothetical" label, and add the footnote "assumes pre-buyout interest level (FY2004)".
   - Alternative: keep $709M, but say explicitly "with no interest bill at all" and drop the implication that the 2005 decision caused all of it.

5. **Line 99 and F019: the job number.**
   - The primary filing (Doc 2050, footnote 13) gives about 30,000 store and distribution-centre employees, plus over 1,100 at headquarters. AP gives "some 30,000".
   - 33,000 is a secondary figure (USA Today via Entrepreneur) that includes headquarters.
   - "Lost their jobs" is not what the sources record: they describe the workforce at the time of the motion.
   - Proposed replacement: "The motion put the jobs of about thirty thousand store and warehouse workers at stake [F019]."
   - Research must update F019: value 30000; primary source Doc 2050, footnote 13, kind "filing"; second source AP/ABC6; note the 33,000 figure as the USA Today total that includes headquarters.
   - Line 100: keep the two-second silence after the job number.

6. **Line 47 and F003: "stopped being a public company".**
   - The cited release does not say this. Also, the company kept filing 10-Ks with the SEC after 2005 because of its public bonds, and those are the filings this episode relies on.
   - Proposed replacement: "On the twenty-first of July 2005, the deal closed, and the three investors now owned Toys "R" Us in equal shares [F003]."
   - Update the F003 claim to match.

7. **Lines 89 and 90: wording about Bain, KKR and Vornado, and an overstatement.**
   - "its new owners had loaded it with debt" attributes the action and implies intent. The filing says the merger financing would substantially increase the company's debt.
   - "The first handed away its online future" is an unsupported causal claim, and it contradicts the "No" two sentences earlier.
   - Proposed replacement for line 89: "...and then had to build its own just as the buyout financing had substantially increased its debt [F003] [F004]."
   - Proposed replacement for line 90: "Two decisions, five years apart. The first left it without a store of its own in the early years of online shopping [F014]. The second took the money it needed to catch up [F007]."

8. **Line 3: the title is not fairly supported as a single-cause claim.**
   - The script itself says "Amazon hurt it" (line 16) and that the lesson is competition and debt "both at once" (line 107).
   - Per Doc 2050, the immediate trigger for liquidation was 2017 holiday sales "well below worst case projections".
   - The number behind the title (interest ≈ operating earnings) is solid. "Amazon Didn't Kill Toys R Us" is not.
   - Options for the owner, who chose this title:
     - "Amazon Didn't Kill Toys R Us Alone. This Number Did the Rest."
     - "Toys R Us Made $460 Million. Its Interest Bill Was $457 Million." (brief option 1, with "paid" removed, see fix 1)
     - A bible-formula variant.
   - The title is the owner's decision, but it must match the script.

9. **Line 36: the percentage disagrees with the on-screen label (line 38, "-6.6%").**
   - Replace "about six and a half percent" with "about six point six percent" (or "nearly seven percent", and change the visual to match).

10. **Line 100 (visual): the store counter is wrong.**
    - "The store-count counter from Scene 03 ticks down to 0" starts from 879 (January 2017). At the motion there were 735 US stores (F018).
    - Change to: the counter shows 879 (Jan 2017), then 735 (Mar 2018, label "remaining US stores"), then 0, captioned "Plan: liquidate all 735 [F018]".

11. **Line 110: next-episode bridge.**
    - "collapsed in the same decade" is inaccurate if "decade" means the 2010s: Bed Bath & Beyond filed in 2023, Toys "R" Us in 2017.
    - "No buyout. No private-equity debt" and the cash-choice claim have no source in this episode.
    - Proposed replacement: "Next week: Bed Bath & Beyond. No buyout, a few years later, and a very different choice about what to do with its cash." Episode 002's fact sheet must support it before publishing, or use only the first and last clauses.

## Optional improvements

1. **Line 87, "at the height of the dot-com boom":** the source gives only the year 2000. Safer: "during the dot-com era".
2. **Line 35:** cite the 10-K wording to support it: "the leading global specialty retailer of toys and baby products as measured by Net sales" (FY2016 10-K Item 1). Add it as a fact or extend F012.
3. **Line 98:** add the Doc 2050 holiday-sales quote to F018's locator. "The plan was to restructure and keep going" has no source; cite CNBC or the first-day declaration.
4. **Line 49:** slightly more precise: "A 2005 company filing put it plainly: because of how the deal would be financed, Toys "R" Us would 'increase substantially the amount of' its debt [F004]."
5. **Line 51 (visual): "a much taller stack labelled Borrowed".**
   - The proportions are unsourced.
   - Either source the equity and debt amounts (the FY2005 10-K MD&A lists the merger financings), or draw the stacks without implied scale.
   - Long-term debt went from 1,860 to 5,540 (FY2005 10-K Selected Financial Data). That would make a sourced before/after chart, but QA could not see the column headers, so Research must confirm the fiscal years first.
6. **Lines 76 and 97:** two debt totals (about $4.8B in Jan 2017, $4.9B in Sept 2017) may confuse viewers. Keep the dates on screen for both cards.
7. **Lines 4 to 112, timestamps:**
   - The header says about 10 minutes, and the narration is 1,331 words (about 9.2 minutes at 145 wpm).
   - The scene timestamps run past 13:00 (Scene 07 at 10:00, Scene 09 at 13:00). Re-time the scenes.
8. **Line 58:** optional on-screen footnote: "FY2012 was a 53-week year".
9. **Packaging:** disclose the AI narration in the description. If the logo is used, use it only to identify the company.

## Notes

- Every source in the fact sheet was reachable. No figure was guessed.
- No changes were made to `script.md`.
- `fact_sheet.json` was changed only by adding `verified_by_qa: true` (17 facts).
- Research agent to-do: update F003 and F019. Add F020 (FY2004/FY2005 interest expense, $130M / $394M, FY2005 10-K MD&A). Optionally add a fact for cash interest paid ($385M) and a sourced competition fact.
