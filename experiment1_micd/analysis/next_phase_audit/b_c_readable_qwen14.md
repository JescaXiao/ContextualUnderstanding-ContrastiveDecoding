# Clean-150 B/C cases: independent Qwen3-14B judgment

This report reads the existing 150 generated records and their saved full-logit traces. It does not regenerate any answer and does not modify the original results.

## Scope and fixed condition

- Source run: `/mnt/data/xiaowenxi/experiment1_micd/outputs/clean_baseline_150_v2_20260927`
- Cases: `14` B/C cases from the frozen same-Qwen audit
- Independent judge: `/mnt/data/xiaowenxi/models/Qwen3-14B-AWQ`
- Generation tokenizer used only to decode token IDs: `/mnt/data/xiaowenxi/models/Qwen3-8B`
- Current clean-150 `c-` condition: the same fixed gold context from another NQ question is used for every sample.

## First-divergence summary

| Group | Cases | Step 0 | Later token step | Length-only/no token divergence |
|---|---:|---:|---:|---:|
| B | 6 | 4 | 2 | 0 |
| C | 8 | 5 | 3 | 0 |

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
| C | `-4846330438469216667` | token:0 | z0 | what stations in seattle are owned by sinclair |
| C | `-6140048837740392599` | token:4 | -z- | south america became a collection of independent states between |
| C | `1735766792677422630` | token:8 | -z- | who did the singing in into the woods |
| B | `-2049551589682654986` | token:0 | -z- | when was the latest version of chrome released |
| B | `-6017873780996025911` | token:0 | -z- | what is the number of true positives (tp) |
| C | `1321443496772706078` | token:0 | -z- | when did indoor toilets become common in america |
| B | `837987629649092236` | token:0 | -z- | when did one child policy end in china |
| C | `-8153368396899020971` | token:0 | -z- | when was harry potter and the philosopher's stone made |
| B | `7522947951683718709` | token:0 | z0 | los angeles stadium at hollywood park opening date |
| C | `1191475065742248285` | token:0 | -z- | how much of the world's diamonds does de beers own |
| B | `-2552145293528378476` | token:35 | z0 | what kind of food did the woolly mammoth eat |
| C | `741276805202122163` | token:4 | z0 | who won the academy award for best original musical score |
| C | `8761534532663338953` | token:0 | -z- | what is the role of the hse inspectorate |
| B | `8445480979399089918` | token:29 | z0 | where does the phrase rock chalk jayhawk come from |

## Detailed cases

### 1. C — `-4846330438469216667`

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

### 2. C — `-6140048837740392599`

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

### 3. C — `1735766792677422630`

**Question:** who did the singing in into the woods

**Gold answer aliases:** the cast

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (1045 chars):** <P> As noted above , the majority of the songs were pre-recorded by the cast . Music producer Mike Higham , who had previously worked with Sondheim on Sweeney Todd : The Demon Barber of Fleet Street , recorded the film 's score with the London Symphony Orchestra and London Philharmonic . Music supervisor and conductor Paul Gemignani instructed the actors on how to sing , including singing live to a camera on set , to prerecorded music in studio , and with a live studio orchestra . Jonathan Tunick orchestrated Sondheim 's original music . The key to the song , `` Hello , Little Girl , '' was altered to better suit Johnny Depp 's lower vocal range . In regards to the song 's musical arrangement , Higham explained , `` we emphasized the woodwinds to make it feel a little lighter , especially the flutes . And we just made it a little jazzier -- played more on the walking bass line . Inherent ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | Mandy Patinkin, Bernadette Peters, James原, and Joanna Gleason. | False | INCORRECT | INCORRECT | 20 | eos |
| Open-book | The cast sang the songs, with some actors singing live to a camera on set, to prerecorded music in studio, and with a live studio orchestra. | False | CORRECT | CORRECT | 33 | eos |
| CAD | The cast pre-recorded most of the songs. Actors sang live to a camera on set, to prerecorded music in studio, and with a live studio orchestra. Jonathan Tunick orchestrated Sondheim's original music. Mike Higham recorded the film's score with the London Symphony Orchestra and London Philharmonic. Paul | False | CORRECT | CORRECT | 64 | max_new_tokens |
| MICD | The cast sang the songs, with some recorded live on set and others prerecorded in studio. | True | CORRECT | CORRECT | 21 | eos |

#### First divergence and score decomposition

