# Ep 001 stills plan v2 (2026-12-12)

Goal: every still slot has one owner (real photo or AI), a source, and a licence check.
Real photos: Wikimedia Commons, CC BY only (no SA / NC / ND). Licence, author, date and size
read from the Commons API (imageinfo/extmetadata) on 2026-12-12; content checked on 500 px previews.
Real files are NOT downloaded yet: that needs the owner's yes (list at the end).

## Count

| | Count |
|---|---|
| Real photos (new) | 8 files, 9 placements |
| AI images already made | 4 (P01, P02, P03, P04) |
| AI images for the owner to make | 21 (18 existing prompts + new P29, P30, P31) |
| AI prompts dropped (replaced by real photos) | P19, P26, P27, P28 |

## Per-shot assignment

Times are from `timeline.json` (v3.6 narration). "Split" = the long shot becomes two images, half each (visual cadence rule: no still over ~5 s without a new event).

| Shot | Start | Len | Line (cue) | Image | Type |
|---|---|---|---|---|---|
| 1.1 | 0:00 | 4.7 | in March | P01_d | AI, done |
| 1.6 | 0:35 | 5.1 | everyone says | P02_d | AI, done |
| 2.1 | 0:44 | 5.8 | this is the story | P03 | AI, done |
| 3.2 | 1:18 | 7.5 | in 1948 | P04_b | AI, done |
| 3.3 | 1:25 | 2.9 | then customers | P05 | AI, to make |
| 3.5 | 1:32 | 6.4 | in 1957 | P06 | AI, to make |
| 3.8 | 1:51 | 7.1 | picture it | P03 | AI, done |
| 3.9 (N → S) | 1:58 | 5.0 | for a generation … the destination | R1 Times Square flagship, Ferris wheel | REAL |
| 3.10 | 2:03 | 5.5 | but by the time | P08 | AI |
| 4.1 | 2:09 | 5.6 | the threat | P09 (no CC BY Walmart photo found; the known one is BY-SA) | AI |
| 4.9 | 3:23 | 1.7 | the company started | P11 | AI |
| 4.12 | 3:40 | 3.3 | if you remember | P03 | AI, done |
| 5.1 | 3:56 | 5.0 | by the summer | P12 | AI |
| 5.4 | 4:25 | 5.5 | then in March | P13 | AI |
| 5.6 + 5.6b | 4:47 | 8.3 split | on the 21st of July 2005 | P14, then P31 (new) | AI |
| 5.12 | 5:35 | 2.6 | there are two | P15 | AI |
| 6.1 | 5:56 | 5.5 | the debt was | P16 | AI |
| 6.5 | 6:32 | 4.3 | the exit was | P17 | AI |
| 7.4 | 6:55 | 3.7 | now put that | P18 | AI |
| 8.1 | 8:05 | 3.6 | and remember, not a dying corner store | R2 operating store front, 2014 | REAL (replaces P19) |
| 8.5 | 8:45 | 4.8 | a slip like | P20 | AI |
| 9.2 | 8:58 | 6.8 | here's the myth | P21 | AI |
| 9.6 | 9:28 | 4.0 | and there's a second | P22 | AI |
| 9.9 | 9:56 | 5.1 | a company whose | P14 (reuse) | AI |
| 10.2 + 10.2b | 10:16 | 8.5 split | in 2000 (Amazon alliance) | P23, then P29 (new) | AI |
| 10.5 | 10:34 | 3.5 | in May 2004 | P24 | AI |
| 10.8 + 10.8b | 10:53 | 7.9 split | in March 2006 (court) | P25, then P30 (new) | AI |
| 10.11 | 11:11 | 5.0 | but it meant | P23 (reuse) | AI |
| 11.1 | 11:38 | 6.8 | on the 18th of September 2017 | R3 store front, Feb 2018 (during Chapter 11) | REAL (replaces P26) |
| 11.3 | ~11:55 | ~2 | it didn't work (QA: not on "the plan was") | R4 entrance with "going out of business" banners, Apr 2018 | REAL (replaces P27) |
| 11.4 (plate) | 12:02 | first ~3 s | on the 15th of March 2018 | R5 store front "GOING OUT OF BUSINESS", 30 Mar 2018, dimmed under the motion graphic | REAL |
| 11.6 (plate) | 12:18 | 6.3 + silence | human card | R6 liquidation aisle with caution tape, June 2018, darkened ~60 %, slow push | REAL |
| 12.1 | 12:24 | 6.0 | the lesson | R7 emptied toy aisle, June 2018 | REAL (replaces P28) |
| 12.4 + 12.4b | 12:58 | 13.2 split | now your turn | P03, then R1b (second crop of R1: the Ferris wheel and logo) | AI + REAL |

## Real photos: licence check

All are CC BY (attribution only; commercial use and changes allowed). Commons shows no
"Restrictions" field and no share-alike on any of them.

| ID | Commons file | Author | Licence | Taken | Size | Use |
|---|---|---|---|---|---|---|
| R1 | Toys 'R Us at Times Square - panoramio.jpg | TomasEE | CC BY 3.0 | 11 Mar 2012 | 5200×3455, 13.7 MB | 3.9 |
| R2 | Toys R Us (13140654405).jpg | Mike Mozart | CC BY 2.0 | 12 Mar 2014 | 2572×1748, 2.6 MB | 8.1 |
| R3 | Toys R Us, Waterbury, CT.jpg | JJBers | CC BY 4.0 | 24 Feb 2018 | 5152×3864, 6.5 MB | 11.1 |
| R4 | Toys R Us Hialeah Florida Closing Sale (26581532387).jpg | Phillip Pessar | CC BY 2.0 | 14 Apr 2018 | 4032×3024, 2.1 MB | 11.3 |
| R5 | Toys R Us, South Miami, FL.jpg | Phillip Pessar | CC BY 2.0 | 30 Mar 2018 | 4032×3024, 2.4 MB | 11.4 plate |
| R6 | Toys "R" Us Store Closing 01.jpg | Talor Berthelson | CC BY 2.0 | 17 Jun 2018 | 4032×3024, 3.1 MB | 11.6 plate |
| R7 | Toys "R" Us Store Closing 05.jpg | Talor Berthelson | CC BY 2.0 | 17 Jun 2018 | 4032×3024, 2.9 MB | 12.1 |
| R8 | Times Square, New York (3618422587).jpg | Rob Young | CC BY 2.0 | 8 Jun 2009 | 3008×2000, 3.8 MB | 12.4b |

