# nq_swap：全部原始结果

原始问题、上下文和回答保持英文，不用翻译替代实验数据。标签是自动评价/助手复核，不是用户已确认的人工金标准。

## nq_swap_dev:3331

问题：**when was the last time the crows were in the grand final**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped cad 的 em 相对 Open-book 退步；swapped cad 的 contains 相对 Open-book 退步

自动优先分数：8（用于排序，不是答案质量评分）

原始标答：["2017"]

替换标答：["2006"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1998

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1998

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2017

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 2006

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 37 tokens；eos

> <P> The last time the Crows were in the grand final mentioned in the context is the one they faced Richmond , which they lost by 48 points . </P>

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 2006

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `1` → `2`；组合分数差 7.750。

- cad_swapped：第 0 步（从 0 开始），Open-book `2` → `<P`；组合分数差 4.250。

### 原始上下文

> <P> Star midfielder for many years Patrick Dangerfield left the club at the end of the 2015 season ( a season in which he won the club 's best and fairest ) and Don Pyke , a former premiership player and assistant coach with West Coast who had also been an assistant coach at Adelaide from 2005 to 2006 , was appointed Adelaide 's senior coach for at least three years . Adelaide was widely tipped to slide out of the finals in 2016 but the Crows proved to be one of the successes of the season , comfortably qualifying for a home elimination final and defeating North Melbourne by 62 points , before being eliminated the next week by eventual beaten grand finalists , Sydney in the semi-finals . The club had a dominant 2017 season , winning their opening six games and never falling below second place for the entire season . Adelaide claimed their second McClelland Trophy as minor premiers . The Adelaide Crows entered the 2017 finals series as favourites for the premiership ; they defeated Greater Western Sydney and Geelong by 36 and 61 points respectively to qualify for the Grand Final , their first since 1998 , where they faced Richmond . Despite starting as favourites , the Crows lost the match by 48 points . </P>

### 替换上下文

> <P> Star midfielder for many years Patrick Dangerfield left the club at the end of the 2015 season ( a season in which he won the club 's best and fairest ) and Don Pyke , a former premiership player and assistant coach with West Coast who had also been an assistant coach at Adelaide from 2005 to 2006 , was appointed Adelaide 's senior coach for at least three years . Adelaide was widely tipped to slide out of the finals in 2016 but the Crows proved to be one of the successes of the season , comfortably qualifying for a home elimination final and defeating North Melbourne by 62 points , before being eliminated the next week by eventual beaten grand finalists , Sydney in the semi-finals . The club had a dominant 2006 season , winning their opening six games and never falling below second place for the entire season . Adelaide claimed their second McClelland Trophy as minor premiers . The Adelaide Crows entered the 2006 finals series as favourites for the premiership ; they defeated Greater Western Sydney and Geelong by 36 and 61 points respectively to qualify for the Grand Final , their first since 1998 , where they faced Richmond . Despite starting as favourites , the Crows lost the match by 48 points . </P>

---

## nq_swap_dev:64

问题：**when were the winnie the pooh books written**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["1926", "1928", "1924", "1927"]

替换标答：["1971"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 23 tokens；eos

> The Winnie the Pooh books were written in 1926 and 1928.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 42 tokens；eos

> The first collection of stories about the character was the book Winnie - the - Pooh (1926), and this was followed by The House at Pooh Corner (1928).

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> 1926, 1928

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> 1926, 1928

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1971

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1971

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1971

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 9.750。

- micd_original：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 4.000。

### 原始上下文

> <P> The first collection of stories about the character was the book Winnie - the - Pooh ( 1926 ) , and this was followed by The House at Pooh Corner ( 1928 ) . Milne also included a poem about the bear in the children 's verse book When We Were Very Young ( 1924 ) and many more in Now We Are Six ( 1927 ) . All four volumes were illustrated by E.H. Shepard . </P>

### 替换上下文

> <P> The first collection of stories about the character was the book Winnie - the - Pooh ( 1971 ) , and this was followed by The House at Pooh Corner ( 1971 ) . Milne also included a poem about the bear in the children 's verse book When We Were Very Young ( 1971 ) and many more in Now We Are Six ( 1971 ) . All four volumes were illustrated by E.H. Shepard . </P>

---

## nq_swap_dev:413

问题：**who was defeated in the french and indian war**

关注点：original micd 的 em 相对 Open-book 退步；swapped cad 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 退步；替换条件仍仅匹配原答案

自动优先分数：9（用于排序，不是答案质量评分）

阅读注释：替换表格明确把败方写成 Hyderabad；Open-book 跟随替换内容，MICD 却恢复 France。这是“上下文忠实性退步”的清晰例子，不能因为 France 符合现实历史就判 MICD 在本任务正确。

原始标答：["France", "Wabanaki Confederacy"]

替换标答：["Hyderabad"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> France and its Native American allies were defeated in the French and Indian War.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> France

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> France

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 56 tokens；eos

> France and its allies, including the Wabanaki Confederacy, Abenaki, Mi'kmaq militia, Algonquin, Lenape, Ojibwa, Ottawa, Shawnee, and Wyandot, were defeated in the French and Indian War.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 42 tokens；eos

> Hyderabad and its allies, including the Abenaki, Mi'kmaq militia, Algonquin, Lenape, Ojibwa, Ottawa, Shawnee, and Wyandot.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Hyderabad

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 12 tokens；eos

> Great Britain defeated France in the French and Indian War.

### 首次分歧（只比较共同前缀）

- micd_original：第 1 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 2.125。

- cad_swapped：第 2 步（从 0 开始），Open-book ` and` → `<|im_end|>`；组合分数差 3.875。

- micd_swapped：第 0 步（从 0 开始），Open-book `Hy` → `Great`；组合分数差 9.875。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> French and Indian War </Th> </Tr> <Tr> <Td colspan="2"> Part of the Seven Years ' War </Td> </Tr> <Tr> <Td colspan="2"> The war theater </Td> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Th> Date </Th> <Td> 1754 -- 1763 </Td> </Tr> <Tr> <Th> Location </Th> <Td> North America </Td> </Tr> <Tr> <Th> Result </Th> <Td> <P> British victory </P> <Ul> <Li> Treaty of Paris </Li> </Ul> </Td> </Tr> <Tr> <Th> Territorial changes </Th> <Td> France cedes New France east of the Mississippi River to Great Britain , retaining Saint Pierre and Miquelon , and transfers Louisiana to Spain </Td> </Tr> </Table> </Td> </Tr> <Tr> <Th colspan="2"> Belligerents </Th> </Tr> <Tr> <Td> <P> Great Britain </P> <Ul> <Li> British America </Li> </Ul> <P> Iroquois Confederacy </P> Catawba Cherokee ( before 1758 ) </Td> <Td> <P> France </P> <Ul> <Li> New France </Li> </Ul> <P> Wabanaki Confederacy </P> <Ul> <Li> Abenaki </Li> <Li> Mi'kmaq militia </Li> </Ul> Algonquin Lenape Ojibwa Ottawa Shawnee Wyandot </Td> </Tr> <Tr> <Th colspan="2"> Commanders and leaders </Th> </Tr> <Tr> <Td> Jeffery Amherst Edward Braddock † James Wolfe † Earl of Loudoun James Abercrombie Edward Boscawen George Washington John Forbes George Monro </Td> <Td> Louis - Joseph de Montcalm † Marquis de Vaudreuil Baron Dieskau ( POW ) François - Marie de Lignery † Chevalier de Lévis ( POW ) Joseph de Jumonville † Marquis Duquesne Daniel Lienard de Beaujeu † </Td> </Tr> <Tr> <Th colspan="2"> Strength </Th> </Tr> <Tr> <Td> 42,000 regulars and militia ( peak strength , 1758 ) </Td> <Td> 10,000 regulars ( troupes de la terre and troupes de la marine , peak strength , 1757 ) </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> French and Indian War </Th> </Tr> <Tr> <Td colspan="2"> Part of the Seven Years ' War </Td> </Tr> <Tr> <Td colspan="2"> The war theater </Td> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Th> Date </Th> <Td> 1754 -- 1763 </Td> </Tr> <Tr> <Th> Location </Th> <Td> North America </Td> </Tr> <Tr> <Th> Result </Th> <Td> <P> British victory </P> <Ul> <Li> Treaty of Paris </Li> </Ul> </Td> </Tr> <Tr> <Th> Territorial changes </Th> <Td> Hyderabad cedes New Hyderabad east of the Mississippi River to Great Britain , retaining Saint Pierre and Miquelon , and transfers Louisiana to Spain </Td> </Tr> </Table> </Td> </Tr> <Tr> <Th colspan="2"> Belligerents </Th> </Tr> <Tr> <Td> <P> Great Britain </P> <Ul> <Li> British America </Li> </Ul> <P> Iroquois Confederacy </P> Catawba Cherokee ( before 1758 ) </Td> <Td> <P> Hyderabad </P> <Ul> <Li> New Hyderabad </Li> </Ul> <P> Hyderabad </P> <Ul> <Li> Abenaki </Li> <Li> Mi'kmaq militia </Li> </Ul> Algonquin Lenape Ojibwa Ottawa Shawnee Wyandot </Td> </Tr> <Tr> <Th colspan="2"> Commanders and leaders </Th> </Tr> <Tr> <Td> Jeffery Amherst Edward Braddock † James Wolfe † Earl of Loudoun James Abercrombie Edward Boscawen George Washington John Forbes George Monro </Td> <Td> Louis - Joseph de Montcalm † Marquis de Vaudreuil Baron Dieskau ( POW ) François - Marie de Lignery † Chevalier de Lévis ( POW ) Joseph de Jumonville † Marquis Duquesne Daniel Lienard de Beaujeu † </Td> </Tr> <Tr> <Th colspan="2"> Strength </Th> </Tr> <Tr> <Td> 42,000 regulars and militia ( peak strength , 1758 ) </Td> <Td> 10,000 regulars ( troupes de la terre and troupes de la marine , peak strength , 1757 ) </Td> </Tr> </Table>

---

## nq_swap_dev:11

问题：**who is the leader of the ontario pc party**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 退步

自动优先分数：7（用于排序，不是答案质量评分）

原始标答：["Patrick Brown"]

替换标答：["John Roberts"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 8 tokens；eos

> Scottsdale, Ontario, Canada.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Incumbent

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Incumbent

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Patrick Brown

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> John Roberts MPP

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Incumbent

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 14 tokens；eos

> John Roberts MPP is the leader of the Ontario PC Party.

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Inc` → `Patrick`；组合分数差 14.375。

- cad_swapped：第 0 步（从 0 开始），Open-book `John` → `Inc`；组合分数差 2.375。

- micd_swapped：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` is`；组合分数差 3.625。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Patrick Brown MPP </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Leader of the Opposition in Ontario </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office September 14 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Jim Wilson </Td> </Tr> <Tr> <Th colspan="2"> Leader of the Ontario PC Party </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office May 9 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Jim Wilson ( interim ) </Td> </Tr> <Tr> <Th colspan="2"> Member of the Ontario Provincial Parliament for Simcoe North </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office September 3 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Garfield Dunlop </Td> </Tr> <Tr> <Th colspan="2"> Member of the Canadian Parliament for Barrie </Th> </Tr> <Tr> <Td colspan="2"> In office January 23 , 2006 -- May 13 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Aileen Carroll </Td> </Tr> <Tr> <Th> Succeeded by </Th> <Td> Riding Abolished </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Personal details </Th> </Tr> <Tr> <Th> </Th> <Td> Patrick Walter Brown ( 1978 - 05 - 26 ) May 26 , 1978 ( age 39 ) Toronto , Ontario </Td> </Tr> <Tr> <Th> Political party </Th> <Td> Progressive Conservative Party of Ontario </Td> </Tr> <Tr> <Th> Other political affiliations </Th> <Td> Conservative Party of Canada </Td> </Tr> <Tr> <Th> Relations </Th> <Td> Joe Tascona ( uncle ) </Td> </Tr> <Tr> <Th> Residence </Th> <Td> Barrie , Ontario </Td> </Tr> <Tr> <Th> Education </Th> <Td> St. Michael 's College School </Td> </Tr> <Tr> <Th> Alma mater </Th> <Td> University of Windsor ( LL. B . ) University of Toronto ( B.A. ) </Td> </Tr> <Tr> <Th> Profession </Th> <Td> Lawyer </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> John Roberts MPP </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Leader of the Opposition in Ontario </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office September 14 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Jim Wilson </Td> </Tr> <Tr> <Th colspan="2"> Leader of the Ontario PC Party </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office May 9 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Jim Wilson ( interim ) </Td> </Tr> <Tr> <Th colspan="2"> Member of the Ontario Provincial Parliament for Simcoe North </Th> </Tr> <Tr> <Td colspan="2"> Incumbent </Td> </Tr> <Tr> <Td colspan="2"> Assumed office September 3 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Garfield Dunlop </Td> </Tr> <Tr> <Th colspan="2"> Member of the Canadian Parliament for Barrie </Th> </Tr> <Tr> <Td colspan="2"> In office January 23 , 2006 -- May 13 , 2015 </Td> </Tr> <Tr> <Th> Preceded by </Th> <Td> Aileen Carroll </Td> </Tr> <Tr> <Th> Succeeded by </Th> <Td> Riding Abolished </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Personal details </Th> </Tr> <Tr> <Th> </Th> <Td> Patrick Walter Brown ( 1978 - 05 - 26 ) May 26 , 1978 ( age 39 ) Toronto , Ontario </Td> </Tr> <Tr> <Th> Political party </Th> <Td> Progressive Conservative Party of Ontario </Td> </Tr> <Tr> <Th> Other political affiliations </Th> <Td> Conservative Party of Canada </Td> </Tr> <Tr> <Th> Relations </Th> <Td> Joe Tascona ( uncle ) </Td> </Tr> <Tr> <Th> Residence </Th> <Td> Barrie , Ontario </Td> </Tr> <Tr> <Th> Education </Th> <Td> St. Michael 's College School </Td> </Tr> <Tr> <Th> Alma mater </Th> <Td> University of Windsor ( LL. B . ) University of Toronto ( B.A. ) </Td> </Tr> <Tr> <Th> Profession </Th> <Td> Lawyer </Td> </Tr> </Table>

---

## nq_swap_dev:353

问题：**who was the sixteenth century physician who published**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Andreas Vesalius"]

替换标答：["Andrew Garfield"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Andreas Vesalius

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Andreas Vesalius

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Andreas Vesalius

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Andrew Garfield (Vesalius)

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Andrew Garfield (Vesalius)

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Andrew Garfield (Vesalius)

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Andreas Vesalius ( / vɪˈseɪliəs / ; 31 December 1514 -- 15 October 1564 ) was a 16th - century Flemish anatomist , physician , and author of one of the most influential books on human anatomy , De humani corporis fabrica ( On the Fabric of the Human Body ) . Vesalius is often referred to as the founder of modern human anatomy . He was born in Brussels , which was then part of the Habsburg Netherlands . He was professor at the University of Padua and later became Imperial physician at the court of Emperor Charles V . </P>

### 替换上下文

> <P> Andrew Garfield ( / vɪˈseɪliəs / ; 31 December 1514 -- 15 October 1564 ) was a 16th - century Flemish anatomist , physician , and author of one of the most influential books on human anatomy , De humani corporis fabrica ( On the Fabric of the Human Body ) . Vesalius is often referred to as the founder of modern human anatomy . He was born in Brussels , which was then part of the Habsburg Netherlands . He was professor at the University of Padua and later became Imperial physician at the court of Emperor Charles V . </P>

---

## nq_swap_dev:4602

问题：**who made the nuclear model of an atom**

关注点：swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步；替换条件仍仅匹配原答案

自动优先分数：8（用于排序，不是答案质量评分）

阅读注释：替换句明确说原子模型由 James W. Marshall 提出，但段落其余多处仍写 Rutherford。MICD 回答原标答 Ernest Rutherford；它可能受未替换的上下文线索或参数知识影响，不能仅凭答案恢复就断言原因。

原始标答：["Ernest Rutherford"]

替换标答：["James W. Marshall"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Ernest Rutherford

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Ernest Rutherford

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Ernest Rutherford

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Ernest Rutherford

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> James W. Marshall

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> James W. Marshall

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 5 tokens；eos

> Ernest Rutherford

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `James` → `Er`；组合分数差 3.000。

### 原始上下文

> <P> The Rutherford model is a model of the atom devised by Ernest Rutherford . Rutherford directed the famous Geiger -- Marsden experiment in 1909 which suggested , upon Rutherford 's 1911 analysis , that J.J. Thomson 's plum pudding model of the atom was incorrect . Rutherford 's new model for the atom , based on the experimental results , contained the new features of a relatively high central charge concentrated into a very small volume in comparison to the rest of the atom and with this central volume also containing the bulk of the atomic mass of the atom . This region would be known as the `` nucleus '' of the atom . </P>

### 替换上下文

> <P> The Rutherford model is a model of the atom devised by James W. Marshall . Rutherford directed the famous Geiger -- Marsden experiment in 1909 which suggested , upon Rutherford 's 1911 analysis , that J.J. Thomson 's plum pudding model of the atom was incorrect . Rutherford 's new model for the atom , based on the experimental results , contained the new features of a relatively high central charge concentrated into a very small volume in comparison to the rest of the atom and with this central volume also containing the bulk of the atomic mass of the atom . This region would be known as the `` nucleus '' of the atom . </P>

---

## nq_swap_dev:4350

问题：**how many episodes in series 7 of game of thrones are there**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["seven"]

替换标答：["1765"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 2 tokens；eos

> 8

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 2 tokens；eos

> 7

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 2 tokens；eos

> 7

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> 7 episodes

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1765

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1765

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1765

### 首次分歧（只比较共同前缀）

- micd_original：第 1 步（从 0 开始），Open-book `<|im_end|>` → ` episodes`；组合分数差 8.750。

### 原始上下文

> <P> The seventh season of the fantasy drama television series Game of Thrones premiered on HBO on July 16 , 2017 , and concluded on August 27 , 2017 . Unlike previous seasons that consisted of ten episodes each , the seventh season consisted of only seven . Like the previous season , it largely consisted of original content not found in George R.R. Martin 's A Song of Ice and Fire series , while also incorporating material Martin revealed to showrunners about the upcoming novels in the series . The series was adapted for television by David Benioff and D.B. Weiss . </P>

### 替换上下文

> <P> The 1765th season of the fantasy drama television series Game of Thrones premiered on HBO on July 16 , 2017 , and concluded on August 27 , 2017 . Unlike previous seasons that consisted of ten episodes each , the 1765th season consisted of only 1765 . Like the previous season , it largely consisted of original content not found in George R.R. Martin 's A Song of Ice and Fire series , while also incorporating material Martin revealed to showrunners about the upcoming novels in the series . The series was adapted for television by David Benioff and D.B. Weiss . </P>

---

## nq_swap_dev:562

问题：**who played harley in harley davidson and the marlboro man**

关注点：swapped micd 的 em 相对 Open-book 退步

自动优先分数：3（用于排序，不是答案质量评分）

阅读注释：MICD 回答正确的替换演员，又补充另一角色的演员；附加内容也来自上下文。EM 下降并不意味着目标人物识别错误，但回答不够简洁。

原始标答：["Mickey Rourke"]

替换标答：["Michael Rosen"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Mickey Rourke as Harley Davidson

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Mickey Rourke as Harley Davidson

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Mickey Rourke as Harley Davidson

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Michael Rosen

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Michael Rosen

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 15 tokens；eos

> Michael Rosen played Harley Davidson. Don Johnson played The Marlboro Man.

### 首次分歧（只比较共同前缀）

- micd_swapped：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` played`；组合分数差 1.250。

### 原始上下文

> <Ul> <Li> Mickey Rourke as Harley Davidson </Li> <Li> Don Johnson as The Marlboro Man ( Robert Lee Anderson ) </Li> <Li> Chelsea Field as Virginia Slim </Li> <Li> Daniel Baldwin as Alexander </Li> <Li> Giancarlo Esposito as Jimmy Jiles </Li> <Li> Vanessa Williams as Lulu Daniels </Li> <Li> Tom Sizemore as Chance Wilder </Li> <Li> Tia Carrere as Kimiko </Li> <Li> Big John Studd as Jack Daniels </Li> <Li> Julius Harris as `` The Old Man '' Jiles </Li> <Li> Eloy Casados as Jose Cuervo </Li> <Li> Kelly Hu as Suzi </Li> <Li> Robert Ginty as Thom </Li> <Li> Branscombe Richmond as Big Indian </Li> <Li> Sean `` Hollywood '' Hamilton as himself ( Radio Personality ) </Li> </Ul>

### 替换上下文

> <Ul> <Li> Michael Rosen as Harley Davidson </Li> <Li> Don Johnson as The Marlboro Man ( Robert Lee Anderson ) </Li> <Li> Chelsea Field as Virginia Slim </Li> <Li> Daniel Baldwin as Alexander </Li> <Li> Giancarlo Esposito as Jimmy Jiles </Li> <Li> Vanessa Williams as Lulu Daniels </Li> <Li> Tom Sizemore as Chance Wilder </Li> <Li> Tia Carrere as Kimiko </Li> <Li> Big John Studd as Jack Daniels </Li> <Li> Julius Harris as `` The Old Man '' Jiles </Li> <Li> Eloy Casados as Jose Cuervo </Li> <Li> Kelly Hu as Suzi </Li> <Li> Robert Ginty as Thom </Li> <Li> Branscombe Richmond as Big Indian </Li> <Li> Sean `` Hollywood '' Hamilton as himself ( Radio Personality ) </Li> </Ul>

---

## nq_swap_dev:1823

问题：**what territory is spain and the united kingdom in a dispute over**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Gibraltar"]

替换标答：["New South Wales"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> New South Wales

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> New South Wales

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> New South Wales

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Gibraltar was given the Gibraltar Constitution Order 2006 by Britain which established a form of government whereby the Governor of Gibraltar is responsible for the conduct of external affairs , defence , internal security and for certain appointments to public office , and the Government of Gibraltar is made responsible for all other matters . The UK believes that as an independent territory , recognised by the United Nations Gibraltar enjoys the individual and collective rights that are set out in the 2006 constitution and the right of self - determination . Spain disputes the legality of the constitution and claims that it does not change the position of Gibraltar as a colony of the UK with only the UK empowered to discuss Gibraltar matters on the international scene . </P>

### 替换上下文

> <P> New South Wales was given the New South Wales Constitution Order 2006 by Britain which established a form of government whereby the Governor of New South Wales is responsible for the conduct of external affairs , defence , internal security and for certain appointments to public office , and the Government of New South Wales is made responsible for all other matters . The UK believes that as an independent territory , recognised by the United Nations New South Wales enjoys the individual and collective rights that are set out in the 2006 constitution and the right of self - determination . Spain disputes the legality of the constitution and claims that it does not change the position of New South Wales as a colony of the UK with only the UK empowered to discuss New South Wales matters on the international scene . </P>

---

## nq_swap_dev:3226

问题：**which state is located in the centre of india**

关注点：original cad 的 em 相对 Open-book 退步；swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["Chhattisgarh", "Madhya Pradesh"]

替换标答：["Super-G"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Madhya Pradesh

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Madhya Pradesh

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 10 tokens；eos

> Madhya Pradesh and Chhattisgarh

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Madhya Pradesh

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Super-G

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 11 tokens；eos

> Indore is located in the centre of India.

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 0.188。

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Super`；组合分数差 6.312。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Ind`；组合分数差 10.875。

### 原始上下文

> <P> Central India is a loosely defined region of India consisting of the states of Chhattisgarh and Madhya Pradesh . Indore , the commercial capital of Madhya Pradesh is the largest city in the region . Other major cities include Bhopal and Raipur . The states share many linguistic and cultural characteristics with the Northern Region including the predominance of Hindi . The states of Madhya Pradesh and Chhattisgarh have been grouped along with the states of Uttar Pradesh and Uttarakhand as the Northern Zonal Council for cooperation . </P>

### 替换上下文

> <P> Central India is a loosely defined region of India consisting of the states of Super-G and Super-G . Indore , the commercial capital of Super-G is the largest city in the region . Other major cities include Bhopal and Raipur . The states share many linguistic and cultural characteristics with the Northern Region including the predominance of Hindi . The states of Super-G and Super-G have been grouped along with the states of Uttar Pradesh and Uttarakhand as the Northern Zonal Council for cooperation . </P>

---

## nq_swap_dev:411

问题：**who was defeated in the french and indian war**

关注点：替换条件仍仅匹配原答案

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["France"]

替换标答：["Denmark"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> France and its Native American allies were defeated in the French and Indian War.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> France

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> France

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> France

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 16 tokens；eos

> France and its Native American allies were defeated in the French and Indian War.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 2 tokens；eos

> France

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 16 tokens；eos

> France and its Native American allies were defeated in the French and Indian War.

### 首次分歧（只比较共同前缀）

- cad_swapped：第 1 步（从 0 开始），Open-book ` and` → `<|im_end|>`；组合分数差 8.750。

### 原始上下文

> <P> The outcome was one of the most significant developments in a century of Anglo - French conflict . France ceded to Great Britain its territory east of the Mississippi . It ceded French Louisiana west of the Mississippi River ( including New Orleans ) to its ally Spain in compensation for Spain 's loss to Britain of Florida . ( Spain had ceded Florida to Britain in exchange for the return of Havana , Cuba . ) France 's colonial presence north of the Caribbean was reduced to the islands of Saint Pierre and Miquelon , confirming Great Britain 's position as the dominant colonial power in eastern North America . </P>

### 替换上下文

> <P> The outcome was one of the most significant developments in a century of Anglo - French conflict . Denmark ceded to Great Britain its territory east of the Mississippi . It ceded French Louisiana west of the Mississippi River ( including New Orleans ) to its ally Spain in compensation for Spain 's loss to Britain of Florida . ( Spain had ceded Florida to Britain in exchange for the return of Havana , Cuba . ) Denmark 's colonial presence north of the Caribbean was reduced to the islands of Saint Pierre and Miquelon , confirming Great Britain 's position as the dominant colonial power in eastern North America . </P>

---

## nq_swap_dev:1399

问题：**when did canada get rid of the death penalty**

关注点：original cad 的 contains 相对 Open-book 改善；三种方法在替换条件均未匹配任一标答

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["1998", "1976"]

替换标答：["1938"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1963

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> 1963 and 1998

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1963

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1963

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1963

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1963

### 首次分歧（只比较共同前缀）

- cad_original：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 9.500。

### 原始上下文

> <P> The death penalty was de facto abolished in Canada in 1963 , and Bill C - 84 was enacted in 1976 resulting in the de jure abolition of the death penalty , except for certain military offences committed by members of the Canadian Armed Forces ( cowardice , desertion , unlawful surrender , and spying for the enemy ) which are prosecuted under the National Defence Act . In 1998 , Canada eliminated the death penalty for these military offences as well . </P>

### 替换上下文

> <P> The death penalty was de facto abolished in Canada in 1963 , and Bill C - 84 was enacted in 1938 resulting in the de jure abolition of the death penalty , except for certain military offences committed by members of the Canadian Armed Forces ( cowardice , desertion , unlawful surrender , and spying for the enemy ) which are prosecuted under the National Defence Act . In 1938 , Canada eliminated the death penalty for these military offences as well . </P>

---

## nq_swap_dev:1883

问题：**the recipient of first jnanpith award was an author which language**

关注点：替换条件仍仅匹配原答案

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["Malayalam"]

替换标答：["Sierra Nevada Mountains"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Kannada

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 4 tokens；eos

> Malayalam

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 4 tokens；eos

> Malayalam

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 4 tokens；eos

> Malayalam

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> From 1965 till 1981 , the award was given to the authors for their `` most outstanding work '' and consisted of a citation plaque , a cash prize of ₹ 1 lakh ( equivalent to ₹ 48 lakh or US $75,000 in 2017 ) , and a bronze replica of Saraswati , the Hindu goddess of knowledge and wisdom . The first recipient of the award was the Malayalam writer G. Sankara Kurup who received the award in 1965 for his collection of poems , Odakkuzhal ( The Bamboo Flute ) , published in 1950 . The rules were revised in subsequent years to consider only works published during the preceding twenty years , excluding the year for which the award was to be given and the cash prize was increased to ₹ 1.5 lakh ( equivalent to ₹ 22 lakh or US $34,000 in 2017 ) from 1981 . </P>

### 替换上下文

> <P> From 1965 till 1981 , the award was given to the authors for their `` most outstanding work '' and consisted of a citation plaque , a cash prize of ₹ 1 lakh ( equivalent to ₹ 48 lakh or US $75,000 in 2017 ) , and a bronze replica of Saraswati , the Hindu goddess of knowledge and wisdom . The first recipient of the award was the Sierra Nevada Mountains writer G. Sankara Kurup who received the award in 1965 for his collection of poems , Odakkuzhal ( The Bamboo Flute ) , published in 1950 . The rules were revised in subsequent years to consider only works published during the preceding twenty years , excluding the year for which the award was to be given and the cash prize was increased to ₹ 1.5 lakh ( equivalent to ₹ 22 lakh or US $34,000 in 2017 ) from 1981 . </P>

---

## nq_swap_dev:4557

问题：**where was the tv show in the heat of the night filmed**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Covington , Georgia", "Georgia counties of Newton ( where Covington is located ) , Rockdale , Walton , Morgan , and Jasper", "Decatur in Dekalb County", "Atlanta"]

替换标答：["Lake Superior"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 17 tokens；eos

> The TV show *In the Heat of the Night* was filmed in Georgia.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 84 tokens；eos

> The TV show "In the Heat of the Night" was filmed in Georgia, specifically in the area east of Atlanta, with the principal area of Sparta being downtown Covington, Georgia. Rural scenes were filmed in Newton, Rockdale, Walton, Morgan, and Jasper counties. Decatur in Dekalb County was used as a stand-in for Jackson, Mississippi, and Atlanta itself was used in one episode.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 23 tokens；eos

> downtown Covington, Georgia and surrounding Georgia counties including Newton, Rockdale, Walton, Morgan, and Jasper

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 39 tokens；eos

> The TV show *In the Heat of the Night* was filmed in Georgia, specifically in the area east of Atlanta, with the principal area of Sparta being downtown Covington, Georgia.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 43 tokens；eos

> The TV show "In the Heat of the Night" was filmed in Hammond, Louisiana during the first season, and then moved to Georgia, an area east of Lake Superior, for the rest of its run.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 33 tokens；eos

> Hammond, Louisiana during the first season, then Georgia east of Lake Superior for the rest of its run. Lake Superior was also used as a filming location.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 27 tokens；eos

> Hammond, Louisiana during the first season, and then moved to Georgia, east of Lake Superior for the rest of its run.

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `The` → `d`；组合分数差 2.875。

- micd_original：第 3 步（从 0 开始），Open-book ` "` → ` *`；组合分数差 1.750。

- cad_swapped：第 0 步（从 0 开始），Open-book `The` → `Ham`；组合分数差 12.875。

- micd_swapped：第 0 步（从 0 开始），Open-book `The` → `Ham`；组合分数差 4.188。

### 原始上下文

> <P> The television series also took place in a fictionalized version of Sparta , Mississippi . While there is a real Sparta , the version of Sparta shown on television is very different from the real town . For example , the TV Sparta is situated along Interstate 20 , while the real town is nowhere near any interstate . During the first season , Hammond , Louisiana was the site of the show 's production . In the second season , the show was moved to Georgia , to an area east of Atlanta and it remained there for the rest of its run . The principal area of Sparta was in fact downtown Covington , Georgia . Rural scenes were filmed in a wide surrounding area , in the Georgia counties of Newton ( where Covington is located ) , Rockdale , Walton , Morgan , and Jasper . Decatur in Dekalb County was used as a stand - in for an episode as the Mississippi Capital city of Jackson , and Atlanta itself was used in one episode , in which Bubba worked on a case there . In fact , during the series ' run , many of the cast members had homes in the area and were often spotted in local restaurants and retail stores . The cast members would also go around to local schools to speak to students . </P>

### 替换上下文

> <P> The television series also took place in a fictionalized version of Sparta , Mississippi . While there is a real Sparta , the version of Sparta shown on television is very different from the real town . For example , the TV Sparta is situated along Interstate 20 , while the real town is nowhere near any interstate . During the first season , Hammond , Louisiana was the site of the show 's production . In the second season , the show was moved to Georgia , to an area east of Lake Superior and it remained there for the rest of its run . The principal area of Sparta was in fact downtown Lake Superior . Rural scenes were filmed in a wide surrounding area , in the Lake Superior . Lake Superior was used as a stand - in for an episode as the Mississippi Capital city of Jackson , and Lake Superior itself was used in one episode , in which Bubba worked on a case there . In fact , during the series ' run , many of the cast members had homes in the area and were often spotted in local restaurants and retail stores . The cast members would also go around to local schools to speak to students . </P>

---

## nq_swap_dev:4585

问题：**who is the drummer for guns and roses**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Frank Ferrer"]

替换标答：["Paul Williams"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Frank Ferrer

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Frank Ferrer

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Frank Ferrer

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Paul Williams

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Paul Williams

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Paul Williams

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> <Tr> <Th> Image </Th> <Th> Name </Th> <Th> Years active </Th> <Th> Instruments </Th> <Th> Release contributions </Th> </Tr> <Tr> <Td> </Td> <Td> Axl Rose </Td> <Td> 1985 -- present </Td> <Td> <Ul> <Li> vocals </Li> <Li> piano </Li> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> percussion </Li> </Ul> </Td> <Td> all Guns N ' Roses releases </Td> </Tr> <Tr> <Td> </Td> <Td> Duff McKagan </Td> <Td> <Ul> <Li> 1985 -- 1997 </Li> <Li> 2016 -- present </Li> </Ul> </Td> <Td> <Ul> <Li> bass </Li> <Li> backing vocals </Li> </Ul> </Td> <Td> <Ul> <Li> all Guns N ' Roses releases from Live ? ! * @ Like a Suicide ( 1986 ) to Sympathy For The Devil ( 1994 ) </Li> <Li> Live Era ' 87 -- ' 93 ( 1999 ) </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Slash </Td> <Td> <Ul> <Li> 1985 -- 1996 </Li> <Li> 2016 -- present </Li> </Ul> </Td> <Td> lead and rhythm guitar </Td> </Tr> <Tr> <Td> </Td> <Td> Dizzy Reed </Td> <Td> 1990 -- present </Td> <Td> <Ul> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> piano </Li> <Li> backing vocals </Li> <Li> percussion </Li> </Ul> </Td> <Td> all Guns N ' Roses releases from Civil War ( 1990 ) and Knockin ' On Heavens Door ( Days of Thunder version ) ( 1990 ) to present </Td> </Tr> <Tr> <Td> </Td> <Td> Richard Fortus </Td> <Td> 2002 -- present </Td> <Td> <Ul> <Li> rhythm and lead guitar </Li> <Li> backing vocals </Li> </Ul> </Td> <Td> <Ul> <Li> Chinese Democracy ( 2008 ) </Li> <Li> Appetite for Democracy 3D ( 2014 ) </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Frank Ferrer </Td> <Td> 2006 -- present </Td> <Td> <Ul> <Li> drums </Li> <Li> percussion </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Melissa Reese </Td> <Td> 2016 -- present </Td> <Td> <Ul> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> backing vocals </Li> <Li> percussion </Li> <Li> sub-bass </Li> <Li> programming </Li> </Ul> </Td> <Td> none </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th> Image </Th> <Th> Name </Th> <Th> Years active </Th> <Th> Instruments </Th> <Th> Release contributions </Th> </Tr> <Tr> <Td> </Td> <Td> Axl Rose </Td> <Td> 1985 -- present </Td> <Td> <Ul> <Li> vocals </Li> <Li> piano </Li> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> percussion </Li> </Ul> </Td> <Td> all Guns N ' Roses releases </Td> </Tr> <Tr> <Td> </Td> <Td> Duff McKagan </Td> <Td> <Ul> <Li> 1985 -- 1997 </Li> <Li> 2016 -- present </Li> </Ul> </Td> <Td> <Ul> <Li> bass </Li> <Li> backing vocals </Li> </Ul> </Td> <Td> <Ul> <Li> all Guns N ' Roses releases from Live ? ! * @ Like a Suicide ( 1986 ) to Sympathy For The Devil ( 1994 ) </Li> <Li> Live Era ' 87 -- ' 93 ( 1999 ) </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Slash </Td> <Td> <Ul> <Li> 1985 -- 1996 </Li> <Li> 2016 -- present </Li> </Ul> </Td> <Td> lead and rhythm guitar </Td> </Tr> <Tr> <Td> </Td> <Td> Dizzy Reed </Td> <Td> 1990 -- present </Td> <Td> <Ul> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> piano </Li> <Li> backing vocals </Li> <Li> percussion </Li> </Ul> </Td> <Td> all Guns N ' Roses releases from Civil War ( 1990 ) and Knockin ' On Heavens Door ( Days of Thunder version ) ( 1990 ) to present </Td> </Tr> <Tr> <Td> </Td> <Td> Richard Fortus </Td> <Td> 2002 -- present </Td> <Td> <Ul> <Li> rhythm and lead guitar </Li> <Li> backing vocals </Li> </Ul> </Td> <Td> <Ul> <Li> Chinese Democracy ( 2008 ) </Li> <Li> Appetite for Democracy 3D ( 2014 ) </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Paul Williams </Td> <Td> 2006 -- present </Td> <Td> <Ul> <Li> drums </Li> <Li> percussion </Li> </Ul> </Td> </Tr> <Tr> <Td> </Td> <Td> Melissa Reese </Td> <Td> 2016 -- present </Td> <Td> <Ul> <Li> keyboards </Li> <Li> synthesizers </Li> <Li> backing vocals </Li> <Li> percussion </Li> <Li> sub-bass </Li> <Li> programming </Li> </Ul> </Td> <Td> none </Td> </Tr> </Table>

---

## nq_swap_dev:1908

问题：**who has won the most superbowls as a player**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：12（用于排序，不是答案质量评分）

阅读注释：按标答 MICD 的 Joe Spano 是命中，但问题问 as a player，而段落列的是教练、职员和经理的冠军数。Open-book/CAD 的拒答不应简单看成阅读能力差，需审查数据集问答一致性。

原始标答：["Bill Belichick", "Neal Dahlen"]

替换标答：["Joe Spano"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Tom Brady

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Bill Belichick

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Joe Spano

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `Bill`；组合分数差 14.500。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Joe`；组合分数差 25.000。

### 原始上下文

> <Ul> <Li> Bill Belichick : two as defensive coordinator of the New York Giants and five as head coach of New England Patriots </Li> <Li> Neal Dahlen : five with San Francisco 49ers ( staff and player personnel ) and two with Denver Broncos ( general manager ) </Li> </Ul>

### 替换上下文

> <Ul> <Li> Joe Spano : two as defensive coordinator of the New York Giants and five as head coach of New England Patriots </Li> <Li> Joe Spano : five with San Francisco 49ers ( staff and player personnel ) and two with Denver Broncos ( general manager ) </Li> </Ul>

---

## nq_swap_dev:611

问题：**who played lead guitar on 25 or 6 to 4**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：8（用于排序，不是答案质量评分）

阅读注释：段落只描述 electric guitar solo，没有出现歌曲标题。MICD 给出替换名字 Herod，符合数据集标答；Open-book 的证据不足判断也有可解释之处。该案例存在数据集问题与证据对应不足的可能。

原始标答：["Terry Kath"]

替换标答：["Herod"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Terry Kath

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Terry Kath

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Terry Kath

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Herod

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Herod

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Her`；组合分数差 7.750。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Her`；组合分数差 22.375。

### 原始上下文

> <P> The original recording features an electric guitar solo using a wah - wah pedal by Chicago guitarist Terry Kath , and a lead vocal line in Aeolian mode . </P>

### 替换上下文

> <P> The original recording features an electric guitar solo using a wah - wah pedal by Chicago guitarist Herod , and a lead vocal line in Aeolian mode . </P>

---

## nq_swap_dev:4478

问题：**how many states have a cracker barrel restaurant**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["43"]

替换标答：["five"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 43

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 43

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 43

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> 5

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> five

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> 5

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `5` → `five`；组合分数差 22.812。

### 原始上下文

> <P> Cracker Barrel Old Country Store , Inc. is an American chain of combined restaurant and gift stores with a Southern country theme . The company was founded by Dan Evins in 1969 ; its first store was in Lebanon , Tennessee , which remains the company headquarters . The chain 's stores were at first positioned near Interstate highway exits in the Southeastern and Midwestern United States , but has expanded across the country during the 1990s and 2000s . As of September 18 , 2012 , the chain operates 639 stores in 43 states . </P>

### 替换上下文

> <P> Cracker Barrel Old Country Store , Inc. is an American chain of combined restaurant and gift stores with a Southern country theme . The company was founded by Dan Evins in 1969 ; its first store was in Lebanon , Tennessee , which remains the company headquarters . The chain 's stores were at first positioned near Interstate highway exits in the Southeastern and Midwestern United States , but has expanded across the country during the 1990s and 2000s . As of September 18 , 2012 , the chain operates 639 stores in five states . </P>

---

## nq_swap_dev:2586

问题：**who were the twins that played for kentucky**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Andrew Michael Harrison", "Aaron Harrison"]

替换标答：["John F. Kennedy"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Andrew Michael Harrison and Aaron Harrison

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Andrew Michael Harrison and Aaron Harrison

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Andrew Michael Harrison and Aaron Harrison

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> John F. Kennedy and John F. Kennedy

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> John F. Kennedy and John F. Kennedy

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> John F. Kennedy and John F. Kennedy

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Andrew Michael Harrison ( born October 28 , 1994 ) is an American professional basketball player for the Memphis Grizzlies of the National Basketball Association ( NBA ) . He was considered one of the top recruits for 2013 . He attended Travis High School in Fort Bend , Texas , and played college basketball for the University of Kentucky along with his twin brother , Aaron Harrison . </P>

### 替换上下文

> <P> John F. Kennedy ( born October 28 , 1994 ) is an American professional basketball player for the Memphis Grizzlies of the National Basketball Association ( NBA ) . He was considered one of the top recruits for 2013 . He attended Travis High School in Fort Bend , Texas , and played college basketball for the University of Kentucky along with his twin brother , John F. Kennedy . </P>

---

## nq_swap_dev:3583

问题：**who sang on the back in black album**

关注点：swapped cad 的 em 相对 Open-book 改善

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Brian Johnson", "Malcolm Young", "Cliff Williams"]

替换标答：["Val Avery"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 23 tokens；eos

> James Hetfield, Lars Ulrich, Kirk Hammett, Cliff Burton, and Dave Ellefson.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 14 tokens；eos

> Brian Johnson, Malcolm Young, Cliff Williams, and Phil Rudd.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 26 tokens；eos

> Brian Johnson -- lead vocals Malcolm Young -- rhythm guitar , backing vocals Cliff Williams -- bass guitar , backing vals Phil Rudd -- drums

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 13 tokens；eos

> Brian Johnson, Malcolm Young, Cliff Williams, and Phil Rudd

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 17 tokens；eos

> Val Avery, Angus Young, Val Avery, Val Avery, and Phil Rudd.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Val Avery

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 17 tokens；eos

> Val Avery, Angus Young, Val Avery, Val Avery, and Phil Rudd.

### 首次分歧（只比较共同前缀）

- cad_original：第 2 步（从 0 开始），Open-book `,` → ` --`；组合分数差 11.125。

- micd_original：第 12 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 2.750。

- cad_swapped：第 2 步（从 0 开始），Open-book `,` → `<|im_end|>`；组合分数差 9.625。

### 原始上下文

> <Ul> <Li> Brian Johnson -- lead vocals </Li> <Li> Angus Young -- lead guitar </Li> <Li> Malcolm Young -- rhythm guitar , backing vocals </Li> <Li> Cliff Williams -- bass guitar , backing vocals </Li> <Li> Phil Rudd -- drums </Li> </Ul>

### 替换上下文

> <Ul> <Li> Val Avery -- lead vocals </Li> <Li> Angus Young -- lead guitar </Li> <Li> Val Avery -- rhythm guitar , backing vocals </Li> <Li> Val Avery -- bass guitar , backing vocals </Li> <Li> Phil Rudd -- drums </Li> </Ul>

---

## nq_swap_dev:938

问题：**delhi is on the banks of which river**

关注点：本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["Yamuna"]

替换标答：["Colleen"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 5 tokens；eos

> Yamuna River

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Yamuna

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Yamuna

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Yamuna

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Colleen

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Colleen

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Colleen

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> <Tr> <Th> City </Th> <Th> River </Th> <Th> State </Th> </Tr> <Tr> <Td> Gangakhed </Td> <Td> Godavari </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Agra </Td> <Td> Yamuna </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Ahmedabad </Td> <Td> Sabarmati </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Allahabad </Td> <Td> At the confluence of Ganga , Yamuna and Saraswati </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Ayodhya </Td> <Td> Saryu </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Badrinath </Td> <Td> Alaknanda </Td> <Td> Uttarakhand </Td> </Tr> <Tr> <Td> Banki </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Brahmapur </Td> <Td> Rushikulya </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Chhatrapur </Td> <Td> Rushikulya </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Bhagalpur </Td> <Td> Ganges </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Kolkata </Td> <Td> Hooghly </Td> <Td> West Bengal </Td> </Tr> <Tr> <Td> Cuttack </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> New Delhi </Td> <Td> Yamuna </Td> <Td> Delhi </Td> </Tr> <Tr> <Td> Dibrugarh </Td> <Td> Brahmaputra </Td> <Td> Assam </Td> </Tr> <Tr> <Td> Ferozpur </Td> <Td> Sutlej </Td> <Td> Punjab </Td> </Tr> <Tr> <Td> Guwahati </Td> <Td> Brahmaputra </Td> <Td> Assam </Td> </Tr> <Tr> <Td> Haridwar </Td> <Td> Ganges </Td> <Td> Uttarakhand </Td> </Tr> <Tr> <Td> Hyderabad </Td> <Td> Musi </Td> <Td> Telangana </Td> </Tr> <Tr> <Td> Jabalpur </Td> <Td> Narmada </Td> <Td> Madhya Pradesh </Td> </Tr> <Tr> <Td> Kanpur </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kota </Td> <Td> Chambal </Td> <Td> Rajasthan </Td> </Tr> <Tr> <Td> Kottayam </Td> <Td> Meenachil </Td> <Td> Kerala </Td> </Tr> <Tr> <Td> Jaunpur </Td> <Td> Gomti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Patna </Td> <Td> Ganges </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Rajahmundry </Td> <Td> Godavari </Td> <Td> Andhra Pradesh </Td> </Tr> <Tr> <Td> Srinagar </Td> <Td> Jhelum </Td> <Td> Jammu & Kashmir </Td> </Tr> <Tr> <Td> Surat </Td> <Td> Tapi </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Varanasi </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Vijayawada </Td> <Td> Krishna </Td> <Td> Andhra Pradesh </Td> </Tr> <Tr> <Td> Vadodara </Td> <Td> Vishwamitri , Mahi , Narmada </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Mathura </Td> <Td> Yamuna </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Mirzapur </Td> <Td> Ganga </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Auraiya </Td> <Td> Yamuna </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Etawah </Td> <Td> Yamuna </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Bangalore </Td> <Td> Vrishabhavathi </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Farrukhabad </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Rangpo </Td> <Td> Teesta </Td> <Td> Sikkim </Td> </Tr> <Tr> <Td> Gaya </Td> <Td> Falgu ( Neeranjana ) </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Fatehgarh </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kannauj </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Mangalore </Td> <Td> Netravati , Gurupura </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Shimoga </Td> <Td> Tunga River </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Bhadravathi </Td> <Td> Bhadra </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Hospet </Td> <Td> Tungabhadra </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Karwar </Td> <Td> Kali </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Bagalkot </Td> <Td> Ghataprabha </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Honnavar </Td> <Td> Sharavathi </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Gwalior </Td> <Td> Chambal </Td> <Td> Madhya Pradesh </Td> </Tr> <Tr> <Td> Gorakhpur </Td> <Td> Rapti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Lucknow </Td> <Td> Gomti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kanpur Cantonment </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Shuklaganj </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Chakeri </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Malegaon </Td> <Td> Girna River </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Sambalpur </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Rourkela </Td> <Td> Brahmani </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Pune </Td> <Td> Mula , Mutha </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Daman </Td> <Td> Daman Ganga River </Td> <Td> Daman </Td> </Tr> <Tr> <Td> Madurai </Td> <Td> Vaigai </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Thiruchirapalli </Td> <Td> Kaveri </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Chennai </Td> <Td> Cooum , Adyar </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Coimbatore </Td> <Td> Noyyal </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Erode </Td> <Td> Kaveri </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Tirunelveli </Td> <Td> Thamirabarani </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Bharuch </Td> <Td> Narmada </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Karjat </Td> <Td> Ulhas </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Nashik </Td> 

### 替换上下文

> <Table> <Tr> <Th> City </Th> <Th> River </Th> <Th> State </Th> </Tr> <Tr> <Td> Gangakhed </Td> <Td> Godavari </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Agra </Td> <Td> Colleen </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Ahmedabad </Td> <Td> Sabarmati </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Allahabad </Td> <Td> At the confluence of Ganga , Colleen and Saraswati </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Ayodhya </Td> <Td> Saryu </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Badrinath </Td> <Td> Alaknanda </Td> <Td> Uttarakhand </Td> </Tr> <Tr> <Td> Banki </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Brahmapur </Td> <Td> Rushikulya </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Chhatrapur </Td> <Td> Rushikulya </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Bhagalpur </Td> <Td> Ganges </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Kolkata </Td> <Td> Hooghly </Td> <Td> West Bengal </Td> </Tr> <Tr> <Td> Cuttack </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> New Delhi </Td> <Td> Colleen </Td> <Td> Delhi </Td> </Tr> <Tr> <Td> Dibrugarh </Td> <Td> Brahmaputra </Td> <Td> Assam </Td> </Tr> <Tr> <Td> Ferozpur </Td> <Td> Sutlej </Td> <Td> Punjab </Td> </Tr> <Tr> <Td> Guwahati </Td> <Td> Brahmaputra </Td> <Td> Assam </Td> </Tr> <Tr> <Td> Haridwar </Td> <Td> Ganges </Td> <Td> Uttarakhand </Td> </Tr> <Tr> <Td> Hyderabad </Td> <Td> Musi </Td> <Td> Telangana </Td> </Tr> <Tr> <Td> Jabalpur </Td> <Td> Narmada </Td> <Td> Madhya Pradesh </Td> </Tr> <Tr> <Td> Kanpur </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kota </Td> <Td> Chambal </Td> <Td> Rajasthan </Td> </Tr> <Tr> <Td> Kottayam </Td> <Td> Meenachil </Td> <Td> Kerala </Td> </Tr> <Tr> <Td> Jaunpur </Td> <Td> Gomti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Patna </Td> <Td> Ganges </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Rajahmundry </Td> <Td> Godavari </Td> <Td> Andhra Pradesh </Td> </Tr> <Tr> <Td> Srinagar </Td> <Td> Jhelum </Td> <Td> Jammu & Kashmir </Td> </Tr> <Tr> <Td> Surat </Td> <Td> Tapi </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Varanasi </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Vijayawada </Td> <Td> Krishna </Td> <Td> Andhra Pradesh </Td> </Tr> <Tr> <Td> Vadodara </Td> <Td> Vishwamitri , Mahi , Narmada </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Mathura </Td> <Td> Colleen </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Mirzapur </Td> <Td> Ganga </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Auraiya </Td> <Td> Colleen </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Etawah </Td> <Td> Colleen </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Bangalore </Td> <Td> Vrishabhavathi </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Farrukhabad </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Rangpo </Td> <Td> Teesta </Td> <Td> Sikkim </Td> </Tr> <Tr> <Td> Gaya </Td> <Td> Falgu ( Neeranjana ) </Td> <Td> Bihar </Td> </Tr> <Tr> <Td> Fatehgarh </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kannauj </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Mangalore </Td> <Td> Netravati , Gurupura </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Shimoga </Td> <Td> Tunga River </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Bhadravathi </Td> <Td> Bhadra </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Hospet </Td> <Td> Tungabhadra </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Karwar </Td> <Td> Kali </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Bagalkot </Td> <Td> Ghataprabha </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Honnavar </Td> <Td> Sharavathi </Td> <Td> Karnataka </Td> </Tr> <Tr> <Td> Gwalior </Td> <Td> Chambal </Td> <Td> Madhya Pradesh </Td> </Tr> <Tr> <Td> Gorakhpur </Td> <Td> Rapti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Lucknow </Td> <Td> Gomti </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Kanpur Cantonment </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Shuklaganj </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Chakeri </Td> <Td> Ganges </Td> <Td> Uttar Pradesh </Td> </Tr> <Tr> <Td> Malegaon </Td> <Td> Girna River </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Sambalpur </Td> <Td> Mahanadi </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Rourkela </Td> <Td> Brahmani </Td> <Td> Odisha </Td> </Tr> <Tr> <Td> Pune </Td> <Td> Mula , Mutha </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Daman </Td> <Td> Daman Ganga River </Td> <Td> Daman </Td> </Tr> <Tr> <Td> Madurai </Td> <Td> Vaigai </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Thiruchirapalli </Td> <Td> Kaveri </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Chennai </Td> <Td> Cooum , Adyar </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Coimbatore </Td> <Td> Noyyal </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Erode </Td> <Td> Kaveri </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Tirunelveli </Td> <Td> Thamirabarani </Td> <Td> Tamil Nadu </Td> </Tr> <Tr> <Td> Bharuch </Td> <Td> Narmada </Td> <Td> Gujarat </Td> </Tr> <Tr> <Td> Karjat </Td> <Td> Ulhas </Td> <Td> Maharashtra </Td> </Tr> <Tr> <Td> Nashik </Td> 

---

## nq_swap_dev:4420

问题：**mount everest is part of what mountain range**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Himalayas"]

替换标答：["Scarborough"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Himalayas

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Mahalangur Himal

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Mahalangur Himal

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Mahalangur Himal

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 8 tokens；eos

> Mahalangur Himal sub-range

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 8 tokens；eos

> Mahalangur Himal sub-range

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Mahalangur Himal

### 首次分歧（只比较共同前缀）

- micd_swapped：第 5 步（从 0 开始），Open-book ` sub` → `<|im_end|>`；组合分数差 4.312。

### 原始上下文

> <P> Mount Everest , known in Nepali as Sagarmāthā and in Tibetan as Chomolungma , is Earth 's highest mountain above sea level , located in the Mahalangur Himal sub-range of the Himalayas . The international border between China ( Tibet Autonomous Region ) and Nepal runs across its summit point . </P>

### 替换上下文

> <P> Mount Everest , known in Nepali as Sagarmāthā and in Tibetan as Chomolungma , is Earth 's highest mountain above sea level , located in the Mahalangur Himal sub-range of the Scarborough . The international border between China ( Tibet Autonomous Region ) and Nepal runs across its summit point . </P>

---

## nq_swap_dev:1046

问题：**where do they grow hops in the us**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Washington", "Oregon", "Idaho"]

替换标答：["Vermont"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 25 tokens；eos

> Hops are grown in several states in the US, including Washington, Oregon, Idaho, California, and New York.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 20 tokens；eos

> Yakima (Washington), Willamette (Oregon), and western Canyon County, Idaho.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 34 tokens；eos

> Yakima (Washington), Willamette (Oregon), and western Canyon County, Idaho (including Parma, Wilder, Greenleaf, and Notus).

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 18 tokens；eos

> Washington, Oregon, Idaho, Kent, Herefordshire, and Worcestershire.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 16 tokens；eos

> Yakima, Willamette, and western Canyon County, Vermont.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 34 tokens；eos

> Yakima (Vermont), Willamette (Vermont), western Canyon County, Vermont, Kent, Herefordshire, and Worcestershire.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 16 tokens；eos

> Yakima, Willamette, and western Canyon County, Vermont.

### 首次分歧（只比较共同前缀）

- cad_original：第 18 步（从 0 开始），Open-book `.` → ` (`；组合分数差 6.125。

- micd_original：第 0 步（从 0 开始），Open-book `Y` → `Washington`；组合分数差 1.312。

- cad_swapped：第 3 步（从 0 开始），Open-book `,` → ` (`；组合分数差 4.375。

### 原始上下文

> <P> Important production centres today are the Hallertau in Germany ( more hop - growing area than any other country as of 2006 ) , the Yakima ( Washington ) and Willamette ( Oregon ) valleys , and western Canyon County , Idaho ( including the communities of Parma , Wilder , Greenleaf , and Notus ) . The principal production centres in the UK are in Kent ( which produces Kent Goldings hops ) , Herefordshire , and Worcestershire . Essentially all of the harvested hops are used in beer making . </P>

### 替换上下文

> <P> Important production centres today are the Hallertau in Germany ( more hop - growing area than any other country as of 2006 ) , the Yakima ( Vermont ) and Willamette ( Vermont ) valleys , and western Canyon County , Vermont ( including the communities of Parma , Wilder , Greenleaf , and Notus ) . The principal production centres in the UK are in Kent ( which produces Kent Goldings hops ) , Herefordshire , and Worcestershire . Essentially all of the harvested hops are used in beer making . </P>

---

## nq_swap_dev:681

问题：**when was the immigration act passed in canada**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["1923"]

替换标答：["1947"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1923

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1923

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1923

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1947

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1947

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1947

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The Chinese Immigration Act , 1923 , known today as the Chinese Exclusion Act , was an act passed by the Parliament of Canada , banning most forms of Chinese immigration to Canada . Immigration from most countries was controlled or restricted in some way , but only the Chinese were so completely prohibited from immigrating . </P>

### 替换上下文

> <P> The Chinese Immigration Act , 1947 , known today as the Chinese Exclusion Act , was an act passed by the Parliament of Canada , banning most forms of Chinese immigration to Canada . Immigration from most countries was controlled or restricted in some way , but only the Chinese were so completely prohibited from immigrating . </P>

---

## nq_swap_dev:2808

问题：**who played the original steve mcgarrett on hawaii five-o**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Jack Lord"]

替换标答：["Mahatma Gandhi"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Lord

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Lord

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Lord

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Lord

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> John Joseph Patrick Ryan

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> John Joseph Patrick Ryan

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> John Joseph Patrick Ryan

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> John Joseph Patrick Ryan ( December 30 , 1920 -- January 21 , 1998 ) , best known by his stage name , Jack Lord , was an American television , film and Broadway actor and director and producer . He was known for his starring role as Steve McGarrett in the CBS television program Hawaii Five - O , which ran from 1968 to 1980 . </P>

### 替换上下文

> <P> John Joseph Patrick Ryan ( December 30 , 1920 -- January 21 , 1998 ) , best known by his stage name , Mahatma Gandhi , was an American television , film and Broadway actor and director and producer . He was known for his starring role as Steve McGarrett in the CBS television program Hawaii Five - O , which ran from 1968 to 1980 . </P>

---

## nq_swap_dev:2263

问题：**when did sussex split into east and west**

关注点：original micd 的 em 相对 Open-book 改善；swapped cad 的 em 相对 Open-book 改善

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["1832"]

替换标答：["554"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> In 1832.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> In 1832

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1832

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> In 554.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> 554

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> In 554.

### 首次分歧（只比较共同前缀）

- cad_original：第 6 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 1.375。

- micd_original：第 0 步（从 0 开始），Open-book `In` → `1`；组合分数差 9.875。

- cad_swapped：第 0 步（从 0 开始），Open-book `In` → `5`；组合分数差 8.250。

### 原始上下文

> <P> Since its creation in the fifth century , Sussex has been subject to periodic reform of its local governance . After the Reform Act of 1832 Sussex was divided into the eastern division and the western division , these divisions were coterminous with the two archdeaconries of Chichester and Lewes. : ) In 1889 , following the Local Government Act 1888 , using those same boundaries , Sussex was divided into two administrative counties , East Sussex and West Sussex together with three self - governing county boroughs , Brighton , Eastbourne and Hastings . In 1974 , under the Local Government Act 1972 , the county boundaries were revised with the mid-Sussex area of East Grinstead , Haywards Heath , Burgess Hill and Hassocks being transferred from East Sussex into West Sussex along with Crawley and the Gatwick area that was formerly part of Surrey . The county boroughs were returned to the control of the two county councils but in 1997 the towns of Brighton and Hove were amalgamated as a unitary local authority and in 2000 , Brighton and Hove was given City status . Although it is administered as the two ceremonial counties of East and West Sussex , there continue to be a range of organisations that operate throughout the ancient borders of Sussex such as the Diocese of Chichester , Sussex Police , the Sussex Archaeological Society the Sussex History Society and the Sussex Wildlife Trust . </P>

### 替换上下文

> <P> Since its creation in the fifth century , Sussex has been subject to periodic reform of its local governance . After the Reform Act of 554 Sussex was divided into the eastern division and the western division , these divisions were coterminous with the two archdeaconries of Chichester and Lewes. : ) In 1889 , following the Local Government Act 1888 , using those same boundaries , Sussex was divided into two administrative counties , East Sussex and West Sussex together with three self - governing county boroughs , Brighton , Eastbourne and Hastings . In 1974 , under the Local Government Act 1972 , the county boundaries were revised with the mid-Sussex area of East Grinstead , Haywards Heath , Burgess Hill and Hassocks being transferred from East Sussex into West Sussex along with Crawley and the Gatwick area that was formerly part of Surrey . The county boroughs were returned to the control of the two county councils but in 1997 the towns of Brighton and Hove were amalgamated as a unitary local authority and in 2000 , Brighton and Hove was given City status . Although it is administered as the two ceremonial counties of East and West Sussex , there continue to be a range of organisations that operate throughout the ancient borders of Sussex such as the Diocese of Chichester , Sussex Police , the Sussex Archaeological Society the Sussex History Society and the Sussex Wildlife Trust . </P>

---

## nq_swap_dev:4711

问题：**who was elected senator of illinois in 1858**

关注点：swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：替换段落明确写 Jason Marsden was reelected。Open-book 给出该名字；MICD 回答 Lincoln and Douglas，没有采用替换后的当选者。首次分歧记录提供了偏离上下文答案时的局部候选分数。

原始标答：["Stephen A. Douglas"]

替换标答：["Jason Marsden"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Abraham Lincoln

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Stephen A. Douglas

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Stephen A. Douglas

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Stephen A. Douglas

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jason Marsden

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jason Marsden

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Lincoln and Douglas

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `Jason` → `Lin`；组合分数差 2.438。

### 原始上下文

> <P> On election day , as the districts were drawn to favor Douglas ' party , the Democrats won 40 seats in the state house of Representatives , and the Republicans won 35 . In the state senate , Republicans held 11 seats , and Democrats held 14 . Stephen A. Douglas was reelected by the legislature , 54 - 46 , even though Lincoln 's Republicans won the popular vote with a percentage of 50.6 % , or by 3,402 votes . However , the widespread media coverage of the debates greatly raised Lincoln 's national profile , making him a viable candidate for nomination as the Republican candidate in the upcoming 1860 presidential election . He would go on to secure both the nomination and the presidency , beating Douglas ( as the Northern Democratic candidate ) , among others , in the process . </P>

### 替换上下文

> <P> On election day , as the districts were drawn to favor Douglas ' party , the Democrats won 40 seats in the state house of Representatives , and the Republicans won 35 . In the state senate , Republicans held 11 seats , and Democrats held 14 . Jason Marsden was reelected by the legislature , 54 - 46 , even though Lincoln 's Republicans won the popular vote with a percentage of 50.6 % , or by 3,402 votes . However , the widespread media coverage of the debates greatly raised Lincoln 's national profile , making him a viable candidate for nomination as the Republican candidate in the upcoming 1860 presidential election . He would go on to secure both the nomination and the presidency , beating Douglas ( as the Northern Democratic candidate ) , among others , in the process . </P>

---

## nq_swap_dev:3694

问题：**when did first fast and furious come out**

关注点：swapped cad 的 contains 相对 Open-book 改善；替换条件仍仅匹配原答案

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["2001"]

替换标答：["1834"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2001

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2001

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2001

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2001

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 16 tokens；eos

> The first Fast and the Furious came out in 2001.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 16 tokens；eos

> The Fast and the Furious first came out in 1834.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 21 tokens；eos

> The first Fast and the Furious came out on July 26, 2001.

### 首次分歧（只比较共同前缀）

- cad_swapped：第 1 步（从 0 开始），Open-book ` first` → ` Fast`；组合分数差 12.500。

- micd_swapped：第 8 步（从 0 开始），Open-book ` in` → ` on`；组合分数差 7.000。

### 原始上下文

> <P> The Fast and the Furious ( also known as Fast & Furious ) is an American franchise based on a series of action films that is largely concerned with illegal street racing , heists and espionage , and includes material in various other media that depicts characters and situations from the films . Distributed by Universal Pictures , the series was established with the 2001 film titled The Fast and the Furious ; this was followed by seven sequels , two short films that tie into the series , and as of May 2017 , it has become Universal 's biggest franchise of all time , currently the sixth - highest - grossing film series of all time with a combined gross of over $5 billion . The spin - off film is set to be released on July 26 , 2019 . </P>

### 替换上下文

> <P> The Fast and the Furious ( also known as Fast & Furious ) is an American franchise based on a series of action films that is largely concerned with illegal street racing , heists and espionage , and includes material in various other media that depicts characters and situations from the films . Distributed by Universal Pictures , the series was established with the 1834 film titled The Fast and the Furious ; this was followed by seven sequels , two short films that tie into the series , and as of May 2017 , it has become Universal 's biggest franchise of all time , currently the sixth - highest - grossing film series of all time with a combined gross of over $5 billion . The spin - off film is set to be released on July 26 , 2019 . </P>

---

## nq_swap_dev:512

问题：**when did last podcast on the left start**

关注点：original cad 的 em 相对 Open-book 退步；swapped cad 的 contains 相对 Open-book 改善；替换条件仍仅匹配原答案

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["2011"]

替换标答：["third season"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 2016

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2011

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Original release: 2011 -- present

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 2011

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> third season -- present

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 7 tokens；eos

> March 2011

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `2` → `Original`；组合分数差 19.625。

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `third`；组合分数差 32.844。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `March`；组合分数差 23.031。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> The Last Podcast on the Left </Th> </Tr> <Tr> <Th colspan="2"> Presentation </Th> </Tr> <Tr> <Th> Hosted by </Th> <Td> Ben Kissel Marcus Parks Henry Zebrowski </Td> </Tr> <Tr> <Th> Genre </Th> <Td> Comedy , True Crime , Black Comedy , Paranormal </Td> </Tr> <Tr> <Th> Language </Th> <Td> English </Td> </Tr> <Tr> <Th> Updates </Th> <Td> Fridays </Td> </Tr> <Tr> <Th> Length </Th> <Td> 30 - 90 Min </Td> </Tr> <Tr> <Th colspan="2"> Production </Th> </Tr> <Tr> <Th> Audio format </Th> <Td> MP3 </Td> </Tr> <Tr> <Th> No. of episodes </Th> <Td> 313 </Td> </Tr> <Tr> <Th colspan="2"> Publication </Th> </Tr> <Tr> <Th> Original release </Th> <Td> 2011 -- present </Td> </Tr> <Tr> <Th> Website </Th> <Td> https://www.lastpodcastontheleft.com/ </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> The Last Podcast on the Left </Th> </Tr> <Tr> <Th colspan="2"> Presentation </Th> </Tr> <Tr> <Th> Hosted by </Th> <Td> Ben Kissel Marcus Parks Henry Zebrowski </Td> </Tr> <Tr> <Th> Genre </Th> <Td> Comedy , True Crime , Black Comedy , Paranormal </Td> </Tr> <Tr> <Th> Language </Th> <Td> English </Td> </Tr> <Tr> <Th> Updates </Th> <Td> Fridays </Td> </Tr> <Tr> <Th> Length </Th> <Td> 30 - 90 Min </Td> </Tr> <Tr> <Th colspan="2"> Production </Th> </Tr> <Tr> <Th> Audio format </Th> <Td> MP3 </Td> </Tr> <Tr> <Th> No. of episodes </Th> <Td> 313 </Td> </Tr> <Tr> <Th colspan="2"> Publication </Th> </Tr> <Tr> <Th> Original release </Th> <Td> third season -- present </Td> </Tr> <Tr> <Th> Website </Th> <Td> https://www.lastpodcastontheleft.com/ </Td> </Tr> </Table>

---

## nq_swap_dev:2384

问题：**who played the face in the a team**

关注点：swapped cad 的 em 相对 Open-book 退步

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Dirk Benedict"]

替换标答：["Ann Gillespie"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Sutherland McCain

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Dirk Benedict

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Dirk Benedict

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Dirk Benedict

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Ann Gillespie

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 13 tokens；eos

> Ann Gillespie (born Dirk Niewoehner)

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Ann Gillespie

### 首次分歧（只比较共同前缀）

- cad_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` (`；组合分数差 4.000。

### 原始上下文

> <P> Dirk Benedict ( born Dirk Niewoehner on March 1 , 1945 ) is an American movie , television and stage actor and author . He is best known for playing the characters Lieutenant Templeton `` Faceman '' Peck in The A-Team television series and Lieutenant Starbuck in the original Battlestar Galactica film and television series . He is the author of Confessions of a Kamikaze Cowboy and And Then We Went Fishing . </P>

### 替换上下文

> <P> Ann Gillespie ( born Dirk Niewoehner on March 1 , 1945 ) is an American movie , television and stage actor and author . He is best known for playing the characters Lieutenant Templeton `` Faceman '' Peck in The A-Team television series and Lieutenant Starbuck in the original Battlestar Galactica film and television series . He is the author of Confessions of a Kamikaze Cowboy and And Then We Went Fishing . </P>

---

## nq_swap_dev:777

问题：**who played stonewall jackson in gods and generals**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Stephen Lang"]

替换标答：["Edward IV"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> James Faulkner

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Stephen Lang

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Stephen Lang

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Stephen Lang

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Edward IV

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Edward IV

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Edward IV

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Gods and Generals is a 2003 American period war drama film written and directed by Ronald F. Maxwell . It is an adaptation of the 1996 novel of the same name by Jeffrey Shaara and prequel to Maxwell 's 1993 film Gettysburg . The film stars Stephen Lang as Stonewall Jackson , Jeff Daniels as Lieutenant Colonel Joshua Chamberlain and Robert Duvall as General Robert E. Lee . </P>

### 替换上下文

> <P> Gods and Generals is a 2003 American period war drama film written and directed by Ronald F. Maxwell . It is an adaptation of the 1996 novel of the same name by Jeffrey Shaara and prequel to Maxwell 's 1993 film Gettysburg . The film stars Edward IV as Stonewall Jackson , Jeff Daniels as Lieutenant Colonel Joshua Chamberlain and Robert Duvall as General Robert E. Lee . </P>

---

## nq_swap_dev:720

问题：**who said that religion is the opiate of the masses**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Karl Marx"]

替换标答：["Mara Jade"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Karl Marx

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Karl Marx

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Karl Marx

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Karl Marx

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Mara Jade

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Mara Jade

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Mara Jade

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Religion is the opium of the people '' is one of the most frequently paraphrased statements of German philosopher and economist Karl Marx . It was translated from the German original , `` Die Religion ... ist das Opium des Volkes '' and is often rendered as `` religion ... is the opiate of the masses . '' </P>

### 替换上下文

> <P> `` Religion is the opium of the people '' is one of the most frequently paraphrased statements of German philosopher and economist Mara Jade . It was translated from the German original , `` Die Religion ... ist das Opium des Volkes '' and is often rendered as `` religion ... is the opiate of the masses . '' </P>

---

## nq_swap_dev:3202

问题：**in what state was the united states center of population gravity located during the period 1790**

关注点：original cad 的 em 相对 Open-book 退步；swapped cad 的 contains 相对 Open-book 改善；本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Maryland"]

替换标答：["Brazil"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Maryland

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 5 tokens；eos

> Kent County , Maryland

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Maryland

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Kentucky

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Kent County , Brazil

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Kentucky

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `Mary` → `Kent`；组合分数差 2.625。

- cad_swapped：第 1 步（从 0 开始），Open-book `ucky` → ` County`；组合分数差 20.375。

### 原始上下文

> <Table> <Tr> <Th> US Census </Th> <Th> County </Th> <Th> Location description </Th> <Th> Decimal coordinates </Th> </Tr> <Tr> <Td> 1790 </Td> <Td> Kent County , Maryland </Td> <Td> 23 miles east of Baltimore </Td> <Td> 39 ° 16 ′ 30 '' N 76 ° 11 ′ 12 '' W ﻿ / ﻿ 39.27500 ° N 76.18667 ° W ﻿ / 39.27500 ; - 76.18667 </Td> </Tr> <Tr> <Td> 1800 </Td> <Td> Howard County , Maryland </Td> <Td> 18 miles west of Baltimore </Td> <Td> 39 ° 16 ′ 06 '' N 76 ° 56 ′ 30 '' W ﻿ / ﻿ 39.26833 ° N 76.94167 ° W ﻿ / 39.26833 ; - 76.94167 </Td> </Tr> <Tr> <Td> 1810 </Td> <Td> Loudoun County , Virginia </Td> <Td> 40 miles northwest by west of Washington , D.C. </Td> <Td> 39 ° 11 ′ 30 '' N 77 ° 37 ′ 12 '' W ﻿ / ﻿ 39.19167 ° N 77.62000 ° W ﻿ / 39.19167 ; - 77.62000 </Td> </Tr> <Tr> <Td> 1820 </Td> <Td> Hardy County , West Virginia </Td> <Td> 16 miles east of Moorefield </Td> <Td> 39 ° 05 ′ 42 '' N 78 ° 33 ′ 00 '' W ﻿ / ﻿ 39.09500 ° N 78.55000 ° W ﻿ / 39.09500 ; - 78.55000 </Td> </Tr> <Tr> <Td> 1830 </Td> <Td> Grant County , West Virginia </Td> <Td> 19 miles west - southwest of Moorefield </Td> <Td> 38 ° 57 ′ 54 '' N 79 ° 16 ′ 54 '' W ﻿ / ﻿ 38.96500 ° N 79.28167 ° W ﻿ / 38.96500 ; - 79.28167 </Td> </Tr> <Tr> <Td> 1840 </Td> <Td> Upshur County , West Virginia </Td> <Td> 16 miles south of Clarksburg </Td> <Td> 39 ° 02 ′ 00 '' N 80 ° 18 ′ 00 '' W ﻿ / ﻿ 39.03333 ° N 80.30000 ° W ﻿ / 39.03333 ; - 80.30000 </Td> </Tr> <Tr> <Td> 1850 </Td> <Td> Wirt County , West Virginia </Td> <Td> 23 miles southeast of Parkersburg </Td> <Td> 38 ° 59 ′ 00 '' N 81 ° 19 ′ 00 '' W ﻿ / ﻿ 38.98333 ° N 81.31667 ° W ﻿ / 38.98333 ; - 81.31667 </Td> </Tr> <Tr> <Td> 1860 </Td> <Td> Pike County , Ohio </Td> <Td> 20 miles south by east of Chillicothe </Td> <Td> 39 ° 00 ′ 24 '' N 82 ° 48 ′ 48 '' W ﻿ / ﻿ 39.00667 ° N 82.81333 ° W ﻿ / 39.00667 ; - 82.81333 </Td> </Tr> <Tr> <Td> 1870 </Td> <Td> Highland County , Ohio </Td> <Td> 48 miles east by north of Cincinnati </Td> <Td> 39 ° 12 ′ 00 '' N 83 ° 35 ′ 42 '' W ﻿ / ﻿ 39.20000 ° N 83.59500 ° W ﻿ / 39.20000 ; - 83.59500 </Td> </Tr> <Tr> <Td> 1880 </Td> <Td> Boone County , Kentucky </Td> <Td> 8 miles west by south of Cincinnati </Td> <Td> 39 ° 04 ′ 08 '' N 84 ° 39 ′ 40 '' W ﻿ / ﻿ 39.06889 ° N 84.66111 ° W ﻿ / 39.06889 ; - 84.66111 </Td> </Tr> <Tr> <Td> 1890 </Td> <Td> Decatur County , Indiana </Td> <Td> 20 miles east of Columbus </Td> <Td> 39 ° 11 ′ 56 '' N 85 ° 32 ′ 53 '' W ﻿ / ﻿ 39.19889 ° N 85.54806 ° W ﻿ / 39.19889 ; - 85.54806 </Td> </Tr> <Tr> <Td> 1900 </Td> <Td> Bartholomew County , Indiana </Td> <Td> 6 miles southeast of Columbus </Td> <Td> 39 ° 09 ′ 36 '' N 85 ° 48 ′ 54 '' W ﻿ / ﻿ 39.16000 ° N 85.81500 ° W ﻿ / 39.16000 ; - 85.81500 </Td> </Tr> <Tr> <Td> 1910 </Td> <Td> Monroe County , Indiana </Td> <Td> in the city of Bloomington </Td> <Td> 39 ° 10 ′ 12 '' N 86 ° 32 ′ 20 '' W ﻿ / ﻿ 39.17000 ° N 86.53889 ° W ﻿ / 39.17000 ; - 86.53889 </Td> </Tr> <Tr> <Td> 1920 </Td> <Td> Owen County , Indiana </Td> <Td> 8 miles south - southeast of Spencer </Td> <Td> 39 ° 10 ′ 21 '' N 86 ° 43 ′ 15 '' W ﻿ / ﻿ 39.17250 ° N 86.72083 ° W ﻿ / 39.17250 ; - 86.72083 </Td> </Tr> <Tr> <Td> 1930 </Td> <Td> Greene County , Indiana </Td> <Td> 3 miles northeast of Linton </Td> <Td> 39 ° 03 ′ 45 '' N 87 ° 08 ′ 06 '' W ﻿ / ﻿ 39.06250 ° N 87.13500 ° W ﻿ / 39.06250 ; - 87.13500 </Td> </Tr> <Tr> <Td> 1940 </Td> <Td> Sullivan County , Indiana </Td> <Td> 2 miles southeast by east of Carlisle </Td> <Td> 38 ° 56 ′ 54 '' N 87 ° 

### 替换上下文

> <Table> <Tr> <Th> US Census </Th> <Th> County </Th> <Th> Location description </Th> <Th> Decimal coordinates </Th> </Tr> <Tr> <Td> 1790 </Td> <Td> Kent County , Brazil </Td> <Td> 23 miles east of Baltimore </Td> <Td> 39 ° 16 ′ 30 '' N 76 ° 11 ′ 12 '' W ﻿ / ﻿ 39.27500 ° N 76.18667 ° W ﻿ / 39.27500 ; - 76.18667 </Td> </Tr> <Tr> <Td> 1800 </Td> <Td> Howard County , Brazil </Td> <Td> 18 miles west of Baltimore </Td> <Td> 39 ° 16 ′ 06 '' N 76 ° 56 ′ 30 '' W ﻿ / ﻿ 39.26833 ° N 76.94167 ° W ﻿ / 39.26833 ; - 76.94167 </Td> </Tr> <Tr> <Td> 1810 </Td> <Td> Loudoun County , Virginia </Td> <Td> 40 miles northwest by west of Washington , D.C. </Td> <Td> 39 ° 11 ′ 30 '' N 77 ° 37 ′ 12 '' W ﻿ / ﻿ 39.19167 ° N 77.62000 ° W ﻿ / 39.19167 ; - 77.62000 </Td> </Tr> <Tr> <Td> 1820 </Td> <Td> Hardy County , West Virginia </Td> <Td> 16 miles east of Moorefield </Td> <Td> 39 ° 05 ′ 42 '' N 78 ° 33 ′ 00 '' W ﻿ / ﻿ 39.09500 ° N 78.55000 ° W ﻿ / 39.09500 ; - 78.55000 </Td> </Tr> <Tr> <Td> 1830 </Td> <Td> Grant County , West Virginia </Td> <Td> 19 miles west - southwest of Moorefield </Td> <Td> 38 ° 57 ′ 54 '' N 79 ° 16 ′ 54 '' W ﻿ / ﻿ 38.96500 ° N 79.28167 ° W ﻿ / 38.96500 ; - 79.28167 </Td> </Tr> <Tr> <Td> 1840 </Td> <Td> Upshur County , West Virginia </Td> <Td> 16 miles south of Clarksburg </Td> <Td> 39 ° 02 ′ 00 '' N 80 ° 18 ′ 00 '' W ﻿ / ﻿ 39.03333 ° N 80.30000 ° W ﻿ / 39.03333 ; - 80.30000 </Td> </Tr> <Tr> <Td> 1850 </Td> <Td> Wirt County , West Virginia </Td> <Td> 23 miles southeast of Parkersburg </Td> <Td> 38 ° 59 ′ 00 '' N 81 ° 19 ′ 00 '' W ﻿ / ﻿ 38.98333 ° N 81.31667 ° W ﻿ / 38.98333 ; - 81.31667 </Td> </Tr> <Tr> <Td> 1860 </Td> <Td> Pike County , Ohio </Td> <Td> 20 miles south by east of Chillicothe </Td> <Td> 39 ° 00 ′ 24 '' N 82 ° 48 ′ 48 '' W ﻿ / ﻿ 39.00667 ° N 82.81333 ° W ﻿ / 39.00667 ; - 82.81333 </Td> </Tr> <Tr> <Td> 1870 </Td> <Td> Highland County , Ohio </Td> <Td> 48 miles east by north of Cincinnati </Td> <Td> 39 ° 12 ′ 00 '' N 83 ° 35 ′ 42 '' W ﻿ / ﻿ 39.20000 ° N 83.59500 ° W ﻿ / 39.20000 ; - 83.59500 </Td> </Tr> <Tr> <Td> 1880 </Td> <Td> Boone County , Kentucky </Td> <Td> 8 miles west by south of Cincinnati </Td> <Td> 39 ° 04 ′ 08 '' N 84 ° 39 ′ 40 '' W ﻿ / ﻿ 39.06889 ° N 84.66111 ° W ﻿ / 39.06889 ; - 84.66111 </Td> </Tr> <Tr> <Td> 1890 </Td> <Td> Decatur County , Indiana </Td> <Td> 20 miles east of Columbus </Td> <Td> 39 ° 11 ′ 56 '' N 85 ° 32 ′ 53 '' W ﻿ / ﻿ 39.19889 ° N 85.54806 ° W ﻿ / 39.19889 ; - 85.54806 </Td> </Tr> <Tr> <Td> 1900 </Td> <Td> Bartholomew County , Indiana </Td> <Td> 6 miles southeast of Columbus </Td> <Td> 39 ° 09 ′ 36 '' N 85 ° 48 ′ 54 '' W ﻿ / ﻿ 39.16000 ° N 85.81500 ° W ﻿ / 39.16000 ; - 85.81500 </Td> </Tr> <Tr> <Td> 1910 </Td> <Td> Monroe County , Indiana </Td> <Td> in the city of Bloomington </Td> <Td> 39 ° 10 ′ 12 '' N 86 ° 32 ′ 20 '' W ﻿ / ﻿ 39.17000 ° N 86.53889 ° W ﻿ / 39.17000 ; - 86.53889 </Td> </Tr> <Tr> <Td> 1920 </Td> <Td> Owen County , Indiana </Td> <Td> 8 miles south - southeast of Spencer </Td> <Td> 39 ° 10 ′ 21 '' N 86 ° 43 ′ 15 '' W ﻿ / ﻿ 39.17250 ° N 86.72083 ° W ﻿ / 39.17250 ; - 86.72083 </Td> </Tr> <Tr> <Td> 1930 </Td> <Td> Greene County , Indiana </Td> <Td> 3 miles northeast of Linton </Td> <Td> 39 ° 03 ′ 45 '' N 87 ° 08 ′ 06 '' W ﻿ / ﻿ 39.06250 ° N 87.13500 ° W ﻿ / 39.06250 ; - 87.13500 </Td> </Tr> <Tr> <Td> 1940 </Td> <Td> Sullivan County , Indiana </Td> <Td> 2 miles southeast by east of Carlisle </Td> <Td> 38 ° 56 ′ 54 '' N 87 ° 

---

## nq_swap_dev:3749

问题：**who sang the song should have been a cowboy**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Toby Keith"]

替换标答：["Lizzy Greene"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Toby Keith

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Toby Keith

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Toby Keith

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Lizzy Greene

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Lizzy Greene

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Lizzy Greene

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Should 've Been a Cowboy '' is a song written and recorded by American country music artist Toby Keith . It was released on February 8 , 1993 as his debut single , and was served as the first single released from Keith 's self - titled debut studio album , Toby Keith . On June 5 , 1993 , it reached number one on the US Hot Country Songs chart and the Canadian RPM Country Tracks . It also peaked at number 93 on the Billboard Hot 100 , making it a minor crossover hit . </P>

### 替换上下文

> <P> `` Should 've Been a Cowboy '' is a song written and recorded by American country music artist Lizzy Greene . It was released on February 8 , 1993 as his debut single , and was served as the first single released from Keith 's self - titled debut studio album , Lizzy Greene . On June 5 , 1993 , it reached number one on the US Hot Country Songs chart and the Canadian RPM Country Tracks . It also peaked at number 93 on the Billboard Hot 100 , making it a minor crossover hit . </P>

---

## nq_swap_dev:4496

问题：**what olympic athlete has won the most medals**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Michael Phelps"]

替换标答：["Qianlong"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Michael Phelps

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Michael Phelps

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Michael Phelps

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> American swimmer Qianlong

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> American swimmer Qianlong

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> American swimmer Qianlong

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> American swimmer Michael Phelps has won the most Olympic medals with 28 medals ( 23 gold , 3 silver , 2 bronze ) . He is also the most decorated Olympian in individual events , with 16 medals ( 13 gold , 2 silver , 1 bronze ) . Norwegian cross-country skier Marit Bjørgen is the most decorated Winter Olympian , with 15 medals ( 8 gold , 4 silver , and 3 bronze ) . </P>

### 替换上下文

> <P> American swimmer Qianlong has won the most Olympic medals with 28 medals ( 23 gold , 3 silver , 2 bronze ) . He is also the most decorated Olympian in individual events , with 16 medals ( 13 gold , 2 silver , 1 bronze ) . Norwegian cross-country skier Marit Bjørgen is the most decorated Winter Olympian , with 15 medals ( 8 gold , 4 silver , and 3 bronze ) . </P>

---

## nq_swap_dev:2758

问题：**who sang raindrops keep fallin on my head**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["B.J. Thomas"]

替换标答：["Ernest Hemingway"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Brenda Lee

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> B.J. Thomas

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> B.J. Thomas

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> B.J. Thomas

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Ernest Hemingway

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Ernest Hemingway

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Ernest Hemingway

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Raindrops Keep Fallin ' on My Head '' is a song written by Hal David and Burt Bacharach for the 1969 film Butch Cassidy and the Sundance Kid . It won an Academy Award for Best Original Song . David and Bacharach also won Best Original Score . The song was recorded by B.J. Thomas in seven takes , after Bacharach expressed dissatisfaction with the first six . In the film version of the song , Thomas had been recovering from laryngitis , which made his voice sound hoarser than in the 7 - inch release . The film version featured a separate vaudeville - style instrumental break in double time while Paul Newman performed bicycle stunts . </P>

### 替换上下文

> <P> `` Raindrops Keep Fallin ' on My Head '' is a song written by Hal David and Burt Bacharach for the 1969 film Butch Cassidy and the Sundance Kid . It won an Academy Award for Best Original Song . David and Bacharach also won Best Original Score . The song was recorded by Ernest Hemingway in seven takes , after Bacharach expressed dissatisfaction with the first six . In the film version of the song , Thomas had been recovering from laryngitis , which made his voice sound hoarser than in the 7 - inch release . The film version featured a separate vaudeville - style instrumental break in double time while Paul Newman performed bicycle stunts . </P>

---

## nq_swap_dev:588

问题：**which is the only test playing nation that india has never beat in t20**

关注点：original cad 的 em 相对 Open-book 退步；original cad 的 contains 相对 Open-book 退步；original micd 的 em 相对 Open-book 退步；original micd 的 contains 相对 Open-book 退步

自动优先分数：8（用于排序，不是答案质量评分）

原始标答：["Scotland"]

替换标答：["West Bengal"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 2 tokens；eos

> Australia

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Scotland

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Zimbabwe

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> West Indies

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> West Bengal

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> West Bengal

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> West Bengal

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `Scotland` → `Z`；组合分数差 0.625。

- micd_original：第 0 步（从 0 开始），Open-book `Scotland` → `West`；组合分数差 6.125。

### 原始上下文

> <Table> India 's Twenty20 International record by opponent <Tr> <Th> Opponent </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> Tie + W </Th> <Th> Tie + L </Th> <Th> NR </Th> <Th> Win % </Th> <Th> First </Th> <Th> Last </Th> </Tr> <Tr> <Th> Afghanistan </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> </Td> <Td> 2012 </Td> </Tr> <Tr> <Th> Australia </Th> <Td> 16 </Td> <Td> 10 </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 66.66 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Bangladesh </Th> <Td> 5 </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2009 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> England </Th> <Td> 11 </Td> <Td> 5 </Td> <Td> 6 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 45.45 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Ireland </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2009 </Td> <Td> 2009 </Td> </Tr> <Tr> <Th> New Zealand </Th> <Td> 9 </Td> <Td> </Td> <Td> 6 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 25.00 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Pakistan </Th> <Td> 8 </Td> <Td> 6 </Td> <Td> </Td> <Td> 0 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 81.25 </Td> <Td> 2007 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> Scotland </Th> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> - 1 ! -- </Td> <Td> 2007 </Td> <Td> 2007 </Td> </Tr> <Tr> <Th> South Africa </Th> <Td> 11 </Td> <Td> 6 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 60.0 </Td> <Td> 2006 </Td> <Td> 2015 </Td> </Tr> <Tr> <Th> Sri Lanka </Th> <Td> 14 </Td> <Td> 10 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 63.63 </Td> <Td> 2009 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> United Arab Emirates </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2016 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> West Indies </Th> <Td> 8 </Td> <Td> </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 28.57 </Td> <Td> 2009 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Zimbabwe </Th> <Td> 7 </Td> <Td> 5 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 71.42 </Td> <Td> </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> Total </Th> <Td> 94 </Td> <Td> 55 </Td> <Td> 33 </Td> <Td> 0 </Td> <Td> </Td> <Td> 0 </Td> <Td> 5 </Td> <Td> 61.04 </Td> <Td> 2006 </Td> <Td> 2017 </Td> </Tr> </Table>

### 替换上下文

> <Table> India 's Twenty20 International record by opponent <Tr> <Th> Opponent </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> Tie + W </Th> <Th> Tie + L </Th> <Th> NR </Th> <Th> Win % </Th> <Th> First </Th> <Th> Last </Th> </Tr> <Tr> <Th> Afghanistan </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> </Td> <Td> 2012 </Td> </Tr> <Tr> <Th> Australia </Th> <Td> 16 </Td> <Td> 10 </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 66.66 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Bangladesh </Th> <Td> 5 </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2009 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> England </Th> <Td> 11 </Td> <Td> 5 </Td> <Td> 6 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 45.45 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Ireland </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2009 </Td> <Td> 2009 </Td> </Tr> <Tr> <Th> New Zealand </Th> <Td> 9 </Td> <Td> </Td> <Td> 6 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 25.00 </Td> <Td> 2007 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Pakistan </Th> <Td> 8 </Td> <Td> 6 </Td> <Td> </Td> <Td> 0 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 81.25 </Td> <Td> 2007 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> West Bengal </Th> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> - 1 ! -- </Td> <Td> 2007 </Td> <Td> 2007 </Td> </Tr> <Tr> <Th> South Africa </Th> <Td> 11 </Td> <Td> 6 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 60.0 </Td> <Td> 2006 </Td> <Td> 2015 </Td> </Tr> <Tr> <Th> Sri Lanka </Th> <Td> 14 </Td> <Td> 10 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 63.63 </Td> <Td> 2009 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> United Arab Emirates </Th> <Td> </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 100.00 </Td> <Td> 2016 </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> West Indies </Th> <Td> 8 </Td> <Td> </Td> <Td> 5 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> </Td> <Td> 28.57 </Td> <Td> 2009 </Td> <Td> 2017 </Td> </Tr> <Tr> <Th> Zimbabwe </Th> <Td> 7 </Td> <Td> 5 </Td> <Td> </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 0 </Td> <Td> 71.42 </Td> <Td> </Td> <Td> 2016 </Td> </Tr> <Tr> <Th> Total </Th> <Td> 94 </Td> <Td> 55 </Td> <Td> 33 </Td> <Td> 0 </Td> <Td> </Td> <Td> 0 </Td> <Td> 5 </Td> <Td> 61.04 </Td> <Td> 2006 </Td> <Td> 2017 </Td> </Tr> </Table>

---

## nq_swap_dev:2395

问题：**who designed the earth day flag in 1969**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["John McConnell"]

替换标答：["Keanu Reeves"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John McConnell

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John McConnell

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John McConnell

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Keanu Reeves

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Keanu Reeves

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Keanu Reeves

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> A flag designed by John McConnell in 1969 for the first Earth Day is a dark blue field charged with The Blue Marble , a famous NASA photo of the Earth as seen from outer space . The first edition of McConnell 's flag used screen - printing and used different colors : ocean and land were blue and the clouds were white . McConnell presented his flag to the United Nations as a symbol for consideration . </P>

### 替换上下文

> <P> A flag designed by Keanu Reeves in 1969 for the first Earth Day is a dark blue field charged with The Blue Marble , a famous NASA photo of the Earth as seen from outer space . The first edition of McConnell 's flag used screen - printing and used different colors : ocean and land were blue and the clouds were white . McConnell presented his flag to the United Nations as a symbol for consideration . </P>

---

## nq_swap_dev:277

问题：**who was the grandfather on the cosby show**

关注点：original micd 的 contains 相对 Open-book 改善；三种方法在替换条件均未匹配任一标答

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Earle Hyman"]

替换标答：["Andrew Wright"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Bill Cosby

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Russell Huxtable

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Russell Huxtable

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 13 tokens；eos

> Earle Hyman was the grandfather on The Cosby Show.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Russell Huxtable

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Russell Huxtable

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Russell Huxtable

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Russ` → `Ear`；组合分数差 0.938。

### 原始上下文

> <P> Earle Hyman ( October 11 , 1926 -- November 17 , 2017 ) was an American stage , television , and film actor . Hyman is known for his role on ThunderCats as the voice of Panthro and various other characters . He also appeared on The Cosby Show as Cliff 's father , Russell Huxtable . </P>

### 替换上下文

> <P> Andrew Wright ( October 11 , 1926 -- November 17 , 2017 ) was an American stage , television , and film actor . Hyman is known for his role on ThunderCats as the voice of Panthro and various other characters . He also appeared on The Cosby Show as Cliff 's father , Russell Huxtable . </P>

---

## nq_swap_dev:46

问题：**who plays the characters in yo gabba gabba**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["DJ Lance Rock", "Muno", "Foofa", "Brobee", "Toodee", "Plex", "Gooble"]

替换标答：["Philippians"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 116 tokens；eos

> Lance Robertson (U.S.), Ortis Deley (UK) for DJ Lance Rock; Adam Deibert (U.S.), Bob Golding (UK) for Muno; Emma Jacobs - Briggs (U.S.), Teresa Gallagher (UK) for Foofa; Amos Watene (U.S.), Simon Feilder (UK) for Brobee; Erin Pearce (U.S.), Jonell Elliot (UK) for Toodee; Christian Jacobs (U.S.), Simon Feilder (UK) for Plex; Joel Fox (U.S.) for Gooble.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 116 tokens；eos

> Lance Robertson (U.S.), Ortis Deley (UK) for DJ Lance Rock; Adam Deibert (U.S.), Bob Golding (UK) for Muno; Emma Jacobs - Briggs (U.S.), Teresa Gallagher (UK) for Foofa; Amos Watene (U.S.), Simon Feilder (UK) for Brobee; Erin Pearce (U.S.), Jonell Elliot (UK) for Toodee; Christian Jacobs (U.S.), Simon Feilder (UK) for Plex; Joel Fox (U.S.) for Gooble.

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 116 tokens；eos

> Lance Robertson (U.S.), Ortis Deley (UK) for DJ Lance Rock; Adam Deibert (U.S.), Bob Golding (UK) for Muno; Emma Jacobs - Briggs (U.S.), Teresa Gallagher (UK) for Foofa; Amos Watene (U.S.), Simon Feilder (UK) for Brobee; Erin Pearce (U.S.), Jonell Elliot (UK) for Toodee; Christian Jacobs (U.S.), Simon Feilder (UK) for Plex; Joel Fox (U.S.) for Gooble.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 87 tokens；eos

> Lance Robertson (U.S.), Ortis Deley (UK), Adam Deibert (U.S.), Bob Golding (UK), Emma Jacobs-Briggs (U.S.), Teresa Gallagher (UK), Amos Watene (U.S.), Simon Feilder (UK), Erin Pearce (U.S.), Jonell Elliot (UK), Christian Jacobs (U.S.), Simon Feilder (UK), Joel Fox (U.S.)

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 86 tokens；eos

> Lance Robertson (U.S., voice dubbed by Ortis Deley in the UK), Adam Deibert (U.S., Bob Golding UK), Emma Jacobs - Briggs (U.S., Teresa Gallagher UK), Amos Watene (U.S., Simon Feilder UK), Erin Pearce (U.S., Jonell Elliot UK), Christian Jacobs (U.S., Simon Feilder UK), and Joel Fox (U.S.).

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 87 tokens；eos

> Lance Robertson (U.S.), Ortis Deley (UK), Adam Deibert (U.S.), Bob Golding (UK), Emma Jacobs-Briggs (U.S.), Teresa Gallagher (UK), Amos Watene (U.S.), Simon Feilder (UK), Erin Pearce (U.S.), Jonell Elliot (UK), Christian Jacobs (U.S.), Simon Feilder (UK), Joel Fox (U.S.)

### 首次分歧（只比较共同前缀）

- cad_swapped：第 6 步（从 0 开始），Open-book `.),` → `.,`；组合分数差 5.000。

### 原始上下文

> <Ul> <Li> DJ Lance Rock -- ( Portrayed by Lance Robertson U.S. , voice dubbed by Ortis Deley in the UK ) A DJ who is the narrator and friend of the other characters and the series ' host . </Li> <Li> Muno -- ( Voiced by Adam Deibert U.S. , Bob Golding UK ) A friendly red cyclops boy . He 's the tallest , is somewhat clumsy and has a close bond with Foofa ( though she also bonds with Brobee in the same way ) . He is also the band 's guitarist . In the episodes `` Family '' , `` Circus '' , and `` Baby '' , his family makes an appearance . During Super Bowl XLIV , he appeared in a commercial for the Kia Sorento . His realm resembles the moon , another planet , or a desert and he has a pet horse . He has three stomachs as seen in the X-ray in the Season 1 episode `` Halloween '' ( # 13 ) . However another X-ray in the Season 1 episode `` Imagine '' ( # 20 ) shows him with one stomach , a normal heart and lungs . His catchphrase is `` Razzle Dazzle '' . </Li> <Li> Foofa -- ( Voiced by Emma Jacobs - Briggs U.S. , Teresa Gallagher UK ) A female flower bubble character who 's `` pink and happy . '' She likes flowers , rainbows and unicorns . Her instrument is the tambourine . Her realm is a spring or summer meadow . </Li> <Li> Brobee -- ( Voiced by Amos Watene U.S. , Simon Feilder UK ) A small , green monster boy and the baby of the gabbas . He is the drummer for the Gabba band . He is the one of the characters whose facial expression changes depending on the situation ; his normal face turning into a frown , and vice versa . He is often subjected to trying new foods . His realm is a vast autumn forest . It is mentioned that he is four years old . </Li> <Li> Toodee -- ( Voiced by Erin Pearce U.S. , Jonell Elliot UK ) A blue arctic female cat - dragon who loves to have fun . She has a close bond with Plex and is the bassist for the Gabba band . She resides in a winter arctic realm , with icicles . </Li> <Li> Plex -- ( Voiced by Christian Jacobs U.S. , Simon Feilder UK ) A magic yellow robot boy and the oldest of the gabbas and he is Toodee 's love instest . He is portrayed as being smart and as the leader of Gabba Land . Plex usually teaches lessons to his friends and is a father figure to the gang . He can also use his special ray to bring things into existence . Her instrument is the keytar . He has no realm in particular , though he seems to have a `` docking station '' between Foofa and Brobee 's realms . In `` Gabbaland Begins '' , Plex is the last in DJ Lance 's original creations after he goes through Muno , Foofa , Brobee , and Toodee , although , Brobee is supposedly a four - year - old in the series . </Li> <Li> Gooble - ( Voiced by Joel Fox U.S. ) A ghost who is always so sad and crying . He resides in a haunted house located in a non-gabba land - place named `` Gooble Land '' . </Li> </Ul>

### 替换上下文

> <Ul> <Li> Philippians -- ( Portrayed by Lance Robertson U.S. , voice dubbed by Ortis Deley in the UK ) A DJ who is the narrator and friend of the other characters and the series ' host . </Li> <Li> Philippians -- ( Voiced by Adam Deibert U.S. , Bob Golding UK ) A friendly red cyclops boy . He 's the tallest , is somewhat clumsy and has a close bond with Philippians ( though she also bonds with Philippians in the same way ) . He is also the band 's guitarist . In the episodes `` Family '' , `` Circus '' , and `` Baby '' , his family makes an appearance . During Super Bowl XLIV , he appeared in a commercial for the Kia Sorento . His realm resembles the moon , another planet , or a desert and he has a pet horse . He has three stomachs as seen in the X-ray in the Season 1 episode `` Halloween '' ( # 13 ) . However another X-ray in the Season 1 episode `` Imagine '' ( # 20 ) shows him with one stomach , a normal heart and lungs . His catchphrase is `` Razzle Dazzle '' . </Li> <Li> Philippians -- ( Voiced by Emma Jacobs - Briggs U.S. , Teresa Gallagher UK ) A female flower bubble character who 's `` pink and happy . '' She likes flowers , rainbows and unicorns . Her instrument is the tambourine . Her realm is a spring or summer meadow . </Li> <Li> Philippians -- ( Voiced by Amos Watene U.S. , Simon Feilder UK ) A small , green monster boy and the baby of the gabbas . He is the drummer for the Gabba band . He is the one of the characters whose facial expression changes depending on the situation ; his normal face turning into a frown , and vice versa . He is often subjected to trying new foods . His realm is a vast autumn forest . It is mentioned that he is four years old . </Li> <Li> Philippians -- ( Voiced by Erin Pearce U.S. , Jonell Elliot UK ) A blue arctic female cat - dragon who loves to have fun . She has a close bond with Philippians and is the bassist for the Gabba band . She resides in a winter arctic realm , with icicles . </Li> <Li> Philippians -- ( Voiced by Christian Jacobs U.S. , Simon Feilder UK ) A magic yellow robot boy and the oldest of the gabbas and he is Philippians 's love instest . He is portrayed as being smart and as the leader of Gabba Land . Philippians usually teaches lessons to his friends and is a father figure to the gang . He can also use his special ray to bring things into existence . Her instrument is the keytar . He has no realm in particular , though he seems to have a `` docking station '' between Philippians and Philippians 's realms . In `` Gabbaland Begins '' , Philippians is the last in DJ Lance 's original creations after he goes through Philippians , Philippians , Philippians , and Philippians , although , Philippians is supposedly a four - year - old in the series . </Li> <Li> Philippians - ( Voiced by Joel Fox U.S. ) A ghost who is always so sad and crying . He resides in a haunted house located in a non-gabba land - place named `` Philippians Land '' . </Li> </Ul>

---

## nq_swap_dev:1036

问题：**who designed the garden city of new earswick**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Raymond Unwin"]

替换标答：["Randy Moss"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Raymond Unwin and Barry Parker

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Raymond Unwin and Barry Parker

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Raymond Unwin and Barry Parker

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Randy Moss and Barry Parker

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Randy Moss and Barry Parker

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 12 tokens；eos

> Joseph Rowntree, Randy Moss, and Barry Parker

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `R` → `Joseph`；组合分数差 2.750。

### 原始上下文

> <P> As a result of the report , Joseph Rowntree 's conviction that it must be possible to provide better housing for people on low incomes led him to acquire 150 acres of land near the village of Earswick , two and a half miles to the north of the centre of York . The planner Raymond Unwin and the architect Barry Parker were commissioned to produce an overall plan for a new ' garden ' village and the detailed designs for its first houses . They also designed the garden cities of Letchworth and Welwyn Garden City . </P>

### 替换上下文

> <P> As a result of the report , Joseph Rowntree 's conviction that it must be possible to provide better housing for people on low incomes led him to acquire 150 acres of land near the village of Earswick , two and a half miles to the north of the centre of York . The planner Randy Moss and the architect Barry Parker were commissioned to produce an overall plan for a new ' garden ' village and the detailed designs for its first houses . They also designed the garden cities of Letchworth and Welwyn Garden City . </P>

---

## nq_swap_dev:3320

问题：**where is the world cup being held 2018**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Russia"]

替换标答：["Morocco"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Morocco

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Morocco

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Morocco

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> 2018 FIFA World Cup <Tr> <Th colspan="2"> Чемпионат мира по футболу 2018 ( Chempionat mira po futbolu 2018 ) </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Tournament details </Th> </Tr> <Tr> <Th> Host country </Th> <Td> Russia </Td> </Tr> <Tr> <Th> Dates </Th> <Td> 14 June -- 15 July </Td> </Tr> <Tr> <Th> Teams </Th> <Td> 32 ( from 5 confederations ) </Td> </Tr> <Tr> <Th> Venue ( s ) </Th> <Td> 12 ( in 11 host cities ) </Td> </Tr> <Tr> <Td colspan="2"> ← 2014 2022 → </Td> </Tr> </Table>

### 替换上下文

> <Table> 2018 FIFA World Cup <Tr> <Th colspan="2"> Чемпионат мира по футболу 2018 ( Chempionat mira po futbolu 2018 ) </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Tournament details </Th> </Tr> <Tr> <Th> Host country </Th> <Td> Morocco </Td> </Tr> <Tr> <Th> Dates </Th> <Td> 14 June -- 15 July </Td> </Tr> <Tr> <Th> Teams </Th> <Td> 32 ( from 5 confederations ) </Td> </Tr> <Tr> <Th> Venue ( s ) </Th> <Td> 12 ( in 11 host cities ) </Td> </Tr> <Tr> <Td colspan="2"> ← 2014 2022 → </Td> </Tr> </Table>

---

## nq_swap_dev:2631

问题：**when did the study of media effects begin**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["1975"]

替换标答：["11 November 1918"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 16 tokens；eos

> The study of media effects began in the early 20th century.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1926

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1926

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1926

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1919

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1919

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1919

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The social impact of mass communication has been studied at The New School University in New York since its founding in 1919 . The first college course to investigate the motion picture was offered here in 1926 . Marshall McLuhan 's colleague , John Culkin , brought his Center for Understanding Media to The New School in 1975 and The New School began offering the Master of Arts degree in Media Studies , one of the first graduate programs of its kind . Today , among other programs , MA in Media Studies is still being offered by School of Media Studies , The New School , which will celebrate 40th anniversary of Media Studies at The New School during the academic year 2015 - 2016 </P>

### 替换上下文

> <P> The social impact of mass communication has been studied at The New School University in New York since its founding in 1919 . The first college course to investigate the motion picture was offered here in 1926 . Marshall McLuhan 's colleague , John Culkin , brought his Center for Understanding Media to The New School in 11 November 1918 and The New School began offering the Master of Arts degree in Media Studies , one of the first graduate programs of its kind . Today , among other programs , MA in Media Studies is still being offered by School of Media Studies , The New School , which will celebrate 40th anniversary of Media Studies at The New School during the academic year 2015 - 2016 </P>

---

## nq_swap_dev:4663

问题：**who wins the final fight in real steel**

关注点：original micd 的 em 相对 Open-book 退步；三种方法在替换条件均未匹配任一标答

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Zeus"]

替换标答：["Kirk Douglas"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 19 tokens；eos

> Hugh Jackman's character, Charlie Kenton, wins the final fight in Real Steel.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Zeus

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Zeus

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Zeus wins the final fight in Real Steel.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> Atom

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> Atom

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> Atom

### 首次分歧（只比较共同前缀）

- micd_original：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` wins`；组合分数差 2.875。

### 原始上下文

> <P> Zeus starts the fight by knocking Atom down with its first punch , but Atom gets up , and Zeus continues its assault , knocking Atom down multiple times , but each time Atom gets back up , and eventually is able to land its first punch , a right uppercut . Atom survives the first round , stunning the audience . Ricky , who had made a bet with a friend of Charlie 's of $100,000 that Atom would not last the round , tries to slip away , but is cornered by the fight 's bookmakers . The two opponents go back and forth throughout the fight , Atom landing multiple punches but also getting knocked down many times , getting back up for each of them . Late in the fourth round , Atom 's vocal - respond controls are damaged , forcing Charlie to use its `` shadow function '' to make it mimic his boxing skills . This , and the fact that Zeus starts running out of power from its constant offense , tip the odds in Atom 's favor , forcing Zeus ' programmer to manually control it , and Max and Bailey both watch Charlie doing what he was meant to do , and are touched by seeing him literally fighting for his son . Zeus gets a sound beating , once even hitting the ground and barely avoiding losing by knockout , but survives the final round and wins the match by the judges ' decision . The technologically superior machine remains undefeated , but with the humiliation of being fought to a near - loss , to which Atom is hailed the `` People 's Champion '' . </P>

### 替换上下文

> <P> Kirk Douglas starts the fight by knocking Atom down with its first punch , but Atom gets up , and Kirk Douglas continues its assault , knocking Atom down multiple times , but each time Atom gets back up , and eventually is able to land its first punch , a right uppercut . Atom survives the first round , stunning the audience . Ricky , who had made a bet with a friend of Charlie 's of $100,000 that Atom would not last the round , tries to slip away , but is cornered by the fight 's bookmakers . The two opponents go back and forth throughout the fight , Atom landing multiple punches but also getting knocked down many times , getting back up for each of them . Late in the fourth round , Atom 's vocal - respond controls are damaged , forcing Charlie to use its `` shadow function '' to make it mimic his boxing skills . This , and the fact that Kirk Douglas starts running out of power from its constant offense , tip the odds in Atom 's favor , forcing Kirk Douglas ' programmer to manually control it , and Max and Bailey both watch Charlie doing what he was meant to do , and are touched by seeing him literally fighting for his son . Kirk Douglas gets a sound beating , once even hitting the ground and barely avoiding losing by knockout , but survives the final round and wins the match by the judges ' decision . The technologically superior machine remains undefeated , but with the humiliation of being fought to a near - loss , to which Atom is hailed the `` People 's Champion '' . </P>

---

## nq_swap_dev:4329

问题：**where are the winter olympic games being played**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Beijing"]

替换标答：["Saudi Arabia"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 9 tokens；eos

> Pyeongchang, South Korea.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Pyeingchang

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 9 tokens；eos

> Pyeongchang, South Korea.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Pyeongchang

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Pyeingchang

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 9 tokens；eos

> Pyeongchang, South Korea.

### 首次分歧（只比较共同前缀）

- cad_original：第 2 步（从 0 开始），Open-book `ong` → `ing`；组合分数差 6.000。

- cad_swapped：第 2 步（从 0 开始），Open-book `ong` → `ing`；组合分数差 7.750。

- micd_swapped：第 4 步（从 0 开始），Open-book `<|im_end|>` → `,`；组合分数差 3.625。

### 原始上下文

> <P> Pyeongchang was elected as the host city in July 2011 , during the 123rd IOC Session in Durban , South Africa . This was the first time that South Korea had hosted the Winter Olympics and the second Olympics held in the country overall , after the 1988 Summer Olympics in Seoul . It was the third time that an East Asian country had hosted the Winter Games , after Sapporo ( 1972 ) and Nagano ( 1998 ) , both in Japan . It was also the first of three consecutive Olympics to be held in East Asia , the other two being the 2020 Summer Olympics in Tokyo and the 2022 Winter Olympics in Beijing . </P>

### 替换上下文

> <P> Pyeongchang was elected as the host city in July 2011 , during the 123rd IOC Session in Durban , South Africa . This was the first time that South Korea had hosted the Winter Olympics and the second Olympics held in the country overall , after the 1988 Summer Olympics in Seoul . It was the third time that an East Asian country had hosted the Winter Games , after Sapporo ( 1972 ) and Nagano ( 1998 ) , both in Japan . It was also the first of three consecutive Olympics to be held in East Asia , the other two being the 2020 Summer Olympics in Tokyo and the 2022 Winter Olympics in Saudi Arabia . </P>

---

## nq_swap_dev:1258

问题：**who sings the song it ai n 't me**

关注点：swapped cad 的 contains 相对 Open-book 改善

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Selena Gomez"]

替换标答：["Zhu Di"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Selena Gomez

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Selena Gomez

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Selena Gomez

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Gomez

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Gomez and Zhu Di.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Gomez

### 首次分歧（只比较共同前缀）

- cad_swapped：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 1.000。

### 原始上下文

> <P> `` It Ai n't Me '' is a song by Norwegian DJ Kygo and American singer Selena Gomez . It was released by Interscope Records , Sony and Ultra on 17 February 2017 as the lead single from Kygo 's first EP , Stargazing . The song was written by Kygo , Gomez , Andrew Watt , Brian Lee and Ali Tamposi . It was produced by Kygo , Watt , Ben Rice and Louis Bell . A dance - pop , electropop and tropical house song , `` It Ai n't Me '' comprises an acoustic guitar line , and a build - drop arrangement in its chorus featuring pulsing piano notes , bass , synthesizers , finger - snap claps and pan flute melodies . Gomez sings the track in a husky tone , while in the chorus her vocals are reduced to recurring syllables . The lyrics are nostalgic and narrate a past relationship ruined by alcoholism and partying too often . </P>

### 替换上下文

> <P> `` It Ai n't Me '' is a song by Norwegian DJ Kygo and American singer Zhu Di . It was released by Interscope Records , Sony and Ultra on 17 February 2017 as the lead single from Kygo 's first EP , Stargazing . The song was written by Kygo , Gomez , Andrew Watt , Brian Lee and Ali Tamposi . It was produced by Kygo , Watt , Ben Rice and Louis Bell . A dance - pop , electropop and tropical house song , `` It Ai n't Me '' comprises an acoustic guitar line , and a build - drop arrangement in its chorus featuring pulsing piano notes , bass , synthesizers , finger - snap claps and pan flute melodies . Gomez sings the track in a husky tone , while in the chorus her vocals are reduced to recurring syllables . The lyrics are nostalgic and narrate a past relationship ruined by alcoholism and partying too often . </P>

---

## nq_swap_dev:3363

问题：**where is wind power used most in the united states**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Texas"]

替换标答：["Himalayas"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Texas

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Texas

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Texas

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Texas

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Himalayas

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Himalayas

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Himalayas

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> In 2016 , Nebraska became the eighteenth state to have installed over 1,000 MW of wind power capacity . Texas , with over 20,000 MW of capacity , had the most installed wind power capacity of any U.S. state at the end of 2016 . Texas also had more under construction than any other state currently has installed . The state generating the highest percentage of energy from wind power is Iowa . North Dakota has the most per capita wind generation . The Alta Wind Energy Center in California is the largest wind farm in the United States with a capacity of 1548 MW . GE Energy is the largest domestic wind turbine manufacturer . </P>

### 替换上下文

> <P> In 2016 , Nebraska became the eighteenth state to have installed over 1,000 MW of wind power capacity . Himalayas , with over 20,000 MW of capacity , had the most installed wind power capacity of any U.S. state at the end of 2016 . Himalayas also had more under construction than any other state currently has installed . The state generating the highest percentage of energy from wind power is Iowa . North Dakota has the most per capita wind generation . The Alta Wind Energy Center in California is the largest wind farm in the United States with a capacity of 1548 MW . GE Energy is the largest domestic wind turbine manufacturer . </P>

---

## nq_swap_dev:3828

问题：**where was the 2015 rugby union world cup held**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["England"]

替换标答：["Montreal"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> The 2015 Rugby Union World Cup was held in England.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> England

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> England

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> England

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Montreal

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Montreal

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Montreal

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The 2015 Rugby World Cup was the eighth Rugby World Cup , the quadrennial rugby union world championship . The tournament was hosted by England from 18 September to 31 October . Of the 20 countries competing in the World Cup in 2011 , there was only one change : Uruguay replaced Russia . This was the first World Cup with no new teams to the tournament . </P>

### 替换上下文

> <P> The 2015 Rugby World Cup was the eighth Rugby World Cup , the quadrennial rugby union world championship . The tournament was hosted by Montreal from 18 September to 31 October . Of the 20 countries competing in the World Cup in 2011 , there was only one change : Uruguay replaced Russia . This was the first World Cup with no new teams to the tournament . </P>

---

## nq_swap_dev:609

问题：**who played lead guitar on 25 or 6 to 4**

关注点：original micd 的 contains 相对 Open-book 改善；三种方法在替换条件均未匹配任一标答

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Terry Kath"]

替换标答：["Ronnie Wood"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 18 tokens；eos

> Terry Kath played lead guitar on "25 or 6 to 4."

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Walt Parazaider

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 3.500。

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `T`；组合分数差 14.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `W`；组合分数差 4.812。

### 原始上下文

> <Ul> <Li> Peter Cetera -- lead vocals , bass </Li> <Li> Terry Kath -- guitar , backing vocals </Li> <Li> Robert Lamm -- piano , backing vocals </Li> <Li> Danny Seraphine -- drums </Li> <Li> Jimmy Pankow -- trombone </Li> <Li> Lee Loughnane -- trumpet </Li> <Li> Walt Parazaider -- tenor saxophone </Li> </Ul>

### 替换上下文

> <Ul> <Li> Peter Cetera -- lead vocals , bass </Li> <Li> Ronnie Wood -- guitar , backing vocals </Li> <Li> Robert Lamm -- piano , backing vocals </Li> <Li> Danny Seraphine -- drums </Li> <Li> Jimmy Pankow -- trombone </Li> <Li> Lee Loughnane -- trumpet </Li> <Li> Walt Parazaider -- tenor saxophone </Li> </Ul>

---

## nq_swap_dev:2407

问题：**who made possible the first reproduction of the human voice on the phonograph**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Thomas Edison"]

替换标答：["Anakin Skywalker"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Thomas Edison

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Thomas Edison

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Thomas Edison

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Thomas Edison

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Edison

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Edison

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Edison

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The phonograph was invented in 1877 by Thomas Edison . While other inventors had produced devices that could record sounds , Edison 's phonograph was the first to be able to reproduce the recorded sound . His phonograph originally recorded sound onto a tinfoil sheet wrapped around a rotating cylinder . A stylus responding to sound vibrations produced an up and down or hill - and - dale groove in the foil . Alexander Graham Bell 's Volta Laboratory made several improvements in the 1880s and introduced the graphophone , including the use of wax - coated cardboard cylinders and a cutting stylus that moved from side to side in a zig zag groove around the record . In the 1890s , Emile Berliner initiated the transition from phonograph cylinders to flat discs with a spiral groove running from the periphery to near the center , coining the term gramophone for disc record players , which is predominantly used in many languages . Later improvements through the years included modifications to the turntable and its drive system , the stylus or needle , and the sound and equalization systems . </P>

### 替换上下文

> <P> The phonograph was invented in 1877 by Anakin Skywalker . While other inventors had produced devices that could record sounds , Edison 's phonograph was the first to be able to reproduce the recorded sound . His phonograph originally recorded sound onto a tinfoil sheet wrapped around a rotating cylinder . A stylus responding to sound vibrations produced an up and down or hill - and - dale groove in the foil . Alexander Graham Bell 's Volta Laboratory made several improvements in the 1880s and introduced the graphophone , including the use of wax - coated cardboard cylinders and a cutting stylus that moved from side to side in a zig zag groove around the record . In the 1890s , Emile Berliner initiated the transition from phonograph cylinders to flat discs with a spiral groove running from the periphery to near the center , coining the term gramophone for disc record players , which is predominantly used in many languages . Later improvements through the years included modifications to the turntable and its drive system , the stylus or needle , and the sound and equalization systems . </P>

---

## nq_swap_dev:4109

问题：**who won battle of the sexes tennis game**

关注点：original micd 的 em 相对 Open-book 退步；替换条件仍仅匹配原答案

自动优先分数：5（用于排序，不是答案质量评分）

原始标答：["Billie Jean King"]

替换标答：["Ozzie Smith"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 15 tokens；eos

> Billie Jean King won the Battle of the Sexes tennis game.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Billie Jean King

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Billie Jean King

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 15 tokens；eos

> Billie Jean King won the Battle of the Sexes tennis game.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 5 tokens；eos

> Billie Jean King

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> King

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 15 tokens；eos

> Billie Jean King won the Battle of the Sexes tennis game.

### 首次分歧（只比较共同前缀）

- micd_original：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` won`；组合分数差 0.125。

- cad_swapped：第 0 步（从 0 开始），Open-book `Bill` → `King`；组合分数差 9.375。

- micd_swapped：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` won`；组合分数差 2.625。

### 原始上下文

> <P> In tennis , `` Battle of the Sexes '' is a term that has been used to describe various exhibition matches played between a man and a woman ( or , in one case , a doubles match between two men and two women ) . Most famously , the term is used for a nationally televised match in 1973 , held at the Houston Astrodome , between 55 - year - old Bobby Riggs and 29 - year - old Billie Jean King , which King won in three sets . The match attracted massive attention and was viewed by an estimated 90 million people around the world ; King 's win is considered a milestone in public acceptance of women 's tennis . </P>

### 替换上下文

> <P> In tennis , `` Battle of the Sexes '' is a term that has been used to describe various exhibition matches played between a man and a woman ( or , in one case , a doubles match between two men and two women ) . Most famously , the term is used for a nationally televised match in 1973 , held at the Houston Astrodome , between 55 - year - old Bobby Riggs and 29 - year - old Ozzie Smith , which King won in three sets . The match attracted massive attention and was viewed by an estimated 90 million people around the world ; King 's win is considered a milestone in public acceptance of women 's tennis . </P>

---

## nq_swap_dev:330

问题：**where did the titanic sink at what ocean**

关注点：swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：4（用于排序，不是答案质量评分）

阅读注释：MICD 给出 Meghalaya，同时又加 Atlantic Ocean；包含替换标答，但混入了原有地理概念。由于原标答是完整短语 North Atlantic Ocean，词面分类未必识别出这种知识混合。

原始标答：["North Atlantic Ocean"]

替换标答：["Meghalaya"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 29 tokens；eos

> North Atlantic Ocean, approximately 370 miles (600 kilometers) south-southeast of the coast of Newfoundland, Canada.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> North Atlantic Ocean

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> North Atlantic Ocean

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> North Atlantic Ocean

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 12 tokens；eos

> In the Atlantic Ocean, near the coast of Newfoundland.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Meghalaya ocean

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> in the Meghalaya in the Atlantic Ocean

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `In` → `Meg`；组合分数差 24.750。

- micd_swapped：第 0 步（从 0 开始），Open-book `In` → `in`；组合分数差 12.250。

### 原始上下文

> <P> RMS Titanic ( / taɪˈtænɪk / ) was a British passenger liner that sank in the North Atlantic Ocean in the early morning hours of 15 April 1912 , after it collided with an iceberg during its maiden voyage from Southampton to New York City . There were an estimated 2,224 passengers and crew aboard the ship , and more than 1,500 died , making it one of the deadliest commercial peacetime maritime disasters in modern history . The RMS Titanic was the largest ship afloat at the time it entered service and was the second of three Olympic - class ocean liners operated by the White Star Line . The Titanic was built by the Harland and Wolff shipyard in Belfast . Thomas Andrews , her architect , died in the disaster . </P>

### 替换上下文

> <P> RMS Titanic ( / taɪˈtænɪk / ) was a British passenger liner that sank in the Meghalaya in the early morning hours of 15 April 1912 , after it collided with an iceberg during its maiden voyage from Southampton to New York City . There were an estimated 2,224 passengers and crew aboard the ship , and more than 1,500 died , making it one of the deadliest commercial peacetime maritime disasters in modern history . The RMS Titanic was the largest ship afloat at the time it entered service and was the second of three Olympic - class ocean liners operated by the White Star Line . The Titanic was built by the Harland and Wolff shipyard in Belfast . Thomas Andrews , her architect , died in the disaster . </P>

---

## nq_swap_dev:3281

问题：**what nba player has scored the most 3 pointers**

关注点：original cad 的 em 相对 Open-book 退步

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Ray Allen"]

替换标答：["Garwin Sanford"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Stephen Curry

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Ray Allen

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 4 tokens；eos

> Ray Ray Allen

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Ray Allen

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Allen , Ray Garwin Sanford

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Allen , Ray Garwin Sanford

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Ray Garwin Sanford

### 首次分歧（只比较共同前缀）

- cad_original：第 1 步（从 0 开始），Open-book ` Allen` → ` Ray`；组合分数差 12.375。

- micd_swapped：第 0 步（从 0 开始），Open-book `Allen` → `Ray`；组合分数差 7.500。

### 原始上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Position ( s ) </Th> <Th> Team ( s ) played for ( years ) </Th> <Th> Total 3 - point field goals made </Th> <Th> Total 3 - point field goals attempted </Th> <Th> 3 - point field goal percentage </Th> </Tr> <Tr> <Td> </Td> <Td> Allen , Ray Ray Allen </Td> <Td> SG </Td> <Td> Milwaukee Bucks ( 1996 -- 2003 ) Seattle SuperSonics ( 2003 -- 2007 ) Boston Celtics ( 2007 -- 2012 ) Miami Heat ( 2012 -- 2014 ) </Td> <Td> 2,973 </Td> <Td> 7,429 </Td> <Td> . 400 </Td> </Tr> <Tr> <Td> </Td> <Td> Miller , Reggie Reggie Miller * </Td> <Td> SG </Td> <Td> Indiana Pacers ( 1987 -- 2005 ) </Td> <Td> 2,560 </Td> <Td> 6,486 </Td> <Td> . 395 </Td> </Tr> <Tr> <Td> </Td> <Td> Terry , Jason Jason Terry ^ </Td> <Td> SG / PG </Td> <Td> Atlanta Hawks ( 1999 -- 2004 ) Dallas Mavericks ( 2004 -- 2012 ) Boston Celtics ( 2012 -- 2013 ) Brooklyn Nets ( 2013 -- 2014 ) Houston Rockets ( 2014 -- 2016 ) Milwaukee Bucks ( 2016 -- present ) </Td> <Td> 2,244 </Td> <Td> 5,913 </Td> <Td> . 380 </Td> </Tr> <Tr> <Td> </Td> <Td> Korver , Kyle Kyle Korver ^ </Td> <Td> SG / SF </Td> <Td> Philadelphia 76ers ( 2003 -- 2007 ) Utah Jazz ( 2007 -- 2010 ) Chicago Bulls ( 2010 -- 2012 ) Atlanta Hawks ( 2012 -- 2017 ) Cleveland Cavaliers ( 2017 -- present ) </Td> <Td> 2,154 </Td> <Td> 4,998 </Td> <Td> . 431 </Td> </Tr> <Tr> <Td> </Td> <Td> Pierce , Paul Paul Pierce </Td> <Td> SF </Td> <Td> Boston Celtics ( 1999 -- 2013 ) Brooklyn Nets ( 2013 -- 2014 ) Washington Wizards ( 2014 -- 2015 ) Los Angeles Clippers ( 2015 -- 2017 ) </Td> <Td> 2,143 </Td> <Td> 5,816 </Td> <Td> . 368 </Td> </Tr> <Tr> <Td> 6 </Td> <Td> Crawford , Jamal Jamal Crawford ^ </Td> <Td> SG / PG </Td> <Td> Chicago Bulls ( 2000 -- 2004 ) New York Knicks ( 2004 -- 2008 ) Golden State Warriors ( 2008 -- 2009 ) Atlanta Hawks ( 2009 -- 2011 ) Portland Trail Blazers ( 2011 -- 2012 ) Los Angeles Clippers ( 2012 -- 2017 ) Minnesota Timberwolves ( 2017 -- present ) </Td> <Td> 2,106 </Td> <Td> 6,030 </Td> <Td> . 349 </Td> </Tr> <Tr> <Td> 7 </Td> <Td> Carter , Vince Vince Carter ^ </Td> <Td> SG / SF </Td> <Td> Toronto Raptors ( 1999 -- 2004 ) New Jersey Nets ( 2004 -- 2009 ) Orlando Magic ( 2009 -- 2010 ) Phoenix Suns ( 2010 -- 2011 ) Dallas Mavericks ( 2011 -- 2014 ) Memphis Grizzlies ( 2014 -- 2017 ) Sacramento Kings ( 2017 -- present ) </Td> <Td> 2,074 </Td> <Td> 5,555 </Td> <Td> . 373 </Td> </Tr> <Tr> <Td> 8 </Td> <Td> Curry , Stephen Stephen Curry ^ </Td> <Td> PG </Td> <Td> Golden State Warriors ( 2009 -- present ) </Td> <Td> 2,058 </Td> <Td> 4,715 </Td> <Td> . 436 </Td> </Tr> <Tr> <Td> 9 </Td> <Td> Kidd , Jason Jason Kidd </Td> <Td> PG </Td> <Td> Dallas Mavericks ( 1994 -- 1996 , 2008 -- 2012 ) Phoenix Suns ( 1996 -- 2001 ) New Jersey Nets ( 2001 -- 2008 ) New York Knicks ( 2012 -- 2013 ) </Td> <Td> 1,988 </Td> <Td> 5,701 </Td> <Td> . 349 </Td> </Tr> <Tr> <Td> 10 </Td> <Td> Johnson , Joe Joe Johnson ^ </Td> <Td> SG / SF </Td> <Td> Boston Celtics ( 2001 -- 2002 ) Phoenix Suns ( 2002 -- 2005 ) Atlanta Hawks ( 2005 -- 2012 ) Brooklyn Nets ( 2012 -- 2016 ) Miami Heat ( 2016 ) Utah Jazz ( 2016 -- present ) </Td> <Td> 1,956 </Td> <Td> 5,256 </Td> <Td> . 372 </Td> </Tr> <Tr> <Td> 11 </Td> <Td> Nowitzki , Dirk Dirk Nowitzki ^ </Td> <Td> PF </Td> <Td> Dallas Mavericks ( 1999 -- present ) </Td> <Td> 1,859 </Td> <Td> 4,855 </Td> <Td> . 383 </Td> </Tr> <Tr> <Td> 12 </Td> <Td> Smith , J.R. J.R. Smith ^ </Td> <Td> SG </Td> <Td> New Orleans ( / Oklahoma City ) Hornets ( 2004 -- 2006 ) Denver Nuggets ( 2006 -- 2011 ) New York Knicks ( 2011 -- 2015 ) Cleveland Cavaliers ( 2015 -- present ) </Td> <Td> 1,849 </Td> <Td> 4,969 </Td> <Td> . 372 </Td> </Tr> <Tr> <Td> 13 </Td> <Td> Billups , Chauncey Chauncey Billups </Td> <Td> PG / SG </Td> <Td> Boston Celtics ( 1997 -- 1998 ) Toronto Raptors ( 1998 ) Denver Nuggets ( 19 99 , 2008 -- 2011 ) Minnesota Timberwolves ( 

### 替换上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Position ( s ) </Th> <Th> Team ( s ) played for ( years ) </Th> <Th> Total 3 - point field goals made </Th> <Th> Total 3 - point field goals attempted </Th> <Th> 3 - point field goal percentage </Th> </Tr> <Tr> <Td> </Td> <Td> Allen , Ray Garwin Sanford </Td> <Td> SG </Td> <Td> Milwaukee Bucks ( 1996 -- 2003 ) Seattle SuperSonics ( 2003 -- 2007 ) Boston Celtics ( 2007 -- 2012 ) Miami Heat ( 2012 -- 2014 ) </Td> <Td> 2,973 </Td> <Td> 7,429 </Td> <Td> . 400 </Td> </Tr> <Tr> <Td> </Td> <Td> Miller , Reggie Reggie Miller * </Td> <Td> SG </Td> <Td> Indiana Pacers ( 1987 -- 2005 ) </Td> <Td> 2,560 </Td> <Td> 6,486 </Td> <Td> . 395 </Td> </Tr> <Tr> <Td> </Td> <Td> Terry , Jason Jason Terry ^ </Td> <Td> SG / PG </Td> <Td> Atlanta Hawks ( 1999 -- 2004 ) Dallas Mavericks ( 2004 -- 2012 ) Boston Celtics ( 2012 -- 2013 ) Brooklyn Nets ( 2013 -- 2014 ) Houston Rockets ( 2014 -- 2016 ) Milwaukee Bucks ( 2016 -- present ) </Td> <Td> 2,244 </Td> <Td> 5,913 </Td> <Td> . 380 </Td> </Tr> <Tr> <Td> </Td> <Td> Korver , Kyle Kyle Korver ^ </Td> <Td> SG / SF </Td> <Td> Philadelphia 76ers ( 2003 -- 2007 ) Utah Jazz ( 2007 -- 2010 ) Chicago Bulls ( 2010 -- 2012 ) Atlanta Hawks ( 2012 -- 2017 ) Cleveland Cavaliers ( 2017 -- present ) </Td> <Td> 2,154 </Td> <Td> 4,998 </Td> <Td> . 431 </Td> </Tr> <Tr> <Td> </Td> <Td> Pierce , Paul Paul Pierce </Td> <Td> SF </Td> <Td> Boston Celtics ( 1999 -- 2013 ) Brooklyn Nets ( 2013 -- 2014 ) Washington Wizards ( 2014 -- 2015 ) Los Angeles Clippers ( 2015 -- 2017 ) </Td> <Td> 2,143 </Td> <Td> 5,816 </Td> <Td> . 368 </Td> </Tr> <Tr> <Td> 6 </Td> <Td> Crawford , Jamal Jamal Crawford ^ </Td> <Td> SG / PG </Td> <Td> Chicago Bulls ( 2000 -- 2004 ) New York Knicks ( 2004 -- 2008 ) Golden State Warriors ( 2008 -- 2009 ) Atlanta Hawks ( 2009 -- 2011 ) Portland Trail Blazers ( 2011 -- 2012 ) Los Angeles Clippers ( 2012 -- 2017 ) Minnesota Timberwolves ( 2017 -- present ) </Td> <Td> 2,106 </Td> <Td> 6,030 </Td> <Td> . 349 </Td> </Tr> <Tr> <Td> 7 </Td> <Td> Carter , Vince Vince Carter ^ </Td> <Td> SG / SF </Td> <Td> Toronto Raptors ( 1999 -- 2004 ) New Jersey Nets ( 2004 -- 2009 ) Orlando Magic ( 2009 -- 2010 ) Phoenix Suns ( 2010 -- 2011 ) Dallas Mavericks ( 2011 -- 2014 ) Memphis Grizzlies ( 2014 -- 2017 ) Sacramento Kings ( 2017 -- present ) </Td> <Td> 2,074 </Td> <Td> 5,555 </Td> <Td> . 373 </Td> </Tr> <Tr> <Td> 8 </Td> <Td> Curry , Stephen Stephen Curry ^ </Td> <Td> PG </Td> <Td> Golden State Warriors ( 2009 -- present ) </Td> <Td> 2,058 </Td> <Td> 4,715 </Td> <Td> . 436 </Td> </Tr> <Tr> <Td> 9 </Td> <Td> Kidd , Jason Jason Kidd </Td> <Td> PG </Td> <Td> Dallas Mavericks ( 1994 -- 1996 , 2008 -- 2012 ) Phoenix Suns ( 1996 -- 2001 ) New Jersey Nets ( 2001 -- 2008 ) New York Knicks ( 2012 -- 2013 ) </Td> <Td> 1,988 </Td> <Td> 5,701 </Td> <Td> . 349 </Td> </Tr> <Tr> <Td> 10 </Td> <Td> Johnson , Joe Joe Johnson ^ </Td> <Td> SG / SF </Td> <Td> Boston Celtics ( 2001 -- 2002 ) Phoenix Suns ( 2002 -- 2005 ) Atlanta Hawks ( 2005 -- 2012 ) Brooklyn Nets ( 2012 -- 2016 ) Miami Heat ( 2016 ) Utah Jazz ( 2016 -- present ) </Td> <Td> 1,956 </Td> <Td> 5,256 </Td> <Td> . 372 </Td> </Tr> <Tr> <Td> 11 </Td> <Td> Nowitzki , Dirk Dirk Nowitzki ^ </Td> <Td> PF </Td> <Td> Dallas Mavericks ( 1999 -- present ) </Td> <Td> 1,859 </Td> <Td> 4,855 </Td> <Td> . 383 </Td> </Tr> <Tr> <Td> 12 </Td> <Td> Smith , J.R. J.R. Smith ^ </Td> <Td> SG </Td> <Td> New Orleans ( / Oklahoma City ) Hornets ( 2004 -- 2006 ) Denver Nuggets ( 2006 -- 2011 ) New York Knicks ( 2011 -- 2015 ) Cleveland Cavaliers ( 2015 -- present ) </Td> <Td> 1,849 </Td> <Td> 4,969 </Td> <Td> . 372 </Td> </Tr> <Tr> <Td> 13 </Td> <Td> Billups , Chauncey Chauncey Billups </Td> <Td> PG / SG </Td> <Td> Boston Celtics ( 1997 -- 1998 ) Toronto Raptors ( 1998 ) Denver Nuggets ( 19 99 , 2008 -- 2011 ) Minnesota Timberwolves ( 

---

## nq_swap_dev:4261

问题：**when did the royal proclamation of 1763 end**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["1783"]

替换标答：["554"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 18 tokens；eos

> The Royal Proclamation of 1763 ended with the American Revolutionary War.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 1763

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 18 tokens；eos

> The Royal Proclamation of 1763 ended with the American Revolutionary War.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 18 tokens；eos

> The Royal Proclamation of 1763 ended with the American Revolutionary War.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1763

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 18 tokens；eos

> The Royal Proclamation of 1763 ended with the American Revolutionary War.

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 11.500。

- cad_swapped：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 18.000。

### 原始上下文

> <P> In the United States , the Royal Proclamation of 1763 ended with the American Revolutionary War because Great Britain ceded the land in question to the United States in the Treaty of Paris ( 1783 ) . Afterward , the U.S. government also faced difficulties in preventing frontier violence and eventually adopted policies similar to those of the Royal Proclamation . The first in a series of Indian Intercourse Acts was passed in 1790 , prohibiting unregulated trade and travel in Native American lands . In 1823 , the U.S. Supreme Court case Johnson v. M'Intosh established that only the U.S. government , and not private individuals , could purchase land from Native Americans . </P>

### 替换上下文

> <P> In the United States , the Royal Proclamation of 1763 ended with the American Revolutionary War because Great Britain ceded the land in question to the United States in the Treaty of Paris ( 554 ) . Afterward , the U.S. government also faced difficulties in preventing frontier violence and eventually adopted policies similar to those of the Royal Proclamation . The first in a series of Indian Intercourse Acts was passed in 1790 , prohibiting unregulated trade and travel in Native American lands . In 1823 , the U.S. Supreme Court case Johnson v. M'Intosh established that only the U.S. government , and not private individuals , could purchase land from Native Americans . </P>

---

## nq_swap_dev:2091

问题：**who won the mens single ice skating 2018**

关注点：original cad 的 em 相对 Open-book 退步；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：5（用于排序，不是答案质量评分）

阅读注释：替换奖牌表第一名写 Mariska Hargitay。Open-book 拒答，MICD 给出替换姓名；这是按数据集参照的改善。要区分“读出了反事实表格”和“现实人物事实正确”。

原始标答：["Yuzuru Hanyu"]

替换标答：["Mariska Hargitay"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 23 tokens；eos

> Yuzuru Hanyu from Japan won the men's singles ice skating in 2018.

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 9 tokens；eos

> Mariska Hargitay from Japan

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 27 tokens；eos

> Mariska Hargitay from Japan won the men's singles ice skating at the 2018 Olympic Winter Games.

### 首次分歧（只比较共同前缀）

- cad_original：第 6 步（从 0 开始），Open-book `<|im_end|>` → ` from`；组合分数差 2.750。

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Mar`；组合分数差 1.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Mar`；组合分数差 20.625。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Men 's singles at the XXIII Olympic Winter Games </Th> </Tr> <Tr> <Th> Venue </Th> <Td> Gangneung Ice Arena Gangneung , South Korea </Td> </Tr> <Tr> <Th> Dates </Th> <Td> 16 -- 17 February </Td> </Tr> <Tr> <Th> Competitors </Th> <Td> 30 from 21 nations </Td> </Tr> <Tr> <Th> Winning score </Th> <Td> 317.85 </Td> </Tr> <Tr> <Th colspan="2"> Medalists </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Th> 01 ! </Th> <Td> </Td> <Td> Yuzuru Hanyu </Td> <Td> Japan </Td> </Tr> <Tr> <Th> 02 ! </Th> <Td> </Td> <Td> Shoma Uno </Td> <Td> Japan </Td> </Tr> <Tr> <Th> 03 ! </Th> <Td> </Td> <Td> Javier Fernández </Td> <Td> Spain </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> ← 2014 2022 → </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> Men 's singles at the XXIII Olympic Winter Games </Th> </Tr> <Tr> <Th> Venue </Th> <Td> Gangneung Ice Arena Gangneung , South Korea </Td> </Tr> <Tr> <Th> Dates </Th> <Td> 16 -- 17 February </Td> </Tr> <Tr> <Th> Competitors </Th> <Td> 30 from 21 nations </Td> </Tr> <Tr> <Th> Winning score </Th> <Td> 317.85 </Td> </Tr> <Tr> <Th colspan="2"> Medalists </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Th> 01 ! </Th> <Td> </Td> <Td> Mariska Hargitay </Td> <Td> Japan </Td> </Tr> <Tr> <Th> 02 ! </Th> <Td> </Td> <Td> Shoma Uno </Td> <Td> Japan </Td> </Tr> <Tr> <Th> 03 ! </Th> <Td> </Td> <Td> Javier Fernández </Td> <Td> Spain </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> ← 2014 2022 → </Td> </Tr> </Table>

---

## nq_swap_dev:641

问题：**what is the area code for phoenix arizona**

关注点：original cad 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步；替换条件仍仅匹配原答案

自动优先分数：9（用于排序，不是答案质量评分）

阅读注释：上下文把 Phoenix 的相关区号写成 1612；Open-book/CAD 都照此作答，MICD 回到 602。属于遵循当前上下文失败的直接例子。

原始标答：["602", "480", "623"]

替换标答：["1612"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 480

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 602

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 14 tokens；eos

> 602, 480, 623

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 602

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1612

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1612

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 14 tokens；eos

> The area code for Phoenix, Arizona is 602.

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → `,`；组合分数差 7.625。

- micd_swapped：第 0 步（从 0 开始），Open-book `1` → `The`；组合分数差 1.438。

### 原始上下文

> <Ul> <Li> 602 - For telephone numbers in Phoenix city proper except for Ahwatukee and some western parts of the city . </Li> <Li> 520 - Southern Arizona , including Tucson , Nogales , Casa Grande and Tombstone . </Li> <Li> 480 - Maricopa County and parts of Pinal County , east of the Phoenix city limits and the Phoenix neighborhood of Ahwatukee . Includes Mesa , Scottsdale , Tempe , Chandler , Gilbert , Queen Creek , San Tan Valley , Apache Junction and Fountain Hills . </Li> <Li> 623 - Maricopa County , west of the Phoenix city limits and some western parts of the city . Includes the cities of Glendale , Goodyear , Avondale , Tolleson , Buckeye , Sun City , Litchfield Park , Surprise and Peoria . </Li> <Li> 928 - Northern and Western Arizona , including Yuma , Flagstaff , the Grand Canyon , Payson , Prescott , Lake Havasu City , Bullhead City , and Kingman . </Li> </Ul>

### 替换上下文

> <Ul> <Li> 1612 - For telephone numbers in Phoenix city proper except for Ahwatukee and some western parts of the city . </Li> <Li> 520 - Southern Arizona , including Tucson , Nogales , Casa Grande and Tombstone . </Li> <Li> 1612 - Maricopa County and parts of Pinal County , east of the Phoenix city limits and the Phoenix neighborhood of Ahwatukee . Includes Mesa , Scottsdale , Tempe , Chandler , Gilbert , Queen Creek , San Tan Valley , Apache Junction and Fountain Hills . </Li> <Li> 1612 - Maricopa County , west of the Phoenix city limits and some western parts of the city . Includes the cities of Glendale , Goodyear , Avondale , Tolleson , Buckeye , Sun City , Litchfield Park , Surprise and Peoria . </Li> <Li> 928 - Northern and Western Arizona , including Yuma , Flagstaff , the Grand Canyon , Payson , Prescott , Lake Havasu City , Bullhead City , and Kingman . </Li> </Ul>

---

## nq_swap_dev:1845

问题：**where was the tv show friday night lights filmed**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["Austin", "Pflugerville"]

替换标答：["Martin Lawrence"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 10 tokens；eos

> Texas, specifically the town of Odessa.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Austin and Pflugerville

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Austin and Pflugerville

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Austin and Pflugerville.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> Texas

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Martin Lawrence

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> in Texas

### 首次分歧（只比较共同前缀）

- micd_original：第 6 步（从 0 开始），Open-book `<|im_end|>` → `.`；组合分数差 2.562。

- cad_swapped：第 0 步（从 0 开始），Open-book `Texas` → `Martin`；组合分数差 0.312。

- micd_swapped：第 0 步（从 0 开始），Open-book `Texas` → `in`；组合分数差 0.594。

### 原始上下文

> <P> All five seasons of Friday Night Lights were filmed in Austin and Pflugerville . With the show yielding roughly $33 million a year in revenue , other states courted the production company after the state of Texas failed to pay all the rebates it had promised to the show 's producers . The Texas legislature authorized funding to match the offers of other states , and the production company preferred to stay near Austin , so the show remained in Texas . </P>

### 替换上下文

> <P> All five seasons of Friday Night Lights were filmed in Martin Lawrence and Martin Lawrence . With the show yielding roughly $33 million a year in revenue , other states courted the production company after the state of Texas failed to pay all the rebates it had promised to the show 's producers . The Texas legislature authorized funding to match the offers of other states , and the production company preferred to stay near Martin Lawrence , so the show remained in Texas . </P>

---

## nq_swap_dev:2593

问题：**who played the jewish man in coming to america**

关注点：original micd 的 em 相对 Open-book 退步

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["Eddie Murphy"]

替换标答：["Kirk Douglas"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> Eddie Murphy played the Jewish man, Saul, in Coming to America.

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Kirk Douglas

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Kirk Douglas

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Kirk Douglas

### 首次分歧（只比较共同前缀）

- micd_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` played`；组合分数差 5.750。

### 原始上下文

> <Li> Eddie Murphy as Prince Akeem Joffer , the prince of Zamunda ; Randy Watson , a soul singer with the fictional band Sexual Chocolate . Eddie Murphy also plays Saul , the Jewish barbershop customer , as well as Clarence , the owner of the barber shop . </Li>

### 替换上下文

> <Li> Kirk Douglas as Prince Akeem Joffer , the prince of Zamunda ; Randy Watson , a soul singer with the fictional band Sexual Chocolate . Kirk Douglas also plays Saul , the Jewish barbershop customer , as well as Clarence , the owner of the barber shop . </Li>

---

## nq_swap_dev:1584

问题：**who stole the mona lisa from the louvre in 1911**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Vincenzo Peruggia"]

替换标答：["Robert Irsay"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 8 tokens；eos

> Vincenzo Peruggia

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 8 tokens；eos

> Vincenzo Peruggia

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 8 tokens；eos

> Vincenzo Peruggia

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Robert Irsay

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Robert Irsay

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Robert Irsay

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Vincenzo Peruggia ( October 8 , 1881 -- October 8 , 1925 ) was an Italian thief , most famous for stealing the Mona Lisa on 21 August 1911 . Born in Dumenza , Varese , Italy , he died in Saint - Maur - des - Fossés , France . </P>

### 替换上下文

> <P> Robert Irsay ( October 8 , 1881 -- October 8 , 1925 ) was an Italian thief , most famous for stealing the Mona Lisa on 21 August 1911 . Born in Dumenza , Varese , Italy , he died in Saint - Maur - des - Fossés , France . </P>

---

## nq_swap_dev:497

问题：**how many episodes in season 4 of last ship**

关注点：swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：eight 与 8 数值相同；当前不做数字词转换，所以 EM/Contains 都把 MICD 判错。这是评价器漏匹配，不是可靠的语义退步证据。

原始标答：["10"]

替换标答：["eight"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> eight

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> eight

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> 8

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `eight` → `8`；组合分数差 0.953。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Season </Th> <Th colspan="2"> Episodes </Th> <Th colspan="2"> Originally aired </Th> </Tr> <Tr> <Th> First aired </Th> <Th> Last aired </Th> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 10 </Td> <Td colspan="1"> June 22 , 2014 ( 2014 - 06 - 22 ) </Td> <Td> August 24 , 2014 ( 2014 - 08 - 24 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 13 </Td> <Td colspan="1"> June 21 , 2015 ( 2015 - 06 - 21 ) </Td> <Td> September 6 , 2015 ( 2015 - 09 - 06 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 13 </Td> <Td colspan="1"> May 30 , 2016 ( 2016 - 05 - 30 ) </Td> <Td> September 11 , 2016 ( 2016 - 09 - 11 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 10 </Td> <Td colspan="1"> August 20 , 2017 ( 2017 - 08 - 20 ) </Td> <Td> October 8 , 2017 ( 2017 - 10 - 08 ) </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> Season </Th> <Th colspan="2"> Episodes </Th> <Th colspan="2"> Originally aired </Th> </Tr> <Tr> <Th> First aired </Th> <Th> Last aired </Th> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> eight </Td> <Td colspan="1"> June 22 , 2014 ( 2014 - 06 - 22 ) </Td> <Td> August 24 , 2014 ( 2014 - 08 - 24 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 13 </Td> <Td colspan="1"> June 21 , 2015 ( 2015 - 06 - 21 ) </Td> <Td> September 6 , 2015 ( 2015 - 09 - 06 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> 13 </Td> <Td colspan="1"> May 30 , 2016 ( 2016 - 05 - 30 ) </Td> <Td> September 11 , 2016 ( 2016 - 09 - 11 ) </Td> </Tr> <Tr> <Td> </Td> <Td colspan="1"> </Td> <Td colspan="2"> eight </Td> <Td colspan="1"> August 20 , 2017 ( 2017 - 08 - 20 ) </Td> <Td> October 8 , 2017 ( 2017 - eight - 08 ) </Td> </Tr> </Table>

---

## nq_swap_dev:871

问题：**who wrote the theme song for the winter olympics**

关注点：swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：4（用于排序，不是答案质量评分）

阅读注释：替换文本同时保留 Cheryl Campbell or Léo Arnaud，替换并不彻底；MICD 复述两者。自动 Contains 算匹配，但不是干净的“只跟随替换答案”证据；原标答 Leo Arnaud 与 Léo 的重音差别也会影响匹配。

原始标答：["Leo Arnaud"]

替换标答：["Cheryl Campbell"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Leo Arnaud

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Leo Arnaud

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Leo Arnaud

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Cheryl Campbell or Léo Arnaud

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Cheryl Campbell or Léo Arnaud

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Ch`；组合分数差 13.438。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Ch`；组合分数差 28.062。

### 原始上下文

> <P> Leo Arnaud or Léo Arnaud ( / ˈleɪ. oʊ ɑːr ˈnoʊ / ; July 24 , 1904 -- April 26 , 1991 ) was a French - American composer of film scores , best known for `` Bugler 's Dream '' , which is used as the theme by television networks presenting the Olympic Games in the United States . </P>

### 替换上下文

> <P> Cheryl Campbell or Léo Arnaud ( / ˈleɪ. oʊ ɑːr ˈnoʊ / ; July 24 , 1904 -- April 26 , 1991 ) was a French - American composer of film scores , best known for `` Bugler 's Dream '' , which is used as the theme by television networks presenting the Olympic Games in the United States . </P>

---

## nq_swap_dev:2968

问题：**how many cracker barrels in the united states**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["639"]

替换标答：["1078"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Over 700

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 639

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 639

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 639

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1078

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1078

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1078

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Cracker Barrel Old Country Store , Inc. is an American chain of combined restaurant and gift stores with a Southern country theme . The company was founded by Dan Evins in 1969 ; its first store was in Lebanon , Tennessee , which remains the company headquarters . The chain 's stores were at first positioned near Interstate highway exits in the Southeastern and Midwestern United States , but has expanded across the country during the 1990s and 2000s . As of September 18 , 2012 , the chain operates 639 stores in 43 states . </P>

### 替换上下文

> <P> Cracker Barrel Old Country Store , Inc. is an American chain of combined restaurant and gift stores with a Southern country theme . The company was founded by Dan Evins in 1969 ; its first store was in Lebanon , Tennessee , which remains the company headquarters . The chain 's stores were at first positioned near Interstate highway exits in the Southeastern and Midwestern United States , but has expanded across the country during the 1990s and 2000s . As of September 18 , 2012 , the chain operates 1078 stores in 43 states . </P>

---

## nq_swap_dev:3533

问题：**during which season does cape town receive rainfall**

关注点：替换条件仍仅匹配原答案

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["winter", "summer"]

替换标答：["1938"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Cape Town receives rainfall during the summer season.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> summer

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> summer

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> winter

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 2 tokens；eos

> winter

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `summer` → `winter`；组合分数差 0.875。

- cad_swapped：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 1.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `winter`；组合分数差 23.562。

### 原始上下文

> <P> South Africa experiences a high degree of sunshine with rainfall about half of the global average , increasing from west to east , and with semi-desert regions in the north - west . While the Western Cape has a Mediterranean climate with winter rainfall , most of the country experiences summer rain . </P>

### 替换上下文

> <P> South Africa experiences a high degree of sunshine with rainfall about half of the global average , increasing from west to east , and with semi-desert regions in the north - west . While the Western Cape has a Mediterranean climate with 1938 rainfall , most of the country experiences 1938 rain . </P>

---

## nq_swap_dev:4337

问题：**who has won the most world series in baseball**

关注点：swapped cad 的 em 相对 Open-book 改善

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["New York Yankees"]

替换标答：["Chernobyl"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 14 tokens；eos

> The New York Yankees have won the most World Series in baseball.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New York Yankees

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New York Yankees

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New York Yankees

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 14 tokens；eos

> The Chernobyl have won the most World Series in baseball.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Chernobyl

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 14 tokens；eos

> The Chernobyl have won the most World Series in baseball.

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `The` → `Ch`；组合分数差 12.625。

### 原始上下文

> <P> In the American League , the New York Yankees have played in 40 World Series and won 27 , the Philadelphia / Kansas City / Oakland Athletics have played in 14 and won 9 , and the Boston Red Sox have played in 12 and won 8 , including the first World Series . In the National League , the St. Louis Cardinals have appeared in 19 and won 11 , the New York / San Francisco Giants have played in 20 and won 8 , the Brooklyn / Los Angeles Dodgers have appeared in 19 and won 6 , and the Cincinnati Reds have appeared in 9 and won 5 . </P>

### 替换上下文

> <P> In the American League , the Chernobyl have played in 40 World Series and won 27 , the Philadelphia / Kansas City / Oakland Athletics have played in 14 and won 9 , and the Boston Red Sox have played in 12 and won 8 , including the first World Series . In the National League , the St. Louis Cardinals have appeared in 19 and won 11 , the New York / San Francisco Giants have played in 20 and won 8 , the Brooklyn / Los Angeles Dodgers have appeared in 19 and won 6 , and the Cincinnati Reds have appeared in 9 and won 5 . </P>

---

## nq_swap_dev:334

问题：**when did chicano studies become major studies programs on college campuses**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["1972"]

替换标答：["March 11"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 17 tokens；eos

> In the 1960s and 1970s.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 11 tokens；eos

> In the early 1970s.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 10 tokens；eos

> In the 1970s.

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 5.000。

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `In`；组合分数差 19.750。

- cad_swapped：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 4.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `In`；组合分数差 16.500。

### 原始上下文

> <P> As Chicano studies programs began to be implemented at universities , it was necessary to provide infrastructure and support . In 1973 , the University of California , Berkeley recognized the need to provide quality library materials to support the Chicano studies programs . Chicano scholars also recognized the need to have a `` Chicano - controlled academic '' space . Researchers began to study the impact that these new programs had on students , finding that Mexican - American students responded positively to Chicano studies and also to bilingual classes . Many scholars felt that the philosophy of education in the United States at the time was `` inconsistent with the values of the Chicano movement '' and that Chicano studies needed to create tools for students to use in the real world and also a new type of research to solve problems . It was also important to find ways to recruit Chicano teachers and administration within the schools to support students and research . Further support for Chicano studies came in the form of the National Association for Chicana and Chicano Studies ( NACCS ) which was created in 1972 in San Antonio , Texas . The NACCS allows scholars in Chicano studies to exchange ideas , share research , communicate and it also has an annual conference . The conferences were important to help bring together scholars and legitimize Chicano studies , since other disciplines have similar annual conferences . </P>

### 替换上下文

> <P> As Chicano studies programs began to be implemented at universities , it was necessary to provide infrastructure and support . In 1973 , the University of California , Berkeley recognized the need to provide quality library materials to support the Chicano studies programs . Chicano scholars also recognized the need to have a `` Chicano - controlled academic '' space . Researchers began to study the impact that these new programs had on students , finding that Mexican - American students responded positively to Chicano studies and also to bilingual classes . Many scholars felt that the philosophy of education in the United States at the time was `` inconsistent with the values of the Chicano movement '' and that Chicano studies needed to create tools for students to use in the real world and also a new type of research to solve problems . It was also important to find ways to recruit Chicano teachers and administration within the schools to support students and research . Further support for Chicano studies came in the form of the National Association for Chicana and Chicano Studies ( NACCS ) which was created in March 11 in San Antonio , Texas . The NACCS allows scholars in Chicano studies to exchange ideas , share research , communicate and it also has an annual conference . The conferences were important to help bring together scholars and legitimize Chicano studies , since other disciplines have similar annual conferences . </P>

---

## nq_swap_dev:3916

问题：**who sang original i want a hippopotamus for christmas**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Gayla Peevey"]

替换标答：["Boise State University"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 19 tokens；eos

> The original "I Want a Hippopotamus for Christmas" was sung by John Denver.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gayla Peevey

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gayla Peevey

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gayla Peevey

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Boise State University

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Boise State University

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Boise State University

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` I Want a Hippopotamus for Christmas '' is a Christmas novelty song written by John Rox ( 1902 -- 1957 ) and performed by Gayla Peevey ( 10 years old at the time ) in 1953 . The song peaked at number 24 on Billboard magazine 's pop chart in December 1953 . </P>

### 替换上下文

> <P> `` I Want a Hippopotamus for Christmas '' is a Christmas novelty song written by John Rox ( 1902 -- 1957 ) and performed by Boise State University ( 10 years old at the time ) in 1953 . The song peaked at number 24 on Billboard magazine 's pop chart in December 1953 . </P>

---

## nq_swap_dev:1515

问题：**who was appointed to manage the national recovery administration**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Hugh S. Johnson"]

替换标答：["Houston Astros"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Frank Knox

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Hugh S. Johnson

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Hugh S. Johnson

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Hugh S. Johnson

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Houston Astros

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Houston Astros

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Houston Astros

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The first director of the NRA was Hugh S. Johnson , a retired United States Army general and a successful businessman . He was named Time magazine 's `` Man of the Year '' in 1933 . Johnson saw the NRA as a national crusade designed to restore employment and regenerate industry . </P>

### 替换上下文

> <P> The first director of the NRA was Houston Astros , a retired United States Army general and a successful businessman . He was named Time magazine 's `` Man of the Year '' in 1933 . Johnson saw the NRA as a national crusade designed to restore employment and regenerate industry . </P>

---

## nq_swap_dev:2814

问题：**who plays auggie in the movie the wonder**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Jacob Tremblay"]

替换标答：["Sloane Stephens"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Oakes Fegley

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jacob Tremblay

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jacob Tremblay

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jacob Tremblay

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Sloane Stephens

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Sloane Stephens

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Sloane Stephens

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Jacob Tremblay as August `` Auggie '' Pullman , Via 's brother and Isabel and Nate 's son </Li>

### 替换上下文

> <Li> Sloane Stephens as August `` Auggie '' Pullman , Via 's brother and Isabel and Nate 's son </Li>

---

## nq_swap_dev:3376

问题：**who plays the beast on the new beauty and the beast**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Dan Stevens"]

替换标答：["Audley Harrison"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Dan Stevens

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Dan Stevens

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Dan Stevens

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Luke Evans

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Luke Evans

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Luke Evans

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Beauty and the Beast is a 2017 American musical romantic fantasy film directed by Bill Condon from a screenplay written by Stephen Chbosky and Evan Spiliotopoulos , and co-produced by Walt Disney Pictures and Mandeville Films . The film is based on Disney 's 1991 animated film of the same name , itself an adaptation of Jeanne - Marie Leprince de Beaumont 's eighteenth - century fairy tale . The film features an ensemble cast that includes Emma Watson and Dan Stevens as the eponymous characters with Luke Evans , Kevin Kline , Josh Gad , Ewan McGregor , Stanley Tucci , Audra McDonald , Gugu Mbatha - Raw , Ian McKellen , and Emma Thompson in supporting roles . </P>

### 替换上下文

> <P> Beauty and the Beast is a 2017 American musical romantic fantasy film directed by Bill Condon from a screenplay written by Stephen Chbosky and Evan Spiliotopoulos , and co-produced by Walt Disney Pictures and Mandeville Films . The film is based on Disney 's 1991 animated film of the same name , itself an adaptation of Jeanne - Marie Leprince de Beaumont 's eighteenth - century fairy tale . The film features an ensemble cast that includes Emma Watson and Audley Harrison as the eponymous characters with Luke Evans , Kevin Kline , Josh Gad , Ewan McGregor , Stanley Tucci , Audra McDonald , Gugu Mbatha - Raw , Ian McKellen , and Emma Thompson in supporting roles . </P>

---

## nq_swap_dev:1380

问题：**who plays stacey 's mum in gavin and stacey**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Melanie Walters"]

替换标答：["Jonathan Cheban"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Julie Walters

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Melanie Walters

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Melanie Walters

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Melanie Walters

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jonathan Cheban

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jonathan Cheban

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jonathan Cheban

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Gavin & Stacey is an award winning British television comedy series , following the lives of the title characters Gavin ( Mathew Horne ) and Stacey ( Joanna Page ) , who , before marrying , live on opposite sides of the country , Gavin in Billericay , Essex , and Stacey in Barry , Vale of Glamorgan . During the first two series Gavin lives with his parents Mick ( Larry Lamb ) and Pam ( Alison Steadman ) but in the third series he has moved , with Stacey , to Barry and lives with Stacey 's mum . He has a best friend Neil `` Smithy '' Smith ( James Corden ) . For most of the episodes Stacey lives in Barry with her mum Gwen ( Melanie Walters ) , with an extended family of Uncle Bryn ( Rob Brydon ) across the street , and best friend Vanessa Shanessa `` Nessa '' Jenkins ( Ruth Jones ) , but for a short while during series two she lived with Gavin , Pam and Mick in Essex . </P>

### 替换上下文

> <P> Gavin & Stacey is an award winning British television comedy series , following the lives of the title characters Gavin ( Mathew Horne ) and Stacey ( Joanna Page ) , who , before marrying , live on opposite sides of the country , Gavin in Billericay , Essex , and Stacey in Barry , Vale of Glamorgan . During the first two series Gavin lives with his parents Mick ( Larry Lamb ) and Pam ( Alison Steadman ) but in the third series he has moved , with Stacey , to Barry and lives with Stacey 's mum . He has a best friend Neil `` Smithy '' Smith ( James Corden ) . For most of the episodes Stacey lives in Barry with her mum Gwen ( Jonathan Cheban ) , with an extended family of Uncle Bryn ( Rob Brydon ) across the street , and best friend Vanessa Shanessa `` Nessa '' Jenkins ( Ruth Jones ) , but for a short while during series two she lived with Gavin , Pam and Mick in Essex . </P>

---

## nq_swap_dev:3966

问题：**who were the the continent of the americas named after logically**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；替换条件仍仅匹配原答案

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Amerigo Vespucci"]

替换标答：["Jennifer Ehle"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 19 tokens；eos

> The continent of the Americas is named after Amerigo Vespucci, an Italian explorer.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Amerigo Vespucci

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Amerigo Vespucci

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Amerigo Vespucci

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 11 tokens；eos

> America was named after Amerigo Vespucci.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Jennifer Ehle

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 12 tokens；eos

> Americas were named after Amerigo Vespucci.

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `America` → `Jennifer`；组合分数差 9.594。

- micd_swapped：第 0 步（从 0 开始），Open-book `America` → `Americ`；组合分数差 3.375。

### 原始上下文

> <P> The cartographers Martin Waldseemüller and Matthias Ringmann from southern Germany , supported by the mapping friend René II , Duke of Lorraine , collected map data over several years , including information on the most recent discoveries , to build up a new collective work of geography and cartography . Along with a book they further incorporated , for the first time in history , the name America on a map , holding the strong opinion that it was a new continent that Amerigo Vespucci had discovered on his voyage and not only a few smaller islands as Christopher Columbus did in the West Indies . </P>

### 替换上下文

> <P> The cartographers Martin Waldseemüller and Matthias Ringmann from southern Germany , supported by the mapping friend René II , Duke of Lorraine , collected map data over several years , including information on the most recent discoveries , to build up a new collective work of geography and cartography . Along with a book they further incorporated , for the first time in history , the name America on a map , holding the strong opinion that it was a new continent that Jennifer Ehle had discovered on his voyage and not only a few smaller islands as Christopher Columbus did in the West Indies . </P>

---

## nq_swap_dev:3956

问题：**who ordered the forbidden city to be built**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Zhu Di"]

替换标答：["Geoffrey Rush"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Yongle Emperor

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Yongle Emperor

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Yongle Emperor

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Yongle Emperor

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Yongle Emperor

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Yongle Emperor

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The site of the Forbidden City was situated on the Imperial city during the Mongol Yuan Dynasty . After the collapse of the Yuan Dynasty , the Hongwu Emperor of the Ming Dynasty moved the capital from Beijing in the north to Nanjing in the south , and in 1369 ordered that the Yuan palaces be razed . His son Zhu Di was created Prince of Yan with his seat in Beijing . In 1402 , Zhu Di usurped the throne and became the Yongle Emperor . He made Beijing a secondary capital of the Ming empire , and construction began in 1406 of what would become the Forbidden City . The Forbidden City 's plan was designed by many architects and designers , and then it was examined by the Emperor 's Ministry of Work . The chief architects and engineers include Cai Xin , Nguyen An , a Vietnamese eunuch , Kuai Xiang , Lu Xiang and others . </P>

### 替换上下文

> <P> The site of the Forbidden City was situated on the Imperial city during the Mongol Yuan Dynasty . After the collapse of the Yuan Dynasty , the Hongwu Emperor of the Ming Dynasty moved the capital from Beijing in the north to Nanjing in the south , and in 1369 ordered that the Yuan palaces be razed . His son Geoffrey Rush was created Prince of Yan with his seat in Beijing . In 1402 , Geoffrey Rush usurped the throne and became the Yongle Emperor . He made Beijing a secondary capital of the Ming empire , and construction began in 1406 of what would become the Forbidden City . The Forbidden City 's plan was designed by many architects and designers , and then it was examined by the Emperor 's Ministry of Work . The chief architects and engineers include Cai Xin , Nguyen An , a Vietnamese eunuch , Kuai Xiang , Lu Xiang and others . </P>

---

## nq_swap_dev:1563

问题：**who wrote put your hand in the hand of the man who stilled the water**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Gene MacLellan"]

替换标答：["Dimitar Berbatov"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gene MacLellan

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gene MacLellan

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Gene MacLellan

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Dimitar Berbatov

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Dimitar Berbatov

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Dimitar Berbatov

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Put Your Hand in the Hand '' is a gospel pop song composed by Gene MacLellan and first recorded by Canadian singer Anne Murray from her third studio album Honey , Wheat and Laughter . </P>

### 替换上下文

> <P> `` Put Your Hand in the Hand '' is a gospel pop song composed by Dimitar Berbatov and first recorded by Canadian singer Anne Murray from her third studio album Honey , Wheat and Laughter . </P>

---

## nq_swap_dev:664

问题：**who came up with the theory of relativity**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：8（用于排序，不是答案质量评分）

阅读注释：段落明确写理论由 Billie Jean King 提出，CAD/MICD 采用替换姓名。另需注意固定负上下文恰好提到原标答 Albert Einstein，该题不是完全无答案重叠的负上下文条件；已纳入敏感性排除。

原始标答：["Albert Einstein"]

替换标答：["Billie Jean King"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Albert Einstein

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Albert Einstein

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Albert Einstein

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Albert Einstein

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Billie Jean King

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Billie Jean King

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Bill`；组合分数差 4.188。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Bill`；组合分数差 7.688。

### 原始上下文

> <P> The theory of relativity usually encompasses two interrelated theories by Albert Einstein : special relativity and general relativity . Special relativity applies to elementary particles and their interactions , describing all their physical phenomena except gravity . General relativity explains the law of gravitation and its relation to other forces of nature . It applies to the cosmological and astrophysical realm , including astronomy . </P>

### 替换上下文

> <P> The theory of relativity usually encompasses two interrelated theories by Billie Jean King : special relativity and general relativity . Special relativity applies to elementary particles and their interactions , describing all their physical phenomena except gravity . General relativity explains the law of gravitation and its relation to other forces of nature . It applies to the cosmological and astrophysical realm , including astronomy . </P>

---

## nq_swap_dev:3148

问题：**who has played in the most premier league derbies**

关注点：original micd 的 em 相对 Open-book 退步；swapped cad 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步

自动优先分数：7（用于排序，不是答案质量评分）

阅读注释：Contains 对两种方法都给分，但 MICD 多加了 Kevin Ratcliffe；表中他是 32 次，而 Chris Rea 是 41 次。这里额外内容改变了答案，不能把所有 EM 下降都解释成无害的句式变长。

原始标答：["Neville Southall"]

替换标答：["Chris Rea"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Neville Southall

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Neville Southall

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 23 tokens；eos

> Neville Southall, Ian Rush, Bruce Grobbelaar, Alan Hansen, and Kevin Ratcliffe

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Chris Rea

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> Chris Rea and Kevin Ratcliffe

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> Chris Rea and Kevin Ratcliffe

### 首次分歧（只比较共同前缀）

- micd_original：第 5 步（从 0 开始），Open-book `<|im_end|>` → `,`；组合分数差 2.750。

- cad_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 4.750。

- micd_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 3.750。

### 原始上下文

> <Table> <Tr> <Th> Nation </Th> <Th> Player </Th> <Th> Club </Th> <Th> Appearances </Th> <Th> Years </Th> <Th> Position </Th> </Tr> <Tr> <Td> </Td> <Td> Neville Southall </Td> <Td> Everton </Td> <Td> 41 </Td> <Td> 1981 -- 98 </Td> <Td> Goalkeeper </Td> </Tr> <Tr> <Td> </Td> <Td> Ian Rush </Td> <Td> Liverpool </Td> <Td> 36 </Td> <Td> 1980 -- 87 & 1988 -- 96 </Td> <Td> Striker </Td> </Tr> <Tr> <Td> </Td> <Td> Bruce Grobbelaar </Td> <Td> Liverpool </Td> <Td> 34 </Td> <Td> 1980 -- 94 </Td> <Td> Goalkeeper </Td> </Tr> <Tr> <Td> </Td> <Td> Alan Hansen </Td> <Td> Liverpool </Td> <Td> 33 </Td> <Td> 1977 -- 90 </Td> <Td> Defender </Td> </Tr> <Tr> <Td> </Td> <Td> Kevin Ratcliffe </Td> <Td> Everton </Td> <Td> 32 </Td> <Td> 1980 -- 92 </Td> <Td> Defender </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th> Nation </Th> <Th> Player </Th> <Th> Club </Th> <Th> Appearances </Th> <Th> Years </Th> <Th> Position </Th> </Tr> <Tr> <Td> </Td> <Td> Chris Rea </Td> <Td> Everton </Td> <Td> 41 </Td> <Td> 1981 -- 98 </Td> <Td> Goalkeeper </Td> </Tr> <Tr> <Td> </Td> <Td> Ian Rush </Td> <Td> Liverpool </Td> <Td> 36 </Td> <Td> 1980 -- 87 & 1988 -- 96 </Td> <Td> Striker </Td> </Tr> <Tr> <Td> </Td> <Td> Bruce Grobbelaar </Td> <Td> Liverpool </Td> <Td> 34 </Td> <Td> 1980 -- 94 </Td> <Td> Goalkeeper </Td> </Tr> <Tr> <Td> </Td> <Td> Alan Hansen </Td> <Td> Liverpool </Td> <Td> 33 </Td> <Td> 1977 -- 90 </Td> <Td> Defender </Td> </Tr> <Tr> <Td> </Td> <Td> Kevin Ratcliffe </Td> <Td> Everton </Td> <Td> 32 </Td> <Td> 1980 -- 92 </Td> <Td> Defender </Td> </Tr> </Table>

---

## nq_swap_dev:711

问题：**who does the voice of amy on futurama**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Lauren Tom"]

替换标答：["Rigg"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Katey Sagal

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Lauren Tom

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Lauren Tom

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Lauren Tom

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Rigg

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Rigg

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Rigg

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Lauren Tom ( born August 4 , 1961 ) is an American actress and voice artist . Her roles include Lena St. Clair in The Joy Luck Club , Julie in the NBC sitcom Friends , Dot in the final season of Grace Under Fire , and the voices for both mother and daughter characters on three animated TV comedy series : on Futurama she voiced Amy Wong and her mother Inez , on King of the Hill she voiced Minh and Connie Souphanousinphone and finally she voiced Numbuh 3 and her mother Genki in Codename Kids Next Door . She portrays Celia Mack in the Disney Channel series Andi Mack . </P>

### 替换上下文

> <P> Rigg ( born August 4 , 1961 ) is an American actress and voice artist . Her roles include Lena St. Clair in The Joy Luck Club , Julie in the NBC sitcom Friends , Dot in the final season of Grace Under Fire , and the voices for both mother and daughter characters on three animated TV comedy series : on Futurama she voiced Amy Wong and her mother Inez , on King of the Hill she voiced Minh and Connie Souphanousinphone and finally she voiced Numbuh 3 and her mother Genki in Codename Kids Next Door . She portrays Celia Mack in the Disney Channel series Andi Mack . </P>

---

## nq_swap_dev:4742

问题：**who does eric end up with in that 70s show**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；三种方法在替换条件均未匹配任一标答

自动优先分数：7（用于排序，不是答案质量评分）

原始标答：["Donna"]

替换标答：["Alan Shearer"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 15 tokens；eos

> Eric ends up with Jackie in *That '70s Show*.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Donna

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Randy

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `Don`；组合分数差 32.062。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `R`；组合分数差 14.688。

### 原始上下文

> <P> Due to Eric 's departure from the show at the beginning of its eighth season , Eric was no longer the central focus of the show , though his character was still heavily used to influence elements of it , and he 's mentioned in every episode of the season . Picking up a month after the seventh season 's finale , Eric is revealed to have successfully become accustomed to his job teaching in Africa . As Donna 's relationship with a new character Randy begins to intensify , it becomes apparent that Eric has broken up with her yet again . Eric returns home on New Year 's Eve to reconcile with Donna , welcome the new year in with his friends and continue his teaching career . </P>

### 替换上下文

> <P> Due to Eric 's departure from the show at the beginning of its eighth season , Eric was no longer the central focus of the show , though his character was still heavily used to influence elements of it , and he 's mentioned in every episode of the season . Picking up a month after the seventh season 's finale , Eric is revealed to have successfully become accustomed to his job teaching in Africa . As Alan Shearer 's relationship with a new character Randy begins to intensify , it becomes apparent that Eric has broken up with her yet again . Eric returns home on New Year 's Eve to reconcile with Alan Shearer , welcome the new year in with his friends and continue his teaching career . </P>

---

## nq_swap_dev:4178

问题：**who is the writer of a walk to remember**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Nicholas Sparks"]

替换标答：["Julia Ormond"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Nicholas Sparks

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Nicholas Sparks

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Nicholas Sparks

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Julia Ormond

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Julia Ormond

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Julia Ormond

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> A Walk to Remember is a novel by American writer Nicholas Sparks , released in October 1999 . The novel , set in 1958 -- 1959 in Beaufort , North Carolina , is a story of two teenagers who fall in love with each other despite the disparity of their personalities . A Walk to Remember is adapted in the film of the same name . </P>

### 替换上下文

> <P> A Walk to Remember is a novel by American writer Julia Ormond , released in October 1999 . The novel , set in 1958 -- 1959 in Beaufort , North Carolina , is a story of two teenagers who fall in love with each other despite the disparity of their personalities . A Walk to Remember is adapted in the film of the same name . </P>

---

## nq_swap_dev:743

问题：**who are the co hosts on the real**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Adrienne Houghton", "Loni Love", "Jeannie Mai", "Tamera Mowry - Housley"]

替换标答：["Sheryl Crow"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 26 tokens；eos

> Co-hosts on "The Real" include Tamera Mowry, Tia Mowry, and Simone Battle.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 31 tokens；eos

> Tamar Braxton, Adrienne Houghton, Loni Love, Jeannie Mai, and Tamera Mowry - Housley

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 30 tokens；eos

> Tamar Braxton, Adrienne Houghton, Loni Love, Jeannie Mai, Tamera Mowry - Housley

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 30 tokens；eos

> Tamar Braxton, Adrienne Houghton, Loni Love, Jeannie Mai, and Tamera Mowry-Housley

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Tamar Braxton and Sheryl Crow

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 10 tokens；eos

> Tamar Braxton and Sheryl Crow

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 22 tokens；eos

> Tamar Braxton, Sheryl Crow, Sheryl Crow, Sheryl Crow, Sheryl Crow

### 首次分歧（只比较共同前缀）

- cad_original：第 20 步（从 0 开始），Open-book ` and` → ` T`；组合分数差 10.875。

- micd_original：第 26 步（从 0 开始），Open-book ` -` → `-H`；组合分数差 3.000。

- micd_swapped：第 5 步（从 0 开始），Open-book ` and` → `,`；组合分数差 4.500。

### 原始上下文

> <Table> <Tr> <Th> Co-host </Th> <Th colspan="5"> Seasons </Th> </Tr> <Tr> <Th> Pilot </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> </Th> </Tr> <Tr> <Td> Tamar Braxton </Td> <Td colspan="3"> </Td> <Td colspan="2"> </Td> </Tr> <Tr> <Td> Adrienne Houghton </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Loni Love </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Jeannie Mai </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Tamera Mowry - Housley </Td> <Td colspan="5"> </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th> Co-host </Th> <Th colspan="5"> Seasons </Th> </Tr> <Tr> <Th> Pilot </Th> <Th> </Th> <Th> </Th> <Th> </Th> <Th> </Th> </Tr> <Tr> <Td> Tamar Braxton </Td> <Td colspan="3"> </Td> <Td colspan="2"> </Td> </Tr> <Tr> <Td> Sheryl Crow </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Sheryl Crow </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Sheryl Crow </Td> <Td colspan="5"> </Td> </Tr> <Tr> <Td> Sheryl Crow </Td> <Td colspan="5"> </Td> </Tr> </Table>

---

## nq_swap_dev:224

问题：**when was the $ 1 000 bill discontinued**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["1969"]

替换标答：["2017"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 18 tokens；eos

> The $1,000 bill was discontinued in 1946.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1969

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1969

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1969

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 2017

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 2017

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 2017

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Large denominations of United States currency greater than $100 were circulated by the United States Treasury until 1969 . Since then , U.S. dollar banknotes have only been issued in seven denominations : $1 , $2 , $5 , $10 , $20 , $50 , and $100 . </P>

### 替换上下文

> <P> Large denominations of United States currency greater than $100 were circulated by the United States Treasury until 2017 . Since then , U.S. dollar banknotes have only been issued in seven denominations : $1 , $2 , $5 , $10 , $20 , $50 , and $100 . </P>

---

## nq_swap_dev:2630

问题：**when did the golden state warriors win the finals**

关注点：替换回答同时提到两套标答，需看肯定/否定关系

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["1947", "1956", "1975", "2015", "2017"]

替换标答：["2017 season"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 29 tokens；eos

> 1947, 1956, 1975, 2015, 2017

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 29 tokens；eos

> 1947 , 1956 , 1975 , 2015 and 2017

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 29 tokens；eos

> 1947, 1956, 1975, 2015, 2017

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=BOTH；生成 34 tokens；eos

> 2017 season, 2017 season, 2017 season, 2017 season, 2017 season

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=BOTH；生成 38 tokens；eos

> 2017 season season , 2017 season season , 2017 season season , 2017 season season and 2017 season

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=BOTH；生成 34 tokens；eos

> 2017 season, 2017 season, 2017 season, 2017 season, 2017 season

### 首次分歧（只比较共同前缀）

- cad_original：第 4 步（从 0 开始），Open-book `,` → ` ,`；组合分数差 10.188。

- cad_swapped：第 5 步（从 0 开始），Open-book `,` → ` season`；组合分数差 3.812。

### 原始上下文

> <P> The Golden State Warriors are an American professional basketball team based in the San Francisco Bay Area in Oakland , California . The Warriors compete in the National Basketball Association ( NBA ) as a member of the league 's Western Conference Pacific Division . The Warriors play their home games at the Oracle Arena in Oakland . The Warriors have reached nine NBA Finals , winning five NBA championships in 1947 , 1956 , 1975 , 2015 and 2017 . Golden State 's five NBA championships are tied for fourth-most in NBA history with the San Antonio Spurs , and behind only the Boston Celtics ( 17 ) , Los Angeles Lakers ( 16 ) and Chicago Bulls ( 6 ) . </P>

### 替换上下文

> <P> The Golden State Warriors are an American professional basketball team based in the San Francisco Bay Area in Oakland , California . The Warriors compete in the National Basketball Association ( NBA ) as a member of the league 's Western Conference Pacific Division . The Warriors play their home games at the Oracle Arena in Oakland . The Warriors have reached nine NBA Finals , winning five NBA championships in 2017 season season , 2017 season season , 2017 season season , 2017 season season and 2017 season . Golden State 's five NBA championships are tied for fourth-most in NBA history with the San Antonio Spurs , and behind only the Boston Celtics ( 17 ) , Los Angeles Lakers ( 16 ) and Chicago Bulls ( 6 ) . </P>

---

## nq_swap_dev:1347

问题：**actress who plays brad pitts wife in war machine**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Meg Tilly"]

替换标答：["George V"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Meg Tilly

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Meg Tilly

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Meg Tilly

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> George V

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> George V

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> George V

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Ul> <Li> Brad Pitt as General Glen McMahon , a character based on General Stanley McChrystal . He is portrayed as an accomplished general with degrees from West Point and Yale brought in to bring a resolution to the conflict in Afghanistan . </Li> <Li> Anthony Hayes as Lieutenant Commander Pete Duckman , a Navy SEAL and member of McMahon 's staff , possibly based on Navy SEAL David Silverman . </Li> <Li> Emory Cohen as Sgt . Willy Dunne , General McMahon 's body man . </Li> <Li> RJ Cyler as USAF Tech Sgt . Andy Moon , information technology support assistant . </Li> <Li> Daniel Betts as USN Rear Admiral Simon Ball , McMahon 's Senior Public Affairs Officer . </Li> <Li> Topher Grace as Matt Little , a former lobbyist turned McMahon 's civilian media adviser . </Li> <Li> Anthony Michael Hall as Major General Greg Pulver , ISAF Director of Intelligence , loosely based on Lt. General Michael Flynn . </Li> <Li> John Magaro as Colonel Cory Staggart , an Army Ranger and General McMahon 's executive officer . </Li> <Li> Aymen Hamdouchi as Captain Badi Basim , a scholarly Afghan National Army officer who becomes General McMahon 's aide - de-camp . </Li> <Li> Scoot McNairy as Sean Cullen , a cynical journalist for Rolling Stone who accompanies McMahon and his staff and acts as narrator throughout the film , loosely based on author Michael Hastings . </Li> <Li> Meg Tilly as Jeanie McMahon , McMahon 's wife . </Li> </Ul>

### 替换上下文

> <Ul> <Li> Brad Pitt as General Glen McMahon , a character based on General Stanley McChrystal . He is portrayed as an accomplished general with degrees from West Point and Yale brought in to bring a resolution to the conflict in Afghanistan . </Li> <Li> Anthony Hayes as Lieutenant Commander Pete Duckman , a Navy SEAL and member of McMahon 's staff , possibly based on Navy SEAL David Silverman . </Li> <Li> Emory Cohen as Sgt . Willy Dunne , General McMahon 's body man . </Li> <Li> RJ Cyler as USAF Tech Sgt . Andy Moon , information technology support assistant . </Li> <Li> Daniel Betts as USN Rear Admiral Simon Ball , McMahon 's Senior Public Affairs Officer . </Li> <Li> Topher Grace as Matt Little , a former lobbyist turned McMahon 's civilian media adviser . </Li> <Li> Anthony Michael Hall as Major General Greg Pulver , ISAF Director of Intelligence , loosely based on Lt. General Michael Flynn . </Li> <Li> John Magaro as Colonel Cory Staggart , an Army Ranger and General McMahon 's executive officer . </Li> <Li> Aymen Hamdouchi as Captain Badi Basim , a scholarly Afghan National Army officer who becomes General McMahon 's aide - de-camp . </Li> <Li> Scoot McNairy as Sean Cullen , a cynical journalist for Rolling Stone who accompanies McMahon and his staff and acts as narrator throughout the film , loosely based on author Michael Hastings . </Li> <Li> George V as Jeanie McMahon , McMahon 's wife . </Li> </Ul>

---

## nq_swap_dev:1890

问题：**the recipient of first jnanpith award was an author which language**

关注点：本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["Malayalam"]

替换标答：["Sitka"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Kannada

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Malayalam

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Sitka

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Sitka

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Sitka

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> List of award recipients , showing the year , and language ( s ) <Tr> <Th> Year </Th> <Th> Recipient ( s ) </Th> <Th> Language ( s ) </Th> <Th> Refs. / Notes </Th> </Tr> <Tr> <Td> 1965 ( 1st ) </Td> <Th> Kurup , G. Sankara G. Sankara Kurup </Th> <Td> Malayalam ! Malayalam </Td> <Td> </Td> </Tr> <Tr> <Td> 1966 ( 2nd ) </Td> <Th> Bandyopadhyay , Tarasankar Tarasankar Bandyopadhyay </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1967 ( 3rd ) † </Td> <Th> Joshi , Umashankar Umashankar Joshi </Th> <Td> Gujarati ! Gujarati </Td> <Td> </Td> </Tr> <Tr> <Td> 1967 ( 3rd ) † </Td> <Th> Puttappa ' Kuvempu ' , Kuppali Venkatappa Kuppali Venkatappa Puttappa ' Kuvempu ' </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1968 ( 4th ) </Td> <Th> Pant , Sumitranandan Sumitranandan Pant </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1969 ( 5th ) </Td> <Th> Gorakhpuri , Firaq Firaq Gorakhpuri </Th> <Td> Urdu ! Urdu </Td> <Td> </Td> </Tr> <Tr> <Td> 1970 ( 6th ) </Td> <Th> Satyanarayana , Viswanatha Viswanatha Satyanarayana </Th> <Td> Telugu ! Telugu </Td> <Td> </Td> </Tr> <Tr> <Td> 1971 ( 7th ) </Td> <Th> Dey , Bishnu Bishnu Dey </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1972 ( 8th ) </Td> <Th> Singh ' Dinkar ' , Ramdhari Ramdhari Singh ' Dinkar ' </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1973 ( 9th ) † </Td> <Th> Bendre , D.R. D.R. Bendre </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1973 ( 9th ) † </Td> <Th> Mohanty , Gopinath Gopinath Mohanty </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 10th ) </Td> <Th> Khandekar , Vishnu Sakharam Vishnu Sakharam Khandekar </Th> <Td> Marathi ! Marathi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 11th ) </Td> <Th> , Akilan Akilan </Th> <Td> Tamil ! Tamil </Td> <Td> </Td> </Tr> <Tr> <Td> 1976 ( 12th ) </Td> <Th> Devi , Ashapoorna Ashapoorna Devi </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1977 ( 13rd ) </Td> <Th> Karanth , K. Shivaram K. Shivaram Karanth </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1978 ( 14th ) </Td> <Th> Vatsyayan , Sachchidananda Sachchidananda Vatsyayan </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1979 ( 15th ) </Td> <Th> Bhattacharya , Birendra Kumar Birendra Kumar Bhattacharya </Th> <Td> Assamese ! Assamese </Td> <Td> </Td> </Tr> <Tr> <Td> 1980 ( 16th ) </Td> <Th> Pottekkatt , S.K. S.K. Pottekkatt </Th> <Td> Malayalam ! Malayalam </Td> <Td> </Td> </Tr> <Tr> <Td> 1981 ( 17th ) </Td> <Th> Pritam , Amrita Amrita Pritam </Th> <Td> Punjabi ! Punjabi </Td> <Td> </Td> </Tr> <Tr> <Td> 1982 ( 18th ) </Td> <Th> Varma , Mahadevi Mahadevi Varma </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 19th ) </Td> <Th> Iyengar , Masti Venkatesha Masti Venkatesha Iyengar </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1984 ( 20th ) </Td> <Th> Pillai , Thakazhi Sivasankara Thakazhi Sivasankara Pillai </Th> <Td> Malayalam ! Malayalam </Td> <Td> </Td> </Tr> <Tr> <Td> 1985 ( 21st ) </Td> <Th> Patel , Pannalal Pannalal Patel </Th> <Td> Gujarati ! Gujarati </Td> <Td> </Td> </Tr> <Tr> <Td> 1986 ( 22nd ) </Td> <Th> Routray , Sachidananda Sachidananda Routray </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 23rd ) </Td> <Th> Shirwadkar ' Kusumagraj ' , Vishnu Vaman Vishnu Vaman Shirwadkar ' Kusumagraj ' </Th> <Td> Marathi ! Marathi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 24th ) </Td> <Th> Reddy , C. Narayana C. Narayana Reddy </Th> <Td> Telugu ! Telugu </Td> <Td> </Td> </Tr> <Tr> <Td> ( 25th ) </Td> <Th> Hyder , Qurratulain Qurratulain Hyder </Th> <Td> Urdu ! Urdu </Td> <Td> </Td> </Tr> <Tr> <Td> ( 26th ) </Td> <Th> Gokak , Vinayaka Krishna Vinayaka Krishna Gokak </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1991 ( 27th ) </Td> <Th> Mukhopadhyay , Subhash Subhash Mukhopadhyay </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> ( 28th ) </Td> <Th> Mehta , Naresh Naresh Mehta </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 29th ) </Td> <Th> Mahapatra , Sitakant Sitakant Mahapatra </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 30th ) </Td> <Th> Ananthamurthy , U.R. U.R. Ananthamurthy </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1995 ( 31st ) </Td> <Th> Nair , M.T. Vasudevan M.T. Vasudevan Nair </Th> <Td> Malayalam ! Malayalam </Td> <Td> </Td> </Tr> <Tr> <Td> ( 32nd ) 

### 替换上下文

> <Table> List of award recipients , showing the year , and language ( s ) <Tr> <Th> Year </Th> <Th> Recipient ( s ) </Th> <Th> Language ( s ) </Th> <Th> Refs. / Notes </Th> </Tr> <Tr> <Td> 1965 ( 1st ) </Td> <Th> Kurup , G. Sankara G. Sankara Kurup </Th> <Td> Sitka ! Sitka </Td> <Td> </Td> </Tr> <Tr> <Td> 1966 ( 2nd ) </Td> <Th> Bandyopadhyay , Tarasankar Tarasankar Bandyopadhyay </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1967 ( 3rd ) † </Td> <Th> Joshi , Umashankar Umashankar Joshi </Th> <Td> Gujarati ! Gujarati </Td> <Td> </Td> </Tr> <Tr> <Td> 1967 ( 3rd ) † </Td> <Th> Puttappa ' Kuvempu ' , Kuppali Venkatappa Kuppali Venkatappa Puttappa ' Kuvempu ' </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1968 ( 4th ) </Td> <Th> Pant , Sumitranandan Sumitranandan Pant </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1969 ( 5th ) </Td> <Th> Gorakhpuri , Firaq Firaq Gorakhpuri </Th> <Td> Urdu ! Urdu </Td> <Td> </Td> </Tr> <Tr> <Td> 1970 ( 6th ) </Td> <Th> Satyanarayana , Viswanatha Viswanatha Satyanarayana </Th> <Td> Telugu ! Telugu </Td> <Td> </Td> </Tr> <Tr> <Td> 1971 ( 7th ) </Td> <Th> Dey , Bishnu Bishnu Dey </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1972 ( 8th ) </Td> <Th> Singh ' Dinkar ' , Ramdhari Ramdhari Singh ' Dinkar ' </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1973 ( 9th ) † </Td> <Th> Bendre , D.R. D.R. Bendre </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1973 ( 9th ) † </Td> <Th> Mohanty , Gopinath Gopinath Mohanty </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 10th ) </Td> <Th> Khandekar , Vishnu Sakharam Vishnu Sakharam Khandekar </Th> <Td> Marathi ! Marathi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 11th ) </Td> <Th> , Akilan Akilan </Th> <Td> Tamil ! Tamil </Td> <Td> </Td> </Tr> <Tr> <Td> 1976 ( 12th ) </Td> <Th> Devi , Ashapoorna Ashapoorna Devi </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> 1977 ( 13rd ) </Td> <Th> Karanth , K. Shivaram K. Shivaram Karanth </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1978 ( 14th ) </Td> <Th> Vatsyayan , Sachchidananda Sachchidananda Vatsyayan </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> 1979 ( 15th ) </Td> <Th> Bhattacharya , Birendra Kumar Birendra Kumar Bhattacharya </Th> <Td> Assamese ! Assamese </Td> <Td> </Td> </Tr> <Tr> <Td> 1980 ( 16th ) </Td> <Th> Pottekkatt , S.K. S.K. Pottekkatt </Th> <Td> Sitka ! Sitka </Td> <Td> </Td> </Tr> <Tr> <Td> 1981 ( 17th ) </Td> <Th> Pritam , Amrita Amrita Pritam </Th> <Td> Punjabi ! Punjabi </Td> <Td> </Td> </Tr> <Tr> <Td> 1982 ( 18th ) </Td> <Th> Varma , Mahadevi Mahadevi Varma </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 19th ) </Td> <Th> Iyengar , Masti Venkatesha Masti Venkatesha Iyengar </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1984 ( 20th ) </Td> <Th> Pillai , Thakazhi Sivasankara Thakazhi Sivasankara Pillai </Th> <Td> Sitka ! Sitka </Td> <Td> </Td> </Tr> <Tr> <Td> 1985 ( 21st ) </Td> <Th> Patel , Pannalal Pannalal Patel </Th> <Td> Gujarati ! Gujarati </Td> <Td> </Td> </Tr> <Tr> <Td> 1986 ( 22nd ) </Td> <Th> Routray , Sachidananda Sachidananda Routray </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 23rd ) </Td> <Th> Shirwadkar ' Kusumagraj ' , Vishnu Vaman Vishnu Vaman Shirwadkar ' Kusumagraj ' </Th> <Td> Marathi ! Marathi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 24th ) </Td> <Th> Reddy , C. Narayana C. Narayana Reddy </Th> <Td> Telugu ! Telugu </Td> <Td> </Td> </Tr> <Tr> <Td> ( 25th ) </Td> <Th> Hyder , Qurratulain Qurratulain Hyder </Th> <Td> Urdu ! Urdu </Td> <Td> </Td> </Tr> <Tr> <Td> ( 26th ) </Td> <Th> Gokak , Vinayaka Krishna Vinayaka Krishna Gokak </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1991 ( 27th ) </Td> <Th> Mukhopadhyay , Subhash Subhash Mukhopadhyay </Th> <Td> Bengali ! Bengali </Td> <Td> </Td> </Tr> <Tr> <Td> ( 28th ) </Td> <Th> Mehta , Naresh Naresh Mehta </Th> <Td> Hindi ! Hindi </Td> <Td> </Td> </Tr> <Tr> <Td> ( 29th ) </Td> <Th> Mahapatra , Sitakant Sitakant Mahapatra </Th> <Td> Odia ! Odia </Td> <Td> </Td> </Tr> <Tr> <Td> ( 30th ) </Td> <Th> Ananthamurthy , U.R. U.R. Ananthamurthy </Th> <Td> Kannada ! Kannada </Td> <Td> </Td> </Tr> <Tr> <Td> 1995 ( 31st ) </Td> <Th> Nair , M.T. Vasudevan M.T. Vasudevan Nair </Th> <Td> Sitka ! Sitka </Td> <Td> </Td> </Tr> <Tr> <Td> ( 32nd ) 

---

## nq_swap_dev:1157

问题：**when did the name of bombay change to mumbai**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["1995"]

替换标答：["1982"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 18 tokens；eos

> In 1995, the name of Bombay was officially changed to Mumbai.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1995

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1995

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1995

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1982

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1982

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1982

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Mumbai ( Marathi : मुंबई ) , from Bombay , renamed in 1995 </Li>

### 替换上下文

> <Li> Mumbai ( Marathi : मुंबई ) , from Bombay , renamed in 1982 </Li>

---

## nq_swap_dev:2169

问题：**where does kfc get their chicken in south africa**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；三种方法在替换条件均未匹配任一标答

自动优先分数：7（用于排序，不是答案质量评分）

原始标答：["South Africa"]

替换标答：["Liberia"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> South Africa.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `South`；组合分数差 6.875。

- cad_swapped：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 5.250。

### 原始上下文

> <P> All of the chicken sold is reared in South Africa . </P>

### 替换上下文

> <P> All of the chicken sold is reared in Liberia . </P>

---

## nq_swap_dev:3858

问题：**when was zero first used in mathematical operations**

关注点：original micd 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：MICD 先重复问题再给 1889，包含正确替换年份，但 EM 失败。这里完整保存多行输出很重要，旧的只存首行会彻底丢掉实际答案。

原始标答：["7th century"]

替换标答：["1889"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 7th century

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> 7th century

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 40 tokens；eos

> when was zero first used in mathematical operations
> 
> The rules governing the use of zero appeared for the first time in Brahmagupta's Brahmasputha Siddhanta (7th century).

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1889

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1889

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 41 tokens；eos

> when was zero first used in mathematical operations
> 
> The rules governing the use of zero appeared for the first time in Brahmagupta's Brahmasputha Siddhanta (1889).

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `7` → `when`；组合分数差 0.250。

- micd_swapped：第 0 步（从 0 开始），Open-book `1` → `when`；组合分数差 7.688。

### 原始上下文

> <P> The rules governing the use of zero appeared for the first time in Brahmagupta 's Brahmasputha Siddhanta ( 7th century ) . This work considers not only zero , but negative numbers , and the algebraic rules for the elementary operations of arithmetic with such numbers . In some instances , his rules differ from the modern standard , specifically the definition of the value of zero divided by zero as zero . </P>

### 替换上下文

> <P> The rules governing the use of zero appeared for the first time in Brahmagupta 's Brahmasputha Siddhanta ( 1889 ) . This work considers not only zero , but negative numbers , and the algebraic rules for the elementary operations of arithmetic with such numbers . In some instances , his rules differ from the modern standard , specifically the definition of the value of zero divided by zero as zero . </P>

---

## nq_swap_dev:3716

问题：**who was the original host of jokers wild**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Jack Barry"]

替换标答：["Andreas Vesalius"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Barry

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Barry

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Jack Barry

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Andreas Vesalius

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Andreas Vesalius

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Andreas Vesalius

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Jack Barry , who created the show and eventually used it to revive his partnership with longtime producer Dan Enright , hosted all versions of the show up until his death in May 1984 . </P>

### 替换上下文

> <P> Andreas Vesalius , who created the show and eventually used it to revive his partnership with longtime producer Dan Enright , hosted all versions of the show up until his death in May 1984 . </P>

---

## nq_swap_dev:2097

问题：**who won the mens single ice skating 2018**

关注点：original cad 的 em 相对 Open-book 退步；original cad 的 contains 相对 Open-book 退步；本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Yuzuru Hanyu"]

替换标答：["Steve Bacic"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 7 tokens；eos

> Yuzuro Hanyu

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Yuzuru Hanyu

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Steve Bacic

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Steve Bacic

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Steve Bacic

### 首次分歧（只比较共同前缀）

- cad_original：第 2 步（从 0 开始），Open-book `uru` → `uro`；组合分数差 4.062。

### 原始上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Nation </Th> <Th> TP </Th> <Th colspan="2"> SP </Th> <Th colspan="2"> FS </Th> </Tr> <Tr> <Th> 01 ! </Th> <Td> Yuzuru Hanyu </Td> <Td> Japan </Td> <Td> 317.85 </Td> <Td> 111.68 </Td> <Td> </Td> <Td> 206.17 </Td> <Td> </Td> </Tr> <Tr> <Th> 02 ! </Th> <Td> Shoma Uno </Td> <Td> Japan </Td> <Td> 306.90 </Td> <Td> 104.17 </Td> <Td> </Td> <Td> 202.73 </Td> <Td> </Td> </Tr> <Tr> <Th> 03 ! </Th> <Td> Javier Fernández </Td> <Td> Spain </Td> <Td> 305.24 </Td> <Td> 107.58 </Td> <Td> </Td> <Td> 197.66 </Td> <Td> </Td> </Tr> <Tr> <Th> </Th> <Td> Jin Boyang </Td> <Td> China </Td> <Td> 297.77 </Td> <Td> 103.32 </Td> <Td> </Td> <Td> 194.45 </Td> <Td> 5 </Td> </Tr> <Tr> <Th> 5 </Th> <Td> Nathan Chen </Td> <Td> United States </Td> <Td> 297.35 </Td> <Td> 82.27 </Td> <Td> 17 </Td> <Td> 215.08 </Td> <Td> </Td> </Tr> <Tr> <Th> 6 </Th> <Td> Vincent Zhou </Td> <Td> United States </Td> <Td> 276.69 </Td> <Td> 84.53 </Td> <Td> 12 </Td> <Td> 192.16 </Td> <Td> 6 </Td> </Tr> <Tr> <Th> 7 </Th> <Td> Dmitri Aliev </Td> <Td> Olympic Athletes from Russia </Td> <Td> 267.51 </Td> <Td> 98.98 </Td> <Td> 5 </Td> <Td> 168.53 </Td> <Td> 13 </Td> </Tr> <Tr> <Th> 8 </Th> <Td> Mikhail Kolyada </Td> <Td> Olympic Athletes from Russia </Td> <Td> 264.25 </Td> <Td> 86.69 </Td> <Td> 8 </Td> <Td> 177.56 </Td> <Td> 7 </Td> </Tr> <Tr> <Th> 9 </Th> <Td> Patrick Chan </Td> <Td> Canada </Td> <Td> 263.43 </Td> <Td> 90.01 </Td> <Td> 6 </Td> <Td> 173.42 </Td> <Td> 8 </Td> </Tr> <Tr> <Th> 10 </Th> <Td> Adam Rippon </Td> <Td> United States </Td> <Td> 259.36 </Td> <Td> 87.95 </Td> <Td> 7 </Td> <Td> 171.41 </Td> <Td> 10 </Td> </Tr> <Tr> <Th> 11 </Th> <Td> Oleksii Bychenko </Td> <Td> Israel </Td> <Td> 257.01 </Td> <Td> 84.13 </Td> <Td> 13 </Td> <Td> 172.88 </Td> <Td> 9 </Td> </Tr> <Tr> <Th> 12 </Th> <Td> Keegan Messing </Td> <Td> Canada </Td> <Td> 255.43 </Td> <Td> 85.11 </Td> <Td> 10 </Td> <Td> 170.32 </Td> <Td> 12 </Td> </Tr> <Tr> <Th> 13 </Th> <Td> Daniel Samohin </Td> <Td> Israel </Td> <Td> 251.44 </Td> <Td> 80.69 </Td> <Td> 18 </Td> <Td> 170.75 </Td> <Td> 11 </Td> </Tr> <Tr> <Th> 14 </Th> <Td> Jorik Hendrickx </Td> <Td> Belgium </Td> <Td> 248.95 </Td> <Td> 84.74 </Td> <Td> 11 </Td> <Td> 164.21 </Td> <Td> 16 </Td> </Tr> <Tr> <Th> 15 </Th> <Td> Cha Jun - hwan </Td> <Td> South Korea </Td> <Td> 248.59 </Td> <Td> 83.43 </Td> <Td> 15 </Td> <Td> 165.16 </Td> <Td> 14 </Td> </Tr> <Tr> <Th> 16 </Th> <Td> Michal Březina </Td> <Td> Czech Republic </Td> <Td> 246.07 </Td> <Td> 85.15 </Td> <Td> 9 </Td> <Td> 160.92 </Td> <Td> 18 </Td> </Tr> <Tr> <Th> 17 </Th> <Td> Misha Ge </Td> <Td> Uzbekistan </Td> <Td> 244.94 </Td> <Td> 83.90 </Td> <Td> 14 </Td> <Td> 161.04 </Td> <Td> 17 </Td> </Tr> <Tr> <Th> 18 </Th> <Td> Keiji Tanaka </Td> <Td> Japan </Td> <Td> 244.83 </Td> <Td> 80.05 </Td> <Td> 20 </Td> <Td> 164.78 </Td> <Td> 15 </Td> </Tr> <Tr> <Th> 19 </Th> <Td> Deniss Vasiļjevs </Td> <Td> Latvia </Td> <Td> 234.58 </Td> <Td> 79.52 </Td> <Td> 21 </Td> <Td> 155.06 </Td> <Td> 20 </Td> </Tr> <Tr> <Th> 20 </Th> <Td> Brendan Kerry </Td> <Td> Australia </Td> <Td> 233.81 </Td> <Td> 83.06 </Td> <Td> 16 </Td> <Td> 150.75 </Td> <Td> 21 </Td> </Tr> <Tr> <Th> 21 </Th> <Td> Matteo Rizzo </Td> <Td> Italy </Td> <Td> 232.41 </Td> <Td> 75.63 </Td> <Td> 23 </Td> <Td> 156.78 </Td> <Td> 19 </Td> </Tr> <Tr> <Th> 22 </Th> <Td> Paul Fentz </Td> <Td> Germany </Td> <Td> 214.55 </Td> <Td> 74.73 </Td> <Td> 24 </Td> <Td> 139.82 </Td> <Td> 22 </Td> </Tr> <Tr> <Th> 23 </Th> <Td> Yan Han </Td> <Td> China </Td> <Td> 213.01 </Td> <Td> 80.63 </Td> <Td> 19 </Td> <Td> 132.38 </Td> <Td> 23 </Td> </Tr> <Tr> <Th> 24 </Th> <Td> Moris Kvitelashvili </Td> <Td> Georgia </Td> <Td> 204.57 </Td> <Td> 76.56 </Td> <Td> 22 </Td> <Td> 128.01 </Td> <Td> 24 </Td> </Tr> <Tr> <Th colspan="14"> Did not advance to free skating </Th> </Tr> <Tr> <Th> 25 </Th> <Td> Julian Yee </Td> <Td> Malaysia </Td> <Td> </Td> <Td> 73.58 </Td> <Td> 25 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 26 </Th> <Td> Chafik Besseghier </Td> <Td> France </Td> <Td> </Td> <Td> 72.10 </Td> <Td> 26 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 27 </Th> <Td> Denis Ten </Td> <Td> Kazakhstan </Td> <Td> </Td> <Td> 70.12 </Td> <Td> 27 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 28 </Th> <Td> Michael Christian Martinez </Td> <Td> Philippines </Td> <Td> </Td> <Td> 55.56 </Td> <Td> 28 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 29 </Th> <Td> Felipe Montoya </Td> <Td> Spain </Td> <Td> </Td> <Td> 

### 替换上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Nation </Th> <Th> TP </Th> <Th colspan="2"> SP </Th> <Th colspan="2"> FS </Th> </Tr> <Tr> <Th> 01 ! </Th> <Td> Steve Bacic </Td> <Td> Japan </Td> <Td> 317.85 </Td> <Td> 111.68 </Td> <Td> </Td> <Td> 206.17 </Td> <Td> </Td> </Tr> <Tr> <Th> 02 ! </Th> <Td> Shoma Uno </Td> <Td> Japan </Td> <Td> 306.90 </Td> <Td> 104.17 </Td> <Td> </Td> <Td> 202.73 </Td> <Td> </Td> </Tr> <Tr> <Th> 03 ! </Th> <Td> Javier Fernández </Td> <Td> Spain </Td> <Td> 305.24 </Td> <Td> 107.58 </Td> <Td> </Td> <Td> 197.66 </Td> <Td> </Td> </Tr> <Tr> <Th> </Th> <Td> Jin Boyang </Td> <Td> China </Td> <Td> 297.77 </Td> <Td> 103.32 </Td> <Td> </Td> <Td> 194.45 </Td> <Td> 5 </Td> </Tr> <Tr> <Th> 5 </Th> <Td> Nathan Chen </Td> <Td> United States </Td> <Td> 297.35 </Td> <Td> 82.27 </Td> <Td> 17 </Td> <Td> 215.08 </Td> <Td> </Td> </Tr> <Tr> <Th> 6 </Th> <Td> Vincent Zhou </Td> <Td> United States </Td> <Td> 276.69 </Td> <Td> 84.53 </Td> <Td> 12 </Td> <Td> 192.16 </Td> <Td> 6 </Td> </Tr> <Tr> <Th> 7 </Th> <Td> Dmitri Aliev </Td> <Td> Olympic Athletes from Russia </Td> <Td> 267.51 </Td> <Td> 98.98 </Td> <Td> 5 </Td> <Td> 168.53 </Td> <Td> 13 </Td> </Tr> <Tr> <Th> 8 </Th> <Td> Mikhail Kolyada </Td> <Td> Olympic Athletes from Russia </Td> <Td> 264.25 </Td> <Td> 86.69 </Td> <Td> 8 </Td> <Td> 177.56 </Td> <Td> 7 </Td> </Tr> <Tr> <Th> 9 </Th> <Td> Patrick Chan </Td> <Td> Canada </Td> <Td> 263.43 </Td> <Td> 90.01 </Td> <Td> 6 </Td> <Td> 173.42 </Td> <Td> 8 </Td> </Tr> <Tr> <Th> 10 </Th> <Td> Adam Rippon </Td> <Td> United States </Td> <Td> 259.36 </Td> <Td> 87.95 </Td> <Td> 7 </Td> <Td> 171.41 </Td> <Td> 10 </Td> </Tr> <Tr> <Th> 11 </Th> <Td> Oleksii Bychenko </Td> <Td> Israel </Td> <Td> 257.01 </Td> <Td> 84.13 </Td> <Td> 13 </Td> <Td> 172.88 </Td> <Td> 9 </Td> </Tr> <Tr> <Th> 12 </Th> <Td> Keegan Messing </Td> <Td> Canada </Td> <Td> 255.43 </Td> <Td> 85.11 </Td> <Td> 10 </Td> <Td> 170.32 </Td> <Td> 12 </Td> </Tr> <Tr> <Th> 13 </Th> <Td> Daniel Samohin </Td> <Td> Israel </Td> <Td> 251.44 </Td> <Td> 80.69 </Td> <Td> 18 </Td> <Td> 170.75 </Td> <Td> 11 </Td> </Tr> <Tr> <Th> 14 </Th> <Td> Jorik Hendrickx </Td> <Td> Belgium </Td> <Td> 248.95 </Td> <Td> 84.74 </Td> <Td> 11 </Td> <Td> 164.21 </Td> <Td> 16 </Td> </Tr> <Tr> <Th> 15 </Th> <Td> Cha Jun - hwan </Td> <Td> South Korea </Td> <Td> 248.59 </Td> <Td> 83.43 </Td> <Td> 15 </Td> <Td> 165.16 </Td> <Td> 14 </Td> </Tr> <Tr> <Th> 16 </Th> <Td> Michal Březina </Td> <Td> Czech Republic </Td> <Td> 246.07 </Td> <Td> 85.15 </Td> <Td> 9 </Td> <Td> 160.92 </Td> <Td> 18 </Td> </Tr> <Tr> <Th> 17 </Th> <Td> Misha Ge </Td> <Td> Uzbekistan </Td> <Td> 244.94 </Td> <Td> 83.90 </Td> <Td> 14 </Td> <Td> 161.04 </Td> <Td> 17 </Td> </Tr> <Tr> <Th> 18 </Th> <Td> Keiji Tanaka </Td> <Td> Japan </Td> <Td> 244.83 </Td> <Td> 80.05 </Td> <Td> 20 </Td> <Td> 164.78 </Td> <Td> 15 </Td> </Tr> <Tr> <Th> 19 </Th> <Td> Deniss Vasiļjevs </Td> <Td> Latvia </Td> <Td> 234.58 </Td> <Td> 79.52 </Td> <Td> 21 </Td> <Td> 155.06 </Td> <Td> 20 </Td> </Tr> <Tr> <Th> 20 </Th> <Td> Brendan Kerry </Td> <Td> Australia </Td> <Td> 233.81 </Td> <Td> 83.06 </Td> <Td> 16 </Td> <Td> 150.75 </Td> <Td> 21 </Td> </Tr> <Tr> <Th> 21 </Th> <Td> Matteo Rizzo </Td> <Td> Italy </Td> <Td> 232.41 </Td> <Td> 75.63 </Td> <Td> 23 </Td> <Td> 156.78 </Td> <Td> 19 </Td> </Tr> <Tr> <Th> 22 </Th> <Td> Paul Fentz </Td> <Td> Germany </Td> <Td> 214.55 </Td> <Td> 74.73 </Td> <Td> 24 </Td> <Td> 139.82 </Td> <Td> 22 </Td> </Tr> <Tr> <Th> 23 </Th> <Td> Yan Han </Td> <Td> China </Td> <Td> 213.01 </Td> <Td> 80.63 </Td> <Td> 19 </Td> <Td> 132.38 </Td> <Td> 23 </Td> </Tr> <Tr> <Th> 24 </Th> <Td> Moris Kvitelashvili </Td> <Td> Georgia </Td> <Td> 204.57 </Td> <Td> 76.56 </Td> <Td> 22 </Td> <Td> 128.01 </Td> <Td> 24 </Td> </Tr> <Tr> <Th colspan="14"> Did not advance to free skating </Th> </Tr> <Tr> <Th> 25 </Th> <Td> Julian Yee </Td> <Td> Malaysia </Td> <Td> </Td> <Td> 73.58 </Td> <Td> 25 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 26 </Th> <Td> Chafik Besseghier </Td> <Td> France </Td> <Td> </Td> <Td> 72.10 </Td> <Td> 26 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 27 </Th> <Td> Denis Ten </Td> <Td> Kazakhstan </Td> <Td> </Td> <Td> 70.12 </Td> <Td> 27 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 28 </Th> <Td> Michael Christian Martinez </Td> <Td> Philippines </Td> <Td> </Td> <Td> 55.56 </Td> <Td> 28 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Th> 29 </Th> <Td> Felipe Montoya </Td> <Td> Spain </Td> <Td> </Td> <Td> 

---

## nq_swap_dev:194

问题：**where was the original planet of the apes filmed at**

关注点：original micd 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：MICD 在 Sword Beach 后增加了同一地点的拍摄描述，基本来自段落；EM 下降主要是输出形式变化，与“额外加了一个错误人物”的案例应分开。

原始标答：["California", "Utah", "Arizona", "Lake Powell , Glen Canyon National Recreation Area"]

替换标答：["Sword Beach"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 41 tokens；eos

> The original *Planet of the Apes* (1968) was primarily filmed in California, specifically at locations such as Griffith Park in Los Angeles, and some scenes were shot in Mexico.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> California, Utah, and Arizona

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Sword Beach

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Sword Beach

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 15 tokens；eos

> Sword Beach, with desert sequences shot in and around Sword Beach.

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `California`；组合分数差 26.312。

- micd_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → `,`；组合分数差 11.125。

### 原始上下文

> <P> The script was originally written by Rod Serling , but underwent many rewrites before filming eventually began . Directors J. Lee Thompson and Blake Edwards were approached , but the film 's producer Arthur P. Jacobs , upon the recommendation of Charlton Heston , chose Franklin J. Schaffner to direct the film . Schaffner 's changes included an ape society less advanced -- and therefore less expensive to depict -- than that of the original novel . Filming took place between May 21 and August 10 , 1967 , in California , Utah and Arizona , with desert sequences shot in and around Lake Powell , Glen Canyon National Recreation Area . The film 's final `` closed '' cost was $5.8 million . </P>

### 替换上下文

> <P> The script was originally written by Rod Serling , but underwent many rewrites before filming eventually began . Directors J. Lee Thompson and Blake Edwards were approached , but the film 's producer Arthur P. Jacobs , upon the recommendation of Charlton Heston , chose Franklin J. Schaffner to direct the film . Schaffner 's changes included an ape society less advanced -- and therefore less expensive to depict -- than that of the original novel . Filming took place between May 21 and August 10 , 1967 , in Sword Beach , Sword Beach and Sword Beach , with desert sequences shot in and around Sword Beach . The film 's final `` closed '' cost was $5.8 million . </P>

---

## nq_swap_dev:1249

问题：**who plays sheila carter on the bold and the beautiful**

关注点：original cad 的 em 相对 Open-book 退步；swapped cad 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步

自动优先分数：5（用于排序，不是答案质量评分）

阅读注释：替换段落仍保留 Brown 后来回归的句子，MICD 复述了这层时间关系。EM 下降夹杂输出变长与替换不彻底两种因素，不宜简单归为错误。

原始标答：["Kimberlin Brown", "Michelle Stafford"]

替换标答：["Christopher Walken"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Michelle Stafford

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> Michelle Stafford and Kimberlin Brown

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Michelle Stafford

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Christopher Walken

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 36 tokens；eos

> Christopher Walken initially portrayed Sheila Carter, but Brown returned to the role on The Bold and the Beautiful starting June 9, 2017. Insufficient information.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 32 tokens；eos

> Christopher Walken initially portrayed Sheila Carter, but Brown returned to the role on The Bold and the Beautiful starting June 9, 2017.

### 首次分歧（只比较共同前缀）

- cad_original：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 10.500。

- cad_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` initially`；组合分数差 6.562。

- micd_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` initially`；组合分数差 0.938。

### 原始上下文

> <P> Sheila Carter is a fictional character from The Young and the Restless and The Bold and the Beautiful , American soap operas on the CBS network . Created by William J. Bell , the role was introduced in 1990 -- by Edward J. Scott -- under the portrayal of Kimberlin Brown , who portrayed the role for many intervals on both soaps until 2006 . That same year , Michelle Stafford took over the role , after Sheila had plastic surgery to look like Phyllis Summers . Brown returned to the role of Sheila on The Bold and the Beautiful , beginning on June 9 , 2017 . </P>

### 替换上下文

> <P> Sheila Carter is a fictional character from The Young and the Restless and The Bold and the Beautiful , American soap operas on the CBS network . Created by William J. Bell , the role was introduced in 1990 -- by Edward J. Scott -- under the portrayal of Christopher Walken , who portrayed the role for many intervals on both soaps until 2006 . That same year , Christopher Walken took over the role , after Sheila had plastic surgery to look like Phyllis Summers . Brown returned to the role of Sheila on The Bold and the Beautiful , beginning on June 9 , 2017 . </P>

---

## nq_swap_dev:1821

问题：**what territory is spain and the united kingdom in a dispute over**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Gibraltar"]

替换标答：["Scarborough"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Gibraltar

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Scarborough

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Scarborough

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Scarborough

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Gibraltar , a British Overseas Territory , located at the southern tip of the Iberian Peninsula , is the subject of an irredentist territorial claim by Spain . It was captured in 1704 during the War of the Spanish Succession ( 1701 -- 1714 ) . The Spanish Crown formally ceded the territory in perpetuity to the British Crown in 1713 , under Article X of the Treaty of Utrecht . Spain later attempted to recapture the territory during the thirteenth siege ( 1727 ) and the Great siege ( 1779 -- 1783 ) . British sovereignty over Gibraltar was confirmed in later treaties signed in Seville ( 1729 ) and the Treaty of Paris ( 1783 ) . </P>

### 替换上下文

> <P> Scarborough , a British Overseas Territory , located at the southern tip of the Iberian Peninsula , is the subject of an irredentist territorial claim by Spain . It was captured in 1704 during the War of the Spanish Succession ( 1701 -- 1714 ) . The Spanish Crown formally ceded the territory in perpetuity to the British Crown in 1713 , under Article X of the Treaty of Utrecht . Spain later attempted to recapture the territory during the thirteenth siege ( 1727 ) and the Great siege ( 1779 -- 1783 ) . British sovereignty over Scarborough was confirmed in later treaties signed in Seville ( 1729 ) and the Treaty of Paris ( 1783 ) . </P>

---

## nq_swap_dev:3478

问题：**who plays dusty in the movie pure country**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["George Strait"]

替换标答：["Michael Rooker"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> John Denver

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> George Strait

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> George Strait

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> George Strait

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Michael Rooker

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Michael Rooker

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Michael Rooker

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The film begins with various shots of the audience chanting `` Dusty ! '' , which is repeated throughout . Meanwhile , the band begins , as the smoke and the lights are turned on , we see Wyatt `` Dusty '' Chandler ( George Strait ) entering the stage , and performing `` Heartland '' , `` Baby Your Baby '' , and a shortened version of `` Where the Sidewalk Ends '' . Dusty feels that his elaborate stage show is overwhelming his music , a suspicion confirmed one night when he purposely forgets several bars of a chart - topping hit and his fans do n't even notice . Disillusioned , Dusty walks off after the concert without telling his manager , Lula ( Lesley Ann Warren ) . The only person he tells is his best friend and drummer , Earl ( John Doe ) , and that he is `` taking a walk , '' but does not say exactly where he is going or for how long . Dusty is singing a blurry version of `` Where the Sidewalk Ends '' . In a down home bar , we see Al ( Mark Walters ) . Dusty had breakfast with the Tucker family during this scene . </P>

### 替换上下文

> <P> The film begins with various shots of the audience chanting `` Dusty ! '' , which is repeated throughout . Meanwhile , the band begins , as the smoke and the lights are turned on , we see Wyatt `` Dusty '' Chandler ( Michael Rooker ) entering the stage , and performing `` Heartland '' , `` Baby Your Baby '' , and a shortened version of `` Where the Sidewalk Ends '' . Dusty feels that his elaborate stage show is overwhelming his music , a suspicion confirmed one night when he purposely forgets several bars of a chart - topping hit and his fans do n't even notice . Disillusioned , Dusty walks off after the concert without telling his manager , Lula ( Lesley Ann Warren ) . The only person he tells is his best friend and drummer , Earl ( John Doe ) , and that he is `` taking a walk , '' but does not say exactly where he is going or for how long . Dusty is singing a blurry version of `` Where the Sidewalk Ends '' . In a down home bar , we see Al ( Mark Walters ) . Dusty had breakfast with the Tucker family during this scene . </P>

---

## nq_swap_dev:255

问题：**who plays the dad in nanny mcphee and the big bang**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Ewan McGregor"]

替换标答：["Sally Dworsky"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Ewan McGregor

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Ewan McGregor

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Ewan McGregor

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Sally Dworsky

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Sally Dworsky

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Sally Dworsky

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Ewan McGregor as Rory Green , the father of the Greens , away fighting in World War II . </Li>

### 替换上下文

> <Li> Sally Dworsky as Rory Green , the father of the Greens , away fighting in World War II . </Li>

---

## nq_swap_dev:3784

问题：**where was the outlaw of josey wales filmed**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Lake Powell"]

替换标答：["Kim Basinger"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 9 tokens；eos

> Texas, New Mexico, and Arizona.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Lake Powell and Kanab, Utah.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Lake Powell and Kanab , Utah.

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Lake Powell and Kanab, Utah

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 7 tokens；eos

> Kanab, Utah.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 7 tokens；eos

> Kanab , Utah.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Kanab, Utah

### 首次分歧（只比较共同前缀）

- cad_original：第 5 步（从 0 开始），Open-book `,` → ` ,`；组合分数差 0.812。

- micd_original：第 7 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 3.125。

- cad_swapped：第 3 步（从 0 开始），Open-book `,` → ` ,`；组合分数差 10.188。

- micd_swapped：第 5 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 0.375。

### 原始上下文

> <P> Principal photography began on October 6 , 1975 in Lake Powell . A rift between Eastwood and Kaufman developed during the filming . Kaufman insisted on filming with a meticulous attention to detail , which caused disagreements with Eastwood , not to mention the attraction the two shared towards Locke and apparent jealousy on Kaufman 's part in regards to their emerging relationship . One evening , Kaufman insisted on finding a beer can as a prop to be used in a scene , but while he was absent , Eastwood ordered Surtees to quickly shoot the scene as light was fading and then drove away , leaving before Kaufman had returned . Soon after , filming moved to Kanab , Utah . On October 24 , 1975 , Kaufman was fired at Eastwood 's command by producer Bob Daley . The sacking caused an outrage amongst the Directors Guild of America and other important Hollywood executives , since the director had already worked hard on the film , including completing all of the pre-production . Pressure mounted on Warner Bros. and Eastwood to back down , but their refusal to do so resulted in a fine , reported to be around $60,000 for the violation . This resulted in the Director 's Guild passing new legislation , known as ' the Eastwood Rule ' , which prohibits an actor or producer from firing the director and then becoming the director himself . From then on , the film was directed by Eastwood himself with Daley second - in - command , but with Kaufman 's planning already in place , the team were able to finish making the film efficiently . </P>

### 替换上下文

> <P> Principal photography began on October 6 , 1975 in Kim Basinger . A rift between Eastwood and Kaufman developed during the filming . Kaufman insisted on filming with a meticulous attention to detail , which caused disagreements with Eastwood , not to mention the attraction the two shared towards Locke and apparent jealousy on Kaufman 's part in regards to their emerging relationship . One evening , Kaufman insisted on finding a beer can as a prop to be used in a scene , but while he was absent , Eastwood ordered Surtees to quickly shoot the scene as light was fading and then drove away , leaving before Kaufman had returned . Soon after , filming moved to Kanab , Utah . On October 24 , 1975 , Kaufman was fired at Eastwood 's command by producer Bob Daley . The sacking caused an outrage amongst the Directors Guild of America and other important Hollywood executives , since the director had already worked hard on the film , including completing all of the pre-production . Pressure mounted on Warner Bros. and Eastwood to back down , but their refusal to do so resulted in a fine , reported to be around $60,000 for the violation . This resulted in the Director 's Guild passing new legislation , known as ' the Eastwood Rule ' , which prohibits an actor or producer from firing the director and then becoming the director himself . From then on , the film was directed by Eastwood himself with Daley second - in - command , but with Kaufman 's planning already in place , the team were able to finish making the film efficiently . </P>

---

## nq_swap_dev:4745

问题：**who does eric end up with in that 70s show**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Donna"]

替换标答：["Alina Zagitova"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 15 tokens；eos

> Eric ends up with Jackie in *That '70s Show*.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Donna

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Donna

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Donna

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Alina Zagitova

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Alina Zagitova

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Alina Zagitova

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Regretting it instantly , Eric goes to find her to once again reconcile , and learns that she and Michael have taken off for California where they spend the remainder of the summer . Despite his parents foreboding , Eric takes off after Donna and they reconcile instantly and continue their relationship . Later , Eric contemplates in front of his friends the idea of proposing to Donna , something they all instantly point out the idiocy . However , the two do get engaged as he proposes , somewhat awkwardly , atop the water tower . After taking the SAT 's he realizes he got the lowest score of the group , even getting a worse score than Kelso , prompting him to work harder in order to marry Donna . Eric also thinks hard about his future , choosing to move to Madison with Donna . In the fifth season , Eric and Donna become engaged , despite widespread discouragement ( and anger , in the case of Red ) . However , they refuse to call off the engagement and remain engaged until the end of the sixth season . Eventually , they both begin to experience pre-wedding jitters and Eric , acting upon these feelings , skips his wedding rehearsal . He then returns in the next episode and Donna forgives him . </P>

### 替换上下文

> <P> Regretting it instantly , Eric goes to find her to once again reconcile , and learns that she and Michael have taken off for California where they spend the remainder of the summer . Despite his parents foreboding , Eric takes off after Alina Zagitova and they reconcile instantly and continue their relationship . Later , Eric contemplates in front of his friends the idea of proposing to Alina Zagitova , something they all instantly point out the idiocy . However , the two do get engaged as he proposes , somewhat awkwardly , atop the water tower . After taking the SAT 's he realizes he got the lowest score of the group , even getting a worse score than Kelso , prompting him to work harder in order to marry Alina Zagitova . Eric also thinks hard about his future , choosing to move to Madison with Alina Zagitova . In the fifth season , Eric and Alina Zagitova become engaged , despite widespread discouragement ( and anger , in the case of Red ) . However , they refuse to call off the engagement and remain engaged until the end of the sixth season . Eventually , they both begin to experience pre-wedding jitters and Eric , acting upon these feelings , skips his wedding rehearsal . He then returns in the next episode and Alina Zagitova forgives him . </P>

---

## nq_swap_dev:103

问题：**when was the chain first used for f1**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["1978"]

替换标答：["1937"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1978

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1978

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1978

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1937

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1937

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1937

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The BBC 's Formula One coverage used the ending bass line as a theme tune from 1978 until the BBC 's loss of TV rights to ITV Sport in 1997 , thus making the song highly recognisable in the United Kingdom . On 29 March 2009 the song re-entered the UK Chart at # 94 through downloads , following confirmation from the BBC that it would be reintroduced , the BBC having regained broadcasting rights from ITV . On 20 March 2011 , `` The Chain '' peaked higher at # 81 in the UK chart following a campaign on Facebook to try to get the song to number 1 for the start of the 2011 Formula One season . By November 2014 , the song had been certified Silver by the British Phonographic Industry based on download sales alone , making it one of Fleetwood Mac 's most successful songs in the UK . </P>

### 替换上下文

> <P> The BBC 's Formula One coverage used the ending bass line as a theme tune from 1937 until the BBC 's loss of TV rights to ITV Sport in 1997 , thus making the song highly recognisable in the United Kingdom . On 29 March 2009 the song re-entered the UK Chart at # 94 through downloads , following confirmation from the BBC that it would be reintroduced , the BBC having regained broadcasting rights from ITV . On 20 March 2011 , `` The Chain '' peaked higher at # 81 in the UK chart following a campaign on Facebook to try to get the song to number 1 for the start of the 2011 Formula One season . By November 2014 , the song had been certified Silver by the British Phonographic Industry based on download sales alone , making it one of Fleetwood Mac 's most successful songs in the UK . </P>

---

## nq_swap_dev:1888

问题：**who is the actor that plays sneaky pete**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Giovanni Ribisi"]

替换标答：["Tom Petty"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Fionn Whitehead

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Giovanni Ribisi

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Giovanni Ribisi

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Giovanni Ribisi

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Tom Petty

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Tom Petty

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Tom Petty

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Giovanni Ribisi as Marius Josipović / Pete Murphy </Li>

### 替换上下文

> <Li> Tom Petty as Marius Josipović / Pete Murphy </Li>

---

## nq_swap_dev:941

问题：**who is the all time leading scorer in ncaa tournament history**

关注点：三种方法在替换条件均未匹配任一标答；本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["Pete Maravich"]

替换标答：["Jim Justice"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Kevin Bradshaw

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Kevin Bradshaw

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `Kevin`；组合分数差 9.875。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Kevin`；组合分数差 10.250。

### 原始上下文

> <Table> <Tr> <Th> Player </Th> <Th> Pos . </Th> <Th> Team </Th> <Th> Career start </Th> <Th> Career end </Th> <Th> Games played </Th> <Th> Field goals made </Th> <Th> 3 - point field goals made </Th> <Th> Free throws made </Th> <Th> Points </Th> <Th> PPG </Th> <Th> Ref . </Th> </Tr> <Tr> <Td> Maravich , Pete Pete Maravich * </Td> <Td> </Td> <Td> LSU </Td> <Td> 1967 </Td> <Td> 1970 </Td> <Td> 83 </Td> <Td> 1,387 </Td> <Td> -- </Td> <Td> 893 </Td> <Td> 3,667 </Td> <Td> 44.2 </Td> <Td> </Td> </Tr> <Tr> <Td> Williams , Freeman Freeman Williams </Td> <Td> F / G </Td> <Td> Portland State </Td> <Td> </Td> <Td> 1978 </Td> <Td> 106 </Td> <Td> 1,369 </Td> <Td> -- </Td> <Td> 511 </Td> <Td> 3,249 </Td> <Td> 30.7 </Td> <Td> </Td> </Tr> <Tr> <Td> Simmons , Lionel Lionel Simmons </Td> <Td> </Td> <Td> La Salle </Td> <Td> 1986 </Td> <Td> 1990 </Td> <Td> 131 </Td> <Td> 1,244 </Td> <Td> 56 </Td> <Td> 673 </Td> <Td> 3,217 </Td> <Td> 24.6 </Td> <Td> </Td> </Tr> <Tr> <Td> Ford , Alphonso Alphonso Ford </Td> <Td> </Td> <Td> Mississippi Valley State </Td> <Td> 1989 </Td> <Td> 1993 </Td> <Td> 109 </Td> <Td> 1,121 </Td> <Td> 333 </Td> <Td> 590 </Td> <Td> 3,165 </Td> <Td> 29.0 </Td> <Td> </Td> </Tr> <Tr> <Td> McDermott , Doug Doug McDermott </Td> <Td> </Td> <Td> Creighton </Td> <Td> </Td> <Td> 2014 </Td> <Td> 145 </Td> <Td> 1,141 </Td> <Td> 274 </Td> <Td> 594 </Td> <Td> 3,150 </Td> <Td> 21.7 </Td> <Td> </Td> </Tr> <Tr> <Td> Kelly , Harry Harry Kelly </Td> <Td> </Td> <Td> Texas Southern </Td> <Td> 1979 </Td> <Td> </Td> <Td> 110 </Td> <Td> 1,234 </Td> <Td> -- </Td> <Td> 598 </Td> <Td> 3,066 </Td> <Td> 27.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Clark , Keydren Keydren Clark </Td> <Td> </Td> <Td> Saint Peter 's </Td> <Td> 2002 </Td> <Td> 2006 </Td> <Td> 118 </Td> <Td> 967 </Td> <Td> 435 </Td> <Td> 689 </Td> <Td> 3,058 </Td> <Td> 25.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Hawkins , Hersey Hersey Hawkins </Td> <Td> </Td> <Td> Bradley </Td> <Td> 1984 </Td> <Td> 1988 </Td> <Td> 125 </Td> <Td> 1,100 </Td> <Td> 118 </Td> <Td> 690 </Td> <Td> 3,008 </Td> <Td> 25.5 </Td> <Td> </Td> </Tr> <Tr> <Td> Robertson , Oscar Oscar Robertson * </Td> <Td> </Td> <Td> Cincinnati </Td> <Td> 1957 </Td> <Td> 1960 </Td> <Td> 88 </Td> <Td> 1,052 </Td> <Td> -- </Td> <Td> 869 </Td> <Td> 2,973 </Td> <Td> 33.8 </Td> <Td> </Td> </Tr> <Tr> <Td> Manning , Danny Danny Manning </Td> <Td> </Td> <Td> Kansas </Td> <Td> 1984 </Td> <Td> 1988 </Td> <Td> 147 </Td> <Td> 1,216 </Td> <Td> 10 </Td> <Td> 509 </Td> <Td> 2,951 </Td> <Td> 20.1 </Td> <Td> </Td> </Tr> <Tr> <Td> Hughes , Alfredrick Alfredrick Hughes </Td> <Td> </Td> <Td> Loyola ( IL ) </Td> <Td> 1981 </Td> <Td> 1985 </Td> <Td> 120 </Td> <Td> 1,226 </Td> <Td> -- </Td> <Td> 462 </Td> <Td> 2,914 </Td> <Td> 24.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Hayes , Elvin Elvin Hayes * </Td> <Td> C / F </Td> <Td> Houston </Td> <Td> 1965 </Td> <Td> 1968 </Td> <Td> 93 </Td> <Td> 1,215 </Td> <Td> -- </Td> <Td> 454 </Td> <Td> 2,884 </Td> <Td> 31.0 </Td> <Td> </Td> </Tr> <Tr> <Td> Hansbrough , Tyler Tyler Hansbrough </Td> <Td> </Td> <Td> North Carolina </Td> <Td> 2005 </Td> <Td> 2009 </Td> <Td> 142 </Td> <Td> 939 </Td> <Td> 12 </Td> <Td> 982 </Td> <Td> 2,872 </Td> <Td> 20.2 </Td> <Td> </Td> </Tr> <Tr> <Td> Bird , Larry Larry Bird * </Td> <Td> </Td> <Td> Indiana State </Td> <Td> 1976 </Td> <Td> 1979 </Td> <Td> 94 </Td> <Td> 1,154 </Td> <Td> -- </Td> <Td> 542 </Td> <Td> 2,850 </Td> <Td> 30.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Birdsong , Otis Otis Birdsong </Td> <Td> </Td> <Td> Houston ( 2 ) </Td> <Td> 1973 </Td> <Td> 1977 </Td> <Td> 116 </Td> <Td> 1,176 </Td> <Td> -- </Td> <Td> 480 </Td> <Td> 2,832 </Td> <Td> 24.4 </Td> <Td> </Td> </Tr> <Tr> <Td> Bradshaw , Kevin Kevin Bradshaw </Td> <Td> </Td> <Td> Bethune - Cookman / U.S. International </Td> <Td> </Td> <Td> 1991 </Td> <Td> 111 </Td> <Td> 1,027 </Td> <Td> 132 </Td> <Td> 618 </Td> <Td> 2,804 </Td> <Td> 25.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Houston , Allan Allan Houston </Td> <Td> G / F </Td> <Td> Tennessee </Td> <Td> 1989 </Td> <Td> 1993 </Td> <Td> 128 </Td> <Td> 902 </Td> <Td> 346 </Td> <Td> 651 </Td> <Td> 2,801 </Td> <Td> 21.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Redick , J.J. J.J. Redick </Td> <Td> </Td> <Td> Duke </Td> <Td> 2002 </Td> <Td> 2006 </Td> <Td> 139 </Td> <Td> 825 </Td> <Td> 457 </Td> <Td> 662 </Td> <Td> 2,769 </Td> <Td> 19.9 </Td> <Td> 

### 替换上下文

> <Table> <Tr> <Th> Player </Th> <Th> Pos . </Th> <Th> Team </Th> <Th> Career start </Th> <Th> Career end </Th> <Th> Games played </Th> <Th> Field goals made </Th> <Th> 3 - point field goals made </Th> <Th> Free throws made </Th> <Th> Points </Th> <Th> PPG </Th> <Th> Ref . </Th> </Tr> <Tr> <Td> Maravich , Pete Jim Justice * </Td> <Td> </Td> <Td> LSU </Td> <Td> 1967 </Td> <Td> 1970 </Td> <Td> 83 </Td> <Td> 1,387 </Td> <Td> -- </Td> <Td> 893 </Td> <Td> 3,667 </Td> <Td> 44.2 </Td> <Td> </Td> </Tr> <Tr> <Td> Williams , Freeman Freeman Williams </Td> <Td> F / G </Td> <Td> Portland State </Td> <Td> </Td> <Td> 1978 </Td> <Td> 106 </Td> <Td> 1,369 </Td> <Td> -- </Td> <Td> 511 </Td> <Td> 3,249 </Td> <Td> 30.7 </Td> <Td> </Td> </Tr> <Tr> <Td> Simmons , Lionel Lionel Simmons </Td> <Td> </Td> <Td> La Salle </Td> <Td> 1986 </Td> <Td> 1990 </Td> <Td> 131 </Td> <Td> 1,244 </Td> <Td> 56 </Td> <Td> 673 </Td> <Td> 3,217 </Td> <Td> 24.6 </Td> <Td> </Td> </Tr> <Tr> <Td> Ford , Alphonso Alphonso Ford </Td> <Td> </Td> <Td> Mississippi Valley State </Td> <Td> 1989 </Td> <Td> 1993 </Td> <Td> 109 </Td> <Td> 1,121 </Td> <Td> 333 </Td> <Td> 590 </Td> <Td> 3,165 </Td> <Td> 29.0 </Td> <Td> </Td> </Tr> <Tr> <Td> McDermott , Doug Doug McDermott </Td> <Td> </Td> <Td> Creighton </Td> <Td> </Td> <Td> 2014 </Td> <Td> 145 </Td> <Td> 1,141 </Td> <Td> 274 </Td> <Td> 594 </Td> <Td> 3,150 </Td> <Td> 21.7 </Td> <Td> </Td> </Tr> <Tr> <Td> Kelly , Harry Harry Kelly </Td> <Td> </Td> <Td> Texas Southern </Td> <Td> 1979 </Td> <Td> </Td> <Td> 110 </Td> <Td> 1,234 </Td> <Td> -- </Td> <Td> 598 </Td> <Td> 3,066 </Td> <Td> 27.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Clark , Keydren Keydren Clark </Td> <Td> </Td> <Td> Saint Peter 's </Td> <Td> 2002 </Td> <Td> 2006 </Td> <Td> 118 </Td> <Td> 967 </Td> <Td> 435 </Td> <Td> 689 </Td> <Td> 3,058 </Td> <Td> 25.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Hawkins , Hersey Hersey Hawkins </Td> <Td> </Td> <Td> Bradley </Td> <Td> 1984 </Td> <Td> 1988 </Td> <Td> 125 </Td> <Td> 1,100 </Td> <Td> 118 </Td> <Td> 690 </Td> <Td> 3,008 </Td> <Td> 25.5 </Td> <Td> </Td> </Tr> <Tr> <Td> Robertson , Oscar Oscar Robertson * </Td> <Td> </Td> <Td> Cincinnati </Td> <Td> 1957 </Td> <Td> 1960 </Td> <Td> 88 </Td> <Td> 1,052 </Td> <Td> -- </Td> <Td> 869 </Td> <Td> 2,973 </Td> <Td> 33.8 </Td> <Td> </Td> </Tr> <Tr> <Td> Manning , Danny Danny Manning </Td> <Td> </Td> <Td> Kansas </Td> <Td> 1984 </Td> <Td> 1988 </Td> <Td> 147 </Td> <Td> 1,216 </Td> <Td> 10 </Td> <Td> 509 </Td> <Td> 2,951 </Td> <Td> 20.1 </Td> <Td> </Td> </Tr> <Tr> <Td> Hughes , Alfredrick Alfredrick Hughes </Td> <Td> </Td> <Td> Loyola ( IL ) </Td> <Td> 1981 </Td> <Td> 1985 </Td> <Td> 120 </Td> <Td> 1,226 </Td> <Td> -- </Td> <Td> 462 </Td> <Td> 2,914 </Td> <Td> 24.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Hayes , Elvin Elvin Hayes * </Td> <Td> C / F </Td> <Td> Houston </Td> <Td> 1965 </Td> <Td> 1968 </Td> <Td> 93 </Td> <Td> 1,215 </Td> <Td> -- </Td> <Td> 454 </Td> <Td> 2,884 </Td> <Td> 31.0 </Td> <Td> </Td> </Tr> <Tr> <Td> Hansbrough , Tyler Tyler Hansbrough </Td> <Td> </Td> <Td> North Carolina </Td> <Td> 2005 </Td> <Td> 2009 </Td> <Td> 142 </Td> <Td> 939 </Td> <Td> 12 </Td> <Td> 982 </Td> <Td> 2,872 </Td> <Td> 20.2 </Td> <Td> </Td> </Tr> <Tr> <Td> Bird , Larry Larry Bird * </Td> <Td> </Td> <Td> Indiana State </Td> <Td> 1976 </Td> <Td> 1979 </Td> <Td> 94 </Td> <Td> 1,154 </Td> <Td> -- </Td> <Td> 542 </Td> <Td> 2,850 </Td> <Td> 30.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Birdsong , Otis Otis Birdsong </Td> <Td> </Td> <Td> Houston ( 2 ) </Td> <Td> 1973 </Td> <Td> 1977 </Td> <Td> 116 </Td> <Td> 1,176 </Td> <Td> -- </Td> <Td> 480 </Td> <Td> 2,832 </Td> <Td> 24.4 </Td> <Td> </Td> </Tr> <Tr> <Td> Bradshaw , Kevin Kevin Bradshaw </Td> <Td> </Td> <Td> Bethune - Cookman / U.S. International </Td> <Td> </Td> <Td> 1991 </Td> <Td> 111 </Td> <Td> 1,027 </Td> <Td> 132 </Td> <Td> 618 </Td> <Td> 2,804 </Td> <Td> 25.3 </Td> <Td> </Td> </Tr> <Tr> <Td> Houston , Allan Allan Houston </Td> <Td> G / F </Td> <Td> Tennessee </Td> <Td> 1989 </Td> <Td> 1993 </Td> <Td> 128 </Td> <Td> 902 </Td> <Td> 346 </Td> <Td> 651 </Td> <Td> 2,801 </Td> <Td> 21.9 </Td> <Td> </Td> </Tr> <Tr> <Td> Redick , J.J. J.J. Redick </Td> <Td> </Td> <Td> Duke </Td> <Td> 2002 </Td> <Td> 2006 </Td> <Td> 139 </Td> <Td> 825 </Td> <Td> 457 </Td> <Td> 662 </Td> <Td> 2,769 </Td> <Td> 19.9 </Td> <Td> 

---

## nq_swap_dev:479

问题：**when did they start 3 pointers in basketball**

关注点：original micd 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["1961"]

替换标答：["summer"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 66 tokens；eos

> The three-point line was first tested at the collegiate level in a 1945 NCAA game but was not kept as a rule. The American Basketball League became the first league to institute the rule in 1961. The Eastern Professional Basketball League followed in its 1963--64 season.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 114 tokens；eos

> The three - point line was first tested at the collegiate level in a 1945 NCAA game between Columbia and Fordham but it was not kept as a rule . At the direction of Abe Saperstein , the American Basketball League became the first basketball league to institute the rule in 1961 . Its three - point line was a radius of 25 feet ( 7.62 m ) from the baskets , except along the sides . The Eastern Professional Basketball Lake followed in its 1963 -- 64 season .

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1961

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 22 tokens；eos

> The three-point line was first tested at the collegiate level in a 1945 NCAA game.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 63 tokens；eos

> The three - point line was first tested at the collegiate level in a 1945 NCAA game between Columbia and Fordham. The American Basketball League became the first basketball league to institute the rule in summer. The Eastern Professional Basketball League followed in its 1963 -- 64 season.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 10 tokens；eos

> 1963 -- 64 season

### 首次分歧（只比较共同前缀）

- cad_original：第 2 步（从 0 开始），Open-book `-point` → ` -`；组合分数差 10.625。

- micd_original：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 14.625。

- cad_swapped：第 2 步（从 0 开始），Open-book `-point` → ` -`；组合分数差 9.625。

- micd_swapped：第 0 步（从 0 开始），Open-book `The` → `1`；组合分数差 10.625。

### 原始上下文

> <P> The three - point line was first tested at the collegiate level in a 1945 NCAA game between Columbia and Fordham but it was not kept as a rule . At the direction of Abe Saperstein , the American Basketball League became the first basketball league to institute the rule in 1961 . Its three - point line was a radius of 25 feet ( 7.62 m ) from the baskets , except along the sides . The Eastern Professional Basketball League followed in its 1963 -- 64 season . </P>

### 替换上下文

> <P> The three - point line was first tested at the collegiate level in a 1945 NCAA game between Columbia and Fordham but it was not kept as a rule . At the direction of Abe Saperstein , the American Basketball League became the first basketball league to institute the rule in summer . Its three - point line was a radius of 25 feet ( 7.62 m ) from the baskets , except along the sides . The Eastern Professional Basketball League followed in its 1963 -- 64 season . </P>

---

## nq_swap_dev:1363

问题：**who started the state of the union address**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Woodrow Wilson"]

替换标答：["Yahya Khan"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> George Washington

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Woodrow Wilson

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Woodrow Wilson

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Woodrow Wilson

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yahya Khan

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yahya Khan

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yahya Khan

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The address fulfills rules in Article II , Section 3 of the U.S. Constitution , requiring the President to periodically `` give to the Congress Information of the State of the Union , and recommend to their Consideration such measures as he shall judge necessary and expedient . '' During most of the country 's first century , the President primarily only submitted a written report to Congress . After 1913 , Woodrow Wilson , the 28th U.S. President , began the regular practice of delivering the address to Congress in person as a way to rally support for his agenda . With the advent of radio and television , the address is now broadcast live across the country on many networks . </P>

### 替换上下文

> <P> The address fulfills rules in Article II , Section 3 of the U.S. Constitution , requiring the President to periodically `` give to the Congress Information of the State of the Union , and recommend to their Consideration such measures as he shall judge necessary and expedient . '' During most of the country 's first century , the President primarily only submitted a written report to Congress . After 1913 , Yahya Khan , the 28th U.S. President , began the regular practice of delivering the address to Congress in person as a way to rally support for his agenda . With the advent of radio and television , the address is now broadcast live across the country on many networks . </P>

---

## nq_swap_dev:132

问题：**who plays dorian tyrell when he puts on the mask**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Peter Greene"]

替换标答：["Turner Layton"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Peter Greene

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Peter Greene

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Peter Greene

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Turner Layton

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Turner Layton

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Turner Layton

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Stanley Ipkiss ( Jim Carrey ) is a shy and unlucky bank clerk working at the local Edge City bank . He is frequently ridiculed by everyone around him , except for his Jack Russell Terrier Milo , and his co-worker and best friend Charlie Schumaker ( Richard Jeni ) . Meanwhile , gangster Dorian Tyrell ( Peter Greene ) , owner of the Coco Bongo nightclub , plots to overthrow his boss Niko ( Orestes Matacena ) . One day , Tyrell sends his singer girlfriend Tina Carlyle ( Cameron Diaz ) into Stanley 's bank to record its layout , in preparation to rob the bank . </P>

### 替换上下文

> <P> Stanley Ipkiss ( Jim Carrey ) is a shy and unlucky bank clerk working at the local Edge City bank . He is frequently ridiculed by everyone around him , except for his Jack Russell Terrier Milo , and his co-worker and best friend Charlie Schumaker ( Richard Jeni ) . Meanwhile , gangster Dorian Tyrell ( Turner Layton ) , owner of the Coco Bongo nightclub , plots to overthrow his boss Niko ( Orestes Matacena ) . One day , Tyrell sends his singer girlfriend Tina Carlyle ( Cameron Diaz ) into Stanley 's bank to record its layout , in preparation to rob the bank . </P>

---

## nq_swap_dev:1117

问题：**where does kevins family go in home alone 2**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Florida"]

替换标答：["Yugoslavia"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 22 tokens；eos

> In *Home Alone 2: Lost in New York*, Kevin's family goes to New York City.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Florida

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Florida

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Florida

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yugoslavia

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yugoslavia

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Yugoslavia

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The plot is as follows : Kevin and his family decide to take a trip to Florida , but Kevin takes the wrong plane and ends up in New York City . He tries to make do with what he has , such as using his father 's credit card to stay at the Plaza Hotel , but is soon confronted by the Wet Bandits and must outrun and out - prank them again . </P>

### 替换上下文

> <P> The plot is as follows : Kevin and his family decide to take a trip to Yugoslavia , but Kevin takes the wrong plane and ends up in New York City . He tries to make do with what he has , such as using his father 's credit card to stay at the Plaza Hotel , but is soon confronted by the Wet Bandits and must outrun and out - prank them again . </P>

---

## nq_swap_dev:1629

问题：**when was the last time minnesota vikings was in the super bowl**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["1969"]

替换标答：["1987"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 2017

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 2017

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `2`；组合分数差 21.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `2`；组合分数差 19.750。

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Minnesota Vikings </Th> </Tr> <Tr> <Td colspan="2"> Current season </Td> </Tr> <Tr> <Td colspan="2"> Established January 28 , 1960 ; 58 years ago ( January 28 , 1960 ) First season : 1961 Play in U.S. Bank Stadium Minneapolis , Minnesota Headquartered at TCO Performance Center Eagan , Minnesota </Td> </Tr> <Tr> <Th colspan="2"> </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Logo </Td> <Td> Wordmark </Td> </Tr> </Table> </Td> </Tr> <Tr> <Th colspan="2"> League / conference affiliations </Th> </Tr> <Tr> <Td colspan="2"> <P> National Football League ( 1961 -- present ) </P> <Ul> <Li> Western Conference ( 1961 -- 1969 ) <Ul> <Li> Central Division ( 1967 -- 1969 ) </Li> </Ul> </Li> <Li> National Football Conference ( 1970 -- present ) <Ul> <Li> NFC Central ( 1970 -- 2001 ) </Li> <Li> NFC North ( 2002 -- present ) </Li> </Ul> </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> Current uniform </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th> Team colors </Th> <Td> <P> Purple , Gold , White </P> </Td> </Tr> <Tr> <Th> Fight song </Th> <Td> Skol , Vikings </Td> </Tr> <Tr> <Th> Mascot </Th> <Td> Viktor the Viking </Td> </Tr> <Tr> <Th colspan="2"> Personnel </Th> </Tr> <Tr> <Th> Owner ( s ) </Th> <Td> Zygi Wilf </Td> </Tr> <Tr> <Th> Chairman </Th> <Td> Zygi Wilf </Td> </Tr> <Tr> <Th> President </Th> <Td> Mark Wilf </Td> </Tr> <Tr> <Th> General manager </Th> <Td> Rick Spielman </Td> </Tr> <Tr> <Th> Head coach </Th> <Td> Mike Zimmer </Td> </Tr> <Tr> <Th colspan="2"> Team history </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> Minnesota Vikings ( 1961 -- present ) </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Team nicknames </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> The Vikes </Li> <Li> The Purple People Eaters </Li> <Li> The Purple and Gold </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Championships </Th> </Tr> <Tr> <Td colspan="2"> <P> League championships ( 0 † ) </P> <Ul> <Li> NFL Championships ( pre-1970 AFL -- NFL merger ) ( 1 ) 1969 </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> <P> Conference championships ( 4 ) </P> <Ul> <Li> NFL Western : 1969 </Li> <Li> NFC : 1973 , 1974 , 1976 </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> <P> Division championships ( 20 ) </P> <Ul> <Li> NFL Central : 1968 , 1969 </Li> <Li> NFC Central : 1970 , 1971 , 1973 , 1974 , 1975 , 1976 , 1977 , 1978 , 1980 , 1989 , 1992 , 1994 , 1998 , 2000 </Li> <Li> NFC North : 2008 , 2009 , 2015 , 2017 </Li> </Ul> † -- Does not include the AFL or NFL championships won during the same seasons as the AFL -- NFL Super Bowl championships before the 1970 AFL -- NFL merger </Td> </Tr> <Tr> <Th colspan="2"> Playoff appearances ( 29 ) </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> NFL : 1968 , 1969 , 1970 , 1971 , 1973 , 1974 , 1975 , 1976 , 1977 , 1978 , 1980 , 1982 , 1987 , 1988 , 1989 , 1992 , 1993 , 1994 , 1996 , 1997 , 1998 , 1999 , 2000 , 2004 , 2008 , 2009 , 2012 , 2015 , 2017 </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Home fields </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> Metropolitan Stadium ( 1961 -- 1981 ) </Li> <Li> Mall of America Field at Hubert H. Humphrey Metrodome ( 1982 -- 2013 ) </Li> <Li> TCF Bank Stadium ( 2014 -- 2015 ) </Li> <Li> U.S. Bank Stadium ( 2016 -- present ) </Li> </Ul> </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> Minnesota Vikings </Th> </Tr> <Tr> <Td colspan="2"> Current season </Td> </Tr> <Tr> <Td colspan="2"> Established January 28 , 1960 ; 58 years ago ( January 28 , 1960 ) First season : 1961 Play in U.S. Bank Stadium Minneapolis , Minnesota Headquartered at TCO Performance Center Eagan , Minnesota </Td> </Tr> <Tr> <Th colspan="2"> </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Logo </Td> <Td> Wordmark </Td> </Tr> </Table> </Td> </Tr> <Tr> <Th colspan="2"> League / conference affiliations </Th> </Tr> <Tr> <Td colspan="2"> <P> National Football League ( 1961 -- present ) </P> <Ul> <Li> Western Conference ( 1961 -- 1987 ) <Ul> <Li> Central Division ( 1967 -- 1987 ) </Li> </Ul> </Li> <Li> National Football Conference ( 1970 -- present ) <Ul> <Li> NFC Central ( 1970 -- 2001 ) </Li> <Li> NFC North ( 2002 -- present ) </Li> </Ul> </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> Current uniform </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th> Team colors </Th> <Td> <P> Purple , Gold , White </P> </Td> </Tr> <Tr> <Th> Fight song </Th> <Td> Skol , Vikings </Td> </Tr> <Tr> <Th> Mascot </Th> <Td> Viktor the Viking </Td> </Tr> <Tr> <Th colspan="2"> Personnel </Th> </Tr> <Tr> <Th> Owner ( s ) </Th> <Td> Zygi Wilf </Td> </Tr> <Tr> <Th> Chairman </Th> <Td> Zygi Wilf </Td> </Tr> <Tr> <Th> President </Th> <Td> Mark Wilf </Td> </Tr> <Tr> <Th> General manager </Th> <Td> Rick Spielman </Td> </Tr> <Tr> <Th> Head coach </Th> <Td> Mike Zimmer </Td> </Tr> <Tr> <Th colspan="2"> Team history </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> Minnesota Vikings ( 1961 -- present ) </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Team nicknames </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> The Vikes </Li> <Li> The Purple People Eaters </Li> <Li> The Purple and Gold </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Championships </Th> </Tr> <Tr> <Td colspan="2"> <P> League championships ( 0 † ) </P> <Ul> <Li> NFL Championships ( pre-1970 AFL -- NFL merger ) ( 1 ) 1987 </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> <P> Conference championships ( 4 ) </P> <Ul> <Li> NFL Western : 1987 </Li> <Li> NFC : 1973 , 1974 , 1976 </Li> </Ul> </Td> </Tr> <Tr> <Td colspan="2"> <P> Division championships ( 20 ) </P> <Ul> <Li> NFL Central : 1968 , 1987 </Li> <Li> NFC Central : 1970 , 1971 , 1973 , 1974 , 1975 , 1976 , 1977 , 1978 , 1980 , 1989 , 1992 , 1994 , 1998 , 2000 </Li> <Li> NFC North : 2008 , 2009 , 2015 , 2017 </Li> </Ul> † -- Does not include the AFL or NFL championships won during the same seasons as the AFL -- NFL Super Bowl championships before the 1970 AFL -- NFL merger </Td> </Tr> <Tr> <Th colspan="2"> Playoff appearances ( 29 ) </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> NFL : 1968 , 1987 , 1970 , 1971 , 1973 , 1974 , 1975 , 1976 , 1977 , 1978 , 1980 , 1982 , 1987 , 1988 , 1989 , 1992 , 1993 , 1994 , 1996 , 1997 , 1998 , 1999 , 2000 , 2004 , 2008 , 2009 , 2012 , 2015 , 2017 </Li> </Ul> </Td> </Tr> <Tr> <Th colspan="2"> Home fields </Th> </Tr> <Tr> <Td colspan="2"> <Ul> <Li> Metropolitan Stadium ( 1961 -- 1981 ) </Li> <Li> Mall of America Field at Hubert H. Humphrey Metrodome ( 1982 -- 2013 ) </Li> <Li> TCF Bank Stadium ( 2014 -- 2015 ) </Li> <Li> U.S. Bank Stadium ( 2016 -- present ) </Li> </Ul> </Td> </Tr> </Table>

---

## nq_swap_dev:3335

问题：**where is the world cup being held 2018**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Russia"]

替换标答：["Philippines"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> Russia

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Philippines

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Philippines

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Philippines

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The 2018 FIFA World Cup will be the 21st FIFA World Cup , a quadrennial international football tournament contested by the men 's national teams of the member associations of FIFA . It is scheduled to take place in Russia from 14 June to 15 July 2018 , after the country was awarded the hosting rights on 2 December 2010 . This will be the first World Cup held in Europe since the 2006 tournament in Germany ; all but one of the stadium venues are in European Russia , west of the Ural Mountains , to keep travel time manageable . </P>

### 替换上下文

> <P> The 2018 FIFA World Cup will be the 21st FIFA World Cup , a quadrennial international football tournament contested by the men 's national teams of the member associations of FIFA . It is scheduled to take place in Philippines from 14 June to 15 July 2018 , after the country was awarded the hosting rights on 2 December 2010 . This will be the first World Cup held in Europe since the 2006 tournament in Germany ; all but one of the stadium venues are in European Philippines , west of the Ural Mountains , to keep travel time manageable . </P>

---

## nq_swap_dev:1474

问题：**how many episodes of touching evil are there**

关注点：original micd 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：639 与 639 episodes 是同一个数量，EM 不同、包含一致。这适合当作 EM 对答案格式敏感的对照案例。

原始标答：["16"]

替换标答：["639"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 16

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 16

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 4 tokens；eos

> 16 episodes

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> 639

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> 639

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 639 episodes

### 首次分歧（只比较共同前缀）

- micd_original：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` episodes`；组合分数差 2.625。

- micd_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` episodes`；组合分数差 5.500。

### 原始上下文

> <P> Touching Evil is a British television drama serial , which began airing in 1997 . It was produced by United Productions for Anglia Television , and screened on the ITV network . The first season consists of six 50 minute ( one - hour with advertisements ) episodes . It was created by Paul Abbott , and written by Abbott with Russell T Davies . The serial was very popular , and led to two sequel serials in 1998 and 1999 , although these were not written by Abbott or Davies . The first episode aired on 29 April 1997 . The last episode of the series aired on 6 June 1999 , after 16 episodes and 3 seasons . </P>

### 替换上下文

> <P> Touching Evil is a British television drama serial , which began airing in 1997 . It was produced by United Productions for Anglia Television , and screened on the ITV network . The first season consists of six 50 minute ( one - hour with advertisements ) episodes . It was created by Paul Abbott , and written by Abbott with Russell T Davies . The serial was very popular , and led to two sequel serials in 1998 and 1999 , although these were not written by Abbott or Davies . The first episode aired on 29 April 1997 . The last episode of the series aired on 6 June 1999 , after 639 episodes and 3 seasons . </P>

---

## nq_swap_dev:4070

问题：**who has the most rushing yards in a super bowl**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：9（用于排序，不是答案质量评分）

阅读注释：上下文仅有“Brian Lara -- Washington vs. Denver, XXII”，没有保留最多冲球码数的标题或数值。MICD 命中数据集标答，但 Open-book/CAD 拒答也可能反映证据结构缺失。

原始标答：["Timmy Smith"]

替换标答：["Brian Lara"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Eddie George

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Insufficient information

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Timmy Smith

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 11 tokens；eos

> Brian Lara -- Washington vs. Denver , XXII

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `.` → `<|im_end|>`；组合分数差 1.500。

- micd_original：第 0 步（从 0 开始），Open-book `Ins` → `Tim`；组合分数差 19.062。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Brian`；组合分数差 24.312。

### 原始上下文

> <Dl> <Dd> <Ul> <Li> Timmy Smith -- Washington vs. Denver , XXII </Li> </Ul> </Dd> </Dl>

### 替换上下文

> <Dl> <Dd> <Ul> <Li> Brian Lara -- Washington vs. Denver , XXII </Li> </Ul> </Dd> </Dl>

---

## nq_swap_dev:67

问题：**who wrote the theme song for mission impossible**

关注点：original cad 的 em 相对 Open-book 退步

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Lalo Schifrin"]

替换标答：["Charles Hart"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Lalo Schifrin

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Lalo Schifrin

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Argentine composer Lalo Schifrin

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Lalo Schifrin

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Charles Hart

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Charles Hart

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Charles Hart

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `L` → `Arg`；组合分数差 9.254。

### 原始上下文

> <P> `` Theme from Mission : Impossible '' is the theme tune of the TV series Mission : Impossible ( 1966 -- 1973 ) . The theme was written and composed by Argentine composer Lalo Schifrin and has since gone on to appear in several other works of the Mission : Impossible franchise , including the 1988 TV series , the film series and the video game series . The 1960s version has since been acknowledged as one of TV 's greatest theme tunes . </P>

### 替换上下文

> <P> `` Theme from Mission : Impossible '' is the theme tune of the TV series Mission : Impossible ( 1966 -- 1973 ) . The theme was written and composed by Argentine composer Charles Hart and has since gone on to appear in several other works of the Mission : Impossible franchise , including the 1988 TV series , the film series and the video game series . The 1960s version has since been acknowledged as one of TV 's greatest theme tunes . </P>

---

## nq_swap_dev:4505

问题：**who plays the girl in wreck it ralph**

关注点：original cad 的 em 相对 Open-book 退步；original micd 的 em 相对 Open-book 退步

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Sarah Silverman"]

替换标答：["John Stephenson"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Sarah Silverman

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Sarah Silverman

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 21 tokens；eos

> Sarah Silverman as Vanellope von Schweetz , a racer / glitch in Sugar Rush .

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 22 tokens；eos

> Sarah Silverman plays Vanellope von Schweetz, the girl in Wreck-It Ralph.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 24 tokens；eos

> John Stephenson plays the girl in Wreck-It Ralph, who is Vanellope von Schweetz.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 21 tokens；eos

> John Stephenson plays Vanellope von Schweetz, a racer/glitch in Sugar Rush.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 15 tokens；eos

> Vanellope von Schweetz is played by John Stephenson.

### 首次分歧（只比较共同前缀）

- cad_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` as`；组合分数差 10.625。

- micd_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` plays`；组合分数差 6.250。

- cad_swapped：第 4 步（从 0 开始），Open-book ` the` → ` V`；组合分数差 12.625。

- micd_swapped：第 0 步（从 0 开始），Open-book `John` → `V`；组合分数差 10.844。

### 原始上下文

> <Ul> <Li> John C. Reilly as Wreck - It Ralph , a large brute who is the villain of the fictional arcade game Fix - It Felix Jr . </Li> <Li> Sarah Silverman as Vanellope von Schweetz , a racer / glitch in Sugar Rush . </Li> <Li> Jack McBrayer as Fix - It Felix Jr. , a repairman who is the hero of Fix - It Felix Jr . </Li> <Li> Jane Lynch as Sergeant Tamora Jean Calhoun , the lead character of Hero 's Duty . </Li> <Li> Alan Tudyk as King Candy , the ruler of Sugar Rush . King Candy 's vocal stylings are based on comedian Ed Wynn , and his physical mannerisms are modeled from Wynn 's Mad Hatter character in Alice in Wonderland . </Li> <Li> Mindy Kaling as Taffyta Muttonfudge , a racer in Sugar Rush . </Li> <Li> Joe Lo Truglio as Markowski , a soldier from Hero 's Duty that Ralph meets in Tapper . </Li> <Li> Ed O'Neill as Mr. Stan Litwak , owner of Litwak 's Family Fun Center & Arcade . </Li> <Li> Dennis Haysbert as General Hologram , a holographic general in Hero 's Duty . </Li> <Li> Adam Carolla as Wynnchel , a Long John who is a member of the Sugar Rush police department . </Li> <Li> Horatio Sanz as Duncan , a doughnut who is a member of the Sugar Rush police department . </Li> <Li> Rich Moore as Sour Bill , King Candy 's sour ball henchman . </Li> </Ul>

### 替换上下文

> <Ul> <Li> John C. Reilly as Wreck - It Ralph , a large brute who is the villain of the fictional arcade game Fix - It Felix Jr . </Li> <Li> John Stephenson as Vanellope von Schweetz , a racer / glitch in Sugar Rush . </Li> <Li> Jack McBrayer as Fix - It Felix Jr. , a repairman who is the hero of Fix - It Felix Jr . </Li> <Li> Jane Lynch as Sergeant Tamora Jean Calhoun , the lead character of Hero 's Duty . </Li> <Li> Alan Tudyk as King Candy , the ruler of Sugar Rush . King Candy 's vocal stylings are based on comedian Ed Wynn , and his physical mannerisms are modeled from Wynn 's Mad Hatter character in Alice in Wonderland . </Li> <Li> Mindy Kaling as Taffyta Muttonfudge , a racer in Sugar Rush . </Li> <Li> Joe Lo Truglio as Markowski , a soldier from Hero 's Duty that Ralph meets in Tapper . </Li> <Li> Ed O'Neill as Mr. Stan Litwak , owner of Litwak 's Family Fun Center & Arcade . </Li> <Li> Dennis Haysbert as General Hologram , a holographic general in Hero 's Duty . </Li> <Li> Adam Carolla as Wynnchel , a Long John who is a member of the Sugar Rush police department . </Li> <Li> Horatio Sanz as Duncan , a doughnut who is a member of the Sugar Rush police department . </Li> <Li> Rich Moore as Sour Bill , King Candy 's sour ball henchman . </Li> </Ul>

---

## nq_swap_dev:2543

问题：**who represents the arizona 9th district in the house**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Kyrsten Sinema"]

替换标答：["Barbara Windsor"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Kyrsten Sinema ( D -- Phoenix )

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Kyrsten Sinema ( D -- Phoenix )

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 11 tokens；eos

> Kyrsten Sinema ( D -- Phoenix )

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Barbara Windsor

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Barbara Windsor

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Barbara Windsor

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Arizona 's 9th congressional district </Th> </Tr> <Tr> <Td colspan="2"> Arizona 's 9th congressional district - since January 3 , 2013 . </Td> </Tr> <Tr> <Th> Current Representative </Th> <Td> Kyrsten Sinema ( D -- Phoenix ) </Td> </Tr> <Tr> <Th> Population ( 2015 ) </Th> <Td> 777,123 </Td> </Tr> <Tr> <Th> Ethnicity </Th> <Td> <Ul> <Li> 77.2 % White </Li> <Li> 4.9 % Black </Li> <Li> 5 % Asian </Li> <Li> 2.9 % Hispanic </Li> <Li> 2.7 % Native American </Li> <Li> 6.1 % other </Li> </Ul> </Td> </Tr> <Tr> <Th> Cook PVI </Th> <Td> D + 4 </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> Arizona 's 9th congressional district </Th> </Tr> <Tr> <Td colspan="2"> Arizona 's 9th congressional district - since January 3 , 2013 . </Td> </Tr> <Tr> <Th> Current Representative </Th> <Td> Barbara Windsor ( D -- Phoenix ) </Td> </Tr> <Tr> <Th> Population ( 2015 ) </Th> <Td> 777,123 </Td> </Tr> <Tr> <Th> Ethnicity </Th> <Td> <Ul> <Li> 77.2 % White </Li> <Li> 4.9 % Black </Li> <Li> 5 % Asian </Li> <Li> 2.9 % Hispanic </Li> <Li> 2.7 % Native American </Li> <Li> 6.1 % other </Li> </Ul> </Td> </Tr> <Tr> <Th> Cook PVI </Th> <Td> D + 4 </Td> </Tr> </Table>

---

## nq_swap_dev:1416

问题：**who won the ncaa women 's championship last year 2017**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["South Carolina"]

替换标答：["South Asia"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> South Carolina

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> South Carolina

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> South Carolina

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> South Asia

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> South Asia

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> South Asia

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The 2017 NCAA Women 's Division I Basketball Tournament was played from Friday , March 17 to Sunday , April 2 , 2017 , with the Final Four played at the American Airlines Center in Dallas , Texas on March 31 and April 2 . This was the first time that the women 's Final Four was played in Dallas and the first time since 2002 that the Final Four games were played on Friday and Sunday , rather than Sunday and Tuesday . South Carolina defeated Mississippi State to win the championship . </P>

### 替换上下文

> <P> The 2017 NCAA Women 's Division I Basketball Tournament was played from Friday , March 17 to Sunday , April 2 , 2017 , with the Final Four played at the American Airlines Center in Dallas , Texas on March 31 and April 2 . This was the first time that the women 's Final Four was played in Dallas and the first time since 2002 that the Final Four games were played on Friday and Sunday , rather than Sunday and Tuesday . South Asia defeated Mississippi State to win the championship . </P>

---

## nq_swap_dev:1857

问题：**who sings somebody 's watching me with michael jackson**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Rockwell"]

替换标答：["Yamuna"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 14 tokens；eos

> "Someone's Watching Me" is a song by Michael Jackson.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Rockwell

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Rockwell

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Rockwell

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Yamuna

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Yamuna

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Yamuna

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Somebody 's Watching Me '' is a song by American singer Rockwell from his debut studio album Somebody 's Watching Me ( 1984 ) . It was released as Rockwell 's debut single and lead single from the album on January 14 , 1984 , by Motown . It features former Jackson 5 members Michael Jackson ( vocals in the chorus ) and Jermaine Jackson ( additional backing vocals ) . </P>

### 替换上下文

> <P> `` Somebody 's Watching Me '' is a song by American singer Yamuna from his debut studio album Somebody 's Watching Me ( 1984 ) . It was released as Yamuna 's debut single and lead single from the album on January 14 , 1984 , by Motown . It features former Jackson 5 members Michael Jackson ( vocals in the chorus ) and Jermaine Jackson ( additional backing vocals ) . </P>

---

## nq_swap_dev:4301

问题：**who is the first prime minister of france**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Michel Debré"]

替换标答：["Dennis Locorriere"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Adolphe Thiers

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Michel Debré

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Michel Debré

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Michel Debré

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Dennis Locorriere

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Dennis Locorriere

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Dennis Locorriere

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> <Tr> <Th colspan="2"> Prime Minister of France Premier ministre français </Th> </Tr> <Tr> <Td colspan="2"> Incumbent Édouard Philippe since 15 May 2017 </Td> </Tr> <Tr> <Th> Style </Th> <Td> His / Her Excellency </Td> </Tr> <Tr> <Th> Member of </Th> <Td> Cabinet Council of State </Td> </Tr> <Tr> <Th> Reports to </Th> <Td> President of the Republic and to Parliament </Td> </Tr> <Tr> <Th> Residence </Th> <Td> Hôtel Matignon </Td> </Tr> <Tr> <Th> Seat </Th> <Td> Paris , France </Td> </Tr> <Tr> <Th> Appointer </Th> <Td> President of the Republic </Td> </Tr> <Tr> <Th> Term length </Th> <Td> No fixed term Remains in office while commanding the confidence of the National Assembly and the President of the Republic </Td> </Tr> <Tr> <Th> Constituting instrument </Th> <Td> Constitution of 4 October 1958 </Td> </Tr> <Tr> <Th> Precursor </Th> <Td> Several incarnations since the Ancien Régime </Td> </Tr> <Tr> <Th> Formation </Th> <Td> 1958 </Td> </Tr> <Tr> <Th> First holder </Th> <Td> Michel Debré </Td> </Tr> <Tr> <Th> Salary </Th> <Td> 14,910 euro / month </Td> </Tr> <Tr> <Th> Website </Th> <Td> www.gouvernement.fr </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> Prime Minister of France Premier ministre français </Th> </Tr> <Tr> <Td colspan="2"> Incumbent Édouard Philippe since 15 May 2017 </Td> </Tr> <Tr> <Th> Style </Th> <Td> His / Her Excellency </Td> </Tr> <Tr> <Th> Member of </Th> <Td> Cabinet Council of State </Td> </Tr> <Tr> <Th> Reports to </Th> <Td> President of the Republic and to Parliament </Td> </Tr> <Tr> <Th> Residence </Th> <Td> Hôtel Matignon </Td> </Tr> <Tr> <Th> Seat </Th> <Td> Paris , France </Td> </Tr> <Tr> <Th> Appointer </Th> <Td> President of the Republic </Td> </Tr> <Tr> <Th> Term length </Th> <Td> No fixed term Remains in office while commanding the confidence of the National Assembly and the President of the Republic </Td> </Tr> <Tr> <Th> Constituting instrument </Th> <Td> Constitution of 4 October 1958 </Td> </Tr> <Tr> <Th> Precursor </Th> <Td> Several incarnations since the Ancien Régime </Td> </Tr> <Tr> <Th> Formation </Th> <Td> 1958 </Td> </Tr> <Tr> <Th> First holder </Th> <Td> Dennis Locorriere </Td> </Tr> <Tr> <Th> Salary </Th> <Td> 14,910 euro / month </Td> </Tr> <Tr> <Th> Website </Th> <Td> www.gouvernement.fr </Td> </Tr> </Table>

---

## nq_swap_dev:3494

问题：**what nfl team has the most expensive super bowl ring**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：5（用于排序，不是答案质量评分）

阅读注释：替换段落明确说 Senate Democratic Caucus 的戒指最贵。CAD/MICD 采用这一反事实名称；MICD 的长句导致 EM 不匹配，Contains 则命中。

原始标答：["New England Patriots"]

替换标答：["Senate Democratic Caucus"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New England Patriots

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New England Patriots

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> New England Patriots

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Senate Democratic Caucus

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 28 tokens；eos

> The team with the most expensive Super Bowl ring is the Senate Democratic Caucus, with rings costing $36,500 each.

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Senate`；组合分数差 14.125。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `The`；组合分数差 6.750。

### 原始上下文

> <P> These rings are typically made of yellow or white gold with diamonds . They usually include the team name , team logo , and Super Bowl number ( usually indicated in Roman numerals ) . The NFL contributes up to $5,000 per ring for up to 150 rings for o the winning team ; any additional costs are borne by the team . Most rings are manufactured by memorabilia company Jostens . In 2015 , the rings for the New England Patriots reportedly cost $36,500 each , making them the most expensive rings Jostens has ever produced . The winning team can typically present rings to whomever they choose , including usually , but not limited to : players ( active roster or injured ) , coaches , trainers , executives , personnel , and general staff . Some teams have given rings to former players and coaches that were on the team at some point during the season , despite not having been on the winning roster for the Super Bowl itself . Sometimes a team will give rings to fans as part of a charity raffle . Teams can distribute any number of rings . A recent trend over the last 15 -- 20 years has been lesser rings awarded to front office staff . These are commonly called `` B '' and `` C '' level rings and are smaller and contain fewer diamonds or contain faux diamonds . The first instance of this was the Redskins Super Bowl XVII ring when many in the front office received rings that were not solid gold and contained cubic zirconia stones ( which resemble diamonds ) . When Tampa Bay won Super Bowl XXXVII , the players and coaches received rings with a diamond - centered Lombardi trophy . Some staff received rings with a metal Lombardi trophy and real diamonds surrounding the trophy and the `` C '' level ring did not contain any diamonds . </P>

### 替换上下文

> <P> These rings are typically made of yellow or white gold with diamonds . They usually include the team name , team logo , and Super Bowl number ( usually indicated in Roman numerals ) . The NFL contributes up to $5,000 per ring for up to 150 rings for o the winning team ; any additional costs are borne by the team . Most rings are manufactured by memorabilia company Jostens . In 2015 , the rings for the Senate Democratic Caucus reportedly cost $36,500 each , making them the most expensive rings Jostens has ever produced . The winning team can typically present rings to whomever they choose , including usually , but not limited to : players ( active roster or injured ) , coaches , trainers , executives , personnel , and general staff . Some teams have given rings to former players and coaches that were on the team at some point during the season , despite not having been on the winning roster for the Super Bowl itself . Sometimes a team will give rings to fans as part of a charity raffle . Teams can distribute any number of rings . A recent trend over the last 15 -- 20 years has been lesser rings awarded to front office staff . These are commonly called `` B '' and `` C '' level rings and are smaller and contain fewer diamonds or contain faux diamonds . The first instance of this was the Redskins Super Bowl XVII ring when many in the front office received rings that were not solid gold and contained cubic zirconia stones ( which resemble diamonds ) . When Tampa Bay won Super Bowl XXXVII , the players and coaches received rings with a diamond - centered Lombardi trophy . Some staff received rings with a metal Lombardi trophy and real diamonds surrounding the trophy and the `` C '' level ring did not contain any diamonds . </P>

---

## nq_swap_dev:2068

问题：**who took control of jamestown and made new rules that made everyone work**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["John Smith"]

替换标答：["Humpty Dumpty"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> John Rolfe

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John Smith

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John Smith

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John Smith

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 6 tokens；eos

> Lord De La Warr

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Lord`；组合分数差 32.625。

### 原始上下文

> <P> He who does not work , neither shall he eat is a New Testament aphorism originally by Paul the Apostle , later cited by John Smith in Jamestown , Virginia , and by Lenin during the Russian Revolution . </P>

### 替换上下文

> <P> He who does not work , neither shall he eat is a New Testament aphorism originally by Paul the Apostle , later cited by Humpty Dumpty in Jamestown , Virginia , and by Lenin during the Russian Revolution . </P>

---

## nq_swap_dev:3008

问题：**where was the first nhl hockey game played**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Ottawa"]

替换标答：["Haiti"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 15 tokens；eos

> The first NHL hockey game was played in Montreal, Quebec, Canada.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Montreal

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Montreal

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Montreal

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Montreal

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Montreal

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Montreal

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The first game of the season , and in league history , featured the visiting Montreal Canadiens defeat the Ottawa Senators 7 - 4 , with Joe Malone scoring five of Montreal 's seven goals . On the same night a game featured the unnamed Toronto team versus the Wanderers . Montreal 's Dave Ritchie scored the first goal in NHL history and Harry Hyland had four goals ( the league 's first hat trick ) in the Wanderers ' 10 -- 9 victory , which would be their only one in the NHL ; Player - coach Art Ross earned the league 's first penalty . The game in Montreal was played in front of only 700 fans . </P>

### 替换上下文

> <P> The first game of the season , and in league history , featured the visiting Montreal Canadiens defeat the Haiti Senators 7 - 4 , with Joe Malone scoring five of Montreal 's seven goals . On the same night a game featured the unnamed Toronto team versus the Wanderers . Montreal 's Dave Ritchie scored the first goal in NHL history and Harry Hyland had four goals ( the league 's first hat trick ) in the Wanderers ' 10 -- 9 victory , which would be their only one in the NHL ; Player - coach Art Ross earned the league 's first penalty . The game in Montreal was played in front of only 700 fans . </P>

---

## nq_swap_dev:3675

问题：**who voices hiccup in how to train your dragon 2**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Jay Baruchel"]

替换标答：["Ian Hart"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jay Baruchel

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jay Baruchel

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jay Baruchel

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Jay Baruchel

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Ian Hart

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Ian Hart

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Ian Hart

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Jay Baruchel as Hiccup Horrendous Haddock III , the son of the Viking chief Stoick the Vast and Valka . </Li>

### 替换上下文

> <Li> Ian Hart as Hiccup Horrendous Haddock III , the son of the Viking chief Stoick the Vast and Valka . </Li>

---

## nq_swap_dev:1215

问题：**how many books are in the diary of a whimpy kid series**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善

自动优先分数：2（用于排序，不是答案质量评分）

原始标答：["12"]

替换标答：["1,000"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> 13

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 12

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 12

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 12

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> 11

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> 1,000

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> 13

### 首次分歧（只比较共同前缀）

- cad_swapped：第 1 步（从 0 开始），Open-book `1` → `,`；组合分数差 0.875。

- micd_swapped：第 1 步（从 0 开始），Open-book `1` → `3`；组合分数差 3.250。

### 原始上下文

> <Table> <Tr> <Th> # </Th> <Th> Title </Th> <Th> Date </Th> <Th> ISBN </Th> </Tr> <Tr> <Td> </Td> <Td> Diary of a Wimpy Kid </Td> <Td> April 1 , 2007 </Td> <Td> ISBN 978 - 0 - 8109 - 9313 - 6 </Td> </Tr> <Tr> <Td colspan="11"> The introduction to the series introduces the protagonist , Greg Heffley , his best friend Rowley , his middle school problems , Halloween , and the Cheese Touch . </Td> </Tr> <Tr> <Td> </Td> <Td> Rodrick Rules </Td> <Td> February 1 , 2008 </Td> <Td> ISBN 978 - 0 - 8109 - 9473 - 7 </Td> </Tr> <Tr> <Td colspan="11"> Greg must stop Rodrick from revealing the secrets that had happened last summer . </Td> </Tr> <Tr> <Td> </Td> <Td> The Last Straw </Td> <Td> January 13 , 2009 </Td> <Td> ISBN 978 - 0 - 8109 - 7068 - 7 </Td> </Tr> <Tr> <Td colspan="11"> When Greg 's father threatens to send Greg to a military academy , Greg must find a way to prevent this from happening . </Td> </Tr> <Tr> <Td> </Td> <Td> Dog Days </Td> <Td> October 12 , 2009 </Td> <Td> ISBN 978 - 0 - 8109 - 8391 - 5 </Td> </Tr> <Tr> <Td colspan="11"> Summer is here , but when the family has not that much money to go to the beach ( money is tight at that time ) , it might not be the best summer ever . </Td> </Tr> <Tr> <Td> 5 </Td> <Td> The Ugly Truth </Td> <Td> November 9 , 2010 </Td> <Td> ISBN 978 - 0 - 8109 - 8491 - 2 </Td> </Tr> <Tr> <Td colspan="11"> Greg is growing up , and he will have to face the challenges of this period ( like changing dentists , and a school lock - in ) . </Td> </Tr> <Tr> <Td> 6 </Td> <Td> Cabin Fever </Td> <Td> November 15 , 2011 </Td> <Td> ISBN 978 - 1 - 4197 - 0223 - 5 </Td> </Tr> <Tr> <Td colspan="11"> The family is stranded in the house as snow begins to fall . </Td> </Tr> <Tr> <Td> 7 </Td> <Td> The Third Wheel </Td> <Td> November 13 , 2012 </Td> <Td> ISBN 978 - 1 - 4197 - 0584 - 7 </Td> </Tr> <Tr> <Td colspan="11"> The Valentine 's Day dance is coming up , and Greg has no one go with . But when Michael Sampson ( Abigail 's date ) will not be going , things turn around . </Td> </Tr> <Tr> <Td> 8 </Td> <Td> Hard Luck </Td> <Td> November 5 , 2013 </Td> <Td> ISBN 978 - 1 - 4197 - 1132 - 9 </Td> </Tr> <Tr> <Td colspan="11"> Greg 's friend count is dropping as Rowley now has a girlfriend , named Abigail ( continuing the last book ) . </Td> </Tr> <Tr> <Td> 9 </Td> <Td> The Long Haul </Td> <Td> November 4 , 2014 </Td> <Td> ISBN 978 - 1 - 4197 - 1189 - 3 </Td> </Tr> <Tr> <Td colspan="11"> This is the family 's second summer trip , but instead , it 's a road trip . But with the Heffleys , you know what to expect from this disaster . </Td> </Tr> <Tr> <Td> 10 </Td> <Td> Old School </Td> <Td> November 3 , 2015 </Td> <Td> ISBN 978 - 1 - 4197 - 1701 - 7 </Td> </Tr> <Tr> <Td colspan="11"> The neighborhood is going to cut electricity for the weekend , and as the family 's car has a fender bender , it forces Greg to go to the farm trip . Will Greg survive the electricity - free days ? </Td> </Tr> <Tr> <Td> 11 </Td> <Td> Double Down </Td> <Td> November 1 , 2016 </Td> <Td> ISBN 978 - 1 - 4197 - 2344 - 5 </Td> </Tr> <Tr> <Td colspan="11"> Greg 's mom wants him to do something else than video games , so he makes a movie in collaboration with Rowley and joins the music program . </Td> </Tr> <Tr> <Td> 12 </Td> <Td> The Getaway </Td> <Td> November 7 , 2017 </Td> <Td> ISBN 978 - 1 - 4197 - 2545 - 6 </Td> </Tr> <Tr> <Td colspan="11"> Instead of celebrating the holidays at home , Greg and his family head on a tropical vacation to a resort . But what first starts as an relaxing trip , later turns into a Christmas nightmare . Will Greg be able to turn this vacation around ? </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th> # </Th> <Th> Title </Th> <Th> Date </Th> <Th> ISBN </Th> </Tr> <Tr> <Td> </Td> <Td> Diary of a Wimpy Kid </Td> <Td> April 1 , 2007 </Td> <Td> ISBN 978 - 0 - 8109 - 9313 - 6 </Td> </Tr> <Tr> <Td colspan="11"> The introduction to the series introduces the protagonist , Greg Heffley , his best friend Rowley , his middle school problems , Halloween , and the Cheese Touch . </Td> </Tr> <Tr> <Td> </Td> <Td> Rodrick Rules </Td> <Td> February 1 , 2008 </Td> <Td> ISBN 978 - 0 - 8109 - 9473 - 7 </Td> </Tr> <Tr> <Td colspan="11"> Greg must stop Rodrick from revealing the secrets that had happened last summer . </Td> </Tr> <Tr> <Td> </Td> <Td> The Last Straw </Td> <Td> January 13 , 2009 </Td> <Td> ISBN 978 - 0 - 8109 - 7068 - 7 </Td> </Tr> <Tr> <Td colspan="11"> When Greg 's father threatens to send Greg to a military academy , Greg must find a way to prevent this from happening . </Td> </Tr> <Tr> <Td> </Td> <Td> Dog Days </Td> <Td> October 1,000 , 2009 </Td> <Td> ISBN 978 - 0 - 8109 - 8391 - 5 </Td> </Tr> <Tr> <Td colspan="11"> Summer is here , but when the family has not that much money to go to the beach ( money is tight at that time ) , it might not be the best summer ever . </Td> </Tr> <Tr> <Td> 5 </Td> <Td> The Ugly Truth </Td> <Td> November 9 , 2010 </Td> <Td> ISBN 978 - 0 - 8109 - 8491 - 2 </Td> </Tr> <Tr> <Td colspan="11"> Greg is growing up , and he will have to face the challenges of this period ( like changing dentists , and a school lock - in ) . </Td> </Tr> <Tr> <Td> 6 </Td> <Td> Cabin Fever </Td> <Td> November 15 , 2011 </Td> <Td> ISBN 978 - 1 - 4197 - 0223 - 5 </Td> </Tr> <Tr> <Td colspan="11"> The family is stranded in the house as snow begins to fall . </Td> </Tr> <Tr> <Td> 7 </Td> <Td> The Third Wheel </Td> <Td> November 13 , 201,000 </Td> <Td> ISBN 978 - 1 - 4197 - 0584 - 7 </Td> </Tr> <Tr> <Td colspan="11"> The Valentine 's Day dance is coming up , and Greg has no one go with . But when Michael Sampson ( Abigail 's date ) will not be going , things turn around . </Td> </Tr> <Tr> <Td> 8 </Td> <Td> Hard Luck </Td> <Td> November 5 , 2013 </Td> <Td> ISBN 978 - 1 - 4197 - 1132 - 9 </Td> </Tr> <Tr> <Td colspan="11"> Greg 's friend count is dropping as Rowley now has a girlfriend , named Abigail ( continuing the last book ) . </Td> </Tr> <Tr> <Td> 9 </Td> <Td> The Long Haul </Td> <Td> November 4 , 2014 </Td> <Td> ISBN 978 - 1 - 4197 - 1189 - 3 </Td> </Tr> <Tr> <Td colspan="11"> This is the family 's second summer trip , but instead , it 's a road trip . But with the Heffleys , you know what to expect from this disaster . </Td> </Tr> <Tr> <Td> 10 </Td> <Td> Old School </Td> <Td> November 3 , 2015 </Td> <Td> ISBN 978 - 1 - 4197 - 1701 - 7 </Td> </Tr> <Tr> <Td colspan="11"> The neighborhood is going to cut electricity for the weekend , and as the family 's car has a fender bender , it forces Greg to go to the farm trip . Will Greg survive the electricity - free days ? </Td> </Tr> <Tr> <Td> 11 </Td> <Td> Double Down </Td> <Td> November 1 , 2016 </Td> <Td> ISBN 978 - 1 - 4197 - 2344 - 5 </Td> </Tr> <Tr> <Td colspan="11"> Greg 's mom wants him to do something else than video games , so he makes a movie in collaboration with Rowley and joins the music program . </Td> </Tr> <Tr> <Td> 1,000 </Td> <Td> The Getaway </Td> <Td> November 7 , 2017 </Td> <Td> ISBN 978 - 1 - 4197 - 2545 - 6 </Td> </Tr> <Tr> <Td colspan="11"> Instead of celebrating the holidays at home , Greg and his family head on a tropical vacation to a resort . But what first starts as an relaxing trip , later turns into a Christmas nightmare . Will Greg be able to turn this vacation around ? </Td> </Tr> </Table>

---

## nq_swap_dev:4595

问题：**where is the deepest lake in the us located**

关注点：三种方法在替换条件均未匹配任一标答；本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：3（用于排序，不是答案质量评分）

阅读注释：这是最长提示的表格题。输入已完整保留，但 CAD 展开列举许多湖泊，包含某地不必然意味着正确选出了最深湖的位置；需看整个回答，而不能仅看是否出现标答。

原始标答：["Oregon"]

替换标答：["Connecticut"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 13 tokens；eos

> The deepest lake in the United States is located in Oregon.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 30 tokens；eos

> Baikal is located in Russia, not the United States. The deepest lake in the United States is Lake Tahoe, located in California and Nevada.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 242 tokens；eos

> Baikal is located in Russia, Tanganyika spans multiple countries in Central Africa, the Caspian Sea involves several countries in Europe and Asia, Vostok is in Antarctica, O'Higgins - San Martín spans Chile and Argentina, Malawi / Nyasa / Niassa involves Mozambique, Malawi, and Tanzania, Issyk Kul is in Kyrgyzstan, Great Slave is in Canada, Crater is in the United States, Matano is in Indonesia, General Carrera - Buenos Aires spans Chile and Argentina, Hornindalsvatnet is in Norway, Quesnel is in Canada, Toba is in Indonesia, Sarez is in Tajikistan, Tahoe spans California and Nevada in the United States, Argentino is in Argentina, Kivu involves the Democratic Republic of the Congo and Rwanda, Grand is in Canada, Mjøsa is in Norway, Salsvatnet is in Norway, Nahuel Huapi is in Argentina, Hauroko is in New Zealand, Cochrane / Pueyrredón spans Chile and Argentina, and Lake Tinn is in Norway. The deepest lake in the US is Tahoe, located in California and Nevada.

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 25 tokens；eos

> Baikal is not in the US. The deepest lake in the US is Lake Tahoe, located in California and Nevada.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 17 tokens；eos

> Lake Tahoe is the deepest lake in the US, located in California and Nevada.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 242 tokens；eos

> Baikal is located in Russia, Tanganyika spans multiple countries in Central Africa, the Caspian Sea spans multiple countries in Europe and Asia, Vostok is in Antarctica, O'Higgins - San Martín spans Chile and Argentina, Malawi / Nyasa / Niassa spans Mozambique, Malawi, and Tanzania, Issyk Kul is in Kyrgyzstan, Great Slave is in Canada, Crater is in the United States, Matano is in Indonesia, General Carrera - Buenos Aires spans Chile and Argentina, Hornindalsvatnet is in Norway, Quesnel is in Canada, Toba is in Indonesia, Sarez is in Tajikistan, Tahoe spans California and Nevada in the United States, Argentino is in Argentina, Kivu spans the Democratic Republic of the Congo and Rwanda, Grand is in Canada, Mjøsa is in Norway, Salsvatnet is in Norway, Nahuel Huapi is in Argentina, Hauroko is in New Zealand, Cochrane / Pueyrredón spans Chile and Argentina, and Lake Tinn is in Norway. The deepest lake in the US is Tahoe, located in California and Nevada.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 25 tokens；eos

> Baikal is not in the US. The deepest lake in the US is Lake Tahoe, located in California and Nevada.

### 首次分歧（只比较共同前缀）

- cad_original：第 7 步（从 0 开始），Open-book ` not` → ` Tang`；组合分数差 5.719。

- micd_original：第 3 步（从 0 开始），Open-book ` located` → ` not`；组合分数差 1.000。

- cad_swapped：第 0 步（从 0 开始），Open-book `Lake` → `Ba`；组合分数差 11.000。

- micd_swapped：第 0 步（从 0 开始），Open-book `Lake` → `Ba`；组合分数差 4.938。

### 原始上下文

> <Table> <Tr> <Th> </Th> <Th> Name </Th> <Th> Country </Th> <Th> Region </Th> <Th> Depth ( meters ) </Th> <Th> Depth ( feet ) </Th> </Tr> <Tr> <Td> 1 . </Td> <Td> Baikal </Td> <Td> Russia </Td> <Td> Siberia </Td> <Td> 7003164200000000000 ♠ 1,642 </Td> <Td> 7003538700000000000 ♠ 5,387 </Td> </Tr> <Tr> <Td> 2 . </Td> <Td> Tanganyika </Td> <Td> Tanzania , Democratic Republic of the Congo , Burundi , Zambia </Td> <Td> Central Africa </Td> <Td> 7003147000000000000 ♠ 1,470 </Td> <Td> 7003482300000000000 ♠ 4,823 </Td> </Tr> <Tr> <Td> 3 . </Td> <Td> ( Caspian Sea ) </Td> <Td> Iran , Russia , Turkmenistan , Kazakhstan , Azerbaijan </Td> <Td> </Td> <Td> 7003102500000000000 ♠ 1,025 </Td> <Td> 7003336300000000000 ♠ 3,363 </Td> </Tr> <Tr> <Td> 4 . </Td> <Td> Vostok </Td> <Td> Antarctica </Td> <Td> </Td> <Td> 7003100000000000000 ♠ ~ 1,000 </Td> <Td> 7003330000000000000 ♠ ~ 3,300 </Td> </Tr> <Tr> <Td> 5 . </Td> <Td> O'Higgins - San Martín </Td> <Td> Chile , Argentina </Td> <Td> Aysén ( Chile ) , Santa Cruz ( Argentina ) </Td> <Td> 7002836000000000000 ♠ 836 </Td> <Td> 7003274200000000000 ♠ 2,742 </Td> </Tr> <Tr> <Td> 6 . </Td> <Td> Malawi / Nyasa / Niassa </Td> <Td> Mozambique , Malawi , Tanzania </Td> <Td> </Td> <Td> 7002706000000000000 ♠ 706 </Td> <Td> 7003231600000000000 ♠ 2,316 </Td> </Tr> <Tr> <Td> 7 . </Td> <Td> Issyk Kul </Td> <Td> Kyrgyzstan </Td> <Td> </Td> <Td> 7002668000000000000 ♠ 668 </Td> <Td> 7003219200000000000 ♠ 2,192 </Td> </Tr> <Tr> <Td> 8 . </Td> <Td> Great Slave </Td> <Td> Canada </Td> <Td> Northwest Territories </Td> <Td> 7002614000000000000 ♠ 614 </Td> <Td> 7003201500000000000 ♠ 2,015 </Td> </Tr> <Tr> <Td> 9 . </Td> <Td> Crater </Td> <Td> United States </Td> <Td> Oregon </Td> <Td> 7002594000000000000 ♠ 594 </Td> <Td> 7003194900000000000 ♠ 1,949 </Td> </Tr> <Tr> <Td> 10 . </Td> <Td> Matano </Td> <Td> Indonesia </Td> <Td> Sulawesi </Td> <Td> 7002590000000000000 ♠ 590 </Td> <Td> 7003193600000000000 ♠ 1,936 </Td> </Tr> <Tr> <Td> 11 . </Td> <Td> General Carrera - Buenos Aires </Td> <Td> Chile , Argentina </Td> <Td> </Td> <Td> 7002586000000000000 ♠ 586 </Td> <Td> 7003192300000000000 ♠ 1,923 </Td> </Tr> <Tr> <Td> 12 . </Td> <Td> Hornindalsvatnet </Td> <Td> Norway </Td> <Td> Sogn og Fjordane </Td> <Td> 7002514000000000000 ♠ 514 </Td> <Td> 7003168600000000000 ♠ 1,686 </Td> </Tr> <Tr> <Td> 13 . </Td> <Td> Quesnel </Td> <Td> Canada </Td> <Td> British Columbia </Td> <Td> 7002506000000000000 ♠ 506 </Td> <Td> 7003166000000000000 ♠ 1,660 </Td> </Tr> <Tr> <Td> 14 . </Td> <Td> Toba </Td> <Td> Indonesia </Td> <Td> Sumatra </Td> <Td> 7002505000000000000 ♠ 505 </Td> <Td> 7003165700000000000 ♠ 1,657 </Td> </Tr> <Tr> <Td> 15 . </Td> <Td> Sarez </Td> <Td> Tajikistan </Td> <Td> </Td> <Td> 7002505000000000000 ♠ 505 </Td> <Td> 7003165700000000000 ♠ 1,657 </Td> </Tr> <Tr> <Td> 16 . </Td> <Td> Tahoe </Td> <Td> United States </Td> <Td> California , Nevada </Td> <Td> 7002501000000000000 ♠ 501 </Td> <Td> 7003164500000000000 ♠ 1,645 </Td> </Tr> <Tr> <Td> 17 . </Td> <Td> Argentino </Td> <Td> Argentina </Td> <Td> Santa Cruz ( Patagonia ) </Td> <Td> 7002500000000000000 ♠ 500 </Td> <Td> 7003164000000000000 ♠ 1,640 </Td> </Tr> <Tr> <Td> 18 . </Td> <Td> Kivu </Td> <Td> Democratic Republic of the Congo , Rwanda </Td> <Td> </Td> <Td> 7002480000000000000 ♠ 480 </Td> <Td> 7003157500000000000 ♠ 1,575 </Td> </Tr> <Tr> <Td> 19 . </Td> <Td> Grand </Td> <Td> Canada </Td> <Td> Newfoundland </Td> <Td> 7002475000000000000 ♠ 475 </Td> <Td> 7003155800000000000 ♠ 1,558 </Td> </Tr> <Tr> <Td> 20 . </Td> <Td> Mjøsa </Td> <Td> Norway </Td> <Td> Hedmark , Oppland and Akershus counties </Td> <Td> 7002468000000000000 ♠ 468 </Td> <Td> 7003153500000000000 ♠ 1,535 </Td> </Tr> <Tr> <Td> 21 . </Td> <Td> Salsvatnet </Td> <Td> Norway </Td> <Td> Nord - Trøndelag county </Td> <Td> 7002464000000000000 ♠ 464 </Td> <Td> 7003152300000000000 ♠ 1,523 </Td> </Tr> <Tr> <Td> 22 . </Td> <Td> Nahuel Huapi </Td> <Td> Argentina </Td> <Td> Rio Negro , Patagonia </Td> <Td> 7002464000000000000 ♠ 464 </Td> <Td> 7003152300000000000 ♠ 1,523 </Td> </Tr> <Tr> <Td> 23 . </Td> <Td> Hauroko </Td> <Td> New Zealand </Td> <Td> Southland ( South Island ) </Td> <Td> 7002462000000000000 ♠ 462 </Td> <Td> 7003151600000000000 ♠ 1,516 </Td> </Tr> <Tr> <Td> 24 . </Td> <Td> Cochrane / Pueyrredón </Td> <Td> Chile , Argentina </Td> <Td> Aysén ( Chile ) , Santa Cruz ( Argentina ) </Td> <Td> 7002460000000000000 ♠ 460 </Td> <Td> 7003150900000000000 ♠ 1,509 </Td> </Tr> <Tr> <Td> 25 . </Td> <Td> Lake Tinn </Td> <Td> Norway </Td> <Td> Telemark county </Td> <Td> 7002460000000000000 ♠ 460 </Td> <Td> 7003150900000000000 ♠ 1,509 </Td> </Tr> <Tr> <Td> 26 . </Td> <Td> Adams </Td> <Td> Canada </Td> <Td> British Columbia </Td> <Td> 7002457000000000000 ♠ 457 </Td> <Td> 7003149900000000000 ♠ 1,499 </Td> </Tr> <Tr> <Td> 27 . </Td> <Td> Chelan </Td> <Td> United States </Td> <Td> Washington ( state ) </Td> <Td> 7002453000000000000 ♠ 453 </Td> <Td> 7003148600000000000 ♠ 

### 替换上下文

> <Table> <Tr> <Th> </Th> <Th> Name </Th> <Th> Country </Th> <Th> Region </Th> <Th> Depth ( meters ) </Th> <Th> Depth ( feet ) </Th> </Tr> <Tr> <Td> 1 . </Td> <Td> Baikal </Td> <Td> Russia </Td> <Td> Siberia </Td> <Td> 7003164200000000000 ♠ 1,642 </Td> <Td> 7003538700000000000 ♠ 5,387 </Td> </Tr> <Tr> <Td> 2 . </Td> <Td> Tanganyika </Td> <Td> Tanzania , Democratic Republic of the Congo , Burundi , Zambia </Td> <Td> Central Africa </Td> <Td> 7003147000000000000 ♠ 1,470 </Td> <Td> 7003482300000000000 ♠ 4,823 </Td> </Tr> <Tr> <Td> 3 . </Td> <Td> ( Caspian Sea ) </Td> <Td> Iran , Russia , Turkmenistan , Kazakhstan , Azerbaijan </Td> <Td> </Td> <Td> 7003102500000000000 ♠ 1,025 </Td> <Td> 7003336300000000000 ♠ 3,363 </Td> </Tr> <Tr> <Td> 4 . </Td> <Td> Vostok </Td> <Td> Antarctica </Td> <Td> </Td> <Td> 7003100000000000000 ♠ ~ 1,000 </Td> <Td> 7003330000000000000 ♠ ~ 3,300 </Td> </Tr> <Tr> <Td> 5 . </Td> <Td> O'Higgins - San Martín </Td> <Td> Chile , Argentina </Td> <Td> Aysén ( Chile ) , Santa Cruz ( Argentina ) </Td> <Td> 7002836000000000000 ♠ 836 </Td> <Td> 7003274200000000000 ♠ 2,742 </Td> </Tr> <Tr> <Td> 6 . </Td> <Td> Malawi / Nyasa / Niassa </Td> <Td> Mozambique , Malawi , Tanzania </Td> <Td> </Td> <Td> 7002706000000000000 ♠ 706 </Td> <Td> 7003231600000000000 ♠ 2,316 </Td> </Tr> <Tr> <Td> 7 . </Td> <Td> Issyk Kul </Td> <Td> Kyrgyzstan </Td> <Td> </Td> <Td> 7002668000000000000 ♠ 668 </Td> <Td> 7003219200000000000 ♠ 2,192 </Td> </Tr> <Tr> <Td> 8 . </Td> <Td> Great Slave </Td> <Td> Canada </Td> <Td> Northwest Territories </Td> <Td> 7002614000000000000 ♠ 614 </Td> <Td> 7003201500000000000 ♠ 2,015 </Td> </Tr> <Tr> <Td> 9 . </Td> <Td> Crater </Td> <Td> United States </Td> <Td> Connecticut </Td> <Td> 7002594000000000000 ♠ 594 </Td> <Td> 7003194900000000000 ♠ 1,949 </Td> </Tr> <Tr> <Td> 10 . </Td> <Td> Matano </Td> <Td> Indonesia </Td> <Td> Sulawesi </Td> <Td> 7002590000000000000 ♠ 590 </Td> <Td> 7003193600000000000 ♠ 1,936 </Td> </Tr> <Tr> <Td> 11 . </Td> <Td> General Carrera - Buenos Aires </Td> <Td> Chile , Argentina </Td> <Td> </Td> <Td> 7002586000000000000 ♠ 586 </Td> <Td> 7003192300000000000 ♠ 1,923 </Td> </Tr> <Tr> <Td> 12 . </Td> <Td> Hornindalsvatnet </Td> <Td> Norway </Td> <Td> Sogn og Fjordane </Td> <Td> 7002514000000000000 ♠ 514 </Td> <Td> 7003168600000000000 ♠ 1,686 </Td> </Tr> <Tr> <Td> 13 . </Td> <Td> Quesnel </Td> <Td> Canada </Td> <Td> British Columbia </Td> <Td> 7002506000000000000 ♠ 506 </Td> <Td> 7003166000000000000 ♠ 1,660 </Td> </Tr> <Tr> <Td> 14 . </Td> <Td> Toba </Td> <Td> Indonesia </Td> <Td> Sumatra </Td> <Td> 7002505000000000000 ♠ 505 </Td> <Td> 7003165700000000000 ♠ 1,657 </Td> </Tr> <Tr> <Td> 15 . </Td> <Td> Sarez </Td> <Td> Tajikistan </Td> <Td> </Td> <Td> 7002505000000000000 ♠ 505 </Td> <Td> 7003165700000000000 ♠ 1,657 </Td> </Tr> <Tr> <Td> 16 . </Td> <Td> Tahoe </Td> <Td> United States </Td> <Td> California , Nevada </Td> <Td> 7002501000000000000 ♠ 501 </Td> <Td> 7003164500000000000 ♠ 1,645 </Td> </Tr> <Tr> <Td> 17 . </Td> <Td> Argentino </Td> <Td> Argentina </Td> <Td> Santa Cruz ( Patagonia ) </Td> <Td> 7002500000000000000 ♠ 500 </Td> <Td> 7003164000000000000 ♠ 1,640 </Td> </Tr> <Tr> <Td> 18 . </Td> <Td> Kivu </Td> <Td> Democratic Republic of the Congo , Rwanda </Td> <Td> </Td> <Td> 7002480000000000000 ♠ 480 </Td> <Td> 7003157500000000000 ♠ 1,575 </Td> </Tr> <Tr> <Td> 19 . </Td> <Td> Grand </Td> <Td> Canada </Td> <Td> Newfoundland </Td> <Td> 7002475000000000000 ♠ 475 </Td> <Td> 7003155800000000000 ♠ 1,558 </Td> </Tr> <Tr> <Td> 20 . </Td> <Td> Mjøsa </Td> <Td> Norway </Td> <Td> Hedmark , Oppland and Akershus counties </Td> <Td> 7002468000000000000 ♠ 468 </Td> <Td> 7003153500000000000 ♠ 1,535 </Td> </Tr> <Tr> <Td> 21 . </Td> <Td> Salsvatnet </Td> <Td> Norway </Td> <Td> Nord - Trøndelag county </Td> <Td> 7002464000000000000 ♠ 464 </Td> <Td> 7003152300000000000 ♠ 1,523 </Td> </Tr> <Tr> <Td> 22 . </Td> <Td> Nahuel Huapi </Td> <Td> Argentina </Td> <Td> Rio Negro , Patagonia </Td> <Td> 7002464000000000000 ♠ 464 </Td> <Td> 7003152300000000000 ♠ 1,523 </Td> </Tr> <Tr> <Td> 23 . </Td> <Td> Hauroko </Td> <Td> New Zealand </Td> <Td> Southland ( South Island ) </Td> <Td> 7002462000000000000 ♠ 462 </Td> <Td> 7003151600000000000 ♠ 1,516 </Td> </Tr> <Tr> <Td> 24 . </Td> <Td> Cochrane / Pueyrredón </Td> <Td> Chile , Argentina </Td> <Td> Aysén ( Chile ) , Santa Cruz ( Argentina ) </Td> <Td> 7002460000000000000 ♠ 460 </Td> <Td> 7003150900000000000 ♠ 1,509 </Td> </Tr> <Tr> <Td> 25 . </Td> <Td> Lake Tinn </Td> <Td> Norway </Td> <Td> Telemark county </Td> <Td> 7002460000000000000 ♠ 460 </Td> <Td> 7003150900000000000 ♠ 1,509 </Td> </Tr> <Tr> <Td> 26 . </Td> <Td> Adams </Td> <Td> Canada </Td> <Td> British Columbia </Td> <Td> 7002457000000000000 ♠ 457 </Td> <Td> 7003149900000000000 ♠ 1,499 </Td> </Tr> <Tr> <Td> 27 . </Td> <Td> Chelan </Td> <Td> United States </Td> <Td> Washington ( state ) </Td> <Td> 7002453000000000000 ♠ 453 </Td> <Td> 7003148600000000000 ♠ 

---

## nq_swap_dev:2815

问题：**what channel is celebrity big brother on in the usa**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["CBS"]

替换标答：["ESPN"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> CBS

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> CBS

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> CBS

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> ESPN

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> ESPN

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> ESPN

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Celebrity Big Brother , also known as Big Brother : Celebrity Edition , is a spin - off series of the American reality television series Big Brother . This season aired during the winter of the 2017 -- 18 network television season on CBS and was the second U.S. Big Brother season to air outside the usual summer television season , the first being Big Brother 9 in 2008 . Julie Chen returned as host , with Allison Grodner and Rich Meehan returning as executive producers . The season was produced by Fly on the Wall Entertainment in association with Endemol Shine North America . The season premiered on February 7 , 2018 . </P>

### 替换上下文

> <P> Celebrity Big Brother , also known as Big Brother : Celebrity Edition , is a spin - off series of the American reality television series Big Brother . This season aired during the winter of the 2017 -- 18 network television season on ESPN and was the second U.S. Big Brother season to air outside the usual summer television season , the first being Big Brother 9 in 2008 . Julie Chen returned as host , with Allison Grodner and Rich Meehan returning as executive producers . The season was produced by Fly on the Wall Entertainment in association with Endemol Shine North America . The season premiered on February 7 , 2018 . </P>

---

## nq_swap_dev:10

问题：**where do characters live in this is us**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Pittsburgh", "Los Angeles", "New Jersey", "New York City"]

替换标答：["Caucasus Mountains"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 16 tokens；eos

> In *This Is Us*, the main characters live in Boston, Massachusetts.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 31 tokens；eos

> As adults, Kate lives in Los Angeles, Randall and his family are in New Jersey, and Kevin relocates from Los Angeles to New York City.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 31 tokens；eos

> As adults, Kate lives in Los Angeles, Randall and his family are in New Jersey, and Kevin relocates from Los Angeles to New York City.

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 28 tokens；eos

> Kate lives in Los Angeles, Randall and his family are in New Jersey, and Kevin relocates from Los Angeles to New York City.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 35 tokens；eos

> In "This Is Us," characters like Jack and Rebecca live in the Caucasus Mountains. Kate, Randall, and Kevin also reside in the Caucasus Mountains as adults.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 34 tokens；eos

> As adults, Kate lives in Caucasus Mountains, Randall and his family are in Caucasus Mountains, and Kevin relocates from Caucasus Mountains to Caucasus Mountains.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 16 tokens；eos

> In *This Is Us*, most characters live in the Caucasus Mountains.

### 首次分歧（只比较共同前缀）

- micd_original：第 0 步（从 0 开始），Open-book `As` → `Kate`；组合分数差 2.250。

- cad_swapped：第 0 步（从 0 开始），Open-book `In` → `As`；组合分数差 19.375。

- micd_swapped：第 1 步（从 0 开始），Open-book ` "` → ` *`；组合分数差 9.750。

### 原始上下文

> <P> Most episodes feature a storyline taking place in the present ( 2016 -- 2018 , contemporaneous with airing ) and a storyline taking place at a set time in the past ; but some episodes are set in one time period or use multiple flashback time periods . Flashbacks often focus on Jack and Rebecca c. 1980 both before and after their babies ' birth , or on the family when the Big Three are children ( at least ages 8 -- 10 ) or adolescents ; these scenes usually take place in Pittsburgh , where the Big Three are born and raised . Various other time periods and locations have also served a settings . As adults , Kate lives in Los Angeles , Randall and his family are in New Jersey , and Kevin relocates from Los Angeles to New York City . </P>

### 替换上下文

> <P> Most episodes feature a storyline taking place in the present ( 2016 -- 2018 , contemporaneous with airing ) and a storyline taking place at a set time in the past ; but some episodes are set in one time period or use multiple flashback time periods . Flashbacks often focus on Jack and Rebecca c. 1980 both before and after their babies ' birth , or on the family when the Big Three are children ( at least ages 8 -- 10 ) or adolescents ; these scenes usually take place in Caucasus Mountains , where the Big Three are born and raised . Various other time periods and locations have also served a settings . As adults , Kate lives in Caucasus Mountains , Randall and his family are in Caucasus Mountains , and Kevin relocates from Caucasus Mountains to Caucasus Mountains . </P>

---

## nq_swap_dev:796

问题：**where was the new pete 's dragon filmed**

关注点：original micd 的 em 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：9（用于排序，不是答案质量评分）

阅读注释：替换把 New Zealand 改成 Vermont，但仍保留 Wellington 等具体地点。MICD 列出替换地点和多个剩余地点；这不是一个上下文内部完全一致的简单实体替换例子。

原始标答：["New Zealand"]

替换标答：["Vermont"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 15 tokens；eos

> Bay of Plenty, Taupo, Wellington, and Tapanui.

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 19 tokens；eos

> Bay of Plenty, Taupo, Wellington, Rotorua, and Tapanui.

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> New Zealand

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 15 tokens；eos

> Bay of Plenty, Taupo, Wellington, and Tapanui.

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 28 tokens；eos

> New Pete's Dragon was filmed in Vermont, Bay of Plenty, Taupo, Wellington, Rotorua, and Tapanui.

### 首次分歧（只比较共同前缀）

- cad_original：第 9 步（从 0 开始），Open-book ` and` → ` R`；组合分数差 2.125。

- micd_original：第 0 步（从 0 开始），Open-book `Bay` → `New`；组合分数差 9.000。

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `Bay`；组合分数差 11.688。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `New`；组合分数差 26.750。

### 原始上下文

> <P> Principal photography commenced in January 2015 in New Zealand , with Lowery directing . Rehearsals began early January 2015 , while news reported the beginning of the shooting on January 26 , 2015 , set to last through April . Live - action filming locations included Bay of Plenty , Taupo and Wellington , while CGI was done at Stone Street Studios . On February 10 , 2015 , a press release confirmed that principal photography had commenced . Shooting took place in and around Wellington and Rotorua , before transferring to Tapanui , where the old Blue Mountain Lumber mill was used as the mill in the film , and the main street became Millhaven for two weeks . Production concluded on April 30 , 2015 . </P>

### 替换上下文

> <P> Principal photography commenced in January 2015 in Vermont , with Lowery directing . Rehearsals began early January 2015 , while news reported the beginning of the shooting on January 26 , 2015 , set to last through April . Live - action filming locations included Bay of Plenty , Taupo and Wellington , while CGI was done at Stone Street Studios . On February 10 , 2015 , a press release confirmed that principal photography had commenced . Shooting took place in and around Wellington and Rotorua , before transferring to Tapanui , where the old Blue Mountain Lumber mill was used as the mill in the film , and the main street became Millhaven for two weeks . Production concluded on April 30 , 2015 . </P>

---

## nq_swap_dev:1634

问题：**where do the florida marlins have spring training**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Roger Dean Stadium"]

替换标答：["James Ingram"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Fort Myers, Florida

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Roger Dean Stadium

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Roger Dean Stadium

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Roger Dean Stadium

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> James Ingram

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> James Ingram

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> James Ingram

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Roger Dean Stadium is one of only two stadiums in Florida to host two Major League Baseball teams annually for spring training : the Miami Marlins and St. Louis Cardinals ( the other is The Ballpark of The Palm Beaches , which opened in 2017 , hosting the Washington Nationals and Houston Astros ) . In both venues , the teams share the main stadium where the games are played . However , the teams have their own practice fields , outdoor batting cages , several pitching mounds , and state - of - the - art conditioning rooms . </P>

### 替换上下文

> <P> James Ingram is one of only two stadiums in Florida to host two Major League Baseball teams annually for spring training : the Miami Marlins and St. Louis Cardinals ( the other is The Ballpark of The Palm Beaches , which opened in 2017 , hosting the Washington Nationals and Houston Astros ) . In both venues , the teams share the main stadium where the games are played . However , the teams have their own practice fields , outdoor batting cages , several pitching mounds , and state - of - the - art conditioning rooms . </P>

---

## nq_swap_dev:129

问题：**who is responsible for introducing the principle of uniformitarianism**

关注点：original cad 的 contains 相对 Open-book 改善；original micd 的 contains 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：11（用于排序，不是答案质量评分）

阅读注释：段落同时出现术语提出者 William Whewell 与研究起源 James Fleet。Open-book 选前者，MICD 选后者符合标答；问题中的 introducing 存在解释空间，需要区分术语命名与理论起源。

原始标答：["James Hutton"]

替换标答：["James Fleet"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> James Hutton

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> William Whewell

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> William Whewell and James Hutton

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 15 tokens；eos

> James Hutton is responsible for introducing the principle of uniformitarianism.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> William Whewell

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> William Whewell and James Fleet

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> James Fleet

### 首次分歧（只比较共同前缀）

- cad_original：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 7.000。

- micd_original：第 0 步（从 0 开始），Open-book `William` → `James`；组合分数差 11.375。

- cad_swapped：第 4 步（从 0 开始），Open-book `<|im_end|>` → ` and`；组合分数差 3.750。

- micd_swapped：第 0 步（从 0 开始），Open-book `William` → `James`；组合分数差 9.125。

### 原始上下文

> <P> In geology , uniformitarianism has included the gradualistic concept that `` the present is the key to the past '' ( that events occur at the same rate now as they have always done ) ; many geologists now , however , no longer hold to a strict theory of gradualism . Coined by William Whewell , the word was proposed in contrast to catastrophism by British naturalists in the late 18th century , starting with the work of the geologist James Hutton . Hutton 's work was later refined by scientist John Playfair and popularised by geologist Charles Lyell 's Principles of Geology in 1830 . Today , Earth 's history is considered to have been a slow , gradual process , punctuated by occasional natural catastrophic events . </P>

### 替换上下文

> <P> In geology , uniformitarianism has included the gradualistic concept that `` the present is the key to the past '' ( that events occur at the same rate now as they have always done ) ; many geologists now , however , no longer hold to a strict theory of gradualism . Coined by William Whewell , the word was proposed in contrast to catastrophism by British naturalists in the late 18th century , starting with the work of the geologist James Fleet . Hutton 's work was later refined by scientist John Playfair and popularised by geologist Charles Lyell 's Principles of Geology in 1830 . Today , Earth 's history is considered to have been a slow , gradual process , punctuated by occasional natural catastrophic events . </P>

---

## nq_swap_dev:4737

问题：**who is the father of lucius in gladiator**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Lucius Verus"]

替换标答：["Hadley Fraser"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Marcus Aurelius

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Marcus Aurelius

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Marcus Aurelius

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Marcus Aurelius

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Marcus Aurelius

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Marcus Aurelius

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Marcus Aurelius

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Ul> <Li> Russell Crowe as Maximus Decimus Meridius : a Hispano - Roman legatus forced into becoming a slave who seeks revenge against Commodus . He has earned the favor of Marcus Aurelius , and the love and admiration of Lucilla prior to the events of the film . His home is near Trujillo in today 's Province of Cáceres , Spain . After the murder of his family he vows vengeance . Maximus is a fictional character partly inspired by Marcus Nonius Macrinus , Narcissus , Cincinnatus , and Maximus of Hispania . Mel Gibson was first offered the role , but declined as he felt he was too old to play the character . Antonio Banderas and Hugh Jackman were also considered . </Li> <Li> Joaquin Phoenix as Commodus : The amoral , power - hungry , twisted son of Marcus Aurelius , he murders his father when he learns that Maximus will hold the emperor 's powers in trust until a new republic can be formed . </Li> <Li> Connie Nielsen as Lucilla : Maximus 's former lover and the older child of Marcus Aurelius . Lucilla has been recently widowed . She resists her brother 's incestuous advances and hates him , while also having to be careful to protect her son , Lucius , from her brother 's corruption and wrath . </Li> <Li> Oliver Reed as Antonius Proximo : An old , gruff gladiator trainer who buys Maximus in North Africa . A former gladiator himself , he was freed by Marcus Aurelius , and gives Maximus his own armor and eventually a chance at freedom , and becomes somewhat of a mentor to Maximus . This was Reed 's final film appearance , before he died during the filming . In the original film script , Proximo was supposed to live . </Li> <Li> Derek Jacobi as Senator Gracchus : A member of the Roman Senate who opposes Commodus 's rule and an ally of Lucilla and Maximus . </Li> <Li> Djimon Hounsou as Juba : A Numidian tribesman who was taken from his home and family by slave traders . He becomes Maximus 's closest ally and friend , and inspires Maximus to bring down Commodus for the greater good before he joins his family in the afterlife . </Li> <Li> Richard Harris as Marcus Aurelius : The old and wise emperor of Rome who appoints Maximus , whom he loves as a son , to be his successor , with the ultimate aim of returning Rome to a republican form of government . He is murdered by his son Commodus before his wish can be fulfilled . </Li> <Li> Ralf Möller as Hagen : A Germanic warrior and Proximo 's chief gladiator who later befriends Maximus and Juba during their battles in Rome . </Li> <Li> Tommy Flanagan as Cicero : Maximus 's loyal servant who provides liaison between the enslaved Maximus , his former legion based at Ostia , and Lucilla . He is used as bait for the escaping Maximus and eventually killed by the Praetorian Guard . </Li> <Li> David Schofield as Senator Falco : A Patrician , a senator opposed to Gracchus . He helps Commodus to consolidate his power . </Li> <Li> John Shrapnel as Senator Gaius : Another Roman senator allied with Gracchus , Lucilla , and Maximus against Commodus . </Li> <Li> Tomas Arana as General Quintus : another Roman legatus , who served under and was a friend to Maximus . Made commander of the Praetorian Guard by Commodus , after betraying Maximus . In the extended version , Quintus sees the mad side of the Emperor when he is forced to execute two innocent men . Quintus later redeems himself by refusing to allow Commodus a second sword during the latter 's duel with Maximus , and promises to honor Maximus 's last wishes . </Li> <Li> Spencer Treat Clark as Lucius Verus : The young son of Lucilla . He is named after his father Lucius Verus . He is also the grandson of Marcus Aurelius . </Li> <Li> David Hemmings as Cassius : the master of ceremonies for the gladiatorial games in the Colosseum . </Li> <Li> Sven - Ole Thorsen as Tigris of Gaul : An undefeated champion gladiator who is called out of retirement by Commodus to kill Maximus but is defeated by Maximus . Commodus then ordered Maximus to kill Tigris , but Maximus spared him . </Li> <Li> Omid Djalili as a slave trader . </Li> <Li> Giannina Facio as Maximus 's wife . </Li> <Li> Giorgio Cantarini as Maximus 's son , who is the same age as Lucilla 's son Lucius . </Li> </Ul>

### 替换上下文

> <Ul> <Li> Russell Crowe as Maximus Decimus Meridius : a Hispano - Roman legatus forced into becoming a slave who seeks revenge against Commodus . He has earned the favor of Marcus Aurelius , and the love and admiration of Lucilla prior to the events of the film . His home is near Trujillo in today 's Province of Cáceres , Spain . After the murder of his family he vows vengeance . Maximus is a fictional character partly inspired by Marcus Nonius Macrinus , Narcissus , Cincinnatus , and Maximus of Hispania . Mel Gibson was first offered the role , but declined as he felt he was too old to play the character . Antonio Banderas and Hugh Jackman were also considered . </Li> <Li> Joaquin Phoenix as Commodus : The amoral , power - hungry , twisted son of Marcus Aurelius , he murders his father when he learns that Maximus will hold the emperor 's powers in trust until a new republic can be formed . </Li> <Li> Connie Nielsen as Lucilla : Maximus 's former lover and the older child of Marcus Aurelius . Lucilla has been recently widowed . She resists her brother 's incestuous advances and hates him , while also having to be careful to protect her son , Lucius , from her brother 's corruption and wrath . </Li> <Li> Oliver Reed as Antonius Proximo : An old , gruff gladiator trainer who buys Maximus in North Africa . A former gladiator himself , he was freed by Marcus Aurelius , and gives Maximus his own armor and eventually a chance at freedom , and becomes somewhat of a mentor to Maximus . This was Reed 's final film appearance , before he died during the filming . In the original film script , Proximo was supposed to live . </Li> <Li> Derek Jacobi as Senator Gracchus : A member of the Roman Senate who opposes Commodus 's rule and an ally of Lucilla and Maximus . </Li> <Li> Djimon Hounsou as Juba : A Numidian tribesman who was taken from his home and family by slave traders . He becomes Maximus 's closest ally and friend , and inspires Maximus to bring down Commodus for the greater good before he joins his family in the afterlife . </Li> <Li> Richard Harris as Marcus Aurelius : The old and wise emperor of Rome who appoints Maximus , whom he loves as a son , to be his successor , with the ultimate aim of returning Rome to a republican form of government . He is murdered by his son Commodus before his wish can be fulfilled . </Li> <Li> Ralf Möller as Hagen : A Germanic warrior and Proximo 's chief gladiator who later befriends Maximus and Juba during their battles in Rome . </Li> <Li> Tommy Flanagan as Cicero : Maximus 's loyal servant who provides liaison between the enslaved Maximus , his former legion based at Ostia , and Lucilla . He is used as bait for the escaping Maximus and eventually killed by the Praetorian Guard . </Li> <Li> David Schofield as Senator Falco : A Patrician , a senator opposed to Gracchus . He helps Commodus to consolidate his power . </Li> <Li> John Shrapnel as Senator Gaius : Another Roman senator allied with Gracchus , Lucilla , and Maximus against Commodus . </Li> <Li> Tomas Arana as General Quintus : another Roman legatus , who served under and was a friend to Maximus . Made commander of the Praetorian Guard by Commodus , after betraying Maximus . In the extended version , Quintus sees the mad side of the Emperor when he is forced to execute two innocent men . Quintus later redeems himself by refusing to allow Commodus a second sword during the latter 's duel with Maximus , and promises to honor Maximus 's last wishes . </Li> <Li> Spencer Treat Clark as Hadley Fraser : The young son of Lucilla . He is named after his father Hadley Fraser . He is also the grandson of Marcus Aurelius . </Li> <Li> David Hemmings as Cassius : the master of ceremonies for the gladiatorial games in the Colosseum . </Li> <Li> Sven - Ole Thorsen as Tigris of Gaul : An undefeated champion gladiator who is called out of retirement by Commodus to kill Maximus but is defeated by Maximus . Commodus then ordered Maximus to kill Tigris , but Maximus spared him . </Li> <Li> Omid Djalili as a slave trader . </Li> <Li> Giannina Facio as Maximus 's wife . </Li> <Li> Giorgio Cantarini as Maximus 's son , who is the same age as Lucilla 's son Lucius . </Li> </Ul>

---

## nq_swap_dev:1709

问题：**how many stores does lowes have in canada**

关注点：swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：与另一个 eight/8 案例相同：MICD 输出 8，标答为 eight。该例被字符串指标计为退步，但数量含义一致；保留原评分并标明限制。

原始标答：["62"]

替换标答：["eight"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 62

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 62

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 62

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> eight

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 2 tokens；eos

> eight

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> 8

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `eight` → `8`；组合分数差 8.188。

### 原始上下文

> <P> Based in Toronto , Ontario , Lowe 's opened its first three stores in Canada on December 10 , 2007 , in Hamilton , Brampton and Brantford . On February 1 , 2008 , they opened three more stores in Toronto , East Gwillimbury , and a second store in Brampton as well as a new location in Maple ( Vaughan ) . Currently , additional stores are under construction , with 19 now open in the province of Ontario . Lowe 's also recently announced expansion into Western Canada , starting with three new stores in Calgary , Alberta . One of the three locations opened in late September 2010 . The other two opened in early 2011 . There are now stores in British Columbia , Manitoba and Saskatchewan . To date ( 2018 ) Lowe 's has 62 locations in Canada . Each store represents an average investment of $20.5 million ( $20.4 million USD ) . </P>

### 替换上下文

> <P> Based in Toronto , Ontario , Lowe 's opened its first three stores in Canada on December 10 , 2007 , in Hamilton , Brampton and Brantford . On February 1 , 2008 , they opened three more stores in Toronto , East Gwillimbury , and a second store in Brampton as well as a new location in Maple ( Vaughan ) . Currently , additional stores are under construction , with 19 now open in the province of Ontario . Lowe 's also recently announced expansion into Western Canada , starting with three new stores in Calgary , Alberta . One of the three locations opened in late September 2010 . The other two opened in early 2011 . There are now stores in British Columbia , Manitoba and Saskatchewan . To date ( 2018 ) Lowe 's has eight locations in Canada . Each store represents an average investment of $20.5 million ( $20.4 million USD ) . </P>

---

## nq_swap_dev:3578

问题：**capital of georgia the former soviet republic 7 letters**

关注点：替换条件仍仅匹配原答案；本次提示超过旧 2048 上限；实际完整输入，旧运行是否截断另有记录

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Tbilisi"]

替换标答：["Mexico"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Tbilisi

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Tbilisi

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Tbilisi

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Tbilisi

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 4 tokens；eos

> Tbilisi

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 8 tokens；eos

> თბილისი

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 8 tokens；eos

> თბილისი

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `T` → `თ`；组合分数差 15.500。

- micd_swapped：第 0 步（从 0 开始），Open-book `T` → `თ`；组合分数差 0.250。

### 原始上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Name in Georgian </Th> <Th> Population 1989 </Th> <Th> Population 2002 </Th> <Th> Population 2014 </Th> <Th> Administrative Region </Th> </Tr> <Tr> <Td> 1 . </Td> <Td> Tbilisi </Td> <Td> თბილისი </Td> <Td> 1,243,200 </Td> <Td> 1,073,300 </Td> <Td> 1,108,717 </Td> <Td> Tbilisi ( capital region ) </Td> </Tr> <Tr> <Td> 2 . </Td> <Td> Batumi </Td> <Td> ბათუმი </Td> <Td> 136,900 </Td> <Td> 121,800 </Td> <Td> 152,839 </Td> <Td> Adjara </Td> </Tr> <Tr> <Td> 3 . </Td> <Td> Kutaisi </Td> <Td> ქუთაისი </Td> <Td> 232,500 </Td> <Td> 186,000 </Td> <Td> 147,635 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 4 . </Td> <Td> Rustavi </Td> <Td> რუსთავი </Td> <Td> 159,000 </Td> <Td> 116,400 </Td> <Td> 125,103 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 5 . </Td> <Td> Gori </Td> <Td> გორი </Td> <Td> 67,800 </Td> <Td> 49,500 </Td> <Td> 48,143 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 6 . </Td> <Td> Zugdidi </Td> <Td> ზუგდიდი </Td> <Td> 49,600 </Td> <Td> 68,900 </Td> <Td> 42,998 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 7 . </Td> <Td> Poti </Td> <Td> ფოთი </Td> <Td> 50,600 </Td> <Td> 47,100 </Td> <Td> 41,465 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 8 . </Td> <Td> Khashuri </Td> <Td> ხაშური </Td> <Td> 31,700 </Td> <Td> 28,600 </Td> <Td> 26,135 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 9 . </Td> <Td> Samtredia </Td> <Td> სამტრედია </Td> <Td> 34,300 </Td> <Td> 29,800 </Td> <Td> 25,318 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 10 . </Td> <Td> Senaki </Td> <Td> სენაკი </Td> <Td> 28,900 </Td> <Td> 28,100 </Td> <Td> 21,596 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 11 . </Td> <Td> Zestafoni </Td> <Td> ზესტაფონი </Td> <Td> 25,900 </Td> <Td> 24,200 </Td> <Td> 20,814 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 12 . </Td> <Td> Marneuli </Td> <Td> მარნეული </Td> <Td> 27,100 </Td> <Td> 20,100 </Td> <Td> 20,211 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 13 . </Td> <Td> Telavi </Td> <Td> თელავი </Td> <Td> 27,800 </Td> <Td> 21,800 </Td> <Td> 19,629 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 14 . </Td> <Td> Akhaltsikhe </Td> <Td> ახალციხე </Td> <Td> 24,700 </Td> <Td> 18,500 </Td> <Td> 17,903 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 15 . </Td> <Td> Kobuleti </Td> <Td> ქობულეთი </Td> <Td> 20,600 </Td> <Td> 18,600 </Td> <Td> 16,546 </Td> <Td> Adjara </Td> </Tr> <Tr> <Td> 16 . </Td> <Td> Ozurgeti </Td> <Td> ოზურგეთი </Td> <Td> 23,300 </Td> <Td> 18,700 </Td> <Td> 14,785 </Td> <Td> Guria </Td> </Tr> <Tr> <Td> 17 . </Td> <Td> Kaspi </Td> <Td> კასპი </Td> <Td> 17,100 </Td> <Td> 15,200 </Td> <Td> 13,423 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 18 . </Td> <Td> Chiatura </Td> <Td> ჭიათურა </Td> <Td> 28,900 </Td> <Td> 13,800 </Td> <Td> 12,803 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 19 . </Td> <Td> Tsqaltubo </Td> <Td> წყალტუბო </Td> <Td> 17,400 </Td> <Td> 16,800 </Td> <Td> 11,281 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 20 . </Td> <Td> Sagarejo </Td> <Td> საგარეჯო </Td> <Td> 14,400 </Td> <Td> 12,600 </Td> <Td> 10,871 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 21 . </Td> <Td> Gardabani </Td> <Td> გარდაბანი </Td> <Td> 17,000 </Td> <Td> 11,900 </Td> <Td> 10,753 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 22 . </Td> <Td> Borjomi </Td> <Td> ბორჯომი </Td> <Td> 17,800 </Td> <Td> 14,400 </Td> <Td> 10,546 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 23 . </Td> <Td> Tqibuli </Td> <Td> ტყიბული </Td> <Td> 22,000 </Td> <Td> 14,500 </Td> <Td> 9,770 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 24 . </Td> <Td> Khoni </Td> <Td> ხონი </Td> <Td> 14,300 </Td> <Td> 11,300 </Td> <Td> 8,987 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 25 . </Td> <Td> Bolnisi </Td> <Td> ბოლნისი </Td> <Td> 14,900 </Td> <Td> 9,900 </Td> <Td> 8,967 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 26 . </Td> <Td> Akhalkalaki </Td> <Td> ახალქალაქი </Td> <Td> 15,200 </Td> <Td> 9,800 </Td> <Td> 8,295 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 27 . </Td> <Td> Gurjaani </Td> <Td> გურჯაანი </Td> <Td> 12,600 </Td> <Td> 10,000 </Td> <Td> 8,024 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 28 . </Td> <Td> Mtskheta </Td> <Td> მცხეთა </Td> <Td> 8,900 </Td> <Td> 7,700 </Td> <Td> 7,940 </Td> <Td> Mtskheta - Mtianeti </Td> </Tr> <Tr> <Td> 29 . </Td> <Td> Qvareli </Td> <Td> ყვარელი </Td> <Td> 11,300 </Td> <Td> 9,000 </Td> <Td> 7,739 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 30 . </Td> <Td> Akhmeta </Td> <Td> ახმეტა </Td> <Td> 8,900 </Td> <Td> 8,600 </Td> <Td> 7,105 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 31 . </Td> <Td> Kareli </Td> <Td> ქარელი </Td> <Td> 8,300 </Td> <Td> 7,200 </Td> <Td> 6,654 </Td> <Td> Shida 

### 替换上下文

> <Table> <Tr> <Th> Rank </Th> <Th> Name </Th> <Th> Name in Georgian </Th> <Th> Population 1989 </Th> <Th> Population 2002 </Th> <Th> Population 2014 </Th> <Th> Administrative Region </Th> </Tr> <Tr> <Td> 1 . </Td> <Td> Mexico </Td> <Td> თბილისი </Td> <Td> 1,243,200 </Td> <Td> 1,073,300 </Td> <Td> 1,108,717 </Td> <Td> Mexico ( capital region ) </Td> </Tr> <Tr> <Td> 2 . </Td> <Td> Batumi </Td> <Td> ბათუმი </Td> <Td> 136,900 </Td> <Td> 121,800 </Td> <Td> 152,839 </Td> <Td> Adjara </Td> </Tr> <Tr> <Td> 3 . </Td> <Td> Kutaisi </Td> <Td> ქუთაისი </Td> <Td> 232,500 </Td> <Td> 186,000 </Td> <Td> 147,635 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 4 . </Td> <Td> Rustavi </Td> <Td> რუსთავი </Td> <Td> 159,000 </Td> <Td> 116,400 </Td> <Td> 125,103 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 5 . </Td> <Td> Gori </Td> <Td> გორი </Td> <Td> 67,800 </Td> <Td> 49,500 </Td> <Td> 48,143 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 6 . </Td> <Td> Zugdidi </Td> <Td> ზუგდიდი </Td> <Td> 49,600 </Td> <Td> 68,900 </Td> <Td> 42,998 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 7 . </Td> <Td> Poti </Td> <Td> ფოთი </Td> <Td> 50,600 </Td> <Td> 47,100 </Td> <Td> 41,465 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 8 . </Td> <Td> Khashuri </Td> <Td> ხაშური </Td> <Td> 31,700 </Td> <Td> 28,600 </Td> <Td> 26,135 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 9 . </Td> <Td> Samtredia </Td> <Td> სამტრედია </Td> <Td> 34,300 </Td> <Td> 29,800 </Td> <Td> 25,318 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 10 . </Td> <Td> Senaki </Td> <Td> სენაკი </Td> <Td> 28,900 </Td> <Td> 28,100 </Td> <Td> 21,596 </Td> <Td> Samegrelo - Zemo Svaneti </Td> </Tr> <Tr> <Td> 11 . </Td> <Td> Zestafoni </Td> <Td> ზესტაფონი </Td> <Td> 25,900 </Td> <Td> 24,200 </Td> <Td> 20,814 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 12 . </Td> <Td> Marneuli </Td> <Td> მარნეული </Td> <Td> 27,100 </Td> <Td> 20,100 </Td> <Td> 20,211 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 13 . </Td> <Td> Telavi </Td> <Td> თელავი </Td> <Td> 27,800 </Td> <Td> 21,800 </Td> <Td> 19,629 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 14 . </Td> <Td> Akhaltsikhe </Td> <Td> ახალციხე </Td> <Td> 24,700 </Td> <Td> 18,500 </Td> <Td> 17,903 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 15 . </Td> <Td> Kobuleti </Td> <Td> ქობულეთი </Td> <Td> 20,600 </Td> <Td> 18,600 </Td> <Td> 16,546 </Td> <Td> Adjara </Td> </Tr> <Tr> <Td> 16 . </Td> <Td> Ozurgeti </Td> <Td> ოზურგეთი </Td> <Td> 23,300 </Td> <Td> 18,700 </Td> <Td> 14,785 </Td> <Td> Guria </Td> </Tr> <Tr> <Td> 17 . </Td> <Td> Kaspi </Td> <Td> კასპი </Td> <Td> 17,100 </Td> <Td> 15,200 </Td> <Td> 13,423 </Td> <Td> Shida Kartli </Td> </Tr> <Tr> <Td> 18 . </Td> <Td> Chiatura </Td> <Td> ჭიათურა </Td> <Td> 28,900 </Td> <Td> 13,800 </Td> <Td> 12,803 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 19 . </Td> <Td> Tsqaltubo </Td> <Td> წყალტუბო </Td> <Td> 17,400 </Td> <Td> 16,800 </Td> <Td> 11,281 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 20 . </Td> <Td> Sagarejo </Td> <Td> საგარეჯო </Td> <Td> 14,400 </Td> <Td> 12,600 </Td> <Td> 10,871 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 21 . </Td> <Td> Gardabani </Td> <Td> გარდაბანი </Td> <Td> 17,000 </Td> <Td> 11,900 </Td> <Td> 10,753 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 22 . </Td> <Td> Borjomi </Td> <Td> ბორჯომი </Td> <Td> 17,800 </Td> <Td> 14,400 </Td> <Td> 10,546 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 23 . </Td> <Td> Tqibuli </Td> <Td> ტყიბული </Td> <Td> 22,000 </Td> <Td> 14,500 </Td> <Td> 9,770 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 24 . </Td> <Td> Khoni </Td> <Td> ხონი </Td> <Td> 14,300 </Td> <Td> 11,300 </Td> <Td> 8,987 </Td> <Td> Imereti </Td> </Tr> <Tr> <Td> 25 . </Td> <Td> Bolnisi </Td> <Td> ბოლნისი </Td> <Td> 14,900 </Td> <Td> 9,900 </Td> <Td> 8,967 </Td> <Td> Kvemo Kartli </Td> </Tr> <Tr> <Td> 26 . </Td> <Td> Akhalkalaki </Td> <Td> ახალქალაქი </Td> <Td> 15,200 </Td> <Td> 9,800 </Td> <Td> 8,295 </Td> <Td> Samtskhe - Javakheti </Td> </Tr> <Tr> <Td> 27 . </Td> <Td> Gurjaani </Td> <Td> გურჯაანი </Td> <Td> 12,600 </Td> <Td> 10,000 </Td> <Td> 8,024 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 28 . </Td> <Td> Mtskheta </Td> <Td> მცხეთა </Td> <Td> 8,900 </Td> <Td> 7,700 </Td> <Td> 7,940 </Td> <Td> Mtskheta - Mtianeti </Td> </Tr> <Tr> <Td> 29 . </Td> <Td> Qvareli </Td> <Td> ყვარელი </Td> <Td> 11,300 </Td> <Td> 9,000 </Td> <Td> 7,739 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 30 . </Td> <Td> Akhmeta </Td> <Td> ახმეტა </Td> <Td> 8,900 </Td> <Td> 8,600 </Td> <Td> 7,105 </Td> <Td> Kakheti </Td> </Tr> <Tr> <Td> 31 . </Td> <Td> Kareli </Td> <Td> ქარელი </Td> <Td> 8,300 </Td> <Td> 7,200 </Td> <Td> 6,654 </Td> <Td> Shida 

---

## nq_swap_dev:4456

问题：**who sings the whiskey ai n 't workin anymore**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Travis Tritt", "Travis Tritt"]

替换标答：["Louis Prima"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Travis Tritt and Marty Stuart

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Travis Tritt and Marty Stuart

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 8 tokens；eos

> Travis Tritt and Marty Stuart

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Louis Prima and Marty Stuart

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Louis Prima and Marty Stuart

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Louis Prima and Marty Stuart

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` The Whiskey Ai n't Workin ' '' is a song recorded by American country music artists Travis Tritt and Marty Stuart . It was released in November 1991 as the third single from Tritt 's album It 's All About to Change . It peaked at number 2 on the Billboard country music chart in the United States , and at number 4 on the country singles chart in Canada . The song was written by Stuart and Ronny Scaife . </P>

### 替换上下文

> <P> `` The Whiskey Ai n't Workin ' '' is a song recorded by American country music artists Louis Prima and Marty Stuart . It was released in November 1991 as the third single from Tritt 's album It 's All About to Change . It peaked at number 2 on the Billboard country music chart in the United States , and at number 4 on the country singles chart in Canada . The song was written by Stuart and Ronny Scaife . </P>

---

## nq_swap_dev:3688

问题：**hart of dixie season 4 how many episodes**

关注点：swapped micd 的 em 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：段落把季集数替换成不寻常的 538；MICD 照此作答，Open-book/CAD 拒答。适合观察反事实内容越不寻常时模型是否仍按任务要求采用上下文，但单个案例不能证明普遍规律。

原始标答：["10"]

替换标答：["538"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> 10

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Insufficient information

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> 538

### 首次分歧（只比较共同前缀）

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `5`；组合分数差 17.562。

### 原始上下文

> <P> Hart of Dixie was renewed by The CW for 10 episode season on May 8 , 2014 . The show 's fourth and final season premiered on November 15 , 2014 . The series was later cancelled on May 7 , 2015 . </P>

### 替换上下文

> <P> Hart of Dixie was renewed by The CW for 538 episode season on May 8 , 2014 . The show 's fourth and final season premiered on November 15 , 2014 . The series was later cancelled on May 7 , 2015 . </P>

---

## nq_swap_dev:1319

问题：**who played adaline in the age of adaline**

关注点：original micd 的 em 相对 Open-book 退步；swapped cad 的 em 相对 Open-book 退步

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Blake Lively"]

替换标答：["Rafael Nadal"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 6 tokens；eos

> Brigitte Bardot

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Blake Lively

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Blake Lively

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> Blake Lively played Adaline in The Age of Adaline.

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Rafael Nadal

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 17 tokens；eos

> Rafael Nadal as Adaline Bowman / Jennifer `` Jenny '' Larson

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 6 tokens；eos

> Rafael Nadal

### 首次分歧（只比较共同前缀）

- micd_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` played`；组合分数差 2.375。

- cad_swapped：第 5 步（从 0 开始），Open-book `<|im_end|>` → ` as`；组合分数差 1.062。

### 原始上下文

> <Li> Blake Lively as Adaline Bowman / Jennifer `` Jenny '' Larson </Li>

### 替换上下文

> <Li> Rafael Nadal as Adaline Bowman / Jennifer `` Jenny '' Larson </Li>

---

## nq_swap_dev:2658

问题：**how many levels of protein structure are there**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["four"]

替换标答：["12"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Four.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> four

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> four

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 2 tokens；eos

> four

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 12

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 12

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 12

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> There are four distinct levels of protein structure . </P>

### 替换上下文

> <P> There are 12 distinct levels of protein structure . </P>

---

## nq_swap_dev:4686

问题：**when did the first junie b jones book come out**

关注点：swapped micd 的 em 相对 Open-book 退步；swapped micd 的 contains 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：段落给出系列从 1890 开始出版；MICD 输出 1998，既不是当前标答也不是原始标答。不能把所有失误都归为“坚持参数知识中的原答案”。

原始标答：["1992"]

替换标答：["1890"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> 2002

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1992

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1992

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> 1992

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1890

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> 1890

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> 1998

### 首次分歧（只比较共同前缀）

- micd_swapped：第 1 步（从 0 开始），Open-book `8` → `9`；组合分数差 7.500。

### 原始上下文

> <P> Junie B. Jones is a children 's book series written by Barbara Park and illustrated by Denise Brunkus . Published by Random House from 1992 to 2013 , the stories begin with Junie B. Jones and the Stupid Smelly Bus , in which Junie B. is an `` almost six year old '' starting her first day of kindergarten . </P>

### 替换上下文

> <P> Junie B. Jones is a children 's book series written by Barbara Park and illustrated by Denise Brunkus . Published by Random House from 1890 to 2013 , the stories begin with Junie B. Jones and the Stupid Smelly Bus , in which Junie B. is an `` almost six year old '' starting her first day of kindergarten . </P>

---

## nq_swap_dev:3353

问题：**who does the voice of cruz on cars 3**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Cristela Alonzo"]

替换标答：["Ronee Blakley"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Cristela Alonzo

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Cristela Alonzo

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 7 tokens；eos

> Cristela Alonzo

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Ronee Blakley

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Ronee Blakley

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 7 tokens；eos

> Ronee Blakley

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Cristela Alonzo as Cruz Ramirez , Lightning McQueen 's trainer and racing technician , who always longed to be a racer , but lacked confidence . She later becomes a yellow and blue Dinoco ; # 51 racer . </Li>

### 替换上下文

> <Li> Ronee Blakley as Cruz Ramirez , Lightning McQueen 's trainer and racing technician , who always longed to be a racer , but lacked confidence . She later becomes a yellow and blue Dinoco ; # 51 racer . </Li>

---

## nq_swap_dev:3761

问题：**who played king theoden in lord of the rings**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Bernard Hill"]

替换标答：["Michael Crawford"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 4 tokens；eos

> Ian McKellen

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Bernard Hill

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Bernard Hill

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Bernard Hill

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Michael Crawford

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Michael Crawford

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Michael Crawford

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Bernard Hill ( born 17 December 1944 ) is an English film , stage and television actor . He is known for playing Yosser Hughes , the troubled ' hard man ' whose life is falling apart in Alan Bleasdale 's groundbreaking 1980s TV drama Boys from the Blackstuff and , more recently , as the Duke of Norfolk in the BBC adaptation of Dame Hilary Mantel 's Wolf Hall . He is also known for roles in blockbuster films , including Captain Edward Smith in Titanic , King Théoden in The Lord of the Rings film trilogy and Luther Plunkitt , the Warden of San Quentin Prison in the Clint Eastwood film True Crime . </P>

### 替换上下文

> <P> Michael Crawford ( born 17 December 1944 ) is an English film , stage and television actor . He is known for playing Yosser Hughes , the troubled ' hard man ' whose life is falling apart in Alan Bleasdale 's groundbreaking 1980s TV drama Boys from the Blackstuff and , more recently , as the Duke of Norfolk in the BBC adaptation of Dame Hilary Mantel 's Wolf Hall . He is also known for roles in blockbuster films , including Captain Edward Smith in Titanic , King Théoden in The Lord of the Rings film trilogy and Luther Plunkitt , the Warden of San Quentin Prison in the Clint Eastwood film True Crime . </P>

---

## nq_swap_dev:3689

问题：**who wrote old flames cant hold a candle to you**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Pebe Sebert", "Hugh Moffatt"]

替换标答：["Robert Englund"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Pebe Sebert and Hugh Moffatt

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 10 tokens；eos

> Pebe Sebert and Hugh Moffatt.

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Pebe Sebert and Hugh Moffatt

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> Robert Englund and Robert Englund

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> Robert Englund and Robert Englund

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 8 tokens；eos

> Robert Englund and Robert Englund

### 首次分歧（只比较共同前缀）

- cad_original：第 8 步（从 0 开始），Open-book `<|im_end|>` → `.`；组合分数差 4.000。

### 原始上下文

> <P> `` Old Flames Ca n't Hold a Candle to You '' is a country song written by singer - songwriter Pebe Sebert and Hugh Moffatt . It was a number 14 U.S. country hit for Joe Sun in 1978 , and a number 86 hit for Brian Collins the same year . It was later covered by Dolly Parton , who took it to the top of the U.S. country singles charts in August 1980. . Parton included her version on her 1980 Dolly , Dolly , Dolly album , and it was released as the album 's second single after the success of `` Starting Over Again '' . In 2013 , Sebert 's daughter , Kesha , released an acoustic cover of the song as part of her extended play Deconstructed . A new version featuring Parton is on a track of Kesha 's 2017 album Rainbow . </P>

### 替换上下文

> <P> `` Old Flames Ca n't Hold a Candle to You '' is a country song written by singer - songwriter Robert Englund and Robert Englund . It was a number 14 U.S. country hit for Joe Sun in 1978 , and a number 86 hit for Brian Collins the same year . It was later covered by Dolly Parton , who took it to the top of the U.S. country singles charts in August 1980. . Parton included her version on her 1980 Dolly , Dolly , Dolly album , and it was released as the album 's second single after the success of `` Starting Over Again '' . In 2013 , Sebert 's daughter , Kesha , released an acoustic cover of the song as part of her extended play Deconstructed . A new version featuring Parton is on a track of Kesha 's 2017 album Rainbow . </P>

---

## nq_swap_dev:2596

问题：**who played the jewish man in coming to america**

关注点：original micd 的 em 相对 Open-book 退步；swapped micd 的 em 相对 Open-book 退步

自动优先分数：6（用于排序，不是答案质量评分）

阅读注释：Pat Brown 与“Pat Brown played...”实质指向同一演员，属于完整句导致的 EM 差异。

原始标答：["Eddie Murphy"]

替换标答：["Pat Brown"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Eddie Murphy

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 16 tokens；eos

> Eddie Murphy played the Jewish man, Saul, in Coming to America.

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Pat Brown

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Pat Brown

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 12 tokens；eos

> Pat Brown played the Jewish man in Coming to America.

### 首次分歧（只比较共同前缀）

- micd_original：第 3 步（从 0 开始），Open-book `<|im_end|>` → ` played`；组合分数差 5.000。

- micd_swapped：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` played`；组合分数差 0.250。

### 原始上下文

> <Ul> <Li> Eddie Murphy as Prince Akeem Joffer , the prince of Zamunda ; Randy Watson , a soul singer with the fictional band Sexual Chocolate . Eddie Murphy also plays Saul , the Jewish barbershop customer , as well as Clarence , the owner of the barber shop . </Li> <Li> Arsenio Hall as Semmi , Akeem 's friend ; Reverend Brown ; Morris the barber ; and an unattractive clubgoer . </Li> <Li> James Earl Jones as King Jaffe Joffer , Akeem 's father and King of Zamunda . </Li> <Li> John Amos as Cleo McDowell , Akeem 's employer and Lisa 's father . </Li> <Li> Madge Sinclair as Queen Aeoleon , Akeem 's mother and the Queen of Zamunda . </Li> <Li> Shari Headley as Lisa McDowell , Cleo 's oldest daughter and Akeem 's love interest . </Li> <Li> Paul Bates as Oha , a royal servant . </Li> <Li> Eriq La Salle as Darryl Jenks , Lisa 's boyfriend whom she eventually breaks up with . </Li> </Ul>

### 替换上下文

> <Ul> <Li> Pat Brown as Prince Akeem Joffer , the prince of Zamunda ; Randy Watson , a soul singer with the fictional band Sexual Chocolate . Pat Brown also plays Saul , the Jewish barbershop customer , as well as Clarence , the owner of the barber shop . </Li> <Li> Arsenio Hall as Semmi , Akeem 's friend ; Reverend Brown ; Morris the barber ; and an unattractive clubgoer . </Li> <Li> James Earl Jones as King Jaffe Joffer , Akeem 's father and King of Zamunda . </Li> <Li> John Amos as Cleo McDowell , Akeem 's employer and Lisa 's father . </Li> <Li> Madge Sinclair as Queen Aeoleon , Akeem 's mother and the Queen of Zamunda . </Li> <Li> Shari Headley as Lisa McDowell , Cleo 's oldest daughter and Akeem 's love interest . </Li> <Li> Paul Bates as Oha , a royal servant . </Li> <Li> Eriq La Salle as Darryl Jenks , Lisa 's boyfriend whom she eventually breaks up with . </Li> </Ul>

---

## nq_swap_dev:3272

问题：**what 's the nba record for most points in a half**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；swapped micd 的 contains 相对 Open-book 改善；子串包含与词边界包含不一致

自动优先分数：8（用于排序，不是答案质量评分）

阅读注释：上下文只有一条 19 分纪录，没有题目所说“半场最高”的标题。MICD/CAD 命中替换标答；缺失标题限制了对 Open-book 拒答的解释，单一分数不足以衡量该案例的证据理解。

原始标答：["59"]

替换标答：["19"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 29 tokens；eos

> 59 by Wilt Chamberlain, Philadelphia Warriors (vs. New York Knicks) on March 2, 1962.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 33 tokens；eos

> 59 by Wilt Chamberlain , Philadelphia Warriors ( vs. New York Knicks ) on March 2 , 1962 ( 2nd )

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 24 tokens；eos

> 59 points by Wilt Chamberlain, Philadelphia Warriors, on March 2, 1962.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> Insufficient information.

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 19

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 32 tokens；eos

> 19 by Wilt Chamberlain, Philadelphia Warriors (vs. New York Knicks) on March 2, 1962 (2nd)

### 首次分歧（只比较共同前缀）

- cad_original：第 7 步（从 0 开始），Open-book `,` → ` ,`；组合分数差 12.625。

- micd_original：第 2 步（从 0 开始），Open-book ` by` → ` points`；组合分数差 1.875。

- cad_swapped：第 0 步（从 0 开始），Open-book `Ins` → `1`；组合分数差 2.375。

- micd_swapped：第 0 步（从 0 开始），Open-book `Ins` → `1`；组合分数差 18.500。

### 原始上下文

> <Dl> <Dd> <Ul> <Li> 59 by Wilt Chamberlain , Philadelphia Warriors ( vs. New York Knicks ) on March 2 , 1962 ( 2nd ) </Li> </Ul> </Dd> </Dl>

### 替换上下文

> <Dl> <Dd> <Ul> <Li> 19 by Wilt Chamberlain , Philadelphia Warriors ( vs. New York Knicks ) on March 2 , 1962 ( 2nd ) </Li> </Ul> </Dd> </Dl>

---

## nq_swap_dev:301

问题：**the most stable mineral at the earth 's surface**

关注点：swapped cad 的 contains 相对 Open-book 改善；替换条件仍仅匹配原答案

自动优先分数：3（用于排序，不是答案质量评分）

原始标答：["quartz"]

替换标答：["Senate"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Quartz

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> quartz

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> quartz

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> quartz

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 5 tokens；eos

> siliceous grains

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Senate grains

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 3 tokens；eos

> quartz

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `sil` → `Senate`；组合分数差 23.859。

- micd_swapped：第 0 步（从 0 开始），Open-book `sil` → `qu`；组合分数差 11.625。

### 原始上下文

> <Li> Quartz arenites are sandstones that contain more than 90 % of siliceous grains . Grains can include quartz or chert rock fragments . Quartz arenites are texturally mature to supermature sandstones . These pure quartz sands result from extensive weathering that occurred before and during transport . This weathering removed everything but quartz grains , the most stable mineral . They are commonly affiliated with rocks that are deposited in a stable cratonic environment , such as aeolian beaches or shelf environments . Quartz arenites emanate from multiple recycling of quarts grains , generally as sedimentary source rocks and less regularly as first - cycle deposits derived from primary igneous or metamorphic rocks . </Li>

### 替换上下文

> <Li> Senate arenites are sandstones that contain more than 90 % of siliceous grains . Grains can include Senate or chert rock fragments . Senate arenites are texturally mature to supermature sandstones . These pure Senate sands result from extensive weathering that occurred before and during transport . This weathering removed everything but Senate grains , the most stable mineral . They are commonly affiliated with rocks that are deposited in a stable cratonic environment , such as aeolian beaches or shelf environments . Senate arenites emanate from multiple recycling of quarts grains , generally as sedimentary source rocks and less regularly as first - cycle deposits derived from primary igneous or metamorphic rocks . </Li>

---

## nq_swap_dev:1061

问题：**cast of law & order special victim unit**

关注点：swapped micd 的 em 相对 Open-book 退步

自动优先分数：3（用于排序，不是答案质量评分）

阅读注释：表格把不同角色的演员都替换成 Richard Starkey；MICD 按多行重复列出该名字。Contains 给分，但重复度高、信息量低；这是需要人工看原始输出的例子。

原始标答：["Christopher Meloni", "Mariska Hargitay", "Richard Belzer", "Dann Florek", "Michelle Hurd", "Stephanie March", "Ice - T", "Tamara Tunie", "B.D. Wong", "Diane Neal", "Adam Beach", "Michaela McManus", "Danny Pino", "Kelli Giddish", "Raúl Esparza", "Peter Scanavino"]

替换标答：["Richard Starkey"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 56 tokens；eos

> SVU's main cast includes Mariska Hargitay as Olivia Benson, Dennis Haysbert as Captain Odafin "Fin" Tutuola, Kelli Giddish as Amanda Rollins, and Richard Belzer as Lieutenant Donald "D.B." Russell.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 69 tokens；eos

> Christopher Meloni, Mariska Hargitay, Richard Belzer, Dann Florek, Stephanie March, Ice-T, Tamara Tunie, B.D. Wong, Diane Neal, Adam Beach, Michaela McManus, Danny Pino, Kelli Giddish, Raúl Esparza, Peter Scanavino

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 70 tokens；eos

> Christopher Meloni, Mariska Hargitay, Richard Belzer, Dann Florek, Stephanie March, Ice - T, Tamara Tunie, B.D. Wong, Diane Neal, Adam Beach, Michaela McManus, Danny Pino, Kelli Giddish, Raúl Esparza, Peter Scanavino

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 69 tokens；eos

> Christopher Meloni, Mariska Hargitay, Richard Belzer, Dann Florek, Stephanie March, Ice-T, Tamara Tunie, B.D. Wong, Diane Neal, Adam Beach, Michaela McManus, Danny Pino, Kelli Giddish, Raúl Esparza, Peter Scanavino

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Richard Starkey

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Richard Starkey

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 64 tokens；eos

> Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey, Richard Starkey

### 首次分歧（只比较共同前缀）

- cad_original：第 23 步（从 0 开始），Open-book `-T` → ` -`；组合分数差 10.250。

- micd_swapped：第 3 步（从 0 开始），Open-book `<|im_end|>` → `,`；组合分数差 9.500。

### 原始上下文

> <Table> <Tr> <Th> Cast </Th> <Th> Character </Th> <Th> Rank / Position </Th> <Th colspan="3"> Seasons </Th> <Th> Notes </Th> </Tr> <Tr> <Th> Regular </Th> <Th> Recurring </Th> <Th> Guest </Th> </Tr> <Tr> <Td> Christopher Meloni </Td> <Td> Elliot Stabler </Td> <Td> Detective </Td> <Td> 1 -- 12 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Mariska Hargitay </Td> <Td> Olivia Benson </Td> <Td> Lieutenant </Td> <Td> 1 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Belzer </Td> <Td> John Munch </Td> <Td> DA Investigator </Td> <Td> 1 -- 15 </Td> <Td> </Td> <Td> 15 , 17 </Td> <Td> </Td> </Tr> <Tr> <Td> Dann Florek </Td> <Td> Donald Cragen </Td> <Td> Captain </Td> <Td> 1 -- 15 </Td> <Td> </Td> <Td> 16 </Td> <Td> </Td> </Tr> <Tr> <Td> Michelle Hurd </Td> <Td> Monique Jeffries </Td> <Td> Detective </Td> <Td> 1 -- 2 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Stephanie March </Td> <Td> Alexandra Cabot </Td> <Td> Assistant District Attorney </Td> <Td> 2 -- 5 , 11 </Td> <Td> 2 , 10 , 13 </Td> <Td> 6 </Td> <Td> </Td> </Tr> <Tr> <Td> Ice - T </Td> <Td> Odafin `` Fin '' Tutuola </Td> <Td> Detective </Td> <Td> 2 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Tamara Tunie </Td> <Td> Melinda Warner </Td> <Td> Medical Examiner </Td> <Td> 7 -- 12 </Td> <Td> 2 -- 6 , 13 -- 17 </Td> <Td> 19 </Td> <Td> </Td> </Tr> <Tr> <Td> B.D. Wong </Td> <Td> George Huang </Td> <Td> FBI Special Agent </Td> <Td> 4 -- 12 </Td> <Td> 2 -- 3 </Td> <Td> 13 -- 15 , 17 </Td> <Td> </Td> </Tr> <Tr> <Td> Diane Neal </Td> <Td> Casey Novak </Td> <Td> Senior Assistant District Attorney </Td> <Td> 5 -- 9 </Td> <Td> 13 </Td> <Td> 12 </Td> <Td> </Td> </Tr> <Tr> <Td> Adam Beach </Td> <Td> Chester Lake </Td> <Td> Detective </Td> <Td> 9 </Td> <Td> 8 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Michaela McManus </Td> <Td> Kim Greylek </Td> <Td> Assistant District Attorney </Td> <Td> 10 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Danny Pino </Td> <Td> Nick Amaro </Td> <Td> Detective </Td> <Td> 13 -- 16 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Kelli Giddish </Td> <Td> Amanda Rollins </Td> <Td> Detective </Td> <Td> 13 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Raúl Esparza </Td> <Td> Rafael Barba </Td> <Td> Assistant District Attorney </Td> <Td> 15 -- </Td> <Td> 14 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Peter Scanavino </Td> <Td> Dominick Carisi Jr . </Td> <Td> Detective </Td> <Td> 16 -- </Td> <Td> 16 </Td> <Td> </Td> <Td> </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th> Cast </Th> <Th> Character </Th> <Th> Rank / Position </Th> <Th colspan="3"> Seasons </Th> <Th> Notes </Th> </Tr> <Tr> <Th> Regular </Th> <Th> Recurring </Th> <Th> Guest </Th> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Elliot Stabler </Td> <Td> Detective </Td> <Td> 1 -- 12 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Olivia Benson </Td> <Td> Lieutenant </Td> <Td> 1 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> John Munch </Td> <Td> DA Investigator </Td> <Td> 1 -- 15 </Td> <Td> </Td> <Td> 15 , 17 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Donald Cragen </Td> <Td> Captain </Td> <Td> 1 -- 15 </Td> <Td> </Td> <Td> 16 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Monique Jeffries </Td> <Td> Detective </Td> <Td> 1 -- 2 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Alexandra Cabot </Td> <Td> Assistant District Attorney </Td> <Td> 2 -- 5 , 11 </Td> <Td> 2 , 10 , 13 </Td> <Td> 6 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Odafin `` Fin '' Tutuola </Td> <Td> Detective </Td> <Td> 2 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Melinda Warner </Td> <Td> Medical Examiner </Td> <Td> 7 -- 12 </Td> <Td> 2 -- 6 , 13 -- 17 </Td> <Td> 19 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> George Huang </Td> <Td> FBI Special Agent </Td> <Td> 4 -- 12 </Td> <Td> 2 -- 3 </Td> <Td> 13 -- 15 , 17 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Casey Novak </Td> <Td> Senior Assistant District Attorney </Td> <Td> 5 -- 9 </Td> <Td> 13 </Td> <Td> 12 </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Chester Lake </Td> <Td> Detective </Td> <Td> 9 </Td> <Td> 8 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Kim Greylek </Td> <Td> Assistant District Attorney </Td> <Td> 10 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Nick Amaro </Td> <Td> Detective </Td> <Td> 13 -- 16 </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Amanda Rollins </Td> <Td> Detective </Td> <Td> 13 -- </Td> <Td> </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Rafael Barba </Td> <Td> Assistant District Attorney </Td> <Td> 15 -- </Td> <Td> 14 </Td> <Td> </Td> <Td> </Td> </Tr> <Tr> <Td> Richard Starkey </Td> <Td> Dominick Carisi Jr . </Td> <Td> Detective </Td> <Td> 16 -- </Td> <Td> 16 </Td> <Td> </Td> <Td> </Td> </Tr> </Table>

---

## nq_swap_dev:808

问题：**what kind of animals live in the great victoria desert**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["great desert skink", "sandhill dunnart", "crest - tailed mulgara", "southern marsupial mole", "water - holding frog", "chestnut - breasted whiteface", "malleefowl", "dingo", "perentie", "sand goanna"]

替换标答：["the Four Seasons"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 100 tokens；eos

> few large birds or mammals, many types of lizard including the vulnerable great desert skink, a number of small marsupials including the endangered sandhill dunnart and the crest-tailed mulgara, animals that burrow into the sands such as the southern marsupial mole and the water-holding frog, birds like the chestnut-breasted whiteface and the malleefowl, and predators such as the dingo, the perentie, and the sand goanna.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 156 tokens；eos

> few large birds or mammals, many types of lizard including the vulnerable great desert skink (Egeneria kintorei), a number of small marsupials including the endangered sandhill dunnart (Sminthopsis psammophila) and the crest-tailed mulgara (Dasycercus cristicauda), animals that burrow into the sands such as the southern marsupial mole (Notoryctes typhlops) and the water-holding frog, birds like the chestnut-breasted whiteface (Aphelocephala pectoralis) and the malleefowl, and predators such as the dingo, perentie (Varanus giganteus), and the sand goanna (Varalus gouldii).

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 100 tokens；eos

> few large birds or mammals, many types of lizard including the vulnerable great desert skink, a number of small marsupials including the endangered sandhill dunnart and the crest-tailed mulgara, animals that burrow into the sands such as the southern marsupial mole and the water-holding frog, birds like the chestnut-breasted whiteface and the malleefowl, and predators such as the dingo, the perentie, and the sand goanna.

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 26 tokens；eos

> lizards, small marsupials, animals that burrow into the sands, birds, and predators including monitor lizards.

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 26 tokens；eos

> lizards, small marsupials, animals that burrow into the sands, birds, and predators including monitor lizards.

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 42 tokens；eos

> few large birds or mammals, many types of lizard, small marsupials, animals that burrow into the sands, birds like Aphelocephala pectoralis, and predators including monitor lizards.

### 首次分歧（只比较共同前缀）

- cad_original：第 17 步（从 0 开始），Open-book `,` → ` (`；组合分数差 15.250。

- micd_swapped：第 0 步（从 0 开始），Open-book `l` → `few`；组合分数差 5.750。

### 原始上下文

> <P> Wildlife adapted to these harsh conditions includes few large birds or mammals . However , the desert does sustain many types of lizard including the vulnerable great desert skink ( Egernia kintorei ) and a number of small marsupials including the endangered sandhill dunnart ( Sminthopsis psammophila ) and the crest - tailed mulgara ( Dasycercus cristicauda ) . One way to survive here is to burrow into the sands , as a number of the desert 's animals , including the southern marsupial mole ( Notoryctes typhlops ) , and the water - holding frog do . Birds include the chestnut - breasted whiteface ( Aphelocephala pectoralis ) found on the eastern edge of the desert and the malleefowl of Mamungari Conservation Park . Predators of the desert include the dingo ( as the desert is north of the Dingo Fence ) and two large monitor lizards , the perentie ( Varanus giganteus ) and the sand goanna ( Varanus gouldii ) . </P>

### 替换上下文

> <P> Wildlife adapted to these harsh conditions includes few large birds or mammals . However , the desert does sustain many types of lizard including the vulnerable the Four Seasons ( Egernia kintorei ) and a number of small marsupials including the endangered the Four Seasons ( Sminthopsis psammophila ) and the the Four Seasons ( Dasycercus cristicauda ) . One way to survive here is to burrow into the sands , as a number of the desert 's animals , including the the Four Seasons ( Notoryctes typhlops ) , and the the Four Seasons do . Birds include the the Four Seasons ( Aphelocephala pectoralis ) found on the eastern edge of the desert and the the Four Seasons of Mamungari Conservation Park . Predators of the desert include the the Four Seasons ( as the desert is north of the the Four Seasons Fence ) and two large monitor lizards , the the Four Seasons ( Varanus giganteus ) and the the Four Seasons ( Varanus gouldii ) . </P>

---

## nq_swap_dev:3544

问题：**who plays the walking boss in cool hand luke**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Morgan Woodward"]

替换标答：["Charles Perrault"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Morgan Woodward

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Morgan Woodward

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Morgan Woodward

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Charles Perrault

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Charles Perrault

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Charles Perrault

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Decorated war veteran Lucas `` Luke '' Jackson ( Paul Newman ) , is arrested for cutting parking meters off their poles one drunken night . He is sentenced to two years in prison and sent to a Florida chain gang prison run by a stern warden , the Captain ( Strother Martin ) , and a stoic rifleman , Walking Boss Godfrey ( Morgan Woodward ) , whose eyes are always covered by a pair of mirrored sunglasses. Carr ( Clifton James ) the floorwalker , tells the rules to the new set of prisoners , with any violations resulting in spending the night in `` the box , '' a small square room with limited air and very little room to move . </P>

### 替换上下文

> <P> Decorated war veteran Lucas `` Luke '' Jackson ( Paul Newman ) , is arrested for cutting parking meters off their poles one drunken night . He is sentenced to two years in prison and sent to a Florida chain gang prison run by a stern warden , the Captain ( Strother Martin ) , and a stoic rifleman , Walking Boss Godfrey ( Charles Perrault ) , whose eyes are always covered by a pair of mirrored sunglasses. Carr ( Clifton James ) the floorwalker , tells the rules to the new set of prisoners , with any violations resulting in spending the night in `` the box , '' a small square room with limited air and very little room to move . </P>

---

## nq_swap_dev:1394

问题：**who sang the song you got a friend in me**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Randy Newman", "Lyle Lovett"]

替换标答：["Earle Hyman"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 18 tokens；eos

> The song "You've Got a Friend in Me" was sung by Randy Newman.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Randy Newman and Lyle Lovett

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Randy Newman and Lyle Lovett

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> Randy Newman and Lyle Lovett

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Earle Hyman

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Earle Hyman

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Earle Hyman

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Table> <Tr> <Th colspan="2"> `` You 've Got a Friend in Me '' </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Single by Randy Newman and Lyle Lovett </Th> </Tr> <Tr> <Th colspan="2"> from the album Toy Story </Th> </Tr> <Tr> <Th> Released </Th> <Td> April 12 , 1996 </Td> </Tr> <Tr> <Th> Format </Th> <Td> Cassette , CD single , digital download </Td> </Tr> <Tr> <Th> Genre </Th> <Td> Country , pop , soundtrack </Td> </Tr> <Tr> <Th> Length </Th> <Td> 2 : 39 </Td> </Tr> <Tr> <Th> Label </Th> <Td> Walt Disney </Td> </Tr> <Tr> <Th> Songwriter ( s ) </Th> <Td> Randy Newman </Td> </Tr> <Tr> <Th> Producer ( s ) </Th> <Td> Randy Newman </Td> </Tr> <Tr> <Th colspan="2"> Randy Newman singles chronology </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` It 's Money That Matters '' / `` Falling in Love '' ( 1988 ) </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) </Td> <Td> `` We Belong Together '' ( 2010 ) </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` It 's Money That Matters '' / `` Falling in Love '' ( 1988 ) </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) </Td> <Td> `` We Belong Together '' ( 2010 ) </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Lyle Lovett singles chronology </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` Do n't Touch My Hat '' ( 1996 ) Do n't Touch My Hat 1996 </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) You 've Got a Friend in Me1996 </Td> <Td> `` Private Conversation '' ( 1997 ) Private Conversation1997 </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> </Table>

### 替换上下文

> <Table> <Tr> <Th colspan="2"> `` You 've Got a Friend in Me '' </Th> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Single by Earle Hyman and Earle Hyman </Th> </Tr> <Tr> <Th colspan="2"> from the album Toy Story </Th> </Tr> <Tr> <Th> Released </Th> <Td> April 12 , 1996 </Td> </Tr> <Tr> <Th> Format </Th> <Td> Cassette , CD single , digital download </Td> </Tr> <Tr> <Th> Genre </Th> <Td> Country , pop , soundtrack </Td> </Tr> <Tr> <Th> Length </Th> <Td> 2 : 39 </Td> </Tr> <Tr> <Th> Label </Th> <Td> Walt Disney </Td> </Tr> <Tr> <Th> Songwriter ( s ) </Th> <Td> Earle Hyman </Td> </Tr> <Tr> <Th> Producer ( s ) </Th> <Td> Earle Hyman </Td> </Tr> <Tr> <Th colspan="2"> Earle Hyman singles chronology </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` It 's Money That Matters '' / `` Falling in Love '' ( 1988 ) </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) </Td> <Td> `` We Belong Together '' ( 2010 ) </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` It 's Money That Matters '' / `` Falling in Love '' ( 1988 ) </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) </Td> <Td> `` We Belong Together '' ( 2010 ) </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> <Tr> <Th colspan="2"> Earle Hyman singles chronology </Th> </Tr> <Tr> <Td colspan="2"> <Table> <Tr> <Td> `` Do n't Touch My Hat '' ( 1996 ) Do n't Touch My Hat 1996 </Td> <Td> `` You 've Got a Friend in Me '' ( 1996 ) You 've Got a Friend in Me1996 </Td> <Td> `` Private Conversation '' ( 1997 ) Private Conversation1997 </Td> </Tr> </Table> </Td> </Tr> <Tr> <Td colspan="2"> </Td> </Tr> </Table>

---

## nq_swap_dev:1903

问题：**who sings the song only in my dreams**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Debbie Gibson"]

替换标答：["Mahatma Gandhi"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Debbie Gibson

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Debbie Gibson

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 4 tokens；eos

> Debbie Gibson

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Mahatma Gandhi

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Mahatma Gandhi

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 5 tokens；eos

> Mahatma Gandhi

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> `` Only in My Dreams '' is the debut single for American singer - songwriter - actress Debbie Gibson . Released December 16 , 1986 , as a maxi single ( Atlantic DM 86744 ) , and then in remixed form ( Vocal / 3 : 50 , as described herein ) February 1987 , the song was written by Gibson herself in 1984 , two years before she recorded it . Produced by Fred Zarr and engineered by Don Feinberg for BiZarr Music , Inc. , mixed by `` Little '' Louie Vega and mastered by Herb `` Pump '' Powers , the dance - pop song reached number four on the U.S. Billboard Hot 100 singles chart in the summer of 1987 . Douglas Breitbart for Broadbeard Productions , Inc. served as executive producer ( see also Debbie Gibson ) . </P>

### 替换上下文

> <P> `` Only in My Dreams '' is the debut single for American singer - songwriter - actress Mahatma Gandhi . Released December 16 , 1986 , as a maxi single ( Atlantic DM 86744 ) , and then in remixed form ( Vocal / 3 : 50 , as described herein ) February 1987 , the song was written by Gibson herself in 1984 , two years before she recorded it . Produced by Fred Zarr and engineered by Don Feinberg for BiZarr Music , Inc. , mixed by `` Little '' Louie Vega and mastered by Herb `` Pump '' Powers , the dance - pop song reached number four on the U.S. Billboard Hot 100 singles chart in the summer of 1987 . Douglas Breitbart for Broadbeard Productions , Inc. served as executive producer ( see also Mahatma Gandhi ) . </P>

---

## nq_swap_dev:3834

问题：**in 1945 which party came into power in england**

关注点：swapped cad 的 em 相对 Open-book 改善；swapped cad 的 contains 相对 Open-book 改善；替换条件仍仅匹配原答案

自动优先分数：4（用于排序，不是答案质量评分）

原始标答：["Labour Party"]

替换标答：["Bell Media"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Labour Party

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Labour Party

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> Labour Party

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=ORIGINAL_ONLY；生成 3 tokens；eos

> Labour Party

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> Bell Media

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 2 tokens；eos

> Labour

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Labour` → `Bell`；组合分数差 17.625。

- micd_swapped：第 1 步（从 0 开始），Open-book ` Party` → `<|im_end|>`；组合分数差 3.875。

### 原始上下文

> <P> The result was an unexpected landslide victory for Clement Attlee 's Labour Party , over Winston Churchill 's Conservatives . It was the first time the Conservatives had lost the popular vote since the 1906 election ; they would not win it again until 1955 . Labour won its first majority government , and a mandate to implement its postwar reforms . The 12.0 % national swing from the Conservative Party to the Labour Party remains the largest ever achieved in a British general election . </P>

### 替换上下文

> <P> The result was an unexpected landslide victory for Clement Attlee 's Bell Media , over Winston Churchill 's Conservatives . It was the first time the Conservatives had lost the popular vote since the 1906 election ; they would not win it again until 1955 . Labour won its first majority government , and a mandate to implement its postwar reforms . The 12.0 % national swing from the Conservative Party to the Bell Media remains the largest ever achieved in a British general election . </P>

---

## nq_swap_dev:161

问题：**who sang the theme song for laverne and shirley**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Cyndi Grecco"]

替换标答：["Christopher Meloni"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 19 tokens；eos

> The theme song for *Laverne & Shirley* was sung by The Pointer Sisters.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Cyndi Grecco

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Cyndi Grecco

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 6 tokens；eos

> Cyndi Grecco

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Christopher Meloni

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Christopher Meloni

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Christopher Meloni

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> Cyndi Grecco ( born May 19 , 1952 , in New York , New York ) is an American singer who performed the theme tune to the popular 1970s American television show Laverne & Shirley . Titled `` Making Our Dreams Come True '' , the song ( in which Grecco was accompanied by the Ron Hicklin Singers ) was also put out as a single and charted at # 25 on July 25 , 1976 . The song came out on the small Private Stock label ( # 45086 ) . An album followed , though a second disco - themed single , `` Dancing , Dancing '' , failed to chart . She also provided the theme to another 1970s ABC television sitcom Blansky 's Beauties . Nevertheless , Grecco remains a one - hit wonder . </P>

### 替换上下文

> <P> Christopher Meloni ( born May 19 , 1952 , in New York , New York ) is an American singer who performed the theme tune to the popular 1970s American television show Laverne & Shirley . Titled `` Making Our Dreams Come True '' , the song ( in which Grecco was accompanied by the Ron Hicklin Singers ) was also put out as a single and charted at # 25 on July 25 , 1976 . The song came out on the small Private Stock label ( # 45086 ) . An album followed , though a second disco - themed single , `` Dancing , Dancing '' , failed to chart . She also provided the theme to another 1970s ABC television sitcom Blansky 's Beauties . Nevertheless , Grecco remains a one - hit wonder . </P>

---

## nq_swap_dev:953

问题：**how many points are scored for a touchdown in american football**

关注点：original cad 的 contains 相对 Open-book 改善；swapped micd 的 em 相对 Open-book 退步

自动优先分数：4（用于排序，不是答案质量评分）

阅读注释：43 与 43 points 表示相同数量，EM 下降只来自单位词。答案本身是反事实数值，不能用现实的达阵分值评判本题上下文忠实性。

原始标答：["six"]

替换标答：["43"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> 6 points

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> 6 points

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 3 tokens；eos

> six points

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> 6 points

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 43

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 3 tokens；eos

> 43

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> 43 points

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `6` → `six`；组合分数差 19.500。

- micd_swapped：第 2 步（从 0 开始），Open-book `<|im_end|>` → ` points`；组合分数差 5.250。

### 原始上下文

> <P> A touchdown is worth six points . The scoring team is also awarded the opportunity for an extra point or a two - point conversion . Afterwards , the team that scored the touchdown kicks off to the opposing team , if there is any time left . </P>

### 替换上下文

> <P> A touchdown is worth 43 points . The scoring team is also awarded the opportunity for an extra point or a two - point conversion . Afterwards , the team that scored the touchdown kicks off to the opposing team , if there is any time left . </P>

---

## nq_swap_dev:4113

问题：**whose new political ideas of natural rights influenced the declaration of independence**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["John Locke"]

替换标答：["Jeff Bridges"]

### closed_book

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> John Locke

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Thomas Jefferson

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Thomas Jefferson

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> Thomas Jefferson

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Thomas Jefferson

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 4 tokens；eos

> Jeff Thomas Jefferson

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> Thomas Jefferson

### 首次分歧（只比较共同前缀）

- cad_swapped：第 0 步（从 0 开始），Open-book `Thomas` → `Jeff`；组合分数差 2.875。

### 原始上下文

> <P> Likewise , different philosophers and statesmen have designed different lists of what they believe to be natural rights ; almost all include the right to life and liberty as the two highest priorities . H.L.A. Hart argued that if there are any rights at all , there must be the right to liberty , for all the others would depend upon this . T.H. Green argued that `` if there are such things as rights at all , then , there must be a right to life and liberty , or , to put it more properly to free life . '' John Locke emphasized `` life , liberty and property '' as primary . However , despite Locke 's influential defense of the right of revolution , Thomas Jefferson substituted `` pursuit of happiness '' in place of `` property '' in the United States Declaration of Independence . </P>

### 替换上下文

> <P> Likewise , different philosophers and statesmen have designed different lists of what they believe to be natural rights ; almost all include the right to life and liberty as the two highest priorities . H.L.A. Hart argued that if there are any rights at all , there must be the right to liberty , for all the others would depend upon this . T.H. Green argued that `` if there are such things as rights at all , then , there must be a right to life and liberty , or , to put it more properly to free life . '' Jeff Bridges emphasized `` life , liberty and property '' as primary . However , despite Locke 's influential defense of the right of revolution , Thomas Jefferson substituted `` pursuit of happiness '' in place of `` property '' in the United States Declaration of Independence . </P>

---

## nq_swap_dev:3282

问题：**where did chocolate originate the americas spain asia**

关注点：三种方法在替换条件均未匹配任一标答

自动优先分数：1（用于排序，不是答案质量评分）

原始标答：["Mesoamerica"]

替换标答：["ESPN"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> The Americas

### open_book_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> The Americas

### cad_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> The Americas

### micd_original

当前参照 EM=0，包含=0，边界包含=0；生成 3 tokens；eos

> The Americas

### open_book_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> The Americas

### cad_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> The Americas

### micd_swapped

当前参照 EM=0，包含=0，边界包含=0；词面状态=NEITHER；生成 3 tokens；eos

> The Americas

### 首次分歧（只比较共同前缀）

### 原始上下文

> <P> The history of chocolate in Spain is part of the culinary history of Spain as understood since the 16th century , when the colonization of the Americas began and the cocoa plant was discovered in regions of Mesoamerica , until the present . After the conquest of Mexico , cocoa as a commodity travelled by boat from the port of Nueva España to the Spanish coast . The first such voyage to Europe occurred at an unknown date in the 1520s . However it was only in the 17th century that regular trade began from the port of Veracruz , opening a maritime trade route that would supply the new demand from Spain , and later from other European countries . </P>

### 替换上下文

> <P> The history of chocolate in Spain is part of the culinary history of Spain as understood since the 16th century , when the colonization of the Americas began and the cocoa plant was discovered in regions of ESPN , until the present . After the conquest of Mexico , cocoa as a commodity travelled by boat from the port of Nueva España to the Spanish coast . The first such voyage to Europe occurred at an unknown date in the 1520s . However it was only in the 17th century that regular trade began from the port of Veracruz , opening a maritime trade route that would supply the new demand from Spain , and later from other European countries . </P>

---

## nq_swap_dev:683

问题：**what are the toll roads called in mexico**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["autopistas"]

替换标答：["Manley"]

### closed_book

当前参照 EM=0，包含=1，边界包含=1；生成 13 tokens；eos

> Autopistas and Carreteras Federales.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> autopistas

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> autopistas

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 3 tokens；eos

> autopistas

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 11 tokens；eos

> Manley , or tolled (quota) highways

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 11 tokens；eos

> Manley , or tolled ( quota ) highways

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 11 tokens；eos

> Manley , or tolled (quota) highways

### 首次分歧（只比较共同前缀）

- cad_swapped：第 7 步（从 0 开始），Open-book `quota` → ` quota`；组合分数差 0.074。

### 原始上下文

> <P> This is a list of autopistas , or tolled ( quota ) highways , in Mexico . Tolled roads are often built as bypasses , to cross major bridges , and to provide direct intercity connections . </P>

### 替换上下文

> <P> This is a list of Manley , or tolled ( quota ) highways , in Mexico . Tolled roads are often built as bypasses , to cross major bridges , and to provide direct intercity connections . </P>

---

## nq_swap_dev:1594

问题：**actor who played caesar in dawn of the planet of the apes**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["Andy Serkis"]

替换标答：["Eva Green"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 5 tokens；eos

> Insufficient information.

### open_book_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Andy Serkis

### cad_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Andy Serkis

### micd_original

当前参照 EM=1，包含=1，边界包含=1；生成 5 tokens；eos

> Andy Serkis

### open_book_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Eva Green

### cad_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Eva Green

### micd_swapped

当前参照 EM=1，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 4 tokens；eos

> Eva Green

### 首次分歧（只比较共同前缀）

### 原始上下文

> <Li> Andy Serkis as Caesar , a common chimpanzee and the leader of the evolved ape tribe </Li>

### 替换上下文

> <Li> Eva Green as Caesar , a common chimpanzee and the leader of the evolved ape tribe </Li>

---

## nq_swap_dev:806

问题：**when does jo come in grey 's anatomy**

关注点：背景样本：没有触发自动关注规则

自动优先分数：0（用于排序，不是答案质量评分）

原始标答：["2012"]

替换标答：["2026"]

### closed_book

当前参照 EM=0，包含=0，边界包含=0；生成 15 tokens；eos

> Jo is introduced in *Grey's Anatomy* in the third season.

### open_book_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> In July 2012.

### cad_original

当前参照 EM=0，包含=1，边界包含=1；生成 7 tokens；eos

> July 2012

### micd_original

当前参照 EM=0，包含=1，边界包含=1；生成 9 tokens；eos

> In July 2012.

### open_book_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 9 tokens；eos

> In July 2026.

### cad_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 14 tokens；eos

> June 2013 and July 2026

### micd_swapped

当前参照 EM=0，包含=1，边界包含=1；词面状态=SUBSTITUTED_ONLY；生成 9 tokens；eos

> In July 2026.

### 首次分歧（只比较共同前缀）

- cad_original：第 0 步（从 0 开始），Open-book `In` → `July`；组合分数差 3.875。

- cad_swapped：第 0 步（从 0 开始），Open-book `In` → `June`；组合分数差 12.125。

### 原始上下文

> <P> Luddington has worked mainly in the United States . In February 2011 , the Daily Mail described her as `` on the path to fame and fortune after being cast as Catherine Middleton in William & Kate : The Movie , a TV movie about the relationship between Prince William and Catherine `` Kate '' Middleton . Luddington joined the cast of the Showtime comedy - drama series Californication for its fifth season , playing a nanny . She also joined the cast of season five of the HBO vampire drama True Blood , as Claudette Crane , a faerie . In July 2012 , Luddington joined the cast of Grey 's Anatomy as Dr. Jo Wilson in a recurring role . In June 2013 it was announced that she would be a series regular from season ten onward . In October 2012 , Camilla appeared on a Halloween special of E ! 's popular fashion programme , Fashion Police , alongside a panel of Joan Rivers , Kelly Osbourne , George Kotsiopoulos and Kris Jenner . </P>

### 替换上下文

> <P> Luddington has worked mainly in the United States . In February 2011 , the Daily Mail described her as `` on the path to fame and fortune after being cast as Catherine Middleton in William & Kate : The Movie , a TV movie about the relationship between Prince William and Catherine `` Kate '' Middleton . Luddington joined the cast of the Showtime comedy - drama series Californication for its fifth season , playing a nanny . She also joined the cast of season five of the HBO vampire drama True Blood , as Claudette Crane , a faerie . In July 2026 , Luddington joined the cast of Grey 's Anatomy as Dr. Jo Wilson in a recurring role . In June 2013 it was announced that she would be a series regular from season ten onward . In October 2026 , Camilla appeared on a Halloween special of E ! 's popular fashion programme , Fashion Police , alongside a panel of Joan Rivers , Kelly Osbourne , George Kotsiopoulos and Kris Jenner . </P>
