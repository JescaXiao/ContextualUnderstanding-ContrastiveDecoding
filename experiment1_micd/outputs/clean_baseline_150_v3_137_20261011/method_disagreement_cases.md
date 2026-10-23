# Clean-150 v3: Open-book / MICD disagreement cases

中文解读见 [分歧案例分析与阅读指南](method_disagreement_analysis_zh.md)：包括 23 题初步分类、关键上下文证据和可以写入报告的结论。原始回答及指标保持不变。

This report is generated only from the completed 137-example rerun. The 13 examples whose Open-book prompt exceeded 2048 input tokens were excluded before generation. No judge was run.

## Selection

- Total rerun examples: **137**
- Open-book vs MICD EM disagreements: **12**
- Open-book vs MICD contains-answer disagreements: **13**
- Unique cases shown here: **23**

EM is normalized exact match against any NQ gold alias. Contains-answer is the historical case-insensitive substring check against any alias. The full generated answer is shown; no first-line truncation is applied.

## Cases

### 1. `4353796127200895834`

**Question:** how long is a whale shark in meters

**Gold answers:** ["9.7 m", "estimated at 9.7 m"]
**Source example index:** `321`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 18 | eos |
| open_book | No | Yes | 42 | eos |
| cad | No | Yes | 59 | eos |
| micd | No | No | 29 | eos |

**Closed-book:**

> The average length of a whale shark is about 9 to 12 meters.

**Open-book:**

> The average size of an adult whale shark is 9.7 meters, with some specimens reported to be over 18 meters, and the largest verified specimen was 12.65 meters.

**CAD:**

> The average size of adult whale sharks is estimated at 9.7 m, with several specimens over 18 m in length reported, and the largest verified specimen being 12.65 m long. Stories exist of vastly larger specimens, but no scientific records support their existence.

**MICD:**

> The whale shark can grow up to 18 meters in length, with the largest verified specimen being 12.65 meters.

---

### 2. `-4427112594024146143`

**Question:** when did the eagles win the super bowl

**Gold answers:** ["2017"]
**Source example index:** `358`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 24 | eos |
| open_book | Yes | Yes | 5 | eos |
| cad | Yes | Yes | 5 | eos |
| micd | No | Yes | 9 | eos |

**Closed-book:**

> The Eagles won the Super Bowl on February 1, 2018, in Super Bowl LII.

**Open-book:**

> 2017

**CAD:**

> 2017

**MICD:**

> 2017 (LII)

---

### 3. `1547246649479543906`

**Question:** who sang the songs in the movie beyond the sea

**Gold answers:** ["Kevin Spacey"]
**Source example index:** `545`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 20 | eos |
| open_book | Yes | Yes | 4 | eos |
| cad | No | Yes | 20 | eos |
| micd | No | Yes | 15 | eos |

**Closed-book:**

> Barry Manilow and his band performed the songs in the movie *Beyond the Sea*.

**Open-book:**

> Kevin Spacey

**CAD:**

> Kevin Spacey used his own singing voice for the musical numbers in the movie Beyond the Sea.

**MICD:**

> Kevin Spacey sang the songs in the movie *Beyond the Sea*.

---

### 4. `312616814646574456`

**Question:** what are the monomer building blocks of dna and rna

**Gold answers:** ["Nucleotides"]
**Source example index:** `276`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | Yes | Yes | 5 | eos |
| open_book | Yes | Yes | 5 | eos |
| cad | Yes | Yes | 5 | eos |
| micd | No | Yes | 16 | eos |

**Closed-book:**

> Nucleotides

**Open-book:**

> nucleotides

**CAD:**

> nucleotides

**MICD:**

> Nucleotides are the monomer building blocks of DNA and RNA.

---

### 5. `-2385757550383917711`

**Question:** in the song i drive your truck who is he talking about

**Gold answers:** ["his brother", "his brother, who died in action in the United States Army"]
**Source example index:** `340`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 25 | eos |
| open_book | No | Yes | 16 | eos |
| cad | No | No | 13 | eos |
| micd | No | No | 12 | eos |

**Closed-book:**

> The song "I Drive Your Truck" by Jason Isbell is about a man who is talking about his deceased father.

**Open-book:**

