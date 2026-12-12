# Script: 001-toys-r-us (v3.6, QA gate 1 PASS 2026-12-12)

Title: Toys R Us: $460M Operating Profit. $457M Interest Bill. (2026-12-11, QA-fixed wording; chosen after the competitor review: the "not Amazon, the buyout" angle is already common; backup title: Amazon Didn't Kill Toys R Us Alone. This Number Did the Rest.)
Thumbnail: "$4.9B IN DEBT" over a closing store. Promise rule: $4.9B on screen by about 0:10 (spoken about 0:16); $460M / $457M on screen by about 0:20 (spoken about 0:26 / 0:34). Gate 2 checks this against the real audio.
Target length: about 13.5 minutes (about 2,215 narration words at about 166 wpm overall, with designed pauses; v3.5 cut ran 12:52). Owner rule: never pad to reach a length.
Narrator: AI voice "Brian". Editor: Ehsan. No raven in this episode.
Visuals: `storyboard.md` v2 (2026-12-11) is the shot list (v3.6 shots are added in `edit/shots_spec.py`). Where it differs from a "Visual" line below (it adds photoreal AI scenes with no people, logos or readable text), the storyboard wins.

Every number carries its fact id in square brackets. Numbers marked "our arithmetic" are
calculated only from the cited facts; the calculation is shown on screen.
v3.6 changes (algorithm teardown, 2026-12-12, owner-approved wording): method promise in scene 02; forward hooks closing scenes 05, 07 and 10; story-linked next-episode tease in scene 12 with new facts F041-F042 (Bed Bath & Beyond). See `edit/script_v36_proposal.md`.
v3.5 changes (external expert review, 2026-12-11): FAO Schwarz one-time gain (F039) and Adjusted EBITDA (F040) added; 1998 loss given its context (F038); "long-term debt" -> "debt" for the $4.8B total; CEO quote framed neutrally (sale review already under way); scene 07 numbers condensed to two; history trimmed (1980s/1984 lines cut); one fairness sentence cut; US wording (corner store, license). Scene 01 "the court". Map shot for 1984 removed.
Wording rule from QA: $457M is interest EXPENSE (the "interest bill"), not cash paid.
v3.3 changes (competitor review): concrete cold open (date + 735 stores) before $4.9B; a "picture it" line in scene 03; subscribe ask moved from scene 09 to the end of scene 04 (about 28% in); a fairness line in scene 05; a specific comment question in scene 12; new title.
v3 changes: new hook order ($4.9B first), new scenes 03 (rise), 04 (cracks) and 06 (failed IPO),
scene 05 extended with the 2004 strategic review, scene 03 of v2 moved to scene 08. New facts F022-F036.

## Scene 01 (0:00) Hook

- **Narration:**
  In March 2018, Toys "R" Us asked the court to let it close all seven hundred and thirty-five of its American stores [F018].
  At its bankruptcy filing, almost six months earlier, it carried about four point nine billion dollars of debt [F017]. (Our arithmetic from [F017] and [F018].)
  Here's what that debt did. In its last full year before bankruptcy, the business made four hundred and sixty million dollars in operating profit [F006]. That same year, its interest bill came to four hundred and fifty-seven million [F007].
  Its interest expense equalled ninety-nine cents of every dollar it earned from operations. (Our arithmetic from [F006] and [F007].)
  Everyone says Amazon killed Toys "R" Us. Amazon hurt it. But this is the number that made the wound fatal.
- **Visual:** cold open on a dark store front (thumbnail continuity); a counter ticks to "735 remaining U.S. stores" with the caption "Wind-down motion · Mar 15, 2018"; "$4.9B" lands on screen at the start of sentence 2 (about 0:10), source line "CNBC, Sept 18, 2017". Both bars, with their $460M and $457M labels, are fully on screen by "Here's what that debt did." (about 0:19-0:20). Then two bars grow side by side: cream "Operating earnings $460M", amber "Interest expense $457M". An amber marker shows the $3M gap. Source line: "Toys "R" Us 10-K, fiscal year ended Jan 28, 2017."
- **Facts:** F018, F017, F006, F007

## Scene 02 (0:57) Thesis and open loop

- **Narration:**
  This is the story of how a company that still made an operating profit ran out of road.
  It's a story about one decision in 2005, and about a bill that arrived every single year after it.
  And we won't take the usual story on trust. We'll check it against the company's own filings, line by line.
  And there's a twist. Years before Amazon became the enemy, Toys "R" Us made a deal with Amazon that mattered too. We'll get to that.
- **Visual:** timeline from 1948 to 2018 with three unlabelled amber markers: 2000, 2005, 2017. The 2000 marker pulses and fades.
- **Facts:** none

## Scene 03 (1:30) The rise

- **Narration:**
  But to understand the fall, you have to see how high it climbed.
  In 1948, in Washington D.C., Charles Lazarus opened a baby furniture store called Children's Bargain Town [F022].
  Then customers started asking him for toys. He noticed something: toys were a better business than furniture [F034].
  In 1957, he went further. He laid out a toy store like a supermarket, and gave it a new name, with the R written backwards: Toys "R" Us [F023].
  In early 1994 it ran five hundred and eighty-one American toy stores. By early 2000, seven hundred and ten [F025].
  Picture it: a Saturday morning, the doors slide open, and in front of you there's aisle after aisle of toys.
  For a generation of kids, it wasn't a shop. It was the destination.
  But by the time it reached that peak, the ground under it had already started to move.
- **Visual:** illustrations in the channel's fixed style (not photoreal, no period-photo look, and no person who looks like Charles Lazarus or any real person): a 1948 corner shop, then a 1957 "supermarket" toy aisle with the backward R. A line chart of U.S. store count, 581 (FY1993) rising to 710 (FY1999), the peak marked in amber. Source: "Toys "R" Us 2002 Annual Report, ten-year summary".
- **Facts:** F022, F034, F023, F025

## Scene 04 (2:53) The cracks

- **Narration:**
  The threat didn't come from the internet first. It came from the discount store down the road.
  Walmart and Target had worked out that toys bring families through the door. Toys "R" Us said so itself in a later filing: mass merchandisers used aggressive pricing and bigger holiday toy sections to build traffic for the rest of the store [F033].
  For a toy specialist, that's a nightmare. Your whole business is someone else's bait.
  In 1998 it happened. According to data from the NPD Group, Walmart sold more toys in America than Toys "R" Us: seventeen point four percent of the market, against sixteen point eight [F028]. Only a year earlier, Toys "R" Us had held eighteen point three percent [F028]. Analysts said it was the first time in more than a decade that Toys "R" Us had lost the top spot [F028].
  That same fiscal year, after almost seven hundred million dollars of restructuring and other charges [F038], Toys "R" Us reported a net loss of one hundred and thirty-two million dollars [F027].
  And look at the sales line. In fiscal 1997, the company sold about eleven billion dollars [F026]. Seven years later, in fiscal 2004, it sold about eleven point one billion [F026]. Seven years, and about the same sales.
  The company started cutting. In late 2003 it announced it would close all one hundred and forty-six of its stand-alone Kids "R" Us stores, and thirty-six Imaginarium stores [F029].
  This is a company under pressure. But notice what's missing: so far, debt isn't the story.
  If you remember walking down those aisles, subscribe. Every week we take one company everyone thinks they understand and check it against its own numbers.
  Because the deal that would triple its interest bill hasn't happened yet. (Our arithmetic from [F020].)
- **Visual:** a discount store front illustration with a red "TOYS" banner pulling arrows of shoppers away from a Toys "R" Us store. Market-share bars for 1997 and 1998 (TRU 18.3% → 16.8%; Walmart 16.3% → 17.4%), the crossing point marked in amber, source "NPD Group via AP, 1999". Two net-sales points only, FY1997 $11.0B and FY2004 $11.1B, joined by a dashed line labelled "7 years later" (no in-between years drawn). A row of 146 small store icons fading out: "Kids "R" Us closed, 2003-04".
- **Facts:** F033, F028, F027, F038, F026, F029, F020

## Scene 05 (4:59) The fork in the road: 2004-2005

- **Narration:**
  By the summer of 2004, the board was ready for something drastic. In August, it decided to pursue splitting the toy business from Babies "R" Us, and to explore selling the toy business altogether [F030].
  That autumn, with the review already under way, the chief executive said that maintaining, in his words, "an exceptionally strong balance sheet" and "ample liquidity" remained a priority [F032]. That year, its interest bill was one hundred and thirty million dollars [F020].
  Then, in March 2005, Toys "R" Us agreed to be bought by three investors: the private-equity firms KKR and Bain Capital, and the property company Vornado Realty Trust [F001].
  The price: twenty-six dollars and seventy-five cents a share, in cash [F002]. A deal valued at six point six billion dollars, plus the company's existing debt [F001].
  On the twenty-first of July 2005, the deal closed, and the three investors now owned Toys "R" Us in equal shares [F003].
  Here's the part that matters. A deal like this is called a leveraged buyout. The buyers put in some money of their own, and borrow much of the rest. And the borrowing doesn't stay with the buyers. It is placed on the company they bought.
  A 2005 company filing put it plainly: because of how the deal would be financed, Toys "R" Us would increase substantially the amount of its debt [F004].
  You can see it in the next year's numbers. Interest expense went from one hundred and thirty million dollars in fiscal 2004 to three hundred and ninety-four million in fiscal 2005 [F020]. The company itself put the jump down mainly to the borrowing for the merger [F020].
  There are two fair ways to read this deal. In one, a chain under pressure got twelve more years under new owners. (Our arithmetic from [F003] and [F017].) In the other, the debt took much of the money it needed to change. We can't judge anyone's motives. But we can follow the bill. And within five years, the company went looking for a way out. (Our arithmetic from [F003] and [F035].)
- **Visual:** a calendar page "Aug 11, 2004 · Strategic review", then the CEO quote as a typed card showing the full sentence, ending "among Toys "R" Us Inc.'s highest priorities" (text only, no photo of the person), source "Form 8-K, Nov 2004". Card: "FY2004 · interest expense $130M". Illustration of a storefront with two coin stacks, "Buyers' money" and "Borrowed", drawn without implied scale; the borrowed stack slides onto the store. Card: "$26.75 per share · $6.6B · closed July 21, 2005", source "Form 8-K, 2005". Then two bars: interest expense FY2004 $130M, FY2005 $394M. Last, card: "Deal closed Jul 21, 2005 → IPO filing May 27, 2010: under 5 years", source "Form 8-K 2005; Form S-1 2010".
- **Facts:** F030, F032, F020, F001, F002, F003, F004, F017, F035

## Scene 06 (7:21) The way out that never opened

- **Narration:**
  The debt was the obvious problem. And there was one classic way to shrink it.
  In May 2010, Toys "R" Us filed to sell shares on the stock market again. It registered up to eight hundred million dollars of stock, and said it would use the money mainly to pay down its debt [F035]. At that point, its long-term debt stood at about five billion dollars [F035].
  Eight hundred million against five billion. Even if the offering had worked, most of the debt would have stayed. (Our arithmetic from [F035].)
  It never happened. In March 2013, almost three years after filing, the company withdrew it [F036].
  The exit was closed. The bill kept coming.
- **Visual:** a plain document card (no stock-ticker look) "IPO filing · May 2010 · up to $800M · purpose: repay debt", source "Form S-1". A small $800M block next to a tall $5.0B debt column. Then the card is stamped "WITHDRAWN · Mar 2013" (plain graphic, no raven).
- **Facts:** F035, F036

## Scene 07 (8:15) Let's do the math

- **Narration:**
  So what did that bill add up to? Let's do the math.
  In fiscal 2011, 2012 and 2013 alone, Toys "R" Us booked about one point four billion dollars of interest expense. (Our arithmetic from [F013].)
  Over six years, through fiscal 2016, it added up to about two point eight billion dollars. (Our arithmetic from [F013] and [F007].)
  Now put that next to what the company was investing in itself.
  In fiscal 2016, Toys "R" Us spent two hundred and fifty-two million dollars on capital expenditure [F009]. That's its investment in its stores and systems.
  Its interest bill that year was four hundred and fifty-seven million [F007]. Almost twice what it invested in its own future. (Our arithmetic from [F007] and [F009].)
  And that was the year it made four hundred and sixty million in operating profit [F006]. After interest, almost nothing was left.
  And that four hundred and sixty million included a one-time gain of forty-five million dollars from selling the FAO Schwarz brand [F039]. Without it, the business earned less than its interest bill. (Our arithmetic from [F006], [F039] and [F007].)
  After taxes and everything else, it reported a net loss of thirty-six million dollars [F008].
  Now imagine the same business, but with the interest bill it carried before the buyout, about one hundred and thirty million dollars a year [F020]. This is our model, not history. The extra three hundred and twenty-seven million could have more than doubled its investment that year, from two hundred and fifty-two million to about five hundred and eighty million. (Our arithmetic from [F007], [F009] and [F020].)
  That's what the bill cost. And the company paying it was still a giant.
- **Visual:** bar chart of interest expense FY2011–FY2016, bars rise one by one (footnote: "FY2012 was a 53-week year"). A bracket over FY2011-FY2013: "≈ $1.4B". The six bars stack into one amber column "≈ $2.8B". Then amber "Interest expense $457M" vs blue "Capital expenditure $252M". Then "Operating profit $460M − $45M FAO Schwarz gain (one-time) = $415M", beside amber "Interest expense $457M". Last, a dashed bar "Our model: $579M", labelled "Hypothetical", footnote "assumes the pre-buyout interest level (FY2004)".
- **Facts:** F013, F007, F009, F006, F039, F008, F020

## Scene 08 (10:00) Still a giant

- **Narration:**
  And remember, this wasn't a dying corner store.
  In early 2017, Toys "R" Us operated one thousand six hundred and ninety-one stores [F012]. Eight hundred and seventy-nine of them in the United States, and eight hundred and twelve abroad [F012]. Another two hundred and fifty-seven carried its name under license [F012].
  That year, it sold eleven and a half billion dollars of toys, baby products and games [F005]. By its own description, it was the leading specialty retailer of toys and baby products in the world [F021].
  But the sales line was slipping. Two years earlier it had sold twelve point four billion [F005]. That's a fall of about six point six percent in two years. (Our arithmetic from [F005].)
  A slip like that hurts. Retailers survive slips like that all the time. What they struggle to survive is a slip on top of a fixed bill.
- **Visual:** map with US and international store dots, counters ticking to 879 and 812. Then a line chart: net sales FY2014 $12,361M to FY2016 $11,540M, amber arrow "-6.6%".
- **Facts:** F012, F005, F021

## Scene 09 (11:07) The myth vs the number

- **Narration:**
  So, did Amazon kill Toys "R" Us?
  Here's the myth: shoppers moved online, Amazon took the toy aisle, and a store chain couldn't keep up.
  Part of that is true. Sales were falling [F005].
  But here is the number. Over those same two years, operating earnings didn't fall. They rose, from one hundred and ninety-one million to four hundred and sixty million dollars [F006]. Competition squeezed sales. It didn't erase the profit.
  What matched the profit, almost dollar for dollar, was the interest bill [F007].
  And there's a second number that turned a slow problem into an emergency. In early 2017, Toys "R" Us had about four point eight billion dollars of debt [F010]. More than two billion of it was due to be repaid in fiscal 2018 and 2019 [F011].
  Even by a measure the company itself reported, adjusted EBITDA, it earned seven hundred and ninety-two million dollars that year [F040]. Take out the interest and the money it invested in its stores and systems, and about eighty-three million was left. (Our arithmetic from [F040], [F007] and [F009].)
  A company whose interest bill matches its operating profit can't save up two billion dollars. It has to borrow again, from lenders who can read the same numbers you've just seen.
  And the strangest part of this story is that Toys "R" Us and Amazon were once partners.
- **Visual:** signature "myth vs number" segment with its own sound cue. Left card "MYTH: Amazon killed it"; right, operating earnings rising $191M → $378M → $460M (FY2014–FY2016), then the amber interest bar slides in beside the last one. Debt card: "Debt $4.76B (Jan 2017, incl. current portion) · $2.15B due FY2018–2019", source "10-K FY2016". Card: "Adjusted EBITDA $792M (company's own non-GAAP measure) − interest $457M − capex $252M ≈ $83M", footnote "Our arithmetic. Not cash flow; before taxes and debt repayment.", source "10-K FY2016". The 2000 marker pulses again.
- **Facts:** F005, F006, F007, F010, F011, F040, F009

## Scene 10 (12:30) The open loop: the Amazon deal

- **Narration:**
  Back to the marker we left at the year 2000.
  In 2000, during the dot-com era, Toys "R" Us entered a strategic alliance with Amazon and launched a co-branded online toy store [F014]. For years, if you shopped for Toys "R" Us online, you were shopping through a store built with Amazon.
  It was meant to last ten years [F037]. It didn't end well. In May 2004, Toys "R" Us sued Amazon [F015]. Its complaint was about exclusivity: it believed it had the sole right to sell toys, games and baby products on Amazon's site, and said Amazon was letting other sellers in [F037]. Amazon's answer was that Toys "R" Us hadn't kept enough of the right toys in stock [F037]. In March 2006, a New Jersey court ruled for Toys "R" Us: it ended the alliance and rejected Amazon's counterclaim [F015]. In 2009, Amazon agreed to pay fifty-one million dollars to settle the dispute [F016].
  So did that decision kill Toys "R" Us? No. But it meant the company spent the early years of online shopping inside someone else's store, and then had to build its own just as the buyout financing had substantially increased its debt [F003] [F004].
  Two decisions, five years apart. The first left it without a store of its own in the early years of online shopping [F014]. The second took much of the money it needed to catch up [F007].
  In 2017, the clock ran out [F017].
- **Visual:** timeline: 2000 "Alliance with Amazon", 2004 "Lawsuit filed", 2006 "Court ends alliance", 2009 "$51M settlement". The 2005 buyout marker lights up in amber between them.
- **Facts:** F014, F037, F015, F016, F003, F004, F007, F017

## Scene 11 (14:15) The end

- **Narration:**
  On the eighteenth of September 2017, Toys "R" Us filed for Chapter 11 bankruptcy protection. At the time, it carried about four point nine billion dollars of debt, with one point seven billion due in 2019 [F017].
  The plan was to restructure and keep going. It didn't work. The 2017 holiday season came in below the company's worst-case projections, and on the fifteenth of March 2018, it asked the court to wind down its American business and liquidate all seven hundred and thirty-five of its remaining US stores [F018].
  The motion put the jobs of about thirty thousand store and warehouse workers at stake [F019].
- **Visual:** quiet. In the silence after the job number (held 6.5 s), a silent card: "No severance. Nov 2018: KKR and Bain Capital set up a $20M fund for former workers." [F044] Then: the US store counter shows 879 (Jan 2017), then 735 (Mar 2018, "remaining US stores"), then 0, captioned "Plan: liquidate all 735". Cards: "Chapter 11 · Sept 18, 2017 · debt ≈ $4.9B", "Wind-down motion · Mar 15, 2018". No music sting; two seconds of silence after the job number.
- **Facts:** F017, F018, F019, F044

## Scene 12 (15:06) Lesson, question, bridge

- **Narration:**
  The lesson isn't that debt is evil, or that private equity always destroys what it buys.
  It's simpler. A business can survive a strong competitor. It can survive a fixed bill. What it struggles to survive is both at once, because the bill takes the money it needs to fight.
  Toys "R" Us had already lost its crown to Walmart in 1998 [F028]. It survived that. What it couldn't survive was fighting on with a four hundred and fifty-seven million dollar interest bill [F007], against four hundred and sixty million of operating profit [F006].
  Now, your turn. Which Toys "R" Us was yours? Tell us the city, and the last thing you bought there. And if there's a company you think failed for a different reason than the one everyone repeats, name it, and we might pull its numbers next.
  Next week: Bed Bath and Beyond. It never carried a buyout bill like this one [F043]. Instead, it spent nearly twelve billion dollars buying back its own shares [F042]. And it still went bankrupt [F041].
- **Visual:** the hook chart returns, smaller. Next-episode card: "Bed Bath & Beyond · public 1992-2023 · ≈ $11.7B buybacks since 2004 · Chapter 11 Apr 2023", source "10-K FY2012, FY2022; 8-K Apr 2023". End screen with the next-episode card and subscribe button. Description credit: "Edited by Ehsan."
- **Facts:** F028, F007, F006, F041, F042, F043
