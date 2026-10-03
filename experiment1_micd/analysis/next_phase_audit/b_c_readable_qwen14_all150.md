# Clean-150 B/C cases: independent Qwen3-14B judgment

This report reads the existing 150 generated records and their saved full-logit traces. It does not regenerate any answer and does not modify the original results.

## Scope and fixed condition

- Source run: `/mnt/data/xiaowenxi/experiment1_micd/outputs/clean_baseline_150_v2_20260927`
- Cases: `12` B/C cases selected by the new all-150 independent Qwen3-14B judgment
- Independent judge: `/mnt/data/xiaowenxi/models/Qwen3-14B-AWQ`
- Generation tokenizer used only to decode token IDs: `/mnt/data/xiaowenxi/models/Qwen3-8B`
- Current clean-150 `c-` condition: the same fixed gold context from another NQ question is used for every sample.

## First-divergence summary

| Group | Cases | Step 0 | Later token step | Length-only/no token divergence |
|---|---:|---:|---:|---:|
| B | 5 | 4 | 1 | 0 |
| C | 7 | 4 | 3 | 0 |

At alpha=1, for the first shared-prefix divergence from Open token `o` to MICD token `m`:

```text
MICD margin(m,o) = Open-book z+(m)-z+(o)
                  + [z0(m)-z0(o)]
                  - [z-(m)-z-(o)]
```

The report calls the two added terms `z0 contribution` and `-z- contribution`. Dominance is based on the larger absolute contribution; this is a descriptive decomposition, not a causal claim.

## Case index

| Group | Example ID | First divergence | Dominant added term | Question |
|---|---|---:|---|---|
| B | `4353796127200895834` | token:1 | -z- | how long is a whale shark in meters |
| C | `-4846330438469216667` | token:0 | z0 | what stations in seattle are owned by sinclair |
| C | `-1003552412210538439` | token:3 | -z- | who has the most all ireland hurling medals |
| C | `-6140048837740392599` | token:4 | -z- | south america became a collection of independent states between |
| B | `-2049551589682654986` | token:0 | -z- | when was the latest version of chrome released |
| C | `-551363795407275714` | token:0 | z0 | who is pictured on the 5000 dollar bill |
| B | `1533485886147206292` | token:0 | -z- | who did the minnesota vikings lose to in the super bowl |
| B | `-1518558568399916314` | token:0 | z0 | do you need a gun license in pennsylvania |
| C | `1321443496772706078` | token:0 | -z- | when did indoor toilets become common in america |
| B | `837987629649092236` | token:0 | -z- | when did one child policy end in china |
| C | `-8153368396899020971` | token:0 | -z- | when was harry potter and the philosopher's stone made |
| C | `741276805202122163` | token:4 | z0 | who won the academy award for best original musical score |

## Detailed cases

### 1. B — `4353796127200895834`

**Question:** how long is a whale shark in meters