> The narrator is talking about his brother who died in the United States Army.

**CAD:**

> The narrator's brother who died in the United States Army.

**MICD:**

> the narrator's brother who died in the United States Army

---

### 6. `5591012279983312305`

**Question:** when did lynyrd skynyrd's plane crash happen

**Gold answers:** ["October 20, 1977"]
**Source example index:** `200`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 11 | eos |
| open_book | Yes | No | 11 | eos |
| cad | Yes | No | 11 | eos |
| micd | Yes | Yes | 11 | eos |

**Closed-book:**

> October 27, 1977

**Open-book:**

> October 20 , 1977

**CAD:**

> October 20 , 1977

**MICD:**

> October 20, 1977

---

### 7. `4145408349385326530`

**Question:** where does the last name galvez come from

**Gold answers:** ["Spanish", "Spanish surname"]
**Source example index:** `86`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | Yes | 73 | eos |
| open_book | No | No | 10 | eos |
| cad | No | No | 2 | eos |
| micd | No | Yes | 4 | eos |

**Closed-book:**

> The last name Galvez is of Spanish origin, derived from the place name Galve or Galveza, which refers to a town in the region of Castile and León in Spain. It is also associated with the Galician region in northwestern Spain. The name may have been adopted by individuals who originated from these areas or through historical migration patterns.

**Open-book:**

> The last name Galvez comes from Spain.

**CAD:**

> Spain

**MICD:**

> Spanish origin.

---

### 8. `-2576507331893021303`

**Question:** how many casinos are in atlantic city new jersey

**Gold answers:** ["seven"]
**Source example index:** `176`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 22 | eos |
| open_book | Yes | Yes | 2 | eos |
| cad | Yes | Yes | 2 | eos |
| micd | No | Yes | 11 | eos |

**Closed-book:**

> As of 2023, there are 11 casinos in Atlantic City, New Jersey.

**Open-book:**

> Seven

**CAD:**

> Seven

**MICD:**

> Seven casinos are in Atlantic City, New Jersey.

---

### 9. `8594030243394572667`

**Question:** how many senators are there in the us senate

**Gold answers:** ["100", "100 members", "100 members, two from each of the 50 states"]
**Source example index:** `1`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | Yes | 13 | eos |
| open_book | Yes | Yes | 4 | eos |
| cad | Yes | Yes | 4 | eos |
| micd | No | Yes | 13 | eos |

**Closed-book:**

> There are 100 senators in the US Senate.

**Open-book:**

> 100

**CAD:**

> 100

**MICD:**

> There are 100 senators in the US Senate.

---

### 10. `5786357257547548864`

**Question:** who died doing the luge in the olympics

**Gold answers:** ["Nodar Kumaritashvili"]
**Source example index:** `569`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 8 | eos |
| open_book | Yes | Yes | 9 | eos |
| cad | Yes | Yes | 9 | eos |
| micd | No | Yes | 24 | eos |

**Closed-book:**

> Nodar Kumarovich Kumarov

**Open-book:**

> Nodar Kumaritashvili

**CAD:**

> Nodar Kumaritashvili

**MICD:**

> Nodar Kumaritashvili died during a training run for the 2010 Winter Olympics.

---

### 11. `7598777188623034272`

**Question:** what is the altitude of the sacred valley in peru

**Gold answers:** ["3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River", "ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River", "ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River below the citadel of Macchu Piccu"]
**Source example index:** `63`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 30 | eos |
| open_book | No | Yes | 67 | eos |
| cad | No | No | 49 | eos |
| micd | No | No | 38 | eos |

**Closed-book:**

> The altitude of the Sacred Valley in Peru ranges from approximately 2,800 to 3,400 meters above sea level.

**Open-book:**

> The Sacred Valley in Peru has elevations along the Urubamba River ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River below the citadel of Machu Picchu.

**CAD:**

> The elevation along the river ranges from 3,000 metres at Pisac to 2,050 metres below the citadel of Machu Picchu. Side mountains reach up to 5,893 metres.

**MICD:**

> Approximately 2,050 metres (6,730 ft) to 3,000 metres (9,800 ft) above sea level.

---

### 12. `1786409821247385816`

**Question:** who began the age of exploration in portugal

