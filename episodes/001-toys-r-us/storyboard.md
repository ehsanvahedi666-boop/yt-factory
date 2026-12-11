# Storyboard: 001-toys-r-us (v2, 2026-12-11)

Built from `script.md` v3.5. Timestamps are the script's estimates (v1 times; the real times come from narration v2); after the narration exists,
every shot is re-timed to the word timestamps. The visual changes at least every 8 seconds.

## Shot types (the whole visual language of the film)

| Code | Type | How it is made | Rules |
| --- | --- | --- | --- |
| S | AI still, photoreal, slow camera move | Image model, then Remotion `Still` (Ken Burns, grade, grain) | No faces, no real people, no logos, no readable text in the image. Text is added by us, never by the model. Tag "AI illustration" on any scene that stands for a dated, real moment. |
| D | Document card | Remotion `DocCard` | Verbatim words from a source in `fact_sheet.json` only, with "…" where cut; one highlighted phrase; label with source and year. Never made to look like a scan. |
| C | Chart | Remotion, data from `charts/*.json` | Every number has a fact ID; source line on screen. |
| N | Number card | Remotion kinetic type on brand background | One number, one short label. |
| M | Map or timeline | Remotion | Same style as charts. |
| X | Callout over S | Remotion `Callout` | One label per still, at most 8 words plus a source line. |

Style frame: `visuals/ep001_style_sample.mp4` (S + X, then D). Approved look: warm grade, amber accent,
grain, slow push-ins, no whooshes on every cut.

Master suffix added to every S prompt:
`Cinematic photorealistic documentary still. No people, no faces, no hands, no readable words, no brand names, no logos, no text anywhere. Soft film grain, natural light, 35mm lens, wide 16:9.`

## Scene 01 Hook (0:00-0:57)

| # | Time | Code | Picture | On screen |
| --- | --- | --- | --- | --- |
| 1.1 | 0:00 | S | P01 dark, closed toy superstore front at night, empty car park, one flickering light (same mood as thumbnail u2) | counter "735 remaining U.S. stores", caption "Wind-down motion · Mar 15, 2018" |
| 1.2 | 0:09 | N | brand background | "$4.9B" lands, source "CNBC, Sept 18, 2017" |
| 1.3 | 0:17 | C | Hook chart (built) | bars $460M / $457M, $3M gap |
| 1.4 | 0:34 | N | | "99¢ of every $1" with the arithmetic line |
| 1.5 | 0:45 | S | P02 a single toy box sitting in a wide, empty aisle, cold light | none |
| 1.6 | 0:51 | N | | "Amazon hurt it." then "This number made it fatal." |

## Scene 02 Thesis (0:57-1:30)

| 2.1 | 0:57 | S | P03 the toy aisle (style frame image) at dusk, half the lights on | none |
| 2.2 | 1:05 | M | timeline 1948 to 2018, markers 2000, 2005, 2017 | as script |
| 2.3 | 1:22 | M | the 2000 marker pulses (open loop) | "2000 · ?" |

## Scene 03 The rise (1:30-2:53)

| 3.1 | 1:30 | S | P04 1948 corner shop with cribs in the window (test image exists) + AI tag | X "1948 · Washington, D.C." |
| 3.2 | 1:41 | S | P05 close-up: a wooden crib next to a small stack of toy boxes in an old shop | X "Customers asked for toys" |
| 3.3 | 1:52 | S | P06 1957: wide supermarket-style store with long toy aisles and shopping carts, Kodachrome look + AI tag | X "1957 · a toy supermarket" |
| 3.4 | 2:02 | N | | a backward "R" drawn by us (no logo file) |
| 3.6 | 2:18 | C | U.S. store line 581 to 710 | source line |
| 3.7 | 2:31 | S | P03 toy aisle, "Picture it" push-in down the aisle | X "Peak · 710 U.S. stores" (style frame) |
| 3.8 | 2:41 | S | P07 automatic doors opening on bright aisles, seen from outside in morning light | none |
| 3.9 | 2:48 | S | P08 a crack running across a polished store floor, low angle | none |

## Scene 04 The cracks (2:53-4:59)