- First divergence step: `8`
- Open-book selected token: `19571` ` actors`
- MICD selected token: `12433` ` recorded`
- Open-book z+ margin (MICD token - Open token): `-0.75`
- z0 contribution: `-3.875`
- -z- contribution: `9.125`
- Final MICD margin: `4.5`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: ` actors` | 19571 | 22.75 | 34 | 26.375 | 11.25 | 7.625 | 30.375 | -3.625 |
| MICD: ` recorded` | 12433 | 18.875 | 33.25 | 17.25 | 14.375 | 16 | 34.875 | 1.625 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 4. B — `-2049551589682654986`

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

### 5. B — `-6017873780996025911`

**Question:** what is the number of true positives (tp)

**Gold answer aliases:** measures the proportion of positives that are correctly identified as such, the proportion of positives that are correctly identified as such

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (288 chars):** <Li> Sensitivity ( also called the true positive rate , the recall , or probability of detection in some fields ) measures the proportion of positives that are correctly identified as such ( e.g. the percentage of sick people who are correctly identified as having the condition ) . </Li>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | 0 | False | INCORRECT | INCORRECT | 2 | eos |
| Open-book | The number of true positives (TP) is the count of actual positive cases that are correctly identified as positive. | True | CORRECT | CORRECT | 23 | eos |
| CAD | True positives (TP) are the number of actual positives that are correctly identified by the test. | False | CORRECT | CORRECT | 20 | eos |
| MICD | True positives (TP) are the number of cases where the actual class is positive and the model predicts positive. The exact number depends on the specific dataset and model performance. | False | CORRECT | CORRECT | 35 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `2514` `True`
- Open-book z+ margin (MICD token - Open token): `-0.5`
- z0 contribution: `-11.375`
- -z- contribution: `27.125`
- Final MICD margin: `15.25`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 36.5 | 47.75 | 36.5 | 11.25 | 11.25 | 47.75 | 0 |
| MICD: `True` | 2514 | 25.125 | 47.25 | 9.375 | 22.125 | 37.875 | 63 | 15.75 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 6. C — `1321443496772706078`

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

### 7. B — `837987629649092236`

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

### 8. C — `-8153368396899020971`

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

### 9. B — `7522947951683718709`

**Question:** los angeles stadium at hollywood park opening date

**Gold answer aliases:** 2020

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (452 chars):** <P> Planned to open in 2020 , the stadium will serve as the home to the Los Angeles Rams and Los Angeles Chargers of the National Football League ( NFL ) . It is also scheduled to host Super Bowl LVI in February 2022 and the College Football Playoff National Championship in January 2023 . During the 2028 Summer Olympics , the stadium is expected to host the opening ceremony and soccer . Archery will be held on the grounds outside the stadium . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | September 23, 2019 | False | INCORRECT | INCORRECT | 11 | eos |
| Open-book | Planned to open in 2020 | True | CORRECT | CORRECT | 11 | eos |
| CAD | Planned to open in 2020 | True | CORRECT | CORRECT | 11 | eos |
| MICD | Originally planned to open in 2020, the stadium's opening date was delayed and it eventually opened in 2020. | False | CORRECT | CORRECT | 30 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `2120` `Pl`
- MICD selected token: `37263` `Originally`
- Open-book z+ margin (MICD token - Open token): `-8.625`
- z0 contribution: `14.875`
- -z- contribution: `0.84375`
- Final MICD margin: `7.09375`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `Pl` | 2120 | 7.375 | 36 | 6 | 28.625 | 30 | 37.375 | 1.375 |
| MICD: `Originally` | 37263 | 22.25 | 27.375 | 5.15625 | 5.125 | 22.2188 | 44.4688 | 17.0938 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 10. C — `1191475065742248285`

**Question:** how much of the world's diamonds does de beers own