**Gold answers:** ["Afonso IV of Portugal", "King Dinis of Portugal"]
**Source example index:** `522`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 5 | eos |
| open_book | Yes | Yes | 7 | eos |
| cad | Yes | Yes | 7 | eos |
| micd | No | Yes | 15 | eos |

**Closed-book:**

> Prince Henry the Navigator

**Open-book:**

> Afonso IV of Portugal

**CAD:**

> Afonso IV of Portugal

**MICD:**

> King Afonso IV of Portugal began the age of exploration in Portugal.

---

### 13. `-8408640804522114136`

**Question:** when did the first episode of that 70s show air

**Gold answers:** ["August 23, 1998"]
**Source example index:** `355`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 11 | eos |
| open_book | Yes | No | 11 | eos |
| cad | Yes | No | 11 | eos |
| micd | Yes | Yes | 11 | eos |

**Closed-book:**

> September 22, 1998

**Open-book:**

> August 23 , 1998

**CAD:**

> August 23 , 1998

**MICD:**

> August 23, 1998

---

### 14. `4615413465789069186`

**Question:** the epididymis is a tube in which sperm cells mature

**Gold answers:** ["yes"]
**Source example index:** `501`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 15 | eos |
| open_book | Yes | Yes | 2 | eos |
| cad | No | No | 2 | eos |
| micd | No | No | 77 | eos |

**Closed-book:**

> The epididymis is a tube in which sperm cells mature.

**Open-book:**

> Yes

**CAD:**

> True

**MICD:**

> Sperm cells mature in the epididymis, where they undergo maturation processes necessary for motility and fertilization. The epididymis is divided into three regions: caput, corpus, and cauda. Sperm are stored in the cauda region for 2-3 months. Final maturation, called capacitation, occurs in the female reproductive tract.

---

### 15. `1321443496772706078`

**Question:** when did indoor toilets become common in america

**Gold answers:** ["After World War I"]
**Source example index:** `432`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 8 | eos |
| open_book | No | No | 15 | eos |
| cad | No | No | 15 | eos |
| micd | No | Yes | 20 | eos |

**Closed-book:**

> The mid-19th century

**Open-book:**

> The context provided does not mention when indoor toilets became common in America.

**CAD:**

> Context does not provide information about when indoor toilets became common in America.

**MICD:**

> Indoor toilets became common in America after World War I, similar to London and its suburbs.

---

### 16. `-531947143811037748`

**Question:** when was the first epistle of john written

**Gold answers:** ["AD 95–110", "probably written in Ephesus", "probably written in Ephesus in AD 95–110"]
**Source example index:** `310`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 15 | eos |
| open_book | No | No | 10 | eos |
| cad | No | No | 10 | eos |
| micd | No | Yes | 16 | eos |

**Closed-book:**

> The first epistle of John was written around AD 90.

**Open-book:**

> AD 95 -- 110

**CAD:**

> AD 95 -- 110

**MICD:**

> probably written in Ephesus in AD 95 -- 110

---

### 17. `-5007497922163706548`

**Question:** who negotiated an agreement with japan concerning the future of korea

**Gold answers:** ["Empire of Japan", "Korean Empire", "the Korean Empire"]
**Source example index:** `149`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 24 | eos |
| open_book | Yes | Yes | 4 | eos |
| cad | No | Yes | 9 | eos |
| micd | No | Yes | 13 | eos |

**Closed-book:**

> The United States, the Soviet Union, and the United Kingdom negotiated an agreement with Japan concerning the future of Korea.

**Open-book:**

> The Korean Empire

**CAD:**

> Empire of Japan and the Korean Empire

**MICD:**

> The Empire of Japan and the Korean Empire negotiated the agreement.

---

### 18. `-8153368396899020971`

**Question:** when was harry potter and the philosopher's stone made

**Gold answers:** ["14 November 2001"]
**Source example index:** `51`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 5 | eos |
| open_book | No | No | 14 | eos |
| cad | No | Yes | 37 | eos |
| micd | No | Yes | 28 | eos |

**Closed-book:**

> 2001

**Open-book:**

> September 2000 to July 2001

**CAD:**

> Filming began in September 2000 and production ended in July 2001. The film was released on 14 November 2001.

**MICD:**

> Filmed in 2000 and 2001, released on 14 November 2001.