Total download: about 37 MB, 8 files, from upload.wikimedia.org.

Checks done:
- No BY-SA, NC or ND files (rejected: Auburn MA, Springfield, Modesto, Kingstowne, geograph, the Laredo Walmart photo).
- Rejected on content: "Store Closing 04" (an advertising photo of a child on the sign); Mozart 13140771593 (shows the giraffe mascot; we keep the mascot out).
- Dates match the narration: nothing from 2018 appears before the Chapter 11 line; R2 (2014) supports "not a dying store"; R1/R8 sit on "the destination" and the closing question, with no date claim.
- No on-screen caption claims beyond what the photo shows. Callouts stay the fact-sourced text already in the shot spec.
- Logos appear only as part of the company's own stores, to identify the company (documentary use, no implied endorsement).
- People: small and not identifiable at preview size in R1, R4, R8. Re-check at full size after download; blur any identifiable face.
- Changes we make (crop, grade, parallax, darkening) must be stated in the credit ("cropped and colour-graded").

## Credit block for the description (CC BY requires it)

```
Photos (Wikimedia Commons, cropped and colour-graded):
"Toys 'R Us at Times Square" by TomasEE, CC BY 3.0
"Toys R Us" by Mike Mozart, CC BY 2.0
"Toys R Us, Waterbury, CT" by JJBers, CC BY 4.0
"Toys R Us Hialeah Florida Closing Sale" by Phillip Pessar, CC BY 2.0
"Toys R Us, South Miami, FL" by Phillip Pessar, CC BY 2.0
"Toys "R" Us Store Closing 01" and "05" by Talor Berthelson, CC BY 2.0
Licences: creativecommons.org/licenses/by/2.0, /by/3.0, /by/4.0
Other images are AI-generated illustrations; charts are our own.
```
Source pages (put in the description under the credit block):

```
R1: https://commons.wikimedia.org/wiki/File:Toys_%27R_Us_at_Times_Square_-_panoramio.jpg
R2: https://commons.wikimedia.org/wiki/File:Toys_R_Us_(13140654405).jpg
R3: https://commons.wikimedia.org/wiki/File:Toys_R_Us,_Waterbury,_CT.jpg
R4: https://commons.wikimedia.org/wiki/File:Toys_R_Us_Hialeah_Florida_Closing_Sale_(26581532387).jpg
R5: https://commons.wikimedia.org/wiki/File:Toys_R_Us,_South_Miami,_FL.jpg
R6: https://commons.wikimedia.org/wiki/File:Toys_%22R%22_Us_Store_Closing_01.jpg
R7: https://commons.wikimedia.org/wiki/File:Toys_%22R%22_Us_Store_Closing_05.jpg
R8: https://commons.wikimedia.org/wiki/File:Times_Square,_New_York_(3618422587).jpg
```

QA re-check (7d9ad28): PASS with fixes. Done: 11.3 now starts on "it didn't work". Still to do at download: crop R8 to the store front and check sharpness at 1080p (fallback R1 or P03); blur any identifiable face; re-confirm R6 and R8 are CC BY 2.0 on their pages.

## Open upgrade (optional)

1950s archive photos for 3.3 and 3.5: the Library of Congress Gottscho-Schleisner collection
("no known restrictions on publication") has 1950s toy departments and supermarkets
(e.g. Wanamaker Great Neck toy display, 1951; Grand Union East Paterson, 1952).
Both the LOC and Commons search APIs returned HTTP 429 all afternoon; retry later at a slow pace.
If found and digitized, 3.5 becomes "a real 1950s supermarket" then P06; P05 can stay AI.

## Download and processing (2026-12-12, 17:0x)

- The owner downloaded the 8 originals (Commons blocked automated downloads with HTTP 429). All 8 match
  the Commons byte size and pixel size exactly; SHA-1 stored in `stills_plan_v2.json`.
- R8 dropped after the full-size check (as QA allowed): the store front crop is only 1408 px wide and soft,
  shows a dense crowd with recognisable faces and fills the frame with third-party billboards.
  12.4b uses R1b, a second crop of R1. R8 is removed from the credits. 7 photos are used.
- `edit/build_real_plates.py` makes graded 2560x1440 plates in `visuals/real_cc/plates/` (no upscaling):
  16:9 crop, chroma 82 % (R2 62 %: its original is HDR-processed), gentle S-curve, light grain.
  Two recognisable faces behind the R4 doors are pixelated and blurred. Other people are too small to identify.
- Wired into `shots_spec.py`: 8.1 = R2, 11.1 = R3, 11.3 = R4, 12.1 = R7.
  To wire at assembly: 3.9 = R1 (card becomes a still with the callout), 11.4 = R5 plate under the counter,
  11.6 = R6 plate under the human card, 12.4b = R1b.
- Still open: re-read R6's licence on Commons once the 429 clears (same Flickr set as R7, which QA confirmed).