| 4.1 | 2:53 | S | P09 a big discount store at night with a huge car park full of cars, no signage text | X "The threat came from down the road" |
| 4.2 | 3:02 | D | | F033 10-K words on aggressive pricing, highlight "aggressive pricing" |
| 4.3 | 3:15 | S | P10 a discount store toy section at holiday time, deep red and green decorations, carts | none |
| 4.4 | 3:22 | N | | "Your whole business is someone else's bait." |
| 4.5 | 3:27 | C | market share bars 1997/1998, crossing in amber | "NPD Group via AP, 1999" |
| 4.6 | 3:50 | N | | "-$132M · net loss, fiscal 1998", small line "after $698M of restructuring and other charges" |
| 4.7 | 3:57 | C | two sales points $11.0B / $11.1B, dashed "7 years later" | |
| 4.8 | 4:15 | S | P11 a small children's clothing store with its shutter pulled half down | X "146 Kids "R" Us stores closed" |
| 4.9 | 4:24 | M | 146 store icons fading | "2003-04" |
| 4.10 | 4:33 | N | | "So far, debt isn't the story." |
| 4.11 | 4:40 | S | P03 aisle again, warm (memory beat for the subscribe ask) | subscribe lower third, small |
| 4.12 | 4:52 | N | | "The deal that would triple its interest bill…" |

## Scene 05 The fork 2004-2005 (4:59-7:21)

| 5.1 | 4:59 | S | P12 boardroom at dusk, contracts and pen (test image exists) | X "Aug 11, 2004 · strategic review" |
| 5.2 | 5:12 | D | | F032 CEO quote, highlight "exceptionally strong balance sheet"; label "Press release, Form 8-K, Nov 2004" |
| 5.3 | 5:27 | N | | "FY2004 interest expense: $130M" |
| 5.4 | 5:35 | S | P13 a pen resting on a signed contract, close-up, warm lamp | X "March 2005 · KKR, Bain, Vornado" |
| 5.5 | 5:48 | N | | "$26.75 a share · $6.6B" |
| 5.6 | 6:00 | S | P14 a glass office tower at dawn from street level | X "July 21, 2005 · deal closed" |
| 5.7 | 6:10 | M | coin stacks "Buyers' money" / "Borrowed", borrowed stack slides onto the store | |
| 5.8 | 6:30 | D | | F004 "…will increase substantially the amount of their debt…" (style frame) |
| 5.9 | 6:42 | C | interest $130M to $394M | |
| 5.10 | 6:58 | S | P15 a fork in an empty country road at dusk | N "Two ways to read this deal" |
| 5.11 | 7:10 | N | | "This video can't judge motives. It can show the cost." |

## Scene 06 The way out (7:21-8:15)

| 6.1 | 7:21 | S | P16 a trading floor with screens glowing, screens show only abstract lines, no text | X "May 2010 · IPO filing" |
| 6.2 | 7:33 | D | | F035 S-1 words on using proceeds to repay debt |
| 6.3 | 7:45 | C | $800M block next to $5.0B column | |
| 6.4 | 7:58 | M | card stamped "WITHDRAWN · Mar 2013" | |
| 6.5 | 8:07 | S | P17 a locked glass door with rain on it, night | N "The bill kept coming." |

## Scene 07 Let's do the math (8:15-10:00)

| 7.1 | 8:15 | N | | "Let's do the math." |
| 7.2 | 8:20 | C | interest bars FY2011-FY2016 rising one by one; bracket over FY2011-FY2013 "≈ $1.4B" | |
| 7.3 | 8:45 | C | bars stack to "≈ $2.8B" | |
| 7.4 | 8:58 | S | P18 a dim stockroom with half-empty racks, a single work lamp | X "Investing in itself" |
| 7.5 | 9:08 | C | $457M interest vs $252M capex | |
| 7.6 | 9:25 | N | | "Operating profit $460M" then "− $45M FAO Schwarz gain (one-time) = $415M" beside amber "Interest expense $457M"; then "Net loss $36M" |
| 7.7 | 9:38 | C | dashed bar "Our model: $579M", "Hypothetical" | |

## Scene 08 Still a giant (10:00-11:07)