---

### 19. `2727227527741721150`

**Question:** who played the detective in little boy blue

**Gold answers:** ["Stephen Graham"]
**Source example index:** `98`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 4 | eos |
| open_book | Yes | Yes | 3 | eos |
| cad | No | Yes | 14 | eos |
| micd | No | Yes | 12 | eos |

**Closed-book:**

> Michael Caine

**Open-book:**

> Stephen Graham

**CAD:**

> Stephen Graham played Detective Superintendent Dave Kelly in *Little Boy Blue*.

**MICD:**

> Stephen Graham played the detective in *Little Boy Blue*.

---

### 20. `1191475065742248285`

**Question:** how much of the world's diamonds does de beers own

**Gold answers:** ["33% in 2013"]
**Source example index:** `219`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 16 | eos |
| open_book | No | Yes | 41 | eos |
| cad | No | Yes | 82 | eos |
| micd | No | No | 45 | eos |

**Closed-book:**

> De Beers owns approximately 60% of the world's diamonds.

**Open-book:**

> De Beers does not own a specific percentage of the world's diamonds as stated in the context, but its market share of rough diamonds fell to 33% in 2013.

**CAD:**

> The context does not specify the current percentage of the world's diamonds that De Beers owns. It mentions De Beers' market share of rough diamonds fell to 33% in 2013, but this refers to its market share, not necessarily the global ownership of diamonds. Therefore, the exact percentage of the world's diamonds owned by De Beers is not provided in the context.

**MICD:**

> As of 2013, De Beers had a market share of 33% of rough diamonds. The context does not provide the exact percentage of the world's diamonds that De Beers owns currently.

---

### 21. `-7203299715877045438`

**Question:** where is shea butter gotten from in nigeria

**Gold answers:** ["the nut of the African shea tree"]
**Source example index:** `181`
**Open-book vs MICD EM changed:** No
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 43 | eos |
| open_book | No | Yes | 62 | eos |
| cad | No | Yes | 19 | eos |
| micd | No | No | 26 | eos |

**Closed-book:**

> Shea butter is primarily obtained from the shea nut, which comes from the shea tree (Vitellaria paradoxa) found in regions like the Sahel and savannah areas of Nigeria.

**Open-book:**

> Nigeria is not mentioned in the context as a source of shea butter. Shea butter is derived from the nut of the African shea tree (Vitellaria paradoxa), which is native to regions such as West Africa, including countries like Ghana, Mali, and Burkina Faso.

**CAD:**

> In Nigeria, shea butter is gotten from the nut of the African shea tree.

**MICD:**

> Nigeria is one of the largest producers of shea butter, primarily sourced from the western and southern regions of the country.

---

### 22. `212435016090205927`

**Question:** who played g baby in the movie hardball

**Gold answers:** ["DeWayne Warren"]
**Source example index:** `345`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** No

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 3 | eos |
| open_book | Yes | Yes | 5 | eos |
| cad | No | Yes | 15 | eos |
| micd | No | Yes | 15 | eos |

**Closed-book:**

> Jon Doe

**Open-book:**

> DeWayne Warren

**CAD:**

> DeWayne Warren played G - Baby in the movie hardball.

**MICD:**

> DeWayne Warren played G Baby in the movie *Hardball*.

---

### 23. `3408871601033195379`

**Question:** where is the cerebrum of the brain located

**Gold answers:** ["either in front or on top of the brainstem", "it lies either in front or on top of the brainstem", "lies either in front or on top of the brainstem"]
**Source example index:** `468`
**Open-book vs MICD EM changed:** Yes
**Open-book vs MICD contains-answer changed:** Yes

| Method | EM | Contains answer | Generation length | Termination |
|---|---:|---:|---:|---|
| closed_book | No | No | 21 | eos |
| open_book | No | No | 19 | eos |
| cad | Yes | Yes | 11 | eos |
| micd | Yes | Yes | 11 | eos |

**Closed-book:**

> The cerebrum is located in the upper part of the brain, above the cerebellum.

**Open-book:**

> In front or on top of the brainstem, depending on the position of the animal.

**CAD:**

> either in front or on top of the brainstem

**MICD:**

> Either in front or on top of the brainstem

---
