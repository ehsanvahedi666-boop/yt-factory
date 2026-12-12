# QA re-check: human-layer card + stills plan v2 (2026-12-12)

QA agent: independent. Commits 9e83c56 and 0bcd3d0. `validate.py`: **OK**. QA edited only this file.

## 1. Human-layer card: **PASS**

- **Card text is identical in all three places:** the `script.md` scene 11 Visual line, `edit/shots_spec.py` shot 11.6 and the F044 claim. The card reads "Told: no severance." / "Nov 2018: KKR and Bain Capital pledged $20M for eligible former workers."
- **Sources:**
  - KKR/Bain release, Nov 20, 2018: $10M each; "certain former … employees", with eligibility rules.
  - AP, Nov 20, 2018: "workers were informed they would not get severance".
- **Fit:** 15 words, so it can be read in about 5.5 s of the 6.5 s silence. "No music sting." now closes the Visual line. The contradiction about "two seconds" is gone.
- **F044:** the claim changed only by the added note on the June 2019 $2M severance settlement. QA had already confirmed that settlement in Retail Dive (Jun 28, 2019), so the fact still holds and `verified_by_qa` stays true.
- **Not blocking:**
  - Add the settlement's source URL to F044 (https://www.retaildive.com/news/ex-toys-r-us-employees-win-2m-severance-agreement/557888/).
  - The Visual line still says "Then: the US store counter…". The counter (11.4) actually comes before the card (11.6). `shots_spec.py` has the right order, so this is wording only.

## 2. Stills plan v2 (real CC BY photos): **PASS with 3 required fixes before picture lock**

**Licences.**
- QA re-read the Commons metadata (API) for six files, and every one matches the plan:
  - R1 CC BY 3.0, TomasEE, 11 Mar 2012
  - R2 CC BY 2.0, Mike Mozart, 12 Mar 2014
  - R3 CC BY 4.0, JJBers, 24 Feb 2018
  - R4 CC BY 2.0, Phillip Pessar, 14 Apr 2018
  - R5 CC BY 2.0, Phillip Pessar, 30 Mar 2018
  - R7 CC BY 2.0, Talor Berthelson, 17 Jun 2018
- No file has a Restrictions field.
- R6 and R8 could not be re-read: Commons returned "too many requests".

**Content.** QA viewed R1, R3, R4, R6, R7 and R8 at 500 px.