| 8.1 | 10:00 | S | P19 aerial view of a huge big-box store and car park at golden hour, no signage | X "1,691 stores · early 2017" |
| 8.2 | 10:10 | M | world map, counters 879 / 812, 257 licensed | |
| 8.3 | 10:28 | N | | "$11.5B in sales" |
| 8.4 | 10:38 | C | sales FY2014 $12.4B → FY2016 $11.5B, "-6.6%" | |
| 8.5 | 10:55 | S | P20 a heavy padlock on a shop shutter, close-up | N "A slip on top of a fixed bill." |

## Scene 09 Myth vs number (11:07-12:30)

| 9.1 | 11:07 | N | | signature sting: "THE MYTH vs THE NUMBER" |
| 9.2 | 11:13 | S | P21 a cardboard shipping box on a doorstep, rain, porch light | X "Myth: Amazon killed it" |
| 9.3 | 11:25 | C | operating earnings $191M → $378M → $460M | |
| 9.4 | 11:45 | C | interest bar slides in beside $460M | |
| 9.5 | 11:58 | N | | "$4.76B debt · $2.15B due FY2018-19", source "10-K FY2016" |
| 9.5b | 12:05 | N | | "Adjusted EBITDA $792M (company's own non-GAAP measure) − interest $457M − capex $252M ≈ $83M", footnote "Our arithmetic. Not cash flow; before taxes and debt repayment.", source "10-K FY2016" |
| 9.6 | 12:12 | S | P22 a calendar on an office wall with a red circle, shallow focus, no readable text | none |
| 9.7 | 12:22 | M | 2000 marker pulses | "Once, they were partners." |

## Scene 10 The Amazon deal (12:30-14:15)

| 10.1 | 12:30 | S | P23 a 2000-era beige computer and CRT monitor on a desk at night, screen shows an abstract web page with no words + AI tag | X "2000 · the online alliance" |
| 10.2 | 12:45 | M | timeline 2000 / 2004 / 2006 / 2009 builds | |
| 10.3 | 13:05 | S | P24 a courthouse exterior with columns, overcast, no inscription | X "May 2004 · lawsuit" |
| 10.4 | 13:20 | N | | two short claims side by side: "Exclusivity" / "Stock levels" |
| 10.5 | 13:35 | S | P25 a gavel on a wooden desk, close-up | X "March 2006 · court ends alliance" |
| 10.6 | 13:45 | N | | "$51M settlement · 2009" |
| 10.7 | 13:55 | M | 2005 buyout marker lights up between the dates | "Two decisions, five years apart" |

## Scene 11 The end (14:15-15:06) quiet, no music sting

| 11.1 | 14:15 | S | P26 empty closed toy store, bare shelves, lone cart (test image exists) + AI tag | X "Sept 18, 2017 · Chapter 11" |
| 11.2 | 14:28 | N | | "Debt ≈ $4.9B" |
| 11.3 | 14:35 | S | P27 a winter street at night, snow, a dark store front with bare windows | X "Holiday 2017: below worst case" |
| 11.4 | 14:45 | M | counter 879 → 735 → 0 | "Plan: liquidate all 735" |
| 11.5 | 14:58 | N | | "≈ 30,000 jobs" then 2 s of silence |

## Scene 12 Lesson and bridge (15:06-~16:00)

| 12.1 | 15:06 | S | P28 the toy aisle (P03) from a distance, lights slowly turning off one row at a time | none |
| 12.2 | 15:20 | C | hook chart returns, smaller | |
| 12.3 | 15:35 | S | P03 warm version | comment question on screen: "Which Toys "R" Us was yours?" |
| 12.4 | 15:48 | N | end screen: next episode card + subscribe | |

## Image list

28 prompts (P01-P28), plus about 6 spare for re-rolls: about 34 images. Three test images exist (P03 at
full size; P04, P12, P26 only as small previews in Canva). The Canva free AI allowance ran out
after 4 images, so the rest needs a paid image source (see `docs/production-plan-ep001.md`).

## Honesty rules for this film

- YouTube "altered or synthetic content" disclosure: ON, because photoreal AI scenes appear.
- Description line: "Scenes marked AI illustration are AI-generated reconstructions, not photographs."
- No AI image shows a real person, a real logo or a real, identifiable building.