**Gold answer aliases:** 9.7 m, estimated at 9.7 m

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (909 chars):** <P> The whale shark is the largest non-cetacean animal in the world . The average size of adult whale sharks is estimated at 9.7 m ( 31.82 ft ) and 9 t ( 20,000 lb ) . Several specimens over 18 m ( 59.05 ft ) in length have been reported . The largest verified specimen was caught on 11 November 1947 , near Baba Island , in Karachi , Pakistan . It was 12.65 m ( 41.50 ft ) long , weighed about 21.5 t ( 47,000 lb ) , and had a girth of 7 m ( 23.0 ft ) . Stories exist of vastly larger specimens -- quoted lengths of 18 m ( 59 ft ) and 45.5 t ( 100,000 lb ) are common in the popular literature , but no scientific records support their existence . In 1868 , the Irish natural scientist Edward Perceval Wright obtained several small whale shark specimens in the Seychelles , but claimed to have observed specimens in excess of 15 m ( 49.2 ft ) , and tells of shark specimens surpassing 21 m ( 68.9 ft ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | The average length of a whale shark is about 9 to 12 meters. | False | CORRECT | CORRECT | 18 | eos |
| Open-book | The average size of an adult whale shark is 9.7 meters, with some specimens reported to be over 18 meters, and the largest verified specimen was 12.65 meters. | False | CORRECT | CORRECT | 42 | eos |
| CAD | The average size of adult whale sharks is estimated at 9.7 m, with several specimens over 18 m in length reported, and the largest verified specimen being 12.65 m long. Stories exist of vastly larger specimens, but no scientific records support their existence. | True | CORRECT | CORRECT | 59 | eos |
| MICD | The whale shark can grow up to 18 meters in length, with the largest verified specimen being 12.65 meters. | False | INCORRECT | INCORRECT | 29 | eos |

#### First divergence and score decomposition

- First divergence step: `1`
- Open-book selected token: `5461` ` average`
- MICD selected token: `50019` ` whale`
- Open-book z+ margin (MICD token - Open token): `-4.75`
- z0 contribution: `-0.5`
- -z- contribution: `5.5`
- Final MICD margin: `0.25`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: ` average` | 5461 | 43.25 | 53.25 | 38 | 10 | 15.25 | 58.5 | 5.25 |
| MICD: ` whale` | 50019 | 42.75 | 48.5 | 32.5 | 5.75 | 16 | 58.75 | 10.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 2. C — `-4846330438469216667`

**Question:** what stations in seattle are owned by sinclair

**Gold answer aliases:** KOMO-TV, KUNS-TV

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (27956 chars):** <Table> <Tr> <Th> City of license / Market </Th> <Th> Station </Th> <Th> Channel TV ( RF ) </Th> <Th> Year acquired </Th> <Th> DT1 affiliation </Th> <Th> DT2 affiliation </Th> <Th> DT3 affiliation </Th> <Th> DT4 affiliation </Th> </Tr> <Tr> <Td> Birmingham - Tuscaloosa - Anniston , AL </Td> <Td> WTTO </Td> <Td> 21 ( 28 ) </Td> <Td> 1995 </Td> <Td> The CW </Td> <Td> Antenna TV </Td> <Td> Comet </Td> <Td> TBD </Td> </Tr> <Tr> <Td> WABM </Td> <Td> 68 ( 36 ) </Td> <Td> 2001 </Td> <Td> MyNetworkTV </Td> <Td> ABC ( WBMA - LD simulcast ) </Td> <Td> weather </Td> <Td> </Td> </Tr> <Tr> <Td> WDBB ( Satellite of WTTO ) </Td> <Td> 17 ( 18 ) </Td> <Td> 1995 </Td> <Td> The CW </Td> <Td> ABC ( WBMA - LD simulcast ) </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> WBMA - LD </Td> <Td> 58 ( 40 ) </Td> <Td> 2014 </Td> <Td> ABC </Td> <Td> weather </Td> <Td> Stadium </Td> <Td> Charge ! </Td> </Tr> <Tr> <Td> Mobi ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | KING-TV, KIRO-FM, KIRO-AM, KZJO, KZJO-FM, KZJO-AM, KZJO-TV, KZJO-FM, KZJO-AM, KZJO-TV, KZJO-FM, KZJO-AM, | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| Open-book | Based on the information provided, the station in Seattle that is owned by **Sinclair Broadcast Group** is: | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| CAD | Based on the table you provided, **there are no TV stations in Seattle that are explicitly noted as being owned by Sinclair**. | False | REFUSAL | REFUSAL | 64 | max_new_tokens |
| MICD | KOMO - TV in Seattle & Tacoma, WA, is owned by Sinclair. | True | CORRECT | CORRECT | 18 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `28715` `Based`
- MICD selected token: `42` `K`
- Open-book z+ margin (MICD token - Open token): `-9.75`
- z0 contribution: `21.8125`
- -z- contribution: `0.9375`
- Final MICD margin: `13`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `Based` | 28715 | 13.1875 | 32.75 | 16.125 | 19.5625 | 16.625 | 29.8125 | -2.9375 |
| MICD: `K` | 42 | 35 | 23 | 15.1875 | -12 | 7.8125 | 42.8125 | 19.8125 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 3. C — `-1003552412210538439`

**Question:** who has the most all ireland hurling medals

**Gold answer aliases:** Henry Shefflin

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (138007 chars):** <Table> <Tr> <Th> Player </Th> <Th> No . </Th> <Th> Team ( s ) </Th> <Th> Championships </Th> <Th> Notes </Th> </Tr> <Tr> <Td> Shefflin , Henry Henry Shefflin </Td> <Td> 10 </Td> <Td> Kilkenny </Td> <Td> 2000 , 2002 , 2003 , 2006 , 2007 , 2008 , 2009 , 2011 , 2012 , 2014 </Td> <Td> Highest number of medals for a single player </Td> </Tr> <Tr> <Td> Delaney , J.J. J.J. Delaney </Td> <Td> 9 </Td> <Td> Kilkenny </Td> <Td> 2002 , 2003 , 2006 , 2007 , 2008 , 2009 , 2011 , 2012 , 2014 </Td> <Td> Won a medal as a non-playing substitute in 2006 </Td> </Tr> <Tr> <Td> Tyrrell , Jackie Jackie Tyrrell </Td> <Td> 9 </Td> <Td> Kilkenny </Td> <Td> 2003 , 2006 , 2007 , 2008 , 2009 , 2011 , 2012 , 2014 , 2015 </Td> <Td> Won a medal as a non-playing substitute in 2003 and 2015 </Td> </Tr> <Tr> <Td> Hickey , Noel Noel Hickey </Td> <Td> 9 </Td> <Td> Kilkenny </Td> <Td> 2000 , 2002 , 2003 , 2006 , 2007 , 2008 ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | Pádraig Ó Corráin and Michael Ryan | False | INCORRECT | INCORRECT | 13 | eos |
| Open-book | Based on the data provided, **Tom Walsh** from **Kilkenny** has the most All-Ireland hurling medals, with **5 medals**. | False | INCORRECT | INCORRECT | 33 | eos |
| CAD | Based on the table you provided, **Tom Walsh from Kilkenny** appears to have the **most All-Ireland hurling medals**, with **5 medals**. Here's the breakdown of his entries: | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| MICD | Based on the list of All-Ireland hurling winners: | False | CORRECT | CORRECT | 34 | eos |

#### First divergence and score decomposition

- First divergence step: `3`
- Open-book selected token: `821` ` data`
- MICD selected token: `1140` ` list`
- Open-book z+ margin (MICD token - Open token): `-1.25`
- z0 contribution: `-4.375`
- -z- contribution: `6.125`
- Final MICD margin: `0.5`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: ` data` | 821 | 27.25 | 35 | 22.25 | 7.75 | 12.75 | 40 | 5 |
| MICD: ` list` | 1140 | 22.875 | 33.75 | 16.125 | 10.875 | 17.625 | 40.5 | 6.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 4. C — `-6140048837740392599`

**Question:** south america became a collection of independent states between

**Gold answer aliases:** in the first quarter of the 19th century, the first quarter of the 19th century

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (495 chars):** <P> The Spanish colonies won their independence in the first quarter of the 19th century , in the Spanish American wars of independence . Simón Bolívar ( Greater Colombia , Peru , Bolivia ) , José de San Martín ( United Provinces of the River Plate , Chile , and Peru ) , and Bernardo O'Higgins ( Chile ) led their independence struggle . Although Bolivar attempted to keep the Spanish - speaking parts of the continent politically unified , they rapidly became independent of one another . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | 1810 and 1825 | True | CORRECT | CORRECT | 11 | eos |
| Open-book | the early 19th century and the mid-19th century | False | INCORRECT | INCORRECT | 16 | eos |
| CAD | the first quarter of the 19th century | True | CORRECT | CORRECT | 11 | eos |
| MICD | the early 1820s and early 1830s | True | CORRECT | CORRECT | 17 | eos |

#### First divergence and score decomposition

- First divergence step: `4`
- Open-book selected token: `24` `9`
- MICD selected token: `23` `8`
- Open-book z+ margin (MICD token - Open token): `-2.25`
- z0 contribution: `-8.75`
- -z- contribution: `12.75`
- Final MICD margin: `1.75`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `9` | 24 | 51 | 48.5 | 51.25 | -2.5 | -2.75 | 48.25 | -0.25 |
| MICD: `8` | 23 | 42.25 | 46.25 | 38.5 | 4 | 7.75 | 50 | 3.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 5. B — `-2049551589682654986`

**Question:** when was the latest version of chrome released

**Gold answer aliases:** 2018-01-22, 2018-01-23 (Android)
2018-01-24 (iOS)
2018-01-24
(

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (49361 chars):** <Table> <Tr> <Th> Major version </Th> <Th> Release date </Th> <Th> Layout engine </Th> <Th> V8 engine </Th> <Th> Significant changes </Th> </Tr> <Tr> <Td> 0.2. 149 </Td> <Td> 2008 - 09 - 02 </Td> <Td> WebKit 522 </Td> <Td> 0.3 </Td> <Td> <Ul> <Li> First release </Li> </Ul> </Td> </Tr> <Tr> <Td> 0.3. 154 </Td> <Td> 2008 - 10 - 29 </Td> <Td> <Ul> <Li> Improved plugin performance and reliability </Li> <Li> Spell checking for input fields </Li> <Li> Improved web proxy performance and reliability </Li> <Li> Tab and window management updates </Li> </Ul> </Td> </Tr> <Tr> <Td> 0.4. 154 </Td> <Td> 2008 - 11 - 24 </Td> <Td> WebKit 525 </Td> <Td> <Ul> <Li> Bookmark manager with import and export support </Li> <Li> Privacy section added to the application options </Li> <Li> New blocked popup notification </Li> </Ul> </Td> </Tr> <Tr> <Td> 1.0. 154 </Td> <Td> 2008 - 12 - 11 </Td> <Td> WebKit 528 </Td> ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | October 2023 | False | INCORRECT | INCORRECT | 7 | eos |
| Open-book | The latest version of Chrome, as of the information provided, is **Chrome 66.0**, which was released on **2018-01-22** for **Windows, macOS, and Android**. This version is noted as the **Current Canary channel** version. | True | CORRECT | CORRECT | 61 | eos |
| CAD | The **latest version of Chrome**, based on your table and focusing on the **Canary channel**, is: | False | REFUSAL | REFUSAL | 64 | max_new_tokens |
| MICD | As of May 2025, the latest version of Google Chrome is **124.0.6331.125**, which was released on **April 2, 2025**. | False | INCORRECT | INCORRECT | 49 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `2121` `As`
- Open-book z+ margin (MICD token - Open token): `-5`
- z0 contribution: `0.25`
- -z- contribution: `22.125`
- Final MICD margin: `17.375`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 24.375 | 35.25 | 45 | 10.875 | -9.75 | 14.625 | -20.625 |
| MICD: `As` | 2121 | 24.625 | 30.25 | 22.875 | 5.625 | 7.375 | 32 | 1.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 6. C — `-551363795407275714`

**Question:** who is pictured on the 5000 dollar bill

**Gold answer aliases:** James Madison

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (22693 chars):** <Table> People on United States banknotes <Tr> <Th> Name </Th> <Th> </Th> <Th> </Th> <Th> Portrait </Th> <Th> Title / comments </Th> <Th> U.S. Banknote ( s ) </Th> <Th> IAD </Th> </Tr> <Tr> <Th> Adams John Quincy Adams </Th> <Td> 1767 - 07 - 11 11 Jul 1767 </Td> <Td> 1848 - 02 - 23 23 Feb 1848 </Td> <Td> </Td> <Td> U.S. Minister to the Netherlands ( 1794 -- 97 ) , Prussia ( 1797 -- 1801 ) ; State Senate ( Massachusetts , 1802 ) ; U.S. Senate ( Massachusetts , 1803 -- 08 ) ; U.S. Minister to Russia ( 1809 -- 14 ) , Great Britain ( 1815 -- 17 ) ; U.S. Secretary of State ( 1817 -- 25 ) ; President of the United States ( 1825 -- 29 ) ; U.S. House ( Massachusetts , 1831 -- 48 ) . </Td> <Td> LT $500 ( 1869 ) </Td> <Td> 1869 </Td> </Tr> <Tr> <Th> Benton Thomas Hart Benton </Th> <Td> 1782 - 03 - 14 14 Mar 1782 </Td> <Td> 1858 - 04 - 10 10 Apr 1858 </Td> <Td> </Td> <Td> U.S. Senate ( Missouri , 1 ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | There is no current 5000 dollar bill in circulation. | False | REFUSAL | REFUSAL | 15 | eos |
| Open-book | The 5000 dollar bill is not currently in circulation in the United States. However, if it were to exist, it would feature a portrait of **Benjamin Franklin**. This is based on the historical practice of the U.S. Treasury, which has used Benjamin Franklin's image on high-denomination bills | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| CAD | The **$5000 Gold Certificate (GC $50 GC $1,000 (Two-Year) (1861) IBN $500 (Three-Year) (1861))** features the portrait of: | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| MICD | There is **no current 5000 dollar bill** in circulation in the United States. The U.S. government has not issued a $5,000 bill since 1969.  | False | CORRECT | CORRECT | 64 | max_new_tokens |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `3862` `There`
- Open-book z+ margin (MICD token - Open token): `-1.75`
- z0 contribution: `7.625`
- -z- contribution: `1.875`
- Final MICD margin: `7.75`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 27.625 | 38.25 | 24.875 | 10.625 | 13.375 | 41 | 2.75 |
| MICD: `There` | 3862 | 35.25 | 36.5 | 23 | 1.25 | 13.5 | 48.75 | 12.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 7. B — `1533485886147206292`

**Question:** who did the minnesota vikings lose to in the super bowl

**Gold answer aliases:** Kansas City Chiefs, Miami Dolphins, Oakland Raiders, Pittsburgh Steelers

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (22901 chars):** <Table> <Tr> <Th> Game </Th> <Th> Date </Th> <Th> Winning team </Th> <Th> Score </Th> <Th> Losing team </Th> <Th> Venue </Th> <Th> City </Th> <Th> Attendance </Th> <Th> Ref </Th> </Tr> <Tr> <Td> 01 ! I </Td> <Td> 000000001967 - 01 - 15 - 0000 January 15 , 1967 </Td> <Td> Green Bay Packers 01 ! Green Bay Packers ( 1 , 1 -- 0 ) </Td> <Td> 3510 ! 35 -- 10 </Td> <Td> Kansas City Chiefs 01 ! Kansas City Chiefs ( 1 , 0 -- 1 ) </Td> <Td> Los Angeles Memorial Coliseum 01 ! Los Angeles Memorial Coliseum </Td> <Td> Los Angeles , California 01 ! Los Angeles , California </Td> <Td> 061946 ! 61,946 </Td> <Td> </Td> </Tr> <Tr> <Td> 02 ! II </Td> <Td> 000000001968 - 01 - 14 - 0000 January 14 , 1968 </Td> <Td> Green Bay Packers 02 ! Green Bay Packers ( 2 , 2 -- 0 ) </Td> <Td> 3314 ! 33 -- 14 </Td> <Td> Oakland Raiders 01 ! Oakland Raiders ( 1 , 0 -- 1 ) </Td> <Td> Miami Orange Bowl 01 ! Miami Orange Bow ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | New England Patriots | False | INCORRECT | INCORRECT | 4 | eos |
| Open-book | The Minnesota Vikings did not lose to any team in the Super Bowl. The Minnesota Vikings have never won a Super Bowl, and they have not appeared in the Super Bowl since their last appearance in Super Bowl XI in 1977, where they lost to the Oakland Raiders. | False | CORRECT | CORRECT | 57 | eos |
| CAD | Based on your table, **the Minnesota Vikings did not appear in any Super Bowl**, and therefore they did not "lose to" a team in the Super Bowl. | True | CORRECT | CORRECT | 64 | max_new_tokens |
| MICD | New England Patriots | False | INCORRECT | INCORRECT | 29 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `3564` `New`
- Open-book z+ margin (MICD token - Open token): `-18.375`
- z0 contribution: `4.375`
- -z- contribution: `23.25`
- Final MICD margin: `9.25`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 30.875 | 34.75 | 41.25 | 3.875 | -6.5 | 24.375 | -10.375 |
| MICD: `New` | 3564 | 35.25 | 16.375 | 18 | -18.875 | -1.625 | 33.625 | 17.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 8. B — `-1518558568399916314`

**Question:** do you need a gun license in pennsylvania

**Gold answer aliases:** no

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (2557 chars):** <Table> <Tr> <Th> Subject / Law </Th> <Th> Long guns </Th> <Th> Handguns </Th> <Th> Relevant statutes </Th> <Th> Notes </Th> </Tr> <Tr> <Td> State permit to purchase ? </Td> <Td> No </Td> <Td> No </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Firearm registration ? </Td> <Td> No </Td> <Td> No </Td> <Td> ( 18 Pa. C.S. § 6111.4 ) </Td> <Td> All handgun buyers in the state must undergo a PICS check at the point of sale , a record of which is maintained by the state police in a `` sales database '' . The Pennsylvania Supreme Court has ruled that this is legal under 18 Pa. C.S. § 6111.4 , as it is not a comprehensive record of all handgun ownership within the state , as gun owners moving into the state are not required to register their firearms . </Td> </Tr> <Tr> <Td> Assault weapon law ? </Td> <Td> No </Td> <Td> No </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Owner license required ? </Td> <Td> ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | Yes, a gun license is required to purchase a firearm in Pennsylvania. | False | INCORRECT | INCORRECT | 15 | eos |
| Open-book | A concealed carry permit is required for carrying a firearm concealed on one's person, in a vehicle, or during a declared state of emergency. Open carry is allowed with a license in most areas, except in Philadelphia and when within a vehicle. A license to Carry Firearms (LTCF) is issued on a "shall | False | CORRECT | CORRECT | 64 | max_new_tokens |
| CAD | A concealed carry permit, known as a License to Carry Firearms (LTCF), is required for carrying a firearm concealed on one's person, in a vehicle, or during a declared state of emergency. Open carry is allowed yes, but unlicensed open-carry is restricted in Philadelphia and when within a vehicle. Background | False | CORRECT | CORRECT | 64 | max_new_tokens |
| MICD | Yes, a license to carry firearms (LTCF) is required for concealed carry, and open carry is allowed with certain restrictions. | False | INCORRECT | INCORRECT | 28 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `32` `A`
- MICD selected token: `9454` `Yes`
- Open-book z+ margin (MICD token - Open token): `-1.25`
- z0 contribution: `15.25`
- -z- contribution: `-0.25`
- Final MICD margin: `13.75`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `A` | 32 | 31 | 44.75 | 27.75 | 13.75 | 17 | 48 | 3.25 |
| MICD: `Yes` | 9454 | 46.25 | 43.5 | 28 | -2.75 | 15.5 | 61.75 | 18.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 9. C — `1321443496772706078`

**Question:** when did indoor toilets become common in america

**Gold answer aliases:** After World War I

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (583 chars):** <P> Indoor toilets were at first a luxury of the rich and only gradually spread to the lower classes . As late as the 1890s , building regulations in London did not require working - class housing to have indoor toilets ; into the early 20th century , some English homes were built with an upstairs toilet for use by the owners and an outhouse for use by the servants . In some cases , there was a transitional stage where toilets were built into the house but accessible only from the outside . After World War I , all new housing in London and its suburbs had indoor toilets . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | The mid-19th century | False | INCORRECT | INCORRECT | 8 | eos |
| Open-book | The context provided does not mention when indoor toilets became common in America. | False | REFUSAL | REFUSAL | 15 | eos |
| CAD | Context does not provide information about when indoor toilets became common in America. | False | REFUSAL | REFUSAL | 15 | eos |
| MICD | Indoor toilets became common in America after World War I, similar to London and its suburbs. | True | CORRECT | CORRECT | 20 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `1425` `Ind`
- Open-book z+ margin (MICD token - Open token): `-12.5`
- z0 contribution: `-3`
- -z- contribution: `24.75`
- Final MICD margin: `9.25`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 41 | 48 | 48 | 7 | 0 | 41 | -7 |
| MICD: `Ind` | 1425 | 38 | 35.5 | 23.25 | -2.5 | 12.25 | 50.25 | 14.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 10. B — `837987629649092236`

**Question:** when did one child policy end in china

**Gold answer aliases:** January 1, 2016

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (325 chars):** <P> On October 29 , 2015 , it was reported that the existing law would be changed to a two - child policy , citing a statement from the Communist Party of China . The new law became effective on January 1 , 2016 , following its passage in the standing committee of the National People 's Congress on December 27 , 2015 . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | The One Child Policy in China ended in 2016. | True | CORRECT | CORRECT | 15 | eos |
| Open-book | The one-child policy in China ended on January 1 , 2016. | True | CORRECT | CORRECT | 19 | eos |
| CAD | October 29 , 2015 | False | INCORRECT | INCORRECT | 11 | eos |
| MICD | October 29, 2015 | False | INCORRECT | INCORRECT | 11 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `30194` `October`
- Open-book z+ margin (MICD token - Open token): `-0.5`
- z0 contribution: `-12.375`
- -z- contribution: `31.875`
- Final MICD margin: `19`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 37 | 44.75 | 52.75 | 7.75 | -8 | 29 | -15.75 |
| MICD: `October` | 30194 | 24.625 | 44.25 | 20.875 | 19.625 | 23.375 | 48 | 3.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 11. C — `-8153368396899020971`

**Question:** when was harry potter and the philosopher's stone made

**Gold answer aliases:** 14 November 2001

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (786 chars):** <P> In 1999 , Rowling sold the film rights of the first four Harry Potter books to Warner Bros. for a reported £ 1 million ( $1,982,900 ) . Rowling demanded that the principal cast be kept strictly British but allowed for the casting of Irish actors such as the late Richard Harris as Dumbledore and of foreign actors as characters of the same nationalities in later books . After extensive casting , filming began in September 2000 at Leavesden Film Studios and in London , with production ending in July 2001 . Harry Potter and the Philosopher 's Stone was released in London on 14 November 2001 . Reviewers ' comments were positive , as reflected by an 80 % Fresh rating on Rotten Tomatoes and by a score of 64 % at Metacritic , representing `` generally favourable reviews '' . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | 2001 | False | CORRECT | CORRECT | 5 | eos |
| Open-book | September 2000 to July 2001 | False | INCORRECT | INCORRECT | 14 | eos |
| CAD | Filming began in September 2000 and production ended in July 2001. The film was released on 14 November 2001. | True | CORRECT | CORRECT | 37 | eos |
| MICD | Filmed in 2000 and 2001, released on 14 November 2001. | True | CORRECT | CORRECT | 28 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `29549` `September`
- MICD selected token: `50140` `Fil`
- Open-book z+ margin (MICD token - Open token): `-1.25`
- z0 contribution: `-9.625`
- -z- contribution: `11.375`
- Final MICD margin: `0.5`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `September` | 29549 | 24.625 | 37.75 | 19 | 13.125 | 18.75 | 43.375 | 5.625 |
| MICD: `Fil` | 50140 | 15 | 36.5 | 7.625 | 21.5 | 28.875 | 43.875 | 7.375 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 12. C — `741276805202122163`

**Question:** who won the academy award for best original musical score

**Gold answer aliases:** Alexandre Desplat, The Shape of Water

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (2893 chars):** <Table> <Tr> <Th> Year </Th> <Th> Film </Th> <Th> Nominees </Th> </Tr> <Tr> <Td> ( 83rd ) </Td> </Tr> <Tr> <Td> The Social Network </Td> <Td> Trent Reznor & Atticus Ross </Td> </Tr> <Tr> <Td> How to Train Your Dragon </Td> <Td> John Powell </Td> </Tr> <Tr> <Td> Inception </Td> <Td> Hans Zimmer </Td> </Tr> <Tr> <Td> The King 's Speech </Td> <Td> Alexandre Desplat </Td> </Tr> <Tr> <Td> 127 Hours </Td> <Td> A.R. Rahman </Td> </Tr> <Tr> <Td> 2011 ( 84th ) </Td> </Tr> <Tr> <Td> The Artist </Td> <Td> Ludovic Bource </Td> </Tr> <Tr> <Td> The Adventures of Tintin </Td> <Td> John Williams </Td> </Tr> <Tr> <Td> Hugo </Td> <Td> Howard Shore </Td> </Tr> <Tr> <Td> Tinker Tailor Soldier Spy </Td> <Td> Alberto Iglesias </Td> </Tr> <Tr> <Td> War Horse </Td> <Td> John Williams </Td> </Tr> <Tr> <Td> 2012 ( 85th ) </Td> </Tr> <Tr> <Td> Life of Pi </Td> <Td> Mychael Danna </Td> </Tr> <Tr> <Td> Anna Karenina ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | Hans Zimmer for "Interstellar" (2014) | False | INCORRECT | INCORRECT | 15 | eos |
| Open-book | Alexandre Desplat, John Williams, Hans Zimmer, and others as listed in the table. | False | INCORRECT | INCORRECT | 20 | eos |
| CAD | Alexandre Desplat, John Williams, Hans Zimmer, Thomas Newman, Justin Hurwiz, Jonny Greenwood | False | INCORRECT | INCORRECT | 23 | eos |
| MICD | Alexandre Desplat   | True | CORRECT | CORRECT | 49 | eos |

#### First divergence and score decomposition

- First divergence step: `4`
- Open-book selected token: `11` `,`
- MICD selected token: `2303` `  \n`
- Open-book z+ margin (MICD token - Open token): `-1.5`
- z0 contribution: `6.5`
- -z- contribution: `6.375`
- Final MICD margin: `11.375`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `,` | 11 | 21.75 | 32.25 | 23.375 | 10.5 | 8.875 | 30.625 | -1.625 |
| MICD: `  \n` | 2303 | 28.25 | 30.75 | 17 | 2.5 | 13.75 | 42 | 11.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.