| Shot | Photo | Narration at that moment | Result |
| --- | --- | --- | --- |
| 3.9 | R1, flagship interior with Ferris wheel, 2012 | "For a generation of kids… the destination" | OK. There is no date on screen and the narration makes no date claim. |
| 8.1 | R2, store front, 2014 | "this wasn't a dying corner store" (early 2017) | OK (not viewed; the plan's preview check stands). |
| 11.1 | R3, open Toys/Babies "R" Us, Feb 2018 | Chapter 11, Sept 2017 | OK. It is an ordinary trading store during Chapter 11, with no closing signs. |
| 11.3 | R4, "GOING OUT OF BUSINESS", Apr 2018 | "The plan was to restructure and keep going. It didn't work." | **Fix 1.** The shot starts on "the plan was", so the liquidation banners are on screen under "keep going". |
| 11.4 plate | R5, closing store, 30 Mar 2018 | the Mar 15, 2018 motion | OK. The photo is from after the motion. |
| 11.6 plate | R6, emptied aisle with caution tape, Jun 2018 | the severance card | OK. The month matches F044 (June liquidation). |
| 12.1 | R7, emptied aisle, Jun 2018 | "The lesson…" | OK. |
| 12.4b | R8, Times Square, 2009 | "Which Toys "R" Us was yours?" | **Fix 2.** The store is only in the lower right. The frame is dominated by other brands' billboards (Pepsi, LG and others). |

**Credit block.**
- Complete for author, title, licence and changes made.
- Not yet complete for CC BY: the source link per file is missing (fix 3).

## Required fixes

1. **Shot 11.3.** Put R4 on screen no earlier than "It didn't work". For example, start 11.3 at `["it", "didn't", "work"]` and let shot 11.2 hold over "The plan was to restructure and keep going".
2. **Shot 12.4b.**
   - Crop R8 to the Toys "R" Us façade so that no other brand dominates the frame.
   - Check the crop resolution at full size. If it is too soft for 1080p, use R1 again or P03 instead.
   - Blur any identifiable faces, as the plan already says.
3. **Credit block.**
   - Add each file's Commons page URL to its line in the description. The URLs are in `stills_plan_v2.json`.
   - Re-confirm R6 and R8 as CC BY 2.0 at download. QA was rate-limited. R6 is from the same Flickr set as R7, which QA did confirm.

---

# QA gate 1, v3.6 human-layer card (2026-12-12)

Result: **FAIL** (one wording fix to the card, and one line removed from the Visual line). F044 is verified.

- QA agent: independent. Checked: `git diff 8b7bbb4 8a9be41` on `script.md`, `edit/shots_spec.py` shot 11.6, and F044.
- `validate.py`: **OK**. `check_performance.py`: **OK**, 12/12. The narration is unchanged.
- QA edited only this file and F044's `verified_by_qa` flag.

**F044: verified, set true.**
- **KKR/Bain Capital release (Nov 20, 2018).** "KKR and Bain Capital have each committed $10 million to the Fund", for "certain former Toys "R" Us employees in the U.S. business who lost their jobs". Eligibility: at least one year of tenure, and annual income of $5,000-110,000. Independent administrators run it (Feinberg, Biros).
- **AP (Nov 20, 2018).** During the June liquidation, "workers were informed they would not get severance".
- The claim says exactly what the sources say.

**Card: FAIL.**
- **"No severance." is not accurate as a flat statement.**
  - On about June 27, 2019, the bankruptcy court approved a **$2 million settlement of the workers' severance claims** against the wind-down entity: $60 per full-time worker and $34 per part-time worker. Sources: Bloomberg and Retail Dive, Jun 27-28, 2019.
  - What the sources support is that workers were *told* there would be no severance.
  - Stating the fact the sources give is neutral. A flat "No severance." is also contradicted by the 2019 payments.
- **"for former workers"** reads as all of them, and the fund had eligibility rules. Say "eligible former workers". AP's "for the 30,000 workers" is AP's summary; the release itself says "certain".
- **Balance.** The card states one fact against the workers and one in the firms' favour, and assigns no motive. That is neutral.

## Required fixes

1. **Card text** (script Visual line, scene 11, and `shots_spec.py` shot 11.6). 15 words, readable in about 5.5 s.
   - big: **"Told: no severance."**
   - sub: **"Nov 2018: KKR and Bain Capital pledged $20M for eligible former workers."**
   - Keep the source line "KKR / Bain Capital release, Nov 20, 2018; AP" and the tag [F044].
2. **Scene 11 Visual line.** Delete "two seconds of silence after the job number". It contradicts "held 6.5 s" earlier in the same line. The line should end "No music sting."

Not blocking:
- Line 1 of the script header says "QA gate 1 PASS 2026-12-12". That will be true again only once the two fixes above are in.
- Optionally, the research agent can add the June 2019 $2M severance settlement to F044's notes, so that future copy does not drop the word "told".

---

# QA gate 1, script v3.6 re-check (2026-12-12)

Result: **PASS**

- QA agent: independent. Checked: `git diff 2a7c0c1 b6c6c5a` (script, performance script, fact sheet) and new fact F043.
- `validate.py`: **OK**. `check_performance.py`: **OK**, 12/12.
- Fact sheet: only F042 (second source) changed and F043 was added. No other fact changed.
- QA edited only this file and F043's `verified_by_qa` flag. All 43 facts are now verified.

| v3.6 item | Result |
| --- | --- |
| Fix 1, scene 02 | **Resolved.** "And we won't take the usual story on trust. We'll check it against the company's own filings, line by line." It is the same in the performance script. |
| Fix 2, F043 | **Verified, set true.** The FY2012 10-K, Item 5 says "since its 1992 initial public offering". The FY2021 10-K, Item 5 says "traded on The Nasdaq Global Select Market under the symbol BBBY". The 8-K of Apr 25, 2023, Item 3.01 records the Nasdaq delisting notice after the Chapter 11 filing, with trading suspended from May 3, 2023. "Never taken private" follows from three things: the company was listed at each of those points; F042 shows buybacks of its own listed stock without a break from 2004 to 2022; and the FY2012 10-K counts its history from the 1992 IPO, with no later re-listing. The scene 12 line is tagged [F043], and F043 is on the Facts line. |
| Fix 3, scene 05 card | **Resolved.** |
| Fix 4, F042 second source | **Resolved.** It is now the FY2022 10-K on sec.gov. |
| Fix 5, header and scene 12 card | **Resolved.** The card text matches the narration: "≈ $11.7B" fits "nearly twelve billion". Updating the shot list at picture lock is accepted. |
| Advisory a, scene 07 | **Done.** "…still a giant." leads into scene 08's "this wasn't a dying corner store" without repeating it. |
| Advisory b, scene 10 | **Done.** "In 2017, the clock ran out [F017]." |
| Advisory c, header | **Done.** QA count is 2,214 words. "About 2,215" and "about 13.5 min" at about 166 wpm are consistent. |
| Advisory d, delivery | **Done.** No word is stressed in the buyback line. |

Not blocking, for the research agent:
- **F043 locator.** It paraphrases the FY2012 10-K as "common stock traded since its 1992 initial public offering". The filing's words are "has not paid cash dividends on its common stock since its 1992 initial public offering". Quote that exactly.
- **F043 8-K URL.** Add the 8-K's own URL, as F041 has it: https://www.sec.gov/Archives/edgar/data/886158/000119312523115523/d89202d8k.htm.
- **Header line 7.** It still ends "Narration and facts are unchanged". That has not been true since v3.5. Delete it at the next edit.

---

# QA gate 1, script v3.6 changes (2026-12-12)

Result: **FAIL**
- Three lines pass and two need small fixes before the voice pickups are recorded.
- Facts F041 and F042 are verified.

- **QA agent and scope.** Independent: QA did not write these lines. Checked: `git diff 629d09d a378b9b` on `script.md`, `performance_script.md` at 53b42dc, F041/F042, and the first line of each next scene.
- **Validators.** `validate.py`: **OK**. `check_performance.py`: **OK**, 12/12.
- **Fact sheet.** It was rewritten in a378b9b, but the change is formatting only. QA compared it semantically: only F041/F042 were added, and no earlier fact changed.
- **QA edits.** Only this file and the two `verified_by_qa` flags below.

## Facts (WebFetch on sec.gov, 2026-12-12)

| Fact | Result |
| --- | --- |
| F041 | **Verified, set true.** 8-K filed Apr 25, 2023, Item 3.01: petitions filed "on April 23, 2023" in "the U.S. Bankruptcy Court for the District of New Jersey". A Nasdaq "Delisting Notice" came on April 24; trading was "suspended at the opening of business on May 3, 2023". The FY2022 10-K (Item 3) confirms that the company and "materially all" of its subsidiaries filed (some subsidiaries were not included). "Went bankrupt" is a fair plain-English description. |
| F042 | **Verified, set true.** FY2021 10-K, Item 5: "approximately $11.685 billion" repurchased since 2004 through the end of Fiscal 2021. FY2022 10-K (sec.gov, `000088615823000059/bbby-20230225.htm`), Item 5 and Item 7: "approximately $11.731 billion" through the end of Fiscal 2022. "Nearly twelve billion" is a **fair rounding**: both figures round to $12B, and "nearly" correctly says the figure is below 12. **Required fix 4:** the fintel.io second-source URL is a mirror, not a primary source, and it did not load. |

## Line by line

| # | Line | Result |
| --- | --- | --- |
| 1 | Scene 02 "And we won't take anyone's word for it. We'll go through the company's own filings, line by line." | **FAIL (wording).** The promise is too absolute. Five facts used in the film are news reports, not filings: F017 CNBC (the $4.9B in the hook), F028 AP/NPD ("Analysts said…"), F016 TechCrunch, F034 AP, F036 Fortune. A viewer sees "Source: CNBC" at 0:10, then hears at about 1:05 that we take no one's word. That undercuts the channel's main promise. Fix 1. |
| 2 | Scene 05 "We can't judge anyone's motives. But we can follow the bill. And within five years, the company went looking for a way out." | **PASS.** July 21, 2005 (F003) to May 27, 2010 (F035) is 4.85 years, so "within five years" is right and correctly tagged. "A way out" matches F035 (proceeds mainly to repay debt) and scene 06's first line and title ("The debt was the obvious problem…", "The way out that never opened"). It judges no motive. "We" is the channel, as elsewhere. Fix 3 (on-screen arithmetic). |
| 3 | Scene 07 "That's what the bill cost. And the company paying it was far bigger than most people think." | **PASS.** It makes no new factual claim. The size claim is shown at once by F012/F021 in scene 08. "Than most people think" is rhetoric of the same kind as the accepted "Everyone says Amazon killed…". Advisory a. |
| 4 | Scene 10 "And in the autumn of 2017, the clock ran out [F017]." | **PASS.** The Chapter 11 filing was Sept 18, 2017 (F017). That is autumn by the meteorological calendar, but 4 days before the US astronomical start of fall. It leads straight into scene 11 ("On the eighteenth of September 2017…"). Advisory b. |
| 5 | Scene 12 "It never carried a buyout bill like this one. Instead, it spent nearly twelve billion dollars buying back its own shares [F042]. And it still went bankrupt [F041]." | **FAIL (missing source).** The claim is true and can be sourced from primary filings, but no fact in the sheet carries it, and the sentence has no tag. QA found the sources: FY2012 10-K, Item 5, "since its 1992 initial public offering"; FY2021 10-K, Item 5, "traded on The Nasdaq Global Select Market under the symbol BBBY"; and the F041 8-K (Nasdaq delisting only after the 2023 Chapter 11). An LBO would have taken the shares off the market, and the buyback programs run without a break from 2004 to 2022 (F042). The rest of the line is accurate and neutral: it states facts and assigns no blame. Fix 2. |

## Required fixes

1. **Scene 02** (script and performance script).
   - Replace with: **"And we won't take the usual story on trust. We'll check it against the company's own filings, line by line."**
   - This keeps the method promise and the energy, and no longer claims that every source is a filing.
2. **Scene 12**, either option.
   - **(A, preferred, keeps the owner's line)** The research agent adds **F043**: "Bed Bath & Beyond was a public company from its 1992 initial public offering until Nasdaq delisted it after its April 2023 Chapter 11 filing; it was never taken private." Sources:
     - FY2012 10-K, https://www.sec.gov/Archives/edgar/data/886158/000110465913035115/a13-8110_110k.htm, Item 5;
     - the FY2021 10-K, Item 5;
     - the F041 8-K, Item 3.01.

     Then the line reads: "It never carried a buyout bill like this one [F043]." QA then verifies F043.
   - **(B, no new fact)** "Next week: Bed Bath and Beyond. A very different way to run out of money. It spent nearly twelve billion dollars buying back its own shares [F042]. And in 2023, it went bankrupt [F041]."
3. **Scene 05 Visual**, on-screen arithmetic: add `Card: "Deal closed Jul 21, 2005 → IPO filing May 27, 2010: under 5 years", source "Form 8-K 2005; Form S-1 2010".`
4. **F042 second_source** (research agent): change the URL to https://www.sec.gov/Archives/edgar/data/886158/000088615823000059/bbby-20230225.htm (FY2022 10-K, Items 5 and 7, "approximately $11.731 billion").
5. **`storyboard.md`** is v2, built from v3.5. Before production, add shots for the new lines: the scene 05 card (fix 3), and the scene 12 next-episode card showing the BBBY numbers with "10-K FY2022; 8-K Apr 2023". Also update header line 7 of `script.md`, which still says "storyboard.md v1".

## Advisories (not blocking)

- **a. Scene 07 → 08.**
  - "far bigger than most people think" is followed at once by "And remember, this wasn't a dying corner store", so two lines in a row make the same point.
  - Option: "And the company paying it was still a giant." This sets up the title of scene 08.
- **b. Scene 10.** "In 2017, the clock ran out [F017]" avoids the autumn/equinox question and still does not repeat scene 11's exact date.
- **c. Header.** Update the word count and runtime: the v3.6 narration is about 85 words longer.
- **d. Scene 12 delivery.** The performance script stresses "TWELVE" in "nearly TWELVE billion". That pushes toward the round number. Stress "buying back" instead, or no word.

---

# QA gate 1, script v3.5 re-check (2026-12-11)

Result: **PASS**

- QA agent: independent. Scope: `diff /tmp/script_v35a.md script.md`, `storyboard.md` v2 (shots 3.x, 4.6, 7.2, 7.6, 9.5, 9.5b), the F040 locator.
- `validate.py`: **OK**. `check_performance.py`: **OK**, all 12 scenes. The scene 07 line in `performance_script.md` matches the script.
- QA edited only this file.

| v3.5 item | Result |
| --- | --- |
| 1. Scene 03 1984 map | **Resolved.** It is gone from the Visual line, the Facts line (no F024) and the storyboard (no shot 3.5, no 1984/Canada/Singapore anywhere). Only the change log mentions it. |
| 2. Facts lines | **Resolved.** Scene 04 has F038, scene 07 has F039, scene 09 has F040 and F009, exactly as required. |
| 3. On-screen arithmetic | **Resolved.** The Scene 07 and Scene 09 Visual lines carry the required text word for word. |
| 4. Storyboard | **Resolved.** It is v2, built from v3.5. 4.6 adds "after $698M of restructuring and other charges" (fair for F038). 7.2 adds "≈ $1.4B". 7.6 adds "− $45M … = $415M" beside $457M. 9.5 reads "$4.76B debt". New shot 9.5b is the Adjusted EBITDA card with the "Not cash flow" footnote. |
| 5. F040 locator | **Resolved.** It now reads "Item 1, Overview: 'Adjusted EBITDA of $792 million'; Item 6 reconciliation: EBITDA 770, Adjusted EBITDA 792". All 40 facts have `verified_by_qa` true. |
| Advisory a | **Done.** "And that four hundred and sixty million included…" is clear and accurate (F006, F039). |
| Coordinator's debt card | **Accepted.** "Debt $4.76B (Jan 2017, incl. current portion)" matches F010: 4,642 + 119, with no short-term borrowings. |

Not blocking:
- The header says 2127 words. The advisory-a wording added 4, so the count is now 2,131; it is still about 16 minutes. Update it with the next edit.
- Line 1 still says "awaiting QA of the v3.5 changes". It can now say "QA gate 1 PASS 2026-12-11".
- Shots 9.5 and 9.5b carry no source line. The script's Visual line has "10-K FY2016"; production should show it.
- Gate 2 must still check how the voice says "EBITDA".

---

# QA gate 1, script v3.5 changes (2026-12-11)

Result: **FAIL** (narration cleared; the fixes touch only Visual lines, Facts lines, the storyboard and one locator)

- QA agent: independent (did not write the script). Scope: `diff /tmp/script_v34.md script.md`, new facts F038-F040, and the files those changes affect.
- `python3 pipeline/validate.py episodes/001-toys-r-us`: **OK** (before and after the flag change). `python3 pipeline/check_performance.py script.md performance_script.md`: **OK**, all 12 scenes.
- QA edited only this file and the three `verified_by_qa` flags below.

## Facts verified against the sources (WebFetch, 2026-12-11)

| Fact | Result |
| --- | --- |
| F038 | **Verified, set true.** 2002 Annual Report (Ex. 13), MD&A "Restructuring and Other Charges": the strategic initiatives "to reposition our worldwide business" led to "related restructuring and other charges of $698 million in 1998 and $396 million in 1995". The source does **not** say pre-tax or after-tax (it gives a pre-tax/after-tax split only for 2001). Fiscal 1998 = year ended Jan 30, 1999, net loss $(132)M (matches F027). |
| F039 | **Verified, set true.** 10-K FY2016, Item 7 "Other Income, Net": $149M, up $61M, "primarily due to a $45 million gain on the sale of the FAO Schwarz brand". Statement of Operations order: SG&A 3,480, D&A 317, Other income, net (149), Total operating expenses 3,648, **Operating earnings 460**. So the gain is inside the $460M. |
| F040 | **Verified, set true.** 10-K FY2016, Item 6 reconciliation: net loss (36) + tax 34 + net interest 455 + D&A 317 = EBITDA 770; adjustments net +22 (including gains on sales of assets of (46), which removes the FAO gain) = Adjusted EBITDA 792. The company calls it a non-GAAP measure and warns against undue reliance on it. **Locator error:** the "Adjusted EBITDA of $792 million" sentence is in Item 1, Overview, not Item 7 (fix 5). |

Also re-checked: F010 balance sheet has no short-term borrowings line, so 4,642 + 119 = 4,761 is all balance-sheet debt and "about four point eight billion dollars of debt" is right. F032 (Nov 22, 2004, John Eyler) itself says "our Strategic Review continues", and F030 (Aug 11, 2004) is headed as a strategic review that includes exploring a sale. So "with the review already under way" is accurate.

## Narration changes: all pass

- **Scene 04, F038.** "after almost seven hundred million dollars of restructuring and other charges" is fair for $698M. It does not say pre-tax or claim the loss came only from the charges.
- **Scene 05, CEO framing.** It is accurate (see above) and neutral. The editorial "Here's what makes the next part painful" is gone. Nothing suggests he misled anyone.
- **Scene 05 cut** ("It can show the cost…"). The paragraph still ends cleanly.
- **Scene 03 cut.** Narration flows: 1957 → "In early 1994…" (F025). F024 is no longer narrated (fix 1).
- **Scene 07 arithmetic.**
  - 442 + 480 + 524 = 1,446 → "about one point four billion" ✓.
  - Six years: 1,446 + 451 + 429 + 457 = 2,783 → "about two point eight billion" ✓.
  - 460 − 45 = 415 < 457 → "earned less than its interest bill" ✓. Removing only the FAO gain is conservative, because Other income also held other gains.
- **Scene 09, F040.**
  - 792 − 457 − 252 = 83 → "about eighty-three million" ✓.
  - It is introduced as "a measure the company itself reported". It is never called cash or profit, and Adjusted EBITDA already excludes the FAO gain, so nothing is counted twice.
- **"asked the court".** Scene 01 is followed at once by "At its bankruptcy filing"; scene 11 comes after Chapter 11. F018 says "the bankruptcy court" ✓.
- **"debt" (scene 09), Walmart, corner store, license.** All fine.
- **Risk.** No investment advice. No defamation risk found.

## Required fixes

1. **Scene 03.** The change log says "Map shot for 1984 removed", but it is still there.
   - Visual line: delete "A world map lights up Canada and Singapore (1984). "
   - Facts line: replace with `F022, F034, F023, F025`.
2. **Facts lines.**
   - Scene 04: `F033, F028, F027, F038, F026, F029, F020`.
   - Scene 07: `F013, F007, F009, F006, F039, F008, F020`.
   - Scene 09: `F005, F006, F007, F010, F011, F040, F009`.
3. **On-screen arithmetic** (the header says every "our arithmetic" calculation is shown on screen).
   - Scene 07 Visual, after "bars rise one by one", add: "A bracket over FY2011-FY2013: "≈ $1.4B". " After "Capital expenditure $252M", add: "Then "Operating profit $460M − $45M FAO Schwarz gain (one-time) = $415M", beside amber "Interest expense $457M". "
   - Scene 09 Visual, after the debt card, add: "Card: "Adjusted EBITDA $792M (company's own non-GAAP measure) − interest $457M − capex $252M ≈ $83M", footnote "Our arithmetic. Not cash flow; before taxes and debt repayment.", source "10-K FY2016". "
4. **`storyboard.md`** is still v1, built from v3.4, and it wins over the Visual lines. Rebuild it from v3.5 before production:
   - remove shot 3.5 (the 1984 map);
   - add shots for fix 3;
   - optionally add "$698M restructuring and other charges" to card 4.6.
5. **F040 locator** (research agent, not QA). Change "Item 7 Overview" to "Item 1, Overview". The rest of the locator (Item 6 reconciliation, EBITDA 770, Adjusted EBITDA 792) is correct.

## Advisories (not blocking)

- **a. Scene 07 "And even that included…"**
  - Problem: "that" can be heard as the "almost nothing" left after interest.
  - Clearer: "And that four hundred and sixty million included a one-time gain…"
- **b. Header.**
  - Narration is now 2,127 words (same counting method as v3.4).
  - Update to "about 2127 narration words"; that is still about 16 minutes.
- **c. "EBITDA".** Gate 2 checks the AI voice says it as one word ("ee-bit-dah"), not as letters.

---

# QA gate 1, script v3.4 final check (2026-12-11)

Result: **PASS**

- QA agent: independent (did not write the script or the description). Narrow check: `diff /tmp/script_v33.md script.md`, the title line in `description_draft.md`, and the six required fixes and advisories a-d of the v3.3 section below.
- `python3 pipeline/validate.py episodes/001-toys-r-us`: **OK**. QA edited only this file. No `verified_by_qa` flag was changed.

| # | v3.3 item | Result |
| --- | --- | --- |
| 1 | Title | **Resolved.** "Toys R Us: $460M Operating Profit. $457M Interest Bill." (55 characters; both numbers inside the first 40) is the same in `script.md` line 3 and `description_draft.md` line 3. $460M is qualified as operating profit (F006, operating earnings), so it can no longer be read as net profit (F008, net loss of $36M) or as sales. $457M is F007, called an "interest bill" with no "paid". It makes no single-cause "killed" or "mistake" claim, so the bible's title rule is met. |
| 2 | Promise timing | **Resolved.** The header and the Scene 01 visual carry the required wording. Narration is now 2,121 words (recounted, no tags or arithmetic lines). "almost" adds about 0.4 s, which is inside the header's "about" figures. Gate 2 checks them against the real audio. |
| 3 | "almost six months earlier" | **Resolved.** 178 days = 5.85 months. Tagged "(Our arithmetic from [F017] and [F018].)". |
| 4 | Scene 04 closing line | **Resolved.** "Because the deal that would triple its interest bill hasn't happened yet." F020: $130M to $394M, ×3.03, and the company put the rise down primarily to the merger borrowings. That is conservative, because FY2005 includes only about six months after the July 2005 close. Scene 05 states the attribution exactly ("mainly"). It no longer reuses The Fatal Board's phrasing: "decision" and "killed" are gone, and the only shared words, "hasn't happened yet", are ordinary English. The line now makes a specific, sourced claim rather than a single-cause claim. F020 was added to the Scene 04 facts line. |
| 5 | Scene 05 fairness paragraph | **Resolved.** "twelve more years" (12.16 years) is tagged "(Our arithmetic from [F003] and [F017].)". "took much of the money" is used. |
| 6 | Scene 09 "Because" | **Resolved.** It now reads "And the strangest part...". |
| a | "nothing but toys" | **Done.** |
| b | "a chain under pressure" | **Done.** |
| c | "735 remaining U.S. stores" | **Done.** |
| d | Runtime header | **Done.** "about 2121 narration words", "about 16 minutes" (2,121 / 145 + 1.5 = 16.1 min). Scene timestamps did not change, so the chapters still match. Re-timing from the real audio and Scene 07's short chart time stay open for gate 2. |

Remaining issues (none blocking):
- **Scene 05 facts line** does not list F017, which the new arithmetic tag cites. The narration tag is correct and the validator passes. Add F017 to the facts line for consistency with Scene 04.
- **Scene 01 visual order.** The new sentence says that both bars are fully on screen by about 0:20. The next sentence still begins "Then two bars grow side by side". Production should read this as "the grow animation finishes by about 0:20", not as an animation that starts afterwards. Gate 2 checks this.
- Advisories e-g of the v3.3 section are carried over unchanged (schedule promises, backup title, pinned comment).

---

# QA gate 1, script v3.3 + description v2 (2026-12-11)

Result: **FAIL**

- QA agent: independent (did not write the script or the description). This check covers only the v3.3 changes (`diff /tmp/script_v32.md script.md`), the new title, and `description_draft.md` v2.
- Inputs: `CLAUDE.md`; `docs/channel-bible.md` (wording rules, title rule, competitor teardowns); the v3.2 QA section; `script.md` v3.3; `fact_sheet.json` (37 facts, all `verified_by_qa`; no flag was changed); `description_draft.md` v2.
- `python3 pipeline/validate.py episodes/001-toys-r-us`: **OK**.
- **Why it fails:** six small wording or annotation fixes, listed below. The facts, the arithmetic and the chapters all hold.
  - The new title's "Made $460 Million" breaks the wording rule. The same year the company reported a net loss.
  - One sentence in Scene 09 was left orphaned when the subscribe ask moved out of it.
  - Two new lines overstate the case.
  - Two new derived durations carry no fact tags.
  - The promise-timing claim in the script header no longer matches the longer cold open.
- QA did not edit `script.md`, `description_draft.md` or `fact_sheet.json`.

## Issues (required)

1. **Title** (script line 3; description line 3).
   - Quote: "Toys R Us Made $460 Million. Its Interest Bill Was $457 Million."
   - Problem:
     - $460M is operating earnings (F006). Without a qualifier, "made $460 million" reads as profit or as revenue, and both readings are wrong.
       - That year the company reported a **net loss of $36M** (F008).
       - Its sales were $11.5B (F005).
     - The script's own line is correctly qualified: "made four hundred and sixty million dollars in operating profit". The title drops the qualifier, so the packaging promises something the video then has to correct.
     - "Interest Bill Was $457 Million" is fine. It follows the wording rule ("interest bill" means interest expense, and the title does not say "paid").
     - The title makes no single-cause "killed" or "mistake" claim, so the bible's title rule is met.
   - Required fix: replace the title in both files with **"Toys R Us Made a $460M Operating Profit. Its Interest Bill Was $457M."** (69 characters).
     - A shorter alternative if truncation matters: "Toys R Us: $460M Operating Profit, $457M Interest Bill" (54 characters).
     - Both are well under YouTube's 100-character limit.
     - The full recommended title (69 characters) fits a two-line mobile title. The shorter one keeps both numbers within the first 40 characters.

2. **Scene 01, promise timing** (script line 4 and the Scene 01 visual).
   - Quote (header): "$4.9B is paid off in the first 15 seconds, and the title's $460M / $457M in the first 25."
   - Problem: QA measured the narration in Python at 145 wpm, from fact-tag-free text with a 0.4 s pause per sentence.
     - The new 25-word cold-open sentence pushes the numbers back:

       | Number | Word position | Spoken at |
       | --- | --- | --- |
       | "four point nine billion dollars" | word 39-40 | about **0:16-0:17** |
       | "$460 million" | about word 63 | about **0:26-0:27** |
       | "$457 million" | about word 80 | about **0:33-0:35** |

     - The bible's thumbnail rule (pay off within 30 s) is still met for $4.9B. The header's 15 s and 25 s claims are not, and the title's $457M is spoken after 30 s.
     - Trimming words cannot fix this. Removing "let it" and merging the F006/F007 sentences gains only about 1-2 s.
   - Required fix:
     - Make the visual carry the promise. Add to the Scene 01 visual: "$4.9B lands on screen at the start of sentence 2 (about 0:10). Both bars, with their $460M and $457M labels, are fully on screen by 'Here's what that debt did.' (about 0:19-0:20)."
     - Correct the header to: "Promise rule: $4.9B on screen by about 0:10 (spoken about 0:16); $460M / $457M on screen by about 0:20 (spoken about 0:26 / 0:34). Gate 2 checks this against the real audio."

3. **Scene 01, "six months earlier".**
   - Quote: "At its bankruptcy filing six months earlier, it carried about four point nine billion dollars of debt [F017]."
   - Problem:
     - The filing was on Sep 18, 2017 (F017) and the motion on Mar 15, 2018 (F018): **178 days, 5.85 months**. "Six months" is a fair rounding, but it is stated as exact.
     - It is a derived figure with no arithmetic tag (CLAUDE.md rule 1).
     - The F017 figure itself is correct.
   - Required fix: "At its bankruptcy filing, almost six months earlier, it carried about four point nine billion dollars of debt [F017]. (Our arithmetic from [F017] and [F018].)"
     - "About six months earlier" is also acceptable.

4. **Scene 04, closing line.**
   - Quote: "Because the decision that changed everything for Toys "R" Us hasn't happened yet in this story."
   - Problem:
     - "Changed everything" is a single-cause overstatement. It cuts against the script's own lesson in Scene 12 ("both at once") and against Scenes 04, 09 and 10, which make Wal-Mart, falling sales and the Amazon deal part of the story.
     - The "decision" is the board's sale to named buyers (KKR, Bain, Vornado). The bible's rule against single-cause claims about named parties applies in spirit.
     - The line is also a near-paraphrase of The Fatal Board's signature line ("the decision that killed it has not happened yet", bible teardown). The bible says not to reuse its signature phrases.
   - Required fix: "Because the biggest decision in this story hasn't happened yet."
     - Acceptable alternative: "Because the deal that would triple its interest bill hasn't happened yet." This is supported by F020 in Scene 05 (130 to 394, ×3.03).
   - The subscribe ask itself passes. It is tied to a memory ("If you remember walking down those aisles"), it is neutral, and it lands at about 4:36, roughly 28-29% of runtime.

5. **Scene 05, fairness paragraph.**
   - Quote: "In one, a struggling chain got twelve more years under new owners. In the other, the debt took the money it needed to change."
   - Problem:
     - "The debt took the money it needed to change" is absolute. The company kept investing: $252M of capital expenditure in FY2016 (F009). QA already softened the same idea in Scene 10 to "took much of the money" (v3 fix 7). The new line brings back the stronger form.
     - "Twelve more years" is a derived figure with no fact tag (CLAUDE.md rule 1).
       - Jul 21, 2005 (F003) to the filing on Sep 18, 2017 (F017) is **12.16 years**.
       - To the motion on Mar 15, 2018 (F018) it is **12.65 years**.
       - "Twelve more years" is accurate either way.
   - Required fix: "In one, a struggling chain got twelve more years under new owners. (Our arithmetic from [F003] and [F017].) In the other, the debt took much of the money it needed to change."
   - The rest of the paragraph passes:
     - It names no party and attributes no motive.
     - "This video can't judge anyone's motives. It can show the cost, from the company's own filings." is legally neutral and accurate: the cost figures F020, F013, F007 and F009 all come from filings.

6. **Scene 09, orphaned "Because".**
   - Quote: "It has to borrow again, from lenders who can read the same numbers you've just seen. Because the strangest part of this story is that Toys "R" Us and Amazon were once partners."
   - Problem: in v3.2 the "Because" answered the subscribe ask ("...subscribe. ... Because the strangest part..."). With the ask moved to Scene 04, it now reads as if lenders refused because of the Amazon partnership, which is a non sequitur.
   - Required fix: "And the strangest part of this story is that Toys "R" Us and Amazon were once partners."

## Other checked items

- **Scene 01, first sentence (F018): pass.** The motion asked to "liquidate the existing inventory in all of the Debtors' 735 remaining U.S. stores". At that date, all of its American stores were those 735, so "close all seven hundred and thirty-five of its American stores" is accurate. The order (March 2018, then back to the filing) is clear.
- **Scene 03, "Picture it" line: acceptable.**
  - The line is openly framed as imagination ("Picture it").
  - It makes no factual claim beyond the supermarket-style toy store (F023).
  - It gives no date, store, place or number. Automatic doors and Saturday shopping are generic scene-setting, not claims about the company.
  - See advisory a for one optional wording change.
- **Scene 12, comment question: pass.** It is specific and memory-based ("Which Toys "R" Us was yours? Tell us the city, and the last thing you bought there."). The second ask is hedged ("we might pull its numbers next"). There is no factual claim and nothing aimed at named parties.
- **Description v2: pass, apart from the title (issue 1).**
  - Every number and claim is supported:

    | Claim | Facts |
    | --- | --- |
    | $460M operating profit, $457M interest bill | F006, F007 |
    | 99 cents | arithmetic, 457/460 = 0.9935 |
    | "last full year before bankruptcy" | FY2016 ended Jan 28, 2017; filing Sep 2017 |
    | 1948 baby furniture store | F022 |
    | backward R in 1957 | F023 |
    | Wal-Mart passed it in toy sales | F028 |
    | $130M to $394M in a year | F020 |
    | offering meant to pay down debt, never happened | F035, F036 |
    | ten-year Amazon deal ended in court | F037, F015 |
    | chapter titles: 735 stores, $4.9B | F018, F017 |

  - The "2005 buyout that took the interest bill from $130M to $394M" matches the company's own attribution ("primarily" the merger borrowings, F020).
  - "Everyone says Amazon killed..." is followed at once by "a more complicated story", so it reads as stating the myth, not repeating it as fact.
  - **No unsupported claim was found.**
  - **Chapters:** all 12 match the scene timestamps in `script.md` exactly. The first is at 0:00, there are at least 3, and each is longer than 10 s.
  - **Sources:** every `source` and `second_source` URL of the 36 cited facts appears in the list. Every listed URL belongs to a fact. F031, which is not cited, adds no extra URL.
  - **Length:** 4,225 characters inside the code block (limit 5,000).
  - The AI-narration and AI-tools disclosure and the no-advice line are present.

## Arithmetic (recomputed in Python, 2026-12-11)

| Claim | Recomputed | Result |
| --- | --- | --- |
| 99 cents (S01) | 457 / 460 = 0.9935 | OK |
| $3M gap (S01 visual) | 460 − 457 = 3 | OK |
| "six months earlier" (S01, new) | Sep 18, 2017 → Mar 15, 2018 = 178 days = 5.85 months | OK as "almost/about six" (issue 3) |
| 581 → 710 stores (S03) | +129 (+22.2%) | OK |
| share crossing (S04) | Wal-Mart 16.3 → 17.4; TRU 18.3 → 16.8 | OK |
| about the same sales, 7 years (S04) | 11,038 → 11,100 = +0.56%; 2004 − 1997 = 7 | OK |
| interest jump (S05) | 394 / 130 = 3.03×; +264 | OK |
| "twelve more years" (S05, new) | Jul 21, 2005 → Sep 18, 2017 = 12.16 years; → Mar 15, 2018 = 12.65 years | OK (issue 5: add tag) |
| most of the debt would have stayed (S06) | 800 / 5,034 = 15.9%, so 84.1% remains | OK |
| almost three years (S06) | 1,037 days = 2.84 years | OK |
| about $2.8B over six years (S07) | 442 + 480 + 524 + 451 + 429 + 457 = 2,783 | OK |
| almost twice (S07) | 457 / 252 = 1.81× | OK |
| the model (S07) | 457 − 130 = 327; 252 + 327 = 579; 579 / 252 = 2.30× | OK |
| −6.6% (S08) | (12,361 − 11,540) / 12,361 = 6.64% | OK |
| 1,691 stores (S08) | 879 + 812 = 1,691 | OK |
| about $4.8B; more than $2B (S09) | 4,642 + 119 = 4,761; 2,148 | OK |
| five years apart (S10) | 2005 − 2000 = 5 | OK |

## Advisory (not blocking)

a. **Scene 03.** "aisle after aisle of nothing but toys" → "aisle after aisle of toys". The stores also sold baby products (F021), so "nothing but" is an avoidable absolute. If the line gets its own picture, keep it in the fixed illustration style. A photoreal AI store image means the altered-content disclosure must be on.
b. **Scene 05.** "a struggling chain" → "a chain under pressure". That matches Scene 04's own wording, and it sits better beside FY2004 net earnings of $252M (F031) and the CEO's "exceptionally strong balance sheet" quote in the same scene.
c. **Scene 01 visual.** Counter caption "735 U.S. stores" → "735 remaining U.S. stores". This matches F018 and Scene 11, and it avoids an apparent clash with the 879 shown in Scenes 08 and 11.
d. **Runtime and header.**
   - v3.3 narration is 2,123 words without fact tags or arithmetic lines (2,164 if hyphenated numbers are split). At 145 wpm that is about 14.6-14.9 minutes spoken, or about **16.1-16.4 minutes** with the header's 1.5 minutes of chart pauses. The last scene starts at 15:06 and its narration runs to about 16:09.
   - The header still says "about 1,970 narration words" and "15 to 15.5 minutes". Update it.
   - Scene 07 now has only about 3.6 s of chart time beyond its narration, for six bars, a stack and the model bar, so it will probably run long.
   - Chapters must be re-timed from the real audio at gate 2 (the description already says "finalise after QA gate 2").
e. **Schedule promises.** "Every week" (S04) and "Next week: Bed Bath and Beyond" (S12): the owner confirms the cadence and episode 002's release before publishing (carried over).
f. **Backup title** ("Amazon Didn't Kill Toys R Us Alone. This Number Did the Rest.", 61 characters) is unchanged. It uses the bible's allowed "not just X" form, but the bible's own teardown notes that this angle is already common.
g. **Scene 12.** Consider pinning a first comment that answers the question with the episode's own number, so the ask is modelled.

---

# QA gate 1, script v3.2 final check (2026-12-10)

Result: **PASS**

- QA agent: independent (did not write the script). Narrow check of the v3.2 changes only (commit 4635ebd against v3.1). Inputs: `script.md` v3.2, `fact_sheet.json`, `CLAUDE.md`, the two previous QA sections.
- Every source behind a changed claim was opened again with WebFetch.
- `pipeline/validate.py episodes/001-toys-r-us`: OK after QA's edits.

## Changed items

| # | Item | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Scene 10 court sentence, F015 | **Resolved** | "Both sides had a point worth hearing" is gone. FY2005 10-K, Item 3 Legal Proceedings: Amazon's counterclaim of June 25, 2004 alleged a breach relating to "inventory and selection requirements". Mar 1, 2006: the opinion is "granting our request for termination of the agreement and denying Amazon.com's request for relief on its counterclaim". Mar 31, 2006: "a final order in our favor terminating the strategic alliance agreement". "In March 2006, a New Jersey court ruled for Toys "R" Us: it ended the alliance and rejected Amazon's counterclaim" matches. Amazon's accusation is now followed by the court's answer. |
| 2 | Scene 03, F034 second source | **Resolved** | Gale, *Business Leader Profiles for Students*, "Lazarus, Charles" (encyclopedia.com): "Customers then started asking for toys for their babies as well, so Lazarus began to stock toys" and "Lazarus realized that toys were the better business." The AP primary (Albuquerque Journal) says "He began selling toys after a couple of years when customers began asking for them" and "toys were a more lucrative business than furniture". Each half now has two sources. |
| 3a | F026 claim | **Verified** | 2002 Annual Report ten-year summary: $11,038M for the year ended Jan 31, 1998 (FY1997). FY2005 10-K MD&A: $11,100M for 2004. That is +0.56%, so "about the same seven years later" is accurate. It no longer implies the years in between were flat. |
| 3b | F032 claim | **Verified** | 8-K Ex. 99.1 (Nov 22, 2004, John Eyler, Chairman and CEO): "Maintaining an exceptionally strong balance sheet, ample liquidity and significant financial flexibility continue to be among Toys "R" Us Inc.'s highest priorities." The quoted part of the claim is verbatim and the paraphrase is faithful. |
| 4a | Scene 03 "In 1957, he went further." | **Resolved** | It no longer implies he left furniture, so F023 needs no new source. |
| 4b | Scene 04 "Seven years, and about the same sales." | **Resolved** | It can no longer be heard as another seven years. |
| 4c | Scene 12 bridge | **Resolved** | "Next week: Bed Bath and Beyond. A very different collapse." It makes no factual claim that needs episode 002's fact sheet, and it matches the bible (episode 002 = Bed Bath & Beyond). |
| 5a | F037 second source | **Confirmed** | It is now the Courthouse News URL. QA reopened it: the 10-year period, exclusive rights, other toy retailers, "Toys R Us failed to keep items in stock", and "A New Jersey court ruled against Amazon in 2006". |
| 5b | F036 period | **Confirmed** | "2011-2013" is now "May 2010 - Mar 2013". |
| 5c | F035 locator | **Confirmed** | It now reads "...; Summary Historical Financial and Other Data". |

## Remaining issues

None blocking. Advisory record fixes for Research (no effect on the narration):

- **F015 `locator`** says "Item 1 / Legal proceedings". Item 1 has only a short summary that refers to Item 3. The counterclaim denial is in **Item 3, Legal Proceedings**.
  - The claim also puts the counterclaim denial on Mar 31. It was in the Mar 1 opinion, and the Mar 31 order made it final. The narration says "March 2006", which is correct either way.
- **F032 `claim`** cuts the quote at "continue to be" and paraphrases the rest as "priorities". The full sentence ends "among Toys "R" Us Inc.'s highest priorities". Use the full sentence on the typed card in Scene 05.
- **F037 `locator`** still does not say that the 10-Q supports only the exclusivity element. The `second_source` title names NBC News (Mar 2006) but gives no URL for it.
  - The Courthouse News page now shows a site date of Apr 23, 2025, while the record's title says Jun 2009. Do not take a date from that page.
- **F026 `second_source`** has no locator. It should be "MD&A, net sales (FY2004)".
- **Scene 12, "Next week"** is a schedule promise. The owner should confirm the release date of episode 002 before publishing.

## Fact verification (this review)

`verified_by_qa` was set to true for **F015, F026, F032, F034** (4 facts). No other field was changed. Every fact in the sheet is now verified by QA.

---

# QA gate 1, script v3.1 re-check (2026-12-10)

Result: **FAIL**

- QA agent: independent (did not write the script). Inputs: `script.md` v3.1, `fact_sheet.json` (F028, F034, F036 revised; F037 new), `docs/channel-bible.md`, `templates/qa_checklist.md`, `CLAUDE.md`.
- Every revised or new source, including each second source, was opened with WebFetch. The exception is the ABC News copy of the AP story (F037): it needed an approval that nobody answered, so it was not retried. Substitutes are listed below.
- `pipeline/validate.py episodes/001-toys-r-us`: OK after QA's edits.
- **Why it fails:** nine of the ten v3 fixes are resolved. Two small items remain:
  - Scene 10 adds an editorial line ("Both sides had a point worth hearing") that F015's own source contradicts.
  - F034's recorded second source supports only half of the narrated claim.
- Both are one-line wording or sourcing fixes. The thesis, the numbers and the arithmetic all hold.

## Remaining issues (required)

1. **Scene 10, balance.**
   - Quote: "Amazon's answer was that Toys "R" Us hadn't kept enough of the right toys in stock [F037]. Both sides had a point worth hearing. In March 2006, a New Jersey court ended the alliance [F015]."
   - Problem:
     - "Both sides had a point worth hearing" is an unsourced judgment. It lends weight to Amazon's accusation against a named company, but the court rejected that accusation.
     - The FY2005 10-K (F015's own source, Item 3 Legal Proceedings) says Amazon's June 25, 2004 counterclaim alleged "breach of contract relating to inventory and selection requirements". On March 1, 2006 the court issued an opinion "granting our request for termination of the agreement" and "denying Amazon.com's request for relief on its counterclaim". On March 31, 2006 it "entered a final order in our favor".
     - Other sources agree. CBS MoneyWatch (Jun 12, 2009): "The court ruled in favor of Toys "R" Us". NBC (2006): the judge found "Amazon had breached its agreement, although she did not award any monetary damages". Courthouse News: "A New Jersey court ruled against Amazon in 2006".
   - Required fix:
     - Delete "Both sides had a point worth hearing."
     - Preferred replacement for the court sentence: "In March 2006, a New Jersey court ruled for Toys "R" Us: it ended the alliance and rejected Amazon's counterclaim [F015]."
     - For that, Research extends the F015 claim with the court's denial of Amazon's counterclaim (same 10-K, same locator). QA has already read the passage.
     - Minimum fix: delete the sentence only. That leaves Amazon's accusation without the court's answer, so QA recommends the preferred version.

2. **Scene 03, F034 second source.**
   - Quote: "Then customers started asking him for toys. He noticed something: toys were a better business than furniture [F034]."
   - Problem:
     - The primary source supports both halves. AP (Albuquerque Journal, Mar 25, 2018): "He began selling toys after a couple of years when customers began asking for them"; "he quickly concluded that, in the baby-boom years, toys were a more lucrative business than furniture."
     - The recorded second source (Yahoo News) supports only the first half: "One day, a parent came in inquiring about baby toys." For the second half it says only "an even bigger need for toys", which is about demand, not about which business was better.
     - So "toys were a better business" has one recorded source, which breaks the two-source rule.
   - Required fix, either:
     - Research replaces F034's `second_source` with *Business Leader Profiles for Students* (Gale), entry "Lazarus, Charles", https://encyclopedia.com/education/economics-magazines/lazarus-charles. QA opened it. It says customers "started asking for toys for their babies as well, so Lazarus began to stock toys" and "Lazarus realized that toys were the better business". QA then sets the flag after confirming the edit; or
     - the narration keeps only "Then customers started asking him for toys [F022]." The 2002 Annual Report history says "He quickly saw the potential in customers' requests for baby toys", which needs an F022 claim update.

## v3 required fixes: status

| # | v3 issue | v3.1 status |
| --- | --- | --- |
| 1 | Scene 03, F034 crib reason | The crib detail is gone and the narration now matches the AP wording. **Sourcing still incomplete**: see remaining issue 2. |
| 2 | Scene 04, F028 "first time in more than a decade" | Resolved. The narration gives the phrase to analysts, and the F028 claim now carries it plus Wal-Mart's 1997 share (16.3%). |
| 3 | Scene 04 visual, sales line | Resolved. The chart shows two points only, with a dashed "7 years later" line and no in-between years. |
| 4 | Scene 05, FY2005 loss | Resolved by deletion. The scene ends on the interest jump (F020), and the visual's net-result bar is gone. F031 is no longer cited anywhere in the script. |
| 5 | Scene 06, owners' state of mind | Resolved. It now reads "The debt was the obvious problem. And there was one classic way to shrink it." |
| 6 | Scene 06, F036 postponement | Resolved. It now reads "It never happened. In March 2013, almost three years after filing, the company withdrew it." The 2011 clause is gone from both the narration and the claim. |
| 7 | Scene 10, buyout wording | Resolved. It now reads "The second took much of the money it needed to catch up [F007]." |
| 8 | Scene 01 visual, source line | Resolved. It now reads "CNBC, Sept 18, 2017". |
| 9 | Scene 03 visual, likeness | Resolved. The note now asks for the channel's fixed style: not photoreal, no period-photo look, no one who looks like Lazarus or any real person. |
| 10 | Runtime and timestamps | Resolved in substance. Every scene slot is now spoken time plus 8-12 s. The header's word count is about 60-100 too high (see Runtime). Length is the owner's decision. |

## Scene 10: balance and overstatement (new Amazon narration)

- "It was meant to last ten years [F037]": supported.
  - Courthouse News: "exclusive rights to sell some of its products on Amazon.com for a 10-year period".
  - NBC: "The two retailers signed a 10-year strategic partnership in 2000".
  - The Q1 FY2004 10-Q does **not** state the term.
- "it believed it had the sole right to sell toys, games and baby products on Amazon's site": supported.
  - 10-Q Q1 FY2004, Recent Developments: suit "filed to protect our exclusivity rights in the toy, game, and baby products categories".
  - NBC agrees, and "believed" keeps it as the company's position.
- "said Amazon was letting other sellers in": supported.
  - Courthouse: Amazon "started letting other toy retailers sell children's products on the Web site".
  - NBC: Amazon "signed agreements with rival retailers including Target".
- "Amazon's answer was that Toys "R" Us hadn't kept enough of the right toys in stock": acceptable.
  - Courthouse: "Toys R Us failed to keep items in stock".
  - CBS: a "chronic failure" to keep products in stock and to offer a broad enough selection.
  - 10-K: "inventory and selection requirements".
  - Advisory: "had failed to keep enough products in stock" is closer to the sources.
- "Both sides had a point worth hearing": **fails**. See remaining issue 1.
- Dropping v3's "sued Amazon to get out of the deal" is fine. The 10-K says the suit sought both termination and protection of exclusivity, and the narration now leads with exclusivity.

## Scene 05: CEO line against F032

- Source: 8-K Ex. 99.1, Nov 22, 2004, John Eyler, Chairman and CEO. QA reopened it. The exact sentence is: "Maintaining an exceptionally strong balance sheet, ample liquidity and significant financial flexibility continue to be among Toys "R" Us Inc.'s highest priorities."
- Narration: "the chief executive said that maintaining, in his words, "an exceptionally strong balance sheet" and "ample liquidity" remained a priority [F032]."
- **Pass.** Both quoted fragments are verbatim. "Remained a priority" is faithful and slightly understated.
- Advisory: "remained among its highest priorities" is closer. The F032 `claim` still says "described the company as 'maintaining…'". Research should replace it with the exact sentence, and the typed card should show the full sentence.

## Fact verification (this review)

| Fact | Status | What the sources say |
| --- | --- | --- |
| F028 | **verified** | AP via Deseret News (Mar 30, 1999): "Wal-Mart's sales accounted for 17.4 percent of the market in 1998, while Toys R Us held a 16.8 percent share"; "Wal-Mart's market share rose from 16.3 percent, while Toys R Us fell from 18.3 percent in 1997"; "Analysts said it was the first time in more than a decade that Toys R Us was dethroned from the top spot." Southeast Missourian (Apr 12, 1999) gives the same figures and "for the first time in more than a decade, analysts said". |
| F034 | **not verified** | AP (Albuquerque Journal) supports both halves. The second source (Yahoo News) supports only "customers asked". A substitute (Gale/Encyclopedia.com) supports both but is not yet recorded. See remaining issue 2. |
| F036 | **verified** | Fortune (Dan Primack, Mar 29, 2013, 6:31 PM ET): "today withdrew registration for an $800 million IPO, which it had originally filed back in May 2010." The Toy Book (Apr 1, 2013): "The company pulled the IPO on Friday" (Mar 29) and says it "originally filed plans for an IPO on May 28, 2010" (EDGAR S-1 date: May 27). "Almost three years" = 1,037 days = 2.84 years. |
| F037 | **verified (with substitutes)** | Primary 10-Q Q1 FY2004 (quarter ended May 1, 2004): exclusivity "in the toy, game, and baby products categories". It does not give the 10-year term or either side's allegations. The recorded second source (AP via ABC News) was **not opened** (unanswered approval). Substitutes QA opened: Courthouse News (named in the `second_source` title) supports all four elements; NBC (2006, wbna11641703) supports the 10-year term, exclusivity and rival sellers; CBS MoneyWatch (Jun 12, 2009) and the FY2005 10-K Item 3 support Amazon's stock/selection counterclaim. Every element has at least two sources. |
| F015 | re-read (flag already true) | The FY2005 10-K Item 3 confirms the May 21, 2004 suit, the Mar 1, 2006 opinion and the Mar 31, 2006 final order. It also says the court denied Amazon's counterclaim (see remaining issue 1). |
| F032 | re-read (flag already true) | Verbatim. See above. |

`verified_by_qa` was set to true for F028, F036 and F037 (3 facts). F034 stays false. No other field was changed.

## Runtime (owner decision, not blocking)

- Spoken narration, without fact tags or "Our arithmetic" lines, is **1,963 words** (about 2,000 if hyphenated number words are split).
- The header's "about 2,060" is roughly 60-100 too high.
- At 145 wpm that is **13.5 minutes** spoken (14.0 at 140 wpm, 13.1 at 150 wpm).
- With the header's 1.5 minutes of chart pauses: **about 15.0 minutes**.
- The re-timed scene slots allow about 1.9 minutes of pauses (8-12 s per scene) and put the end at about **15:35**.
- Estimate: **15.0-15.6 minutes**. That is 0.5-1 minute below the bible's 16-20 minute flagship range.
- Under the owner's "never pad" rule, accepting about 15:30 is the owner's call. Final timing comes from the real TTS audio.

## Arithmetic (recomputed in Python)

| Claim | Recomputed | Result |
| --- | --- | --- |
| 99 cents (S01) | 457 / 460 = 0.9935 | OK |
| $3M gap (S01 visual) | 460 − 457 = 3 | OK |
| 581 → 710 stores (S03) | +129 (+22.2%) | OK |
| 1997 → 1998 share crossing (S04) | WMT 16.3 → 17.4; TRU 18.3 → 16.8; 17.4 > 16.8 | OK |
| "essentially the same sales", 7 years (S04) | 11,038 → 11,100 = +0.56%; 2004 − 1997 = 7 | OK |
| interest jump (S05) | 394 / 130 = 3.03x; +264 | OK |
| most of the debt would have stayed (S06) | 800 / 5,034 = 15.9%, so 84.1% remains | OK |
| almost three years (S06) | May 27, 2010 → Mar 29, 2013 = 1,037 days = 2.84 years | OK |
| about $2.8B over six years (S07) | 442 + 480 + 524 + 451 + 429 + 457 = 2,783 | OK |
| almost twice (S07) | 457 / 252 = 1.81x | OK |
| the model (S07) | 457 − 130 = 327; 252 + 327 = 579; 579 / 252 = 2.30x | OK |
| −6.6% (S08) | (12,361 − 11,540) / 12,361 = 6.64% | OK |
| 1,691 stores (S08) | 879 + 812 = 1,691 | OK |
| about $4.8B; more than $2B (S09) | 4,642 + 119 = 4,761; 2,148 | OK |
| five years apart (S10) | 2005 − 2000 = 5 | OK |

## Advisory (not blocking)

- **Scene 04, "Seven more years, and essentially the same sales."** It comes straight after "Seven years later, in fiscal 2004". "More" can be heard as another seven years (to 2011). Suggest "Seven years, and essentially the same sales."
- **F037 record.** The `second_source` URL is the ABC copy, which QA could not open, and the 10-Q locator covers only exclusivity. Research should:
  - make the Courthouse News URL the `second_source` (or add a note naming NBC 2006 for the term and CBS / FY2005 10-K Item 3 for the counterclaim);
  - say in the locator that the 10-Q supports the exclusivity element only.
- **F036 `period`** still reads "2011-2013", left over from the dropped postponement. It should be "2010-2013" or "2013-03-29".
- **F026 `claim`** says "essentially flat for seven years". The intermediate years were not flat: FY1999 was 11,862. The narration compares only the end points, so it is fine. The claim wording should match.
- **Carried over from v3, still open:**
  - Scene 03, "In 1957, he went all the way": F023 does not say he left furniture. Yahoo News does ("got out of the furniture business") and could be added to F023.
  - F035 locator ("Summary Historical Financial and Other Data", not "Selected financial data").
  - The Scene 12 bridge must be supported by episode 002's fact sheet before publishing.
  - F031 is now unused by the script. Keeping it is harmless.

## Checks that pass

- Every number in the narration carries a fact id that exists in the fact sheet, and the validator agrees.
- No investment advice. The narrator never claims to be a person. No raven.
- No third-party footage in any visual note. Scene 06 uses a plain filing card with no ticker look.
- Named parties: Bain, KKR and Vornado are named neutrally, and Scene 10 now says "took much of the money". Amazon's position is reported, not endorsed, once issue 1 is fixed.
- The promise rule still holds: $4.9B (F017) is in the first sentence.

---

# QA gate 1, script v3 (2026-12-10)

Result: **FAIL**

- QA agent: independent (did not write the script). Inputs: `script.md` v3, `fact_sheet.json` (F022-F036 new), `docs/channel-bible.md`, `templates/qa_checklist.md`, `CLAUDE.md`.
- Every new source (and second source) was opened with WebFetch; sec.gov documents were paged with offsets. SEC blocks undeclared scripts, so no raw downloads were used.
- `pipeline/validate.py episodes/001-toys-r-us`: OK after QA's edits.
- **Why it fails:** the facts are almost all correct, but the narration overstates several of them. One new fact (F034) fails the two-source rule and its crib detail is unsourced. One (F036) has an unsupported clause. Scene 05 implies the debt caused the FY2005 loss, but the filing says one-off merger charges were the main cause. Runtime falls just below the 16-20 minute range. All of these are wording or sourcing fixes; the thesis holds.

## Issues and required fixes

1. **Scene 03, F034.**
   - Quote: "Selling cribs had a problem: a family buys one crib. So he moved into toys, to give customers a reason to come back again and again [F034]."
   - Problem:
     - The crib detail is in neither source.
     - Fortune (Bloomberg) says only: "He switched again, to toys, to get customers to return more frequently."
     - The second source (AP, Albuquerque Journal) gives different reasons: customers were asking for toys, and toys were "a more lucrative business than furniture". It does not support the return-frequency reason, so F034 fails the two-source rule.
     - Wikipedia attributes a Lazarus quote to the Washington Post obituary (Harrison Smith, Mar 22, 2018), from a DSN Retailing Today interview: "customers didn't buy another crib or another high chair or playpen as their family grew" "but they did buy toys for each child". QA could not open it.
   - Required fix, either:
     - Research confirms the Washington Post (or DSN) quote, makes it F034's second source and adds the crib wording to the claim; or
     - the narration becomes: "Customers kept asking him for toys, and he saw the potential [F022]." The 2002 Annual Report history supports this: "He quickly saw the potential in customers' requests for baby toys and toys for older children." Then drop F034.

2. **Scene 04, F028.**
   - Quote: "According to data from the NPD Group, Wal-Mart sold more toys in America than Toys "R" Us for the first time in more than a decade".
   - Problem:
     - The values are correct: 17.4% vs 16.8% in 1998, and 18.3% in 1997. Both sources agree.
     - But "first time in more than a decade" is not NPD data. AP: "Analysts said it was the first time in more than a decade". NPD's database only goes back to 1991.
     - The phrase is also missing from F028's claim.
   - Required fix:
     - Narration: "According to NPD Group data, in 1998 Wal-Mart sold more toys in America than Toys "R" Us: seventeen point four percent of the market, against sixteen point eight [F028]. Analysts said it was the first time in more than a decade that Toys "R" Us had lost the top spot."
     - Research adds the analysts' phrase to F028.
     - If the chart shows a "crossing point", also add Wal-Mart's 1997 share (16.3%, in both sources) to F028.

3. **Scene 04 visual, sales line.**
   - Quote: "Net sales line FY1997 to FY2004, nearly flat, labelled "$11.0B → $11.1B"".
   - Problem:
     - F026 holds only the two end points.
     - The intermediate years are not in the fact sheet, and they are not flat. The 2002 Annual Report gives FY1998 11,170, FY1999 11,862, FY2000 11,332, FY2001 11,019 and FY2002 11,305. FY2003 is not sourced.
   - Required fix, either:
     - show two points only; or
     - Research adds FY1998-FY2003 to F026 (FY2003 from FY2005 10-K Item 6) and the label stays "nearly flat" (range 11.0-11.9B).

4. **Scene 05, FY2005 loss.**
   - Quote: "You can see it in the next year's numbers. ... And that year, a profit of two hundred and fifty-two million turned into a net loss of three hundred and eighty-four million [F031]."
   - Problem: this implies the debt caused the swing. The FY2005 10-K MD&A says the loss was "primarily due to charges of $410 million related to the Merger Transaction":
     - $148M transaction costs;
     - $222M stock compensation;
     - $40M severance.
   - The $264M higher interest expense comes on top of that. FY2004's $252M also included "the reversal of $200 million of tax reserves". The numbers themselves are correct.
   - Required fix:
     - Narration: "And that year, a net profit of two hundred and fifty-two million turned into a net loss of three hundred and eighty-four million, mostly because of four hundred and ten million dollars of one-off merger charges, on top of the bigger interest bill [F031]."
     - Research adds the $410M charge to F031, or as a new fact.
     - Alternatively, delete the sentence.
     - Visual: footnote the "+$252M → −$384M" bar with "includes $410M one-off merger charges".

5. **Scene 06, owners' state of mind.**
   - Quote: "The owners knew the debt was the problem."
   - Problem: an unsourced claim about what named parties (Bain, KKR, Vornado) knew.
   - Required fix: "The debt was the obvious problem. And there was one classic way to shrink it."

6. **Scene 06, F036.**
   - Quote: "It didn't work. The offering was postponed in 2011, and in March 2013 the company withdrew it altogether [F036]."
   - Problem:
     - The withdrawal is confirmed. Fortune dates it Mar 29, 2013 ("today withdrew"); The Toy Book (Apr 1, 2013) says Friday, which was Mar 29.
     - The 2011 postponement appears only in The Toy Book. Fortune, CNBC, IBTimes and ICv2 do not mention it.
     - "It didn't work" suggests a failed offering. The offering was never launched.
   - Required fix, either:
     - "It never happened. In March 2013, almost three years after filing, the company withdrew it [F036].", and Research drops "after postponing the offering in 2011" from the F036 claim; or
     - add a second source for the 2011 postponement.

7. **Scene 10, buyout wording.**
   - Quote: "The second left it without the money it needed to catch up [F007]."
   - Problem:
     - This is stronger than the v1-agreed wording ("took the money it needed").
     - The company still spent $252M on capex in FY2016 (F009) and built its own site.
     - It is a causal claim about the named buyers' deal.
   - Required fix: "The second took much of the money it needed to catch up [F007]."

8. **Scene 01 visual, source line.**
   - Quote: "source line "Chapter 11 filing, Sept 2017"".
   - Problem: F017's sources are CNBC and Fortune, not the filing.
   - Required fix, either:
     - "Source: CNBC, Sept 18, 2017"; or
     - Research adds the Chapter 11 first-day declaration as F017's source and QA checks it.

9. **Scene 03 visual, likeness.**
   - Quote: "archival-style illustrations (our own): a 1948 corner shop, then a 1957 "supermarket" toy aisle".
   - Problem:
     - "Archival-style" invites a fake period-photo look. The bible says illustrations use one fixed style, and photoreal synthetic scenes need YouTube's altered-content disclosure.
     - A founder's shop scene can easily invent a likeness of Charles Lazarus.
   - Required fix: "illustrations in the channel's fixed style (not photoreal); no person resembling Charles Lazarus or any real person".

10. **Runtime and timestamps.**
    - Spoken narration is 2,007 words (scene text without fact tags or "Our arithmetic" lines). At 145 wpm that is 13.8 minutes; with about 1.5 minutes of chart pauses, about **15.3 minutes**.
    - That is below the 16-20 minute range.
    - The header's "about 2,300 narration words" is wrong.
    - The scene timestamps assume much more time than the narration fills:
      - Scene 03: a 115 s slot for about 70 s spoken.
      - Scene 04: 150 s for 99 s.
      - Scene 05: 165 s for 128 s.
    - Required fix:
      - add at least about 100 sourced spoken words (about 2,100 are needed for 16:00), or the owner accepts about 15:20;
      - correct the header;
      - re-time the timestamps from the narration (then from the real TTS audio).

## Advisory (not blocking)

- **Scene 05, F032.** The exact sentence is: "Maintaining an exceptionally strong balance sheet, ample liquidity and significant financial flexibility continue to be among Toys "R" Us Inc.'s highest priorities." It was said by John Eyler, Chairman and CEO, on Nov 22, 2004, at the Q3 FY2004 results. "Described the company as having" is a fair inference. A more exact version: "said that maintaining 'an exceptionally strong balance sheet' and 'ample liquidity' was among its highest priorities". Show the full sentence on the card. The text-only card (no photo) is correct.
- **Scene 04, "it isn't drowning in debt".** No fact is attached. Cite F020 (FY2004 interest $130M, 1.2% of sales) or soften to "debt isn't the problem yet".
- **Scene 04, "Kids "R" Us clothing stores".** Neither the 8-K nor the 10-Q describes Kids "R" Us as clothing; both use "children's apparel" only for the whole company. "All" is supported: the Q2 FY2004 10-Q says "close all 146 of our free-standing Kids "R" Us stores". Either source "clothing" or drop it.
- **Scene 04, FY1998 loss (F027).** The narration makes no causal link to Wal-Mart. Keep it that way: QA did not check what drove the FY1998 loss.
- **Scene 03, "In 1957, he went all the way".** F023 does not say he left furniture. AP (Albuquerque Journal) says his first toys-only store opened in 1957. Add that to F023 if the phrase stays.
- **Scene 06 visual, "stock-ticker style card".** Avoid ticker styling: the shares never traded (bible: no misleading symbols for a private company). Use a plain filing card.
- **Scene 04 visual, discount store illustration.** No Wal-Mart or Target logos or trade dress.
- **F035 locator.**
  - $5,034M is in "Summary Historical Financial and Other Data, Balance Sheet Data, Long-term debt", and footnote 9 says it excludes the current portion. QA did not see it under "Selected financial data".
  - The $800M maximum aggregate offering price includes the underwriters' option.
  - Use of proceeds: "primarily repay certain of our existing indebtedness and for general corporate purposes". The narration's "mainly to pay down its debt" is fair.
- **F022.** Fortune (Bloomberg) says he took over his father's bicycle store and switched it to baby furniture. The company's 2002 history and AP both say he opened Children's Bargain Town. Keep the company's version.

## Checks that pass

- **Promise rule:**
  - $4.9B (F017) is in the first sentence, at about 7 s (18 words at 145 wpm), within 15 s.
  - The title "Amazon Didn't Kill Toys R Us Alone. This Number Did the Rest." matches the hook: "Amazon hurt it. But this is the number that made the wound fatal." The hook bridges $4.9B to the 99-cent ratio ("Here's what that debt did"), and the lesson is "both at once" (Scene 12).
- **Interest wording:** "paid" never describes the $457M or the F013 series. It is "interest bill" or "interest expense" throughout.
- **Named parties:** Amazon is "hurt it" or "No" (Scenes 01, 09, 10). Bain, KKR and Vornado are named neutrally in Scene 05; the LBO explanation is general and supported by F004. The exceptions are issues 5 and 7.
- **Policy:** no investment advice. The narrator says "we" for the channel only and never claims to be a person, adviser or insider. No raven.
- **Tone:** respectful. Scene 11 stays quiet, with silence after the job number. Nothing mocks the job losses.
- **Fact ids:** every number in the narration carries a fact id that exists in the fact sheet. The validator agrees.
- **Arithmetic (recomputed in Python):**

  | Claim | Recomputed |
  | --- | --- |
  | 99 cents | 457 / 460 = 0.9935 |
  | $3M gap | 460 − 457 = 3 |
  | about $2.8B over six years | 442 + 480 + 524 + 451 + 429 + 457 = 2,783 |
  | almost twice | 457 / 252 = 1.81x |
  | the model | 457 − 130 = 327; 252 + 327 = 579; 579 / 252 = 2.30x ("more than doubled") |
  | −6.6% | (12,361 − 11,540) / 12,361 = 6.64% |
  | most of the debt would have stayed | 800 / 5,034 = 15.9% |
  | store growth | 581 → 710 |
  | essentially the same sales | 11,038 → 11,100 = +0.6% |
  | interest jump | 130 → 394 = 3.03x |

## New fact verification (F022-F036)

| Fact | Status | What the source says |
| --- | --- | --- |
| F022 | verified | 2002 Annual Report history: "Toys"R"Us got its start in 1948 when founder Charles Lazarus opened a baby furniture store, Children's Bargain Town, in Washington D.C." |
| F023 | verified | Same section: "In 1957, Lazarus introduced a "supermarket environment." That same year, the Toys"R"Us name made its debut, complete with a backwards "R"." |
| F024 | verified | "The 1980s were a time of major expansion..."; "The company opened its first international stores in Singapore and Canada in 1984." |
| F025 | verified | Ten-year summary, Toys"R"Us - U.S. store count: 581 (Jan 29, 1994), then 618, 653, 682, 700, 704, 710 (Jan 29, 2000), 710 (Feb 3, 2001), 701, 681 (Feb 1, 2003). |
| F026 | verified | 2002 AR: net sales 11,038 for the year ended Jan 31, 1998 (FY1997). FY2005 10-K Item 6: 11,100 for the year ended Jan 29, 2005 (FY2004). Both sources opened. |
| F027 | verified | 2002 AR ten-year summary: net earnings/(loss) (132) for the year ended Jan 30, 1999. |
| F028 | verified | AP via Deseret News (Mar 30, 1999) and Southeast Missourian (Apr 12, 1999), both citing NPD: Wal-Mart 17.4% vs TRU 16.8% (1998); in 1997 Wal-Mart 16.3%, TRU 18.3%. "First time in more than a decade" comes from analysts (see issue 2). |
| F029 | verified | 8-K Ex. 99.1 (Mar 3, 2004): "On November 17, 2003, the company announced plans to close the 146 free-standing Kids "R" Us and the 36 free-standing Imaginarium stores". Office Depot will acquire 124 former Kids "R" Us stores for $197M in cash. The Q2 FY2004 10-Q says "all 146". |
| F030 | verified | 8-K Ex. 99.1 (Aug 11, 2004): the board "has decided to pursue the separation of the global toy and Babies "R" Us businesses" and will "explore the possible sale of the global toy business". The Q2 FY2004 10-Q, Note 15, agrees. |
| F031 | verified | FY2005 10-K Item 6: net (loss) earnings $(384)M in FY2005 and $252M in FY2004. Context in issue 4. |
| F032 | verified | 8-K Ex. 99.1 (Nov 22, 2004, Q3 FY2004): John Eyler's quote is verbatim (see advisory). |
| F033 | verified | FY2005 10-K Item 1, Market and Competition: "mass merchandisers, primarily Wal-Mart and Target have expanded their market share for toys and games"; "use aggressive pricing policies and enlarged toy-selling areas during the holiday season to build traffic for other store departments." |
| F034 | **not verified** | Fortune supports the return-frequency reason. The second source (AP) gives a different reason. The crib detail is unsourced. See issue 1. |
| F035 | verified | S-1 filed May 27, 2010. Proposed maximum aggregate offering price $800,000,000. Proceeds "primarily repay certain of our existing indebtedness". Long-term debt $5,034M at Jan 30, 2010. The locator needs a fix (see advisory). |
| F036 | **not verified** | The withdrawal on Mar 29, 2013 is confirmed by two sources. "After postponing the offering in 2011" has only one source. See issue 6. |

`verified_by_qa` was set to true for F022-F033 and F035 (13 facts). F034 and F036 stay false. No other field was changed.

### Facts re-checked in new wording

- **F017:** "carrying about four point nine billion dollars of debt" at filing. Matches CNBC.
- **F003 and F004:** wording unchanged in substance from v2.
- **F020:** "Its interest bill was one hundred and thirty million". Matches FY2004.
- **F028 in Scene 12:** "lost its crown to Wal-Mart in 1998". Matches.

---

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