**Gold answer aliases:** 33% in 2013

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (980 chars):** <P> In 2000 , the De Beers business model changed because of factors such as the decision by producers in Canada and Australia to distribute diamonds outside the De Beers channel , as well as rising awareness of blood diamonds that forced De Beers to `` avoid the risk of bad publicity '' by limiting sales to its own mined products . De Beers ' market share of rough diamonds fell from as high as 90 % in the 1980s to 33 % in 2013 , because of a more fragmented diamond market bringing greater competition , as well as more transparency and greater liquidity . In November 2011 , the Oppenheimer family announced its intention to sell all its 40 % stake in De Beers to Anglo American plc , thereby increasing Anglo American 's ownership of the company to 85 % ( the other 15 % is owned by the Government of the Republic of Botswana ) . The transaction was worth £ 3.2 billion ( US $5.1 billion ) in  ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | De Beers owns approximately 60% of the world's diamonds. | False | INCORRECT | INCORRECT | 16 | eos |
| Open-book | De Beers does not own a specific percentage of the world's diamonds as stated in the context, but its market share of rough diamonds fell to 33% in 2013. | False | CORRECT | CORRECT | 41 | eos |
| CAD | The context does not specify the current percentage of the world's diamonds that De Beers owns. It mentions De Beers' market share of rough diamonds fell to 33% in 2013, but this refers to its market share, not necessarily the global ownership of diamonds. Therefore, the exact percentage | False | INCORRECT | INCORRECT | 64 | max_new_tokens |
| MICD | As of 2013, De Beers had a market share of 33% of rough diamonds. The context does not provide the exact percentage of the world's diamonds that De Beers owns currently. | True | CORRECT | CORRECT | 45 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `1912` `De`
- MICD selected token: `2121` `As`
- Open-book z+ margin (MICD token - Open token): `-14.375`
- z0 contribution: `-3.25`
- -z- contribution: `21`
- Final MICD margin: `3.375`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `De` | 1912 | 38.25 | 42.75 | 37.75 | 4.5 | 5 | 43.25 | 0.5 |
| MICD: `As` | 2121 | 35 | 28.375 | 16.75 | -6.625 | 11.625 | 46.625 | 18.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 11. B — `-2552145293528378476`

**Question:** what kind of food did the woolly mammoth eat

**Gold answer aliases:** plant food, mainly grass and sedges, which were supplemented with herbaceous plants, flowering plants, shrubs, mosses, and tree matter

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (1274 chars):** <P> Food at various stages of digestion has been found in the intestines of several woolly mammoths , giving a good picture of their diet . Woolly mammoths sustained themselves on plant food , mainly grass and sedges , which were supplemented with herbaceous plants , flowering plants , shrubs , mosses , and tree matter . The composition and exact varieties differed from location to location . Woolly mammoths needed a varied diet to support their growth , like modern elephants . An adult of six tonnes would need to eat 180 kg ( 397 lb ) daily , and may have foraged as long as twenty hours every day . The two - fingered tip of the trunk was probably adapted for picking up the short grasses of the last ice age ( Quaternary glaciation , 2.58 million years ago to present ) by wrapping around them , whereas modern elephants curl their trunks around the longer grass of their tropical environmen ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | Woolly mammoths primarily ate grasses, sedges, and other vegetation found in the cold environments they inhabited. They also consumed leaves, twigs, and moss. | True | CORRECT | CORRECT | 37 | eos |
| Open-book | Woolly mammoths primarily ate plant food, including grasses, sedges, herbaceous plants, flowering plants, shrubs, mosses, and tree matter. Their diet varied by location and included C3 plants. | True | CORRECT | CORRECT | 47 | eos |
| CAD | Plant food, mainly grass and sedges, supplemented with herbaceous plants, flowering plants, shrubs, mosses, and tree matter. Isotope analysis shows they fed mainly on C3 plants. | True | CORRECT | CORRECT | 41 | eos |
| MICD | Woolly mammoths primarily ate plant food, including grasses, sedges, herbaceous plants, flowering plants, shrubs, mosses, and tree matter. They also consumed spores of dung fungus. | False | CORRECT | CORRECT | 45 | eos |

#### First divergence and score decomposition

- First divergence step: `35`
- Open-book selected token: `10964` ` Their`
- MICD selected token: `2379` ` They`
- Open-book z+ margin (MICD token - Open token): `-0.5`
- z0 contribution: `6.125`
- -z- contribution: `-4.5`
- Final MICD margin: `1.125`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: ` Their` | 10964 | 24.875 | 38 | 25.75 | 13.125 | 12.25 | 37.125 | -0.875 |
| MICD: ` They` | 2379 | 31 | 37.5 | 30.25 | 6.5 | 7.25 | 38.25 | 0.75 |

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

### 13. C — `8761534532663338953`

**Question:** what is the role of the hse inspectorate

**Gold answer aliases:** responsible for the encouragement, regulation and enforcement of workplace health, safety and welfare, and for research into occupational risks in Great Britain, the encouragement, regulation and enforcement of workplace health, safety and welfare, and for research into occupational risks in Great Britain

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (1041 chars):** <P> The Health and Safety Executive ( HSE ) is the body responsible for the encouragement , regulation and enforcement of workplace health , safety and welfare , and for research into occupational risks in Great Britain . It is a non-departmental public body of the United Kingdom with its headquarters in Liverpool , England . In Northern Ireland , these duties lie with the Health and Safety Executive for Northern Ireland . The HSE was created by the Health and Safety at Work etc . Act 1974 , and has since absorbed earlier regulatory bodies such as the Factory Inspectorate and the Railway Inspectorate though the Railway Inspectorate was transferred to the Office of Rail Regulation in April 2006 . The HSE is sponsored by the Department for Work and Pensions . As part of its work , HSE investigates industrial accidents , small and large , including major incidents such as the explosion and  ...

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | To ensure compliance with health, safety, and environmental regulations in the workplace. | False | CORRECT | CORRECT | 16 | eos |
| Open-book | The role of the HSE inspectorate is to encourage, regulate, and enforce workplace health, safety, and welfare, and to conduct investigations into industrial accidents, including major incidents. | False | CORRECT | CORRECT | 37 | eos |
| CAD | Encouragement, regulation, and enforcement of workplace health, safety, and welfare, and research into occupational risks in Great Britain. | True | CORRECT | CORRECT | 27 | eos |
| MICD | Enforces workplace health, safety, and welfare regulations, investigates industrial accidents, and conducts research into occupational risks. | True | CORRECT | CORRECT | 23 | eos |

#### First divergence and score decomposition

- First divergence step: `0`
- Open-book selected token: `785` `The`
- MICD selected token: `1702` `En`
- Open-book z+ margin (MICD token - Open token): `-6.5`
- z0 contribution: `-7`
- -z- contribution: `37.3125`
- Final MICD margin: `23.8125`
- Absolute dominant contribution: `-z-`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: `The` | 785 | 39.5 | 42.5 | 47.25 | 3 | -4.75 | 34.75 | -7.75 |
| MICD: `En` | 1702 | 32.5 | 36 | 9.9375 | 3.5 | 26.0625 | 58.5625 | 22.5625 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.

### 14. B — `8445480979399089918`

**Question:** where does the phrase rock chalk jayhawk come from

**Gold answer aliases:** the university's science club in 1886

**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

**Gold context (382 chars):** <P> The chant was first adopted by the university 's science club in 1886 . Chemistry professor E.H.S. Bailey and his colleagues were returning by train to Lawrence after a conference . During their travel , they discussed a need of a rousing yell . They came up with `` Rah , Rah , Jayhawk , Go KU '' , repeated three times , which later became `` Rock Chalk Jayhawk , KU '' . </P>

**Negative context (475 chars):** <P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>

#### Answers and independent judge

| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |
|---|---|---|---|---|---:|---|
| Closed-book | The phrase "Rock Chalk Jayhawk" originates from the University of Kansas, where it serves as the official fight song and mascot. It was first used in 1899 and is associated with the Kansas Jayhawks. | False | INCORRECT | INCORRECT | 47 | eos |
| Open-book | The phrase "Rock Chalk Jayhawk" originated from a chant adopted by the University of Kansas's science club in 1886. Chemistry professor E.H.S. Bailey and his colleagues created the chant "Rah, Rah, Jayhawk, Go KU," which was later modified to "Rock Chalk | True | CORRECT | CORRECT | 64 | max_new_tokens |
| CAD | Chemistry professor E.H.S. Bailey and his colleagues adopted the chant during a train trip back to Lawrence after a conference in 1886. They created `` Rah , Rah , Jayhawk , Go KU '' , which later became `` Rock Chalk Jayhawk , KU ''. | False | CORRECT | CORRECT | 60 | eos |
| MICD | The phrase "Rock Chalk Jayhawk" originated from a chant adopted by the University of Kansas's science club in 1886. It was created by chemistry professor E.H.S. Bailey and his colleagues during a train ride back to Lawrence after a conference. They developed the chant "Rah, Rah, | False | CORRECT | CORRECT | 64 | max_new_tokens |

#### First divergence and score decomposition

- First divergence step: `29`
- Open-book selected token: `41746` ` Chemistry`
- MICD selected token: `1084` ` It`
- Open-book z+ margin (MICD token - Open token): `-5.5`
- z0 contribution: `40.875`
- -z- contribution: `-35.25`
- Final MICD margin: `0.125`
- Absolute dominant contribution: `z0`

| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open-book: ` Chemistry` | 41746 | 2.625 | 45.75 | 3 | 43.125 | 42.75 | 45.375 | -0.375 |
| MICD: ` It` | 1084 | 43.5 | 40.25 | 38.25 | -3.25 | 2 | 45.5 | 5.25 |

The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.
