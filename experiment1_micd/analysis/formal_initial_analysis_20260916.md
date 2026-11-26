# Formal 300-sample initial analysis

Read-only analysis of `results.jsonl` and `traces/*.npz`; no experiment files were modified and no model forward/generation was run. Each selected sample below includes all 15 decoding steps, all seven distributions, and top-10 entries. `score` is a logit-space value; `probability` is softmax over the corresponding full distribution. `*` marks the method-selected token and `G` marks the aligned canonical gold token when present in the displayed top-k.

## Selected samples

## Sample 1: Random sample

- `index`: 21
- `example_id`: `-9044027905927172037`
- `negative_example_id`: `-5501481664893105662`
- `question`: how many winnie the pooh books are there
- `gold answer aliases`: ["four"]
- `canonical gold answer`: four
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<P> The first collection of stories about the character was the book Winnie - the - Pooh ( 1926 ) , and this was followed by The House at Pooh Corner ( 1928 ) . Milne also included a poem about the bear in the children 's verse book When We Were Very Young ( 1924 ) and many more in Now We Are Six ( 1927 ) . All four volumes were illustrated by E.H. Shepard . </P>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `There are **five main books** in the original Winnie the Pooh`; contains_answer=`False`; exact_match=`False`
- **open_book**: `Based on the context provided, there are **two** main books featuring Winn`; contains_answer=`False`; exact_match=`False`
- **cad**: `Based on the context provided, there are **two** official *Winnie`; contains_answer=`False`; exact_match=`False`
- **micd**: `There are **two** main books featuring Winnie the Pooh:`; contains_answer=`False`; exact_match=`False`

Canonical gold token alignment: `four` -> `[34024]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`3862` `There`; open_book=`28715` `Based`; cad=`28715` `Based`; micd=`3862` `There`
Gold token: `34024` `four`
#### z0 top-10 (score, probability)

- id=`3862` token=`There` score=`48.25` probability=`0.99993301` [selected:closed_book]
- id=`2121` token=`As` score=`38.25` probability=`4.5396889e-05`
- id=`785` token=`The` score=`37.5` probability=`2.1443972e-05`
- id=`54` token=`W` score=`31.25` probability=`4.1396604e-08`
- id=`33714` token=`Currently` score=`30.875` probability=`2.8451442e-08`
- id=`18532` token=`there` score=`30.75` probability=`2.510831e-08`
- id=`37263` token=`Originally` score=`30.625` probability=`2.2158005e-08`
- id=`24894` token=`"There` score=`30.375` probability=`1.7256672e-08`
- id=`59967` token=`"W` score=`28.875` probability=`3.850484e-09`
- id=`1` token=`"` score=`28.375` probability=`2.3354366e-09`
- Gold token `34024`: score=`7.9375`, probability=`3.1079542e-18` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`28715` token=`Based` score=`51` probability=`0.99978859` [selected:open_book]
- id=`3862` token=`There` score=`42.5` probability=`0.00020342535`
- id=`785` token=`The` score=`39.25` probability=`7.887657e-06`
- id=`20205` token=`ĠBased` score=`34.75` probability=`8.7623954e-08`
- id=`11190` token=`According` score=`31.5` probability=`3.3975494e-09`
- id=`29939` token=`based` score=`30.875` probability=`1.8185771e-09`
- id=`3830` token=`From` score=`29.875` probability=`6.6901714e-10`
- id=`3118` token=`Ġbased` score=`29.75` probability=`5.9040556e-10`
- id=`104210` token=`åŁºäºİ` score=`27.625` probability=`7.0513888e-11`
- id=`641` token=`In` score=`27.375` probability=`5.4916271e-11`
- Gold token `34024`: score=`12.4375`, probability=`1.7882458e-17` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`49.5` probability=`0.99992477`
- id=`3862` token=`There` score=`40` probability=`7.4846199e-05`
- id=`28715` token=`Based` score=`34.25` probability=`2.3821904e-07`
- id=`4064` token=`None` score=`33.75` probability=`1.4448715e-07`
- id=`1986` token=`This` score=`30.125` probability=`3.8504522e-09`
- id=`576` token=`ĠThe` score=`25.25` probability=`2.9398565e-11`
- id=`16141` token=`Answer` score=`25.125` probability=`2.5944143e-11`
- id=`15` token=`0` score=`23.75` probability=`6.5597066e-12`
- id=`11568` token=`.The` score=`22.875` probability=`2.7344926e-12`
- id=`2132` token=`It` score=`22.5` probability=`1.8793874e-12`
- Gold token `34024`: score=`6`, probability=`1.2827953e-19` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`28715` token=`Based` score=`30.125` probability=`0.60729219`
- id=`20205` token=`ĠBased` score=`29` probability=`0.19715891`
- id=`3118` token=`Ġbased` score=`28.867188` probability=`0.17263811`
- id=`66679` token=`_based` score=`26.097656` probability=`0.010822922`
- id=`104210` token=`åŁºäºİ` score=`26.0625` probability=`0.010449039`
- id=`29939` token=`based` score=`24.1875` probability=`0.0016024121`
- id=`60339` token=`-Based` score=`20.03125` probability=`2.5103702e-05`
- id=`107083` token=`è¿Ļæ®µ` score=`18.15625` probability=`3.8497773e-06`
- id=`5980` token=`-based` score=`17.523438` probability=`2.0446013e-06`
- id=`104282` token=`ä¾Ŀæį®` score=`16.484375` probability=`7.2335173e-07`
- Gold token `34024`: score=`4.5`, probability=`4.5144162e-12` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`28715` token=`Based` score=`16.75` probability=`0.45581308`
- id=`20205` token=`ĠBased` score=`16.125` probability=`0.24397916`
- id=`81016` token=`Translated` score=`13.34375` probability=`0.015117194`
- id=`105043` token=`ä½łæĺ¯` score=`13.3125` probability=`0.014652087`
- id=`6400` token=`parse` score=`13.03125` probability=`0.011059976`
- id=`4715` token=`Ġparse` score=`12.825195` probability=`0.0090004819`
- id=`80050` token=`|$` score=`12.566406` probability=`0.0069482446`
- id=`66546` token=`plural` score=`12.4375` probability=`0.0061078987`
- id=`86794` token=`Ġ,$` score=`12.171875` probability=`0.0046830884`
- id=`21565` token=`avers` score=`12.125` probability=`0.0044686342`
- Gold token `34024`: score=`6.4375`, probability=`1.5139967e-05` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`28715` token=`Based` score=`81.125` probability=`0.99999997` [selected:cad]
- id=`20205` token=`ĠBased` score=`63.75` probability=`2.8453347e-08`
- id=`3118` token=`Ġbased` score=`58.617188` probability=`1.6787314e-10`
- id=`29939` token=`based` score=`55.0625` probability=`4.7995448e-12`
- id=`104210` token=`åŁºäºİ` score=`53.6875` probability=`1.213515e-12`
- id=`66679` token=`_based` score=`52.972656` probability=`5.9373472e-13`
- id=`60339` token=`-Based` score=`44.03125` probability=`7.7694281e-17`
- id=`11190` token=`According` score=`41.75` probability=`7.9369704e-18`
- id=`785` token=`The` score=`41` probability=`3.7491594e-18`
- id=`3830` token=`From` score=`39.625` probability=`9.4793594e-19`
- Gold token `34024`: score=`16.9375`, probability=`1.3296059e-28` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`3862` token=`There` score=`50.75` probability=`0.99975146` [selected:micd]
- id=`2121` token=`As` score=`42.25` probability=`0.0002034178`
- id=`37263` token=`Originally` score=`40.625` probability=`4.005534e-05`
- id=`18532` token=`there` score=`37.75` probability=`2.2597676e-06`
- id=`28715` token=`Based` score=`37.625` probability=`1.9942379e-06`
- id=`24894` token=`"There` score=`36.25` probability=`5.0422231e-07`
- id=`33714` token=`Currently` score=`35.5` probability=`2.3817776e-07`
- id=`42834` token=`Trad` score=`33.0625` probability=`2.081174e-08`
- id=`1052` token=`Ġthere` score=`32.75` probability=`1.5226195e-08`
- id=`641` token=`In` score=`32` probability=`7.192345e-09`
- Gold token `34024`: score=`14.375`, probability=`1.593787e-16` (**not in top-k**)

### Decoding step 1

Selected: closed_book=`525` `Ġare`; open_book=`389` `Ġon`; cad=`389` `Ġon`; micd=`525` `Ġare`
Gold token: null
#### z0 top-10 (score, probability)

- id=`525` token=`Ġare` score=`47.25` probability=`0.99995436` [selected:closed_book]
- id=`614` token=`Ġhave` score=`37.25` probability=`4.5397858e-05`
- id=`374` token=`Ġis` score=`32` probability=`2.3822609e-07`
- id=`7629` token=`Ġaren` score=`26.625` probability=`1.1032057e-09`
- id=`702` token=`Ġhas` score=`26.125` probability=`6.6912807e-10`
- id=`1033` token=`Ġwere` score=`23.75` probability=`6.2238606e-11`
- id=`8713` token=`ĠAre` score=`23.125` probability=`3.3313925e-11`
- id=`8990` token=`Ġhaven` score=`22` probability=`1.0815448e-11`
- id=`4436` token=`Ġisn` score=`21.875` probability=`9.5445993e-12`
- id=`11526` token=`Are` score=`21` probability=`3.9787809e-12`

#### zp top-10 (score, probability)

- id=`525` token=`Ġare` score=`49.5` probability=`0.99999999`
- id=`614` token=`Ġhave` score=`31` probability=`9.2374495e-09`
- id=`374` token=`Ġis` score=`29.75` probability=`2.6465736e-09`
- id=`1033` token=`Ġwere` score=`29.375` probability=`1.8189617e-09`
- id=`4994` token=`Ġappear` score=`27.125` probability=`1.9171715e-10`
- id=`7629` token=`Ġaren` score=`26.5` probability=`1.0261879e-10`
- id=`2803` token=`Ġseem` score=`24.625` probability=`1.5737102e-11`
- id=`3070` token=`Ġ**` score=`23.125` probability=`3.5114221e-12`
- id=`8713` token=`ĠAre` score=`22.75` probability=`2.4133627e-12`
- id=`7952` token=`Ġappears` score=`21.125` probability=`4.752193e-13`

#### zm top-10 (score, probability)

- id=`374` token=`Ġis` score=`44.5` probability=`0.88079412`
- id=`525` token=`Ġare` score=`42.5` probability=`0.11920252`
- id=`594` token=`'s` score=`32` probability=`3.2824142e-06`
- id=`4436` token=`Ġisn` score=`27.875` probability=`5.3055284e-08`
- id=`4977` token=`Ġseems` score=`26` probability=`8.1362914e-09`
- id=`702` token=`Ġhas` score=`25.75` probability=`6.3365501e-09`
- id=`1033` token=`Ġwere` score=`24.375` probability=`1.6021308e-09`
- id=`7952` token=`Ġappears` score=`23.125` probability=`4.5901815e-10`
- id=`7629` token=`Ġaren` score=`23.125` probability=`4.5901815e-10`
- id=`572` token=`Ġwas` score=`22.25` probability=`1.9134723e-10`

#### zp_minus_z0 top-10 (score, probability)

- id=`9733` token=`Ġmentioned` score=`13.964844` probability=`0.3817362`
- id=`6286` token=`Ġmention` score=`12.925781` probability=`0.135053`
- id=`104496` token=`æıĲåĪ°` score=`12.71875` probability=`0.10979731`
- id=`36591` token=`mentioned` score=`12.388672` probability=`0.078929728`
- id=`85148` token=`ĠMention` score=`11.90625` probability=`0.048722262`
- id=`109361` token=`æıĲåıĬ` score=`10.757812` probability=`0.015451384`
- id=`33845` token=`Ġmentions` score=`10.742188` probability=`0.015211832`
- id=`4994` token=`Ġappear` score=`10.125` probability=`0.0082061679`
- id=`44291` token=`Ġmentioning` score=`10.03125` probability=`0.0074718009`
- id=`104544` token=`çľĭèµ·æĿ¥` score=`9.4960938` probability=`0.0043753206`

#### zp_minus_zm top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`13.6875` probability=`0.22052361`
- id=`114102` token=`å£ģåŀĴ` score=`12.0625` probability=`0.043423674`
- id=`10917` token=`Ġtwice` score=`11.1875` probability=`0.01810168`
- id=`17160` token=`Ġ***` score=`10.75` probability=`0.011687323`
- id=`121562` token=`èķĻ` score=`10.75` probability=`0.011687323`
- id=`76478` token=`allah` score=`10.625` probability=`0.010314027`
- id=`518` token=`Ġat` score=`10.625` probability=`0.010314027`
- id=`11302` token=`aret` score=`10.375` probability=`0.008032572`
- id=`67605` token=`Ġamber` score=`10.3125` probability=`0.007545903`
- id=`5686` token=`Ġconv` score=`10.136719` probability=`0.0063295144`

#### CAD top-10 (score, probability)

- id=`525` token=`Ġare` score=`51.75` probability=`0.99999942`
- id=`4994` token=`Ġappear` score=`37.25` probability=`5.0434737e-07`
- id=`1033` token=`Ġwere` score=`35` probability=`5.3157822e-08`
- id=`2803` token=`Ġseem` score=`34.0625` probability=`2.0816902e-08`
- id=`7952` token=`Ġappears` score=`29.8125` probability=`2.9693716e-10`
- id=`374` token=`Ġis` score=`27.5` probability=`2.940076e-11`
- id=`9733` token=`Ġmentioned` score=`27.339844` probability=`2.5049761e-11`
- id=`3070` token=`Ġ**` score=`26.625` probability=`1.225606e-11`
- id=`4977` token=`Ġseems` score=`26.625` probability=`1.225606e-11`
- id=`7629` token=`Ġaren` score=`26.375` probability=`9.5450294e-12`

#### MICD top-10 (score, probability)

- id=`525` token=`Ġare` score=`54.25` probability=`0.99896777` [selected:micd]
- id=`614` token=`Ġhave` score=`47.375` probability=`0.001032231`
- id=`3070` token=`Ġ**` score=`33.3125` probability=`8.0632618e-10`
- id=`7629` token=`Ġaren` score=`30` probability=`2.9370429e-11`
- id=`1033` token=`Ġwere` score=`28.75` probability=`8.4147688e-12`
- id=`353` token=`Ġ*` score=`28.4375` probability=`6.1563764e-12`
- id=`8990` token=`Ġhaven` score=`27.9375` probability=`3.734031e-12`
- id=`11302` token=`aret` score=`27` probability=`1.4622676e-12`
- id=`8713` token=`ĠAre` score=`27` probability=`1.4622676e-12`
- id=`19016` token=`have` score=`26.65625` probability=`1.036903e-12`

### Decoding step 2

Selected: closed_book=`3070` `Ġ**`; open_book=`279` `Ġthe`; cad=`279` `Ġthe`; micd=`3070` `Ġ**`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`43.25` probability=`0.77546813` [selected:closed_book]
- id=`3807` token=`Ġseveral` score=`42` probability=`0.22217534`
- id=`264` token=`Ġa` score=`37.25` probability=`0.0019221933`
- id=`5248` token=`Ġmultiple` score=`34.5` probability=`0.00012288171`
- id=`4743` token=`Ġsix` score=`34.5` probability=`0.00012288171`
- id=`4236` token=`Ġfive` score=`34` probability=`7.4531523e-05`
- id=`3040` token=`Ġfour` score=`33.5` probability=`4.5205654e-05`
- id=`8094` token=`Ġseven` score=`33.25` probability=`3.5206199e-05`
- id=`2326` token=`Ġthree` score=`32.25` probability=`1.2951637e-05`
- id=`8063` token=`Ġeight` score=`31.625` probability=`6.9325115e-06`

#### zp top-10 (score, probability)

- id=`1378` token=`Ġtwo` score=`45.75` probability=`0.49937612`
- id=`3070` token=`Ġ**` score=`45.75` probability=`0.49937612`
- id=`3040` token=`Ġfour` score=`39.75` probability=`0.0012378296`
- id=`2326` token=`Ġthree` score=`34.75` probability=`8.3404305e-06`
- id=`518` token=`Ġat` score=`33` probability=`1.4493495e-06`
- id=`353` token=`Ġ*` score=`29.75` probability=`5.6197378e-08`
- id=`4236` token=`Ġfive` score=`29.375` probability=`3.8623856e-08`
- id=`4743` token=`Ġsix` score=`28.875` probability=`2.3426553e-08`
- id=`264` token=`Ġa` score=`28.625` probability=`1.8244618e-08`
- id=`5023` token=`Ġcurrently` score=`28` probability=`9.76564e-09`

#### zm top-10 (score, probability)

- id=`4743` token=`Ġsix` score=`30.5` probability=`0.88918502`
- id=`4236` token=`Ġfive` score=`26.875` probability=`0.023695978`
- id=`3807` token=`Ġseveral` score=`26.75` probability=`0.020911627`
- id=`8063` token=`Ġeight` score=`26.625` probability=`0.018454446`
- id=`220` token=`Ġ` score=`26.375` probability=`0.014372337`
- id=`8094` token=`Ġseven` score=`26.375` probability=`0.014372337`
- id=`3040` token=`Ġfour` score=`25.625` probability=`0.0067890114`
- id=`264` token=`Ġa` score=`25.25` probability=`0.0046660147`
- id=`2326` token=`Ġthree` score=`25` probability=`0.0036338959`
- id=`3070` token=`Ġ**` score=`23.875` probability=`0.0011797533`

#### zp_minus_z0 top-10 (score, probability)

- id=`9733` token=`Ġmentioned` score=`22.40625` probability=`0.66498401`
- id=`6286` token=`Ġmention` score=`21.078125` probability=`0.17620322`
- id=`85148` token=`ĠMention` score=`20.21875` probability=`0.074609138`
- id=`104496` token=`æıĲåĪ°` score=`19.328125` probability=`0.030619529`
- id=`36591` token=`mentioned` score=`19` probability=`0.022054419`
- id=`1378` token=`Ġtwo` score=`18.125` probability=`0.0091936497`
- id=`33845` token=`Ġmentions` score=`18.0625` probability=`0.0086366346`
- id=`114942` token=`ä¸¤åı¥` score=`16.96875` probability=`0.0028929102`
- id=`109361` token=`æıĲåıĬ` score=`16.734375` probability=`0.0022884803`
- id=`107985` token=`ä¸¤ä¸ªæľĪ` score=`16.46875` probability=`0.0017546387`

#### zp_minus_zm top-10 (score, probability)

- id=`1378` token=`Ġtwo` score=`25.375` probability=`0.84929618`
- id=`9733` token=`Ġmentioned` score=`23.203125` probability=`0.096788964`
- id=`3070` token=`Ġ**` score=`21.875` probability=`0.025646522`
- id=`6286` token=`Ġmention` score=`21.617188` probability=`0.019818096`
- id=`107379` token=`ä¸¤åĲį` score=`19.5625` probability=`0.0025393496`
- id=`104496` token=`æıĲåĪ°` score=`18.796875` probability=`0.0011809072`
- id=`33845` token=`Ġmentions` score=`18.4375` probability=`0.00082440611`
- id=`518` token=`Ġat` score=`17.9375` probability=`0.00050002758`
- id=`114942` token=`ä¸¤åı¥` score=`17.792969` probability=`0.0004327378`
- id=`19789` token=`two` score=`17.375` probability=`0.00028490713`

#### CAD top-10 (score, probability)

- id=`1378` token=`Ġtwo` score=`63.875` probability=`0.99999959`
- id=`9733` token=`Ġmentioned` score=`48.40625` probability=`1.914287e-07`
- id=`3070` token=`Ġ**` score=`48.25` probability=`1.6373765e-07`
- id=`518` token=`Ġat` score=`46.625` probability=`3.2241854e-08`
- id=`3040` token=`Ġfour` score=`46` probability=`1.7257821e-08`
- id=`6286` token=`Ġmention` score=`44.078125` probability=`2.5253772e-09`
- id=`33845` token=`Ġmentions` score=`40.5625` probability=`7.5077485e-11`
- id=`2326` token=`Ġthree` score=`37.25` probability=`2.7346972e-12`
- id=`19789` token=`two` score=`37.0625` probability=`2.2671436e-12`
- id=`114942` token=`ä¸¤åı¥` score=`35.59375` probability=`5.2192609e-13`

#### MICD top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`65.125` probability=`0.99999455` [selected:micd]
- id=`1378` token=`Ġtwo` score=`53` probability=`5.4222188e-06`
- id=`3040` token=`Ġfour` score=`47.625` probability=`2.5109855e-08`
- id=`353` token=`Ġ*` score=`44.1875` probability=`8.0715496e-10`
- id=`2326` token=`Ġthree` score=`42` probability=`9.0560276e-11`
- id=`264` token=`Ġa` score=`40.625` probability=`2.2897224e-11`
- id=`3807` token=`Ġseveral` score=`38.375` probability=`2.4133496e-12`
- id=`518` token=`Ġat` score=`37.3125` probability=`8.3403131e-13`
- id=`5248` token=`Ġmultiple` score=`37` probability=`6.1019034e-13`
- id=`334` token=`**` score=`36.875` probability=`5.3849109e-13`

### Decoding step 3

Selected: closed_book=`52670` `five`; open_book=`2266` `Ġcontext`; cad=`2266` `Ġcontext`; micd=`19789` `two`
Gold token: null
#### z0 top-10 (score, probability)

- id=`52670` token=`five` score=`37` probability=`0.56365402` [selected:closed_book]
- id=`50364` token=`six` score=`36.5` probability=`0.34187344`
- id=`80185` token=`seven` score=`34.5` probability=`0.046267539`
- id=`27856` token=`three` score=`33.75` probability=`0.021855238`
- id=`34024` token=`four` score=`33.25` probability=`0.013255872`
- id=`67532` token=`eight` score=`33` probability=`0.010323683`
- id=`16` token=`1` score=`31.625` probability=`0.0026102359`
- id=`19789` token=`two` score=`27.75` probability=`5.4173719e-05`
- id=`93223` token=`nine` score=`27.25` probability=`3.2858021e-05`
- id=`325` token=`se` score=`27.125` probability=`2.8997102e-05`

#### zp top-10 (score, probability)

- id=`19789` token=`two` score=`50.5` probability=`0.98893934`
- id=`34024` token=`four` score=`46` probability=`0.010986124`
- id=`27856` token=`three` score=`41` probability=`7.4023919e-05`
- id=`52670` token=`five` score=`36` probability=`4.9876925e-07`
- id=`50364` token=`six` score=`31.875` probability=`8.061854e-09`
- id=`1378` token=`Ġtwo` score=`30` probability=`1.2363254e-09`
- id=`17` token=`2` score=`29.625` probability=`8.4971316e-10`
- id=`3040` token=`Ġfour` score=`29.125` probability=`5.1537708e-10`
- id=`80185` token=`seven` score=`29.125` probability=`5.1537708e-10`
- id=`19` token=`4` score=`27.75` probability=`1.3030773e-10`

#### zm top-10 (score, probability)

- id=`50364` token=`six` score=`30.5` probability=`0.58851368`
- id=`52670` token=`five` score=`30` probability=`0.35695159`
- id=`67532` token=`eight` score=`27.375` probability=`0.025857486`
- id=`80185` token=`seven` score=`26.875` probability=`0.015683358`
- id=`16` token=`1` score=`25.75` probability=`0.0050916409`
- id=`27856` token=`three` score=`25.5` probability=`0.003965374`
- id=`34024` token=`four` score=`25.375` probability=`0.0034994302`
- id=`19789` token=`two` score=`22.625` probability=`0.00022371109`
- id=`17` token=`2` score=`20.875` probability=`3.8875158e-05`
- id=`93223` token=`nine` score=`20.625` probability=`3.0276004e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`19789` token=`two` score=`22.75` probability=`0.90246099`
- id=`107379` token=`ä¸¤åĲį` score=`19.53125` probability=`0.036102982`
- id=`100369` token=`ä¸¤ä¸ª` score=`19.4375` probability=`0.032872139`
- id=`1378` token=`Ġtwo` score=`18.125` probability=`0.0088474162`
- id=`114942` token=`ä¸¤åı¥` score=`17.984375` probability=`0.0076867684`
- id=`114420` token=`ä¸¤å¼ł` score=`16.734375` probability=`0.002202296`
- id=`115367` token=`ä¸¤æ¬¾` score=`16.6875` probability=`0.0021014456`
- id=`25552` token=`Ġdeux` score=`16.21875` probability=`0.001315051`
- id=`101441` token=`ä¸¤ç§į` score=`15.9375` probability=`0.00099265259`
- id=`107985` token=`ä¸¤ä¸ªæľĪ` score=`15.375` probability=`0.0005655964`

#### zp_minus_zm top-10 (score, probability)

- id=`19789` token=`two` score=`27.875` probability=`0.98877654`
- id=`107379` token=`ä¸¤åĲį` score=`22.75` probability=`0.0058794802`
- id=`100369` token=`ä¸¤ä¸ª` score=`22.03125` probability=`0.0028654298`
- id=`1378` token=`Ġtwo` score=`21.0625` probability=`0.0010875945`
- id=`34024` token=`four` score=`20.625` probability=`0.00070220378`
- id=`115367` token=`ä¸¤æ¬¾` score=`19.339844` probability=`0.00019423473`
- id=`114942` token=`ä¸¤åı¥` score=`19.105469` probability=`0.00015365232`
- id=`105736` token=`ä¸¤å¤§` score=`17.65625` probability=`3.6070438e-05`
- id=`112794` token=`ä¸¤é¡¹` score=`17.638672` probability=`3.5441928e-05`
- id=`25552` token=`Ġdeux` score=`17.359375` probability=`2.6805274e-05`

#### CAD top-10 (score, probability)

- id=`19789` token=`two` score=`73.25` probability=`0.9999995`
- id=`34024` token=`four` score=`58.75` probability=`5.0434741e-07`
- id=`27856` token=`three` score=`48.25` probability=`1.3887937e-11`
- id=`1378` token=`Ġtwo` score=`48.125` probability=`1.2256061e-11`
- id=`100369` token=`ä¸¤ä¸ª` score=`44.5625` probability=`3.476777e-13`
- id=`11613` token=`Two` score=`38.5` probability=`8.0959261e-16`
- id=`114942` token=`ä¸¤åı¥` score=`37.859375` probability=`4.2662533e-16`
- id=`126650` token=`à¸ªà¸Ńà¸ĩ` score=`37.625` probability=`3.3748841e-16`
- id=`3040` token=`Ġfour` score=`37.5` probability=`2.9783248e-16`
- id=`115367` token=`ä¸¤æ¬¾` score=`36.8125` probability=`1.4975957e-16`

#### MICD top-10 (score, probability)

- id=`19789` token=`two` score=`55.625` probability=`0.85071566` [selected:micd]
- id=`34024` token=`four` score=`53.875` probability=`0.14783222`
- id=`27856` token=`three` score=`49.25` probability=`0.001449296`
- id=`52670` token=`five` score=`43` probability=`2.7977995e-06`
- id=`50364` token=`six` score=`37.875` probability=`1.6636324e-08`
- id=`80185` token=`seven` score=`36.75` probability=`5.4010237e-09`
- id=`325` token=`se` score=`36.375` probability=`3.7120657e-09`
- id=`3040` token=`Ġfour` score=`35.3125` probability=`1.2828556e-09`
- id=`17` token=`2` score=`35.25` probability=`1.2051313e-09`
- id=`19` token=`4` score=`34` probability=`3.4527589e-10`

### Decoding step 4

Selected: closed_book=`1887` `Ġmain`; open_book=`3897` `Ġprovided`; cad=`3897` `Ġprovided`; micd=`334` `**`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1887` token=`Ġmain` score=`38.5` probability=`0.89253389` [selected:closed_book]
- id=`4024` token=`Ġoriginal` score=`35.75` probability=`0.057057783`
- id=`334` token=`**` score=`35.5` probability=`0.044436646`
- id=`3946` token=`Ġofficial` score=`32.75` probability=`0.0028407397`
- id=`3598` token=`Ġmajor` score=`32` probability=`0.0013418704`
- id=`6028` token=`Ġprimary` score=`31.75` probability=`0.0010450497`
- id=`18562` token=`Ġofficially` score=`30.625` probability=`0.00033927798`
- id=`2480` token=`Ġfull` score=`30.375` probability=`0.00026422996`
- id=`13214` token=`Ġoriginally` score=`29` probability=`6.6807795e-05`
- id=`40531` token=`ĠWinn` score=`28.125` probability=`2.7849632e-05`

#### zp top-10 (score, probability)

- id=`334` token=`**` score=`43.75` probability=`0.99916531`
- id=`1887` token=`Ġmain` score=`36.5` probability=`0.00070958161`
- id=`3946` token=`Ġofficial` score=`34.5` probability=`9.6031429e-05`
- id=`18562` token=`Ġofficially` score=`33.25` probability=`2.7513465e-05`
- id=`6467` token=`Ġbooks` score=`29.25` probability=`5.0392669e-07`
- id=`6028` token=`Ġprimary` score=`28.875` probability=`3.4634341e-07`
- id=`3881` token=`Ġknown` score=`28.75` probability=`3.0564699e-07`
- id=`4652` token=`Ġpublished` score=`28.125` probability=`1.6360104e-07`
- id=`2480` token=`Ġfull` score=`27.625` probability=`9.9229048e-08`
- id=`24849` token=`Ġtitled` score=`26.125` probability=`2.2140993e-08`

#### zm top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`36.5` probability=`0.62536076`
- id=`334` token=`**` score=`35.25` probability=`0.17916886`
- id=`4024` token=`Ġoriginal` score=`35.25` probability=`0.17916886`
- id=`1887` token=`Ġmain` score=`32.5` probability=`0.011453882`
- id=`3946` token=`Ġofficial` score=`31.25` probability=`0.0032815921`
- id=`12190` token=`ĠWin` score=`29.625` probability=`0.0006461838`
- id=`18562` token=`Ġofficially` score=`29.375` probability=`0.00050324845`
- id=`2480` token=`Ġfull` score=`28.25` probability=`0.00016338085`
- id=`13214` token=`Ġoriginally` score=`27.75` probability=`9.9095495e-05`
- id=`3164` token=`Ġwin` score=`27.5` probability=`7.7175649e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`20975` token=`Ġexplicitly` score=`11.4375` probability=`0.097423757`
- id=`11464` token=`Ġexplicit` score=`10.34375` probability=`0.032632871`
- id=`93632` token=`explicit` score=`10.054688` probability=`0.024440891`
- id=`65111` token=`.named` score=`9.9296875` probability=`0.021569011`
- id=`52511` token=`Ġexpressly` score=`9.1484375` probability=`0.0098750127`
- id=`15810` token=`Named` score=`8.96875` probability=`0.0082508819`
- id=`100692` token=`æĺİç¡®` score=`8.6171875` probability=`0.0058052205`
- id=`71834` token=`_named` score=`8.3203125` probability=`0.0043140735`
- id=`334` token=`**` score=`8.25` probability=`0.0040211587`
- id=`31330` token=`ĠExplicit` score=`8.015625` probability=`0.0031809984`

#### zp_minus_zm top-10 (score, probability)

- id=`62963` token=`æĿŁ` score=`11.03125` probability=`0.01792705`
- id=`105980` token=`æĮĤçīĮ` score=`10.859375` probability=`0.01509609`
- id=`20975` token=`Ġexplicitly` score=`10.5625` probability=`0.011218461`
- id=`67153` token=`ĠParkway` score=`10.125` probability=`0.007243183`
- id=`51684` token=`stood` score=`10.106445` probability=`0.0071100272`
- id=`74036` token=`esz` score=`10.09375` probability=`0.0070203337`
- id=`72611` token=`dojo` score=`10.0625` probability=`0.0068043407`
- id=`80105` token=`Ġtitular` score=`9.8125` probability=`0.0052992259`
- id=`63060` token=`Ġtitre` score=`9.75` probability=`0.004978162`
- id=`109913` token=`åĬĽæ°Ķ` score=`9.71875` probability=`0.0048250001`

#### CAD top-10 (score, probability)

- id=`334` token=`**` score=`52` probability=`0.99999963`
- id=`3946` token=`Ġofficial` score=`36.25` probability=`1.4449797e-07`
- id=`18562` token=`Ġofficially` score=`35.875` probability=`9.9311906e-08`
- id=`3881` token=`Ġknown` score=`35` probability=`4.1399362e-08`
- id=`20975` token=`Ġexplicitly` score=`34.8125` probability=`3.4321276e-08`
- id=`1887` token=`Ġmain` score=`34.5` probability=`2.5109982e-08`
- id=`6941` token=`Ġnamed` score=`34` probability=`1.5229974e-08`
- id=`24849` token=`Ġtitled` score=`33.25` probability=`7.1941304e-09`
- id=`6467` token=`Ġbooks` score=`32.875` probability=`4.9444487e-09`
- id=`4652` token=`Ġpublished` score=`28.75` probability=`7.9919569e-11`

#### MICD top-10 (score, probability)

- id=`334` token=`**` score=`44` probability=`0.8171901` [selected:micd]
- id=`1887` token=`Ġmain` score=`42.5` probability=`0.18233976`
- id=`3946` token=`Ġofficial` score=`36` probability=`0.00027413674`
- id=`6028` token=`Ġprimary` score=`35.25` probability=`0.00012949303`
- id=`18562` token=`Ġofficially` score=`34.5` probability=`6.1168174e-05`
- id=`3598` token=`Ġmajor` score=`31` probability=`1.8471188e-06`
- id=`4652` token=`Ġpublished` score=`30.75` probability=`1.4385376e-06`
- id=`6467` token=`Ġbooks` score=`30` probability=`6.7951703e-07`
- id=`2480` token=`Ġfull` score=`29.75` probability=`5.292084e-07`
- id=`15503` token=`Ġprimarily` score=`29.5` probability=`4.1214792e-07`

### Decoding step 5

Selected: closed_book=`6467` `Ġbooks`; open_book=`11` `,`; cad=`11` `,`; micd=`1887` `Ġmain`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1887` token=`Ġmain` score=`37.75` probability=`0.79778774`
- id=`4024` token=`Ġoriginal` score=`36.25` probability=`0.17801051`
- id=`3946` token=`Ġofficial` score=`34` probability=`0.018762169`
- id=`18562` token=`Ġofficially` score=`32.25` probability=`0.0032603761`
- id=`40531` token=`ĠWinn` score=`31` probability=`0.00093411341`
- id=`2480` token=`Ġfull` score=`30.75` probability=`0.00072748825`
- id=`3598` token=`Ġmajor` score=`29.5` probability=`0.00020842887`
- id=`6028` token=`Ġprimary` score=`29.125` probability=`0.00014325093`
- id=`13214` token=`Ġoriginally` score=`28.125` probability=`5.2699072e-05`
- id=`353` token=`Ġ*` score=`27.375` probability=`2.4893279e-05`

#### zp top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`36.5` probability=`0.41633025`
- id=`1887` token=`Ġmain` score=`36.25` probability=`0.32423833`
- id=`3946` token=`Ġofficial` score=`35.75` probability=`0.19666049`
- id=`353` token=`Ġ*` score=`34` probability=`0.034174468`
- id=`6467` token=`Ġbooks` score=`33.25` probability=`0.016142876`
- id=`18562` token=`Ġofficially` score=`32.75` probability=`0.0097911491`
- id=`4024` token=`Ġoriginal` score=`30.375` probability=`0.00091071873`
- id=`12190` token=`ĠWin` score=`30.125` probability=`0.00070926846`
- id=`330` token=`Ġ"` score=`30.125` probability=`0.00070926846`
- id=`4652` token=`Ġpublished` score=`28.875` probability=`0.00020320882`

#### zm top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`38.5` probability=`0.93914233`
- id=`4024` token=`Ġoriginal` score=`35.75` probability=`0.060037361`
- id=`12190` token=`ĠWin` score=`30.375` probability=`0.00027802814`
- id=`1887` token=`Ġmain` score=`30.25` probability=`0.00024535897`
- id=`3946` token=`Ġofficial` score=`29.875` probability=`0.00016863259`
- id=`18562` token=`Ġofficially` score=`29.375` probability=`0.00010228084`
- id=`13214` token=`Ġoriginally` score=`27.125` probability=`1.0780321e-05`
- id=`2480` token=`Ġfull` score=`26.5` probability=`5.7702899e-06`
- id=`3164` token=`Ġwin` score=`25.75` probability=`2.7256919e-06`
- id=`353` token=`Ġ*` score=`25.375` probability=`1.8733389e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`11464` token=`Ġexplicit` score=`10.453125` probability=`0.15587017`
- id=`44040` token=`pecified` score=`7.7265625` probability=`0.010200746`
- id=`99580` token=`æĺ¾` score=`7.6875` probability=`0.009809962`
- id=`93632` token=`explicit` score=`7.6875` probability=`0.009809962`
- id=`26372` token=`Ġdocumented` score=`7.5625` probability=`0.008657261`
- id=`20975` token=`Ġexplicitly` score=`7.5625` probability=`0.008657261`
- id=`10982` token=`Ġstated` score=`7.375` probability=`0.0071771215`
- id=`9733` token=`Ġmentioned` score=`7.25` probability=`0.0063337875`
- id=`31330` token=`ĠExplicit` score=`7.1875` probability=`0.0059500427`
- id=`71690` token=`_known` score=`7.15625` probability=`0.0057669791`

#### zp_minus_zm top-10 (score, probability)

- id=`6467` token=`Ġbooks` score=`8.875` probability=`0.015307648`
- id=`353` token=`Ġ*` score=`8.625` probability=`0.011921609`
- id=`11464` token=`Ġexplicit` score=`8.1875` probability=`0.007697169`
- id=`23195` token=`Ġdesignated` score=`8.125` probability=`0.0072308212`
- id=`91204` token=`Ġ*"` score=`7.8125` probability=`0.0052901818`
- id=`6941` token=`Ġnamed` score=`7.75` probability=`0.0049696659`
- id=`12235` token=`Ġdedicated` score=`7.625` probability=`0.0043857147`
- id=`69414` token=`ĠTU` score=`7.625` probability=`0.0043857147`
- id=`52088` token=`ĠPU` score=`7.3828125` probability=`0.0034423869`
- id=`100692` token=`æĺİç¡®` score=`7.1484375` probability=`0.0027231522`

#### CAD top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`42` probability=`0.70443655`
- id=`353` token=`Ġ*` score=`40.625` probability=`0.17810945`
- id=`6467` token=`Ġbooks` score=`40.125` probability=`0.10802884`
- id=`3946` token=`Ġofficial` score=`37.5` probability=`0.0078255832`
- id=`12190` token=`ĠWin` score=`35.25` probability=`0.00082481041`
- id=`1887` token=`Ġmain` score=`34.75` probability=`0.0005002728`
- id=`18562` token=`Ġofficially` score=`33.25` probability=`0.00011162595`
- id=`330` token=`Ġ"` score=`33` probability=`8.6934377e-05`
- id=`3881` token=`Ġknown` score=`32` probability=`3.198137e-05`
- id=`4652` token=`Ġpublished` score=`31.5` probability=`1.9397681e-05`

#### MICD top-10 (score, probability)

- id=`1887` token=`Ġmain` score=`43.75` probability=`0.97870215` [selected:micd]
- id=`3946` token=`Ġofficial` score=`39.875` probability=`0.020312315`
- id=`353` token=`Ġ*` score=`36` probability=`0.00042156865`
- id=`18562` token=`Ġofficially` score=`35.625` probability=`0.00028973961`
- id=`6467` token=`Ġbooks` score=`35.25` probability=`0.00019913493`
- id=`6028` token=`Ġprimary` score=`33.875` probability=`5.0349195e-05`
- id=`330` token=`Ġ"` score=`32.25` probability=`9.9143444e-06`
- id=`3070` token=`Ġ**` score=`31.625` probability=`5.3067662e-06`
- id=`2480` token=`Ġfull` score=`31.25` probability=`3.6472835e-06`
- id=`4024` token=`Ġoriginal` score=`30.875` probability=`2.5067388e-06`

### Decoding step 6

Selected: closed_book=`334` `**`; open_book=`1052` `Ġthere`; cad=`1052` `Ġthere`; micd=`6467` `Ġbooks`
Gold token: null
#### z0 top-10 (score, probability)

- id=`6467` token=`Ġbooks` score=`32.75` probability=`0.29177267`
- id=`3070` token=`Ġ**` score=`32.75` probability=`0.29177267`
- id=`40531` token=`ĠWinn` score=`32.25` probability=`0.17696907`
- id=`12190` token=`ĠWin` score=`31.75` probability=`0.10733717`
- id=`4013` token=`Ġseries` score=`31.375` probability=`0.073771683`
- id=`4024` token=`Ġoriginal` score=`30.625` probability=`0.034847276`
- id=`330` token=`Ġ"` score=`29.625` probability=`0.012819596`
- id=`353` token=`Ġ*` score=`29.375` probability=`0.0099839116`
- id=`15302` token=`Ġcollections` score=`25.5` probability=`0.00020720948`
- id=`3164` token=`Ġwin` score=`25.375` probability=`0.00018286172`

#### zp top-10 (score, probability)

- id=`6467` token=`Ġbooks` score=`39.25` probability=`0.87996976`
- id=`353` token=`Ġ*` score=`36.5` probability=`0.056254585`
- id=`40531` token=`ĠWinn` score=`36.25` probability=`0.043811115`
- id=`330` token=`Ġ"` score=`35.25` probability=`0.016117208`
- id=`12190` token=`ĠWin` score=`33.5` probability=`0.0028007508`
- id=`3070` token=`Ġ**` score=`32.5` probability=`0.0010303387`
- id=`3164` token=`Ġwin` score=`27.5` probability=`6.9423673e-06`
- id=`7343` token=`Ġstories` score=`26.625` probability=`2.8940092e-06`
- id=`91204` token=`Ġ*"` score=`26.625` probability=`2.8940092e-06`
- id=`26282` token=`Ġvolumes` score=`26` probability=`1.5490515e-06`

#### zm top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`38.5` probability=`0.99392241`
- id=`12190` token=`ĠWin` score=`33.25` probability=`0.0052156261`
- id=`4024` token=`Ġoriginal` score=`30.875` probability=`0.0004851288`
- id=`6467` token=`Ġbooks` score=`30.5` probability=`0.00033342382`
- id=`3164` token=`Ġwin` score=`27.625` probability=`1.8810485e-05`
- id=`3070` token=`Ġ**` score=`27.375` probability=`1.464962e-05`
- id=`330` token=`Ġ"` score=`26.125` probability=`4.1971865e-06`
- id=`353` token=`Ġ*` score=`26.125` probability=`4.1971865e-06`
- id=`16970` token=`Win` score=`24.125` probability=`5.6802742e-07`
- id=`5326` token=`Ġwritten` score=`23.5` probability=`3.0404317e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`400` token=`Ġ$` score=`7.5625` probability=`0.012271177`
- id=`353` token=`Ġ*` score=`7.125` probability=`0.0079228672`
- id=`24437` token=`Ġ$Ċ` score=`7` probability=`0.0069919057`
- id=`57960` token=`Ġ$\` score=`7` probability=`0.0069919057`
- id=`6467` token=`Ġbooks` score=`6.5` probability=`0.0042408052`
- id=`3570` token=`Ġ${` score=`6.03125` probability=`0.0026538281`
- id=`7343` token=`Ġstories` score=`6` probability=`0.0025721784`
- id=`15808` token=`Ġ'.$` score=`5.9863281` probability=`0.0025372512`
- id=`7613` token=`Ġ*čĊ` score=`5.953125` probability=`0.0024543897`
- id=`23123` token=`Ġwages` score=`5.8046875` probability=`0.0021158162`

#### zp_minus_zm top-10 (score, probability)

- id=`91204` token=`Ġ*"` score=`11.125` probability=`0.093976834`
- id=`353` token=`Ġ*` score=`10.375` probability=`0.044391513`
- id=`330` token=`Ġ"` score=`9.125` probability=`0.012718381`
- id=`6467` token=`Ġbooks` score=`8.75` probability=`0.0087412072`
- id=`15630` token=`Ġ"*` score=`8.4375` probability=`0.0063952038`
- id=`35973` token=`Ġ"`` score=`8.1474609` probability=`0.0047851111`
- id=`48188` token=`Ġ"~/` score=`7.8955078` probability=`0.0037193768`
- id=`21857` token=`Ġbooking` score=`7.765625` probability=`0.0032663505`
- id=`11404` token=`Ġ*=` score=`7.75` probability=`0.0032157104`
- id=`400` token=`Ġ$` score=`7.75` probability=`0.0032157104`

#### CAD top-10 (score, probability)

- id=`6467` token=`Ġbooks` score=`45.75` probability=`0.8840266`
- id=`353` token=`Ġ*` score=`43.625` probability=`0.10558192`
- id=`330` token=`Ġ"` score=`40.875` probability=`0.0067496264`
- id=`40531` token=`ĠWinn` score=`40.25` probability=`0.0036128147`
- id=`12190` token=`ĠWin` score=`35.25` probability=`2.4342954e-05`
- id=`7343` token=`Ġstories` score=`32.625` probability=`1.7633977e-06`
- id=`3070` token=`Ġ**` score=`32.25` probability=`1.2119643e-06`
- id=`91204` token=`Ġ*"` score=`32.25` probability=`1.2119643e-06`
- id=`26282` token=`Ġvolumes` score=`31` probability=`3.4723359e-07`
- id=`3164` token=`Ġwin` score=`29.625` probability=`8.7794399e-08`

#### MICD top-10 (score, probability)

- id=`6467` token=`Ġbooks` score=`41.5` probability=`0.79080689` [selected:micd]
- id=`353` token=`Ġ*` score=`39.75` probability=`0.13742163`
- id=`330` token=`Ġ"` score=`38.75` probability=`0.050554593`
- id=`3070` token=`Ġ**` score=`37.875` probability=`0.02107429`
- id=`91204` token=`Ġ*"` score=`32.125` probability=`6.7074845e-05`
- id=`12190` token=`ĠWin` score=`32` probability=`5.9193343e-05`
- id=`40531` token=`ĠWinn` score=`30` probability=`8.0109478e-06`
- id=`2311` token=`Ġbook` score=`29.125` probability=`3.3394599e-06`
- id=`15302` token=`Ġcollections` score=`28.375` probability=`1.5774491e-06`
- id=`26282` token=`Ġvolumes` score=`28.25` probability=`1.392094e-06`

### Decoding step 7

Selected: closed_book=`304` `Ġin`; open_book=`525` `Ġare`; cad=`525` `Ġare`; micd=`16445` `Ġfeaturing`
Gold token: null
#### z0 top-10 (score, probability)

- id=`304` token=`Ġin` score=`42.75` probability=`0.99726186` [selected:closed_book]
- id=`16445` token=`Ġfeaturing` score=`36.75` probability=`0.002471965`
- id=`429` token=`Ġthat` score=`34.25` probability=`0.00020291124`
- id=`911` token=`Ġabout` score=`33` probability=`5.8135045e-05`
- id=`5326` token=`Ġwritten` score=`30.375` probability=`4.2112885e-06`
- id=`24849` token=`Ġtitled` score=`27.5` probability=`2.3758464e-07`
- id=`13214` token=`Ġoriginally` score=`27.125` probability=`1.6328938e-07`
- id=`39400` token=`Ġstarring` score=`26.625` probability=`9.9040013e-08`
- id=`553` token=`Ġby` score=`26.625` probability=`9.9040013e-08`
- id=`448` token=`Ġwith` score=`26` probability=`5.3012299e-08`

#### zp top-10 (score, probability)

- id=`304` token=`Ġin` score=`43.25` probability=`0.67080921`
- id=`16445` token=`Ġfeaturing` score=`42.5` probability=`0.31686783`
- id=`911` token=`Ġabout` score=`39.25` probability=`0.012286299`
- id=`24849` token=`Ġtitled` score=`32.75` probability=`1.8471704e-05`
- id=`429` token=`Ġthat` score=`32.5` probability=`1.4385777e-05`
- id=`11689` token=`Ġspecifically` score=`30.25` probability=`1.5162498e-06`
- id=`14766` token=`Ġfeatured` score=`29.625` probability=`8.1159002e-07`
- id=`5435` token=`Ġrelated` score=`28.875` probability=`3.8336798e-07`
- id=`5961` token=`Ġdirectly` score=`28.5` probability=`2.634847e-07`
- id=`3118` token=`Ġbased` score=`28.375` probability=`2.3252443e-07`

#### zm top-10 (score, probability)

- id=`304` token=`Ġin` score=`48` probability=`0.99999362`
- id=`429` token=`Ġthat` score=`35.5` probability=`3.7266294e-06`
- id=`911` token=`Ġabout` score=`34.5` probability=`1.3709503e-06`
- id=`16445` token=`Ġfeaturing` score=`34.25` probability=`1.0676972e-06`
- id=`5326` token=`Ġwritten` score=`32.25` probability=`1.444971e-07`
- id=`553` token=`Ġby` score=`30.5` probability=`2.5109831e-08`
- id=`315` token=`Ġof` score=`30.375` probability=`2.2159348e-08`
- id=`24849` token=`Ġtitled` score=`29.625` probability=`1.0467335e-08`
- id=`504` token=`Ġfrom` score=`28.75` probability=`4.3634344e-09`
- id=`5435` token=`Ġrelated` score=`28.625` probability=`3.8507174e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`20975` token=`Ġexplicitly` score=`7.625` probability=`0.053837359`
- id=`11689` token=`Ġspecifically` score=`7.375` probability=`0.041928578`
- id=`101041` token=`çĽ´æİ¥` score=`6.640625` probability=`0.020117551`
- id=`5961` token=`Ġdirectly` score=`6.625` probability=`0.019805658`
- id=`109361` token=`æıĲåıĬ` score=`6.5151367` probability=`0.01774501`
- id=`104496` token=`æıĲåĪ°` score=`6.453125` probability=`0.016678036`
- id=`100692` token=`æĺİç¡®` score=`6.3828125` probability=`0.015545639`
- id=`911` token=`Ġabout` score=`6.25` probability=`0.013612216`
- id=`16445` token=`Ġfeaturing` score=`5.75` probability=`0.0082562264`
- id=`9733` token=`Ġmentioned` score=`5.625` probability=`0.0072860943`

#### zp_minus_zm top-10 (score, probability)

- id=`11689` token=`Ġspecifically` score=`10.375` probability=`0.32387704`
- id=`16445` token=`Ġfeaturing` score=`8.25` probability=`0.038681596`
- id=`5961` token=`Ġdirectly` score=`8.125` probability=`0.034136389`
- id=`101041` token=`çĽ´æİ¥` score=`7.984375` probability=`0.029658209`
- id=`30188` token=`Ġcentered` score=`7.875` probability=`0.026585446`
- id=`20975` token=`Ġexplicitly` score=`7.75` probability=`0.023461574`
- id=`4565` token=`Ġfeature` score=`7.5` probability=`0.018271892`
- id=`93551` token=`ĉcenter` score=`7.1875` probability=`0.013368002`
- id=`100692` token=`æĺİç¡®` score=`7.0390625` probability=`0.011523938`
- id=`102093` token=`ä¸ĵéĹ¨` score=`7` probability=`0.011082463`

#### CAD top-10 (score, probability)

- id=`16445` token=`Ġfeaturing` score=`48.25` probability=`0.93014612`
- id=`911` token=`Ġabout` score=`45.5` probability=`0.059462252`
- id=`304` token=`Ġin` score=`43.75` probability=`0.01033299`
- id=`24849` token=`Ġtitled` score=`38` probability=`3.2887642e-05`
- id=`11689` token=`Ġspecifically` score=`37.625` probability=`2.2603324e-05`
- id=`5961` token=`Ġdirectly` score=`35.125` probability=`1.8553938e-06`
- id=`5435` token=`Ġrelated` score=`33.75` probability=`4.6911702e-07`
- id=`14766` token=`Ġfeatured` score=`33.375` probability=`3.224191e-07`
- id=`12235` token=`Ġdedicated` score=`33.125` probability=`2.5110025e-07`
- id=`20975` token=`Ġexplicitly` score=`32.625` probability=`1.523e-07`

#### MICD top-10 (score, probability)

- id=`16445` token=`Ġfeaturing` score=`45` probability=`0.99836959` [selected:micd]
- id=`304` token=`Ġin` score=`38` probability=`0.00091039523`
- id=`911` token=`Ġabout` score=`37.75` probability=`0.00070901652`
- id=`11689` token=`Ġspecifically` score=`33.25` probability=`7.876462e-06`
- id=`429` token=`Ġthat` score=`31.25` probability=`1.0659632e-06`
- id=`30188` token=`Ġcentered` score=`30.75` probability=`6.4653937e-07`
- id=`24849` token=`Ġtitled` score=`30.625` probability=`5.7056899e-07`
- id=`5961` token=`Ġdirectly` score=`30` probability=`3.0540358e-07`
- id=`14766` token=`Ġfeatured` score=`29.25` probability=`1.4426243e-07`
- id=`4565` token=`Ġfeature` score=`28.5` probability=`6.8144749e-08`

### Decoding step 8

Selected: closed_book=`279` `Ġthe`; open_book=`3070` `Ġ**`; cad=`3070` `Ġ**`; micd=`40531` `ĠWinn`
Gold token: null
#### z0 top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`36.75` probability=`0.7307703`
- id=`3070` token=`Ġ**` score=`35.75` probability=`0.26883537`
- id=`12190` token=`ĠWin` score=`28.5` probability=`0.00019091999`
- id=`279` token=`Ġthe` score=`28.125` probability=`0.00013121727` [selected:closed_book]
- id=`353` token=`Ġ*` score=`27.375` probability=`6.1982647e-05`
- id=`467` token=`ĠW` score=`24.75` probability=`4.4900079e-06`
- id=`5766` token=`Ġcharacters` score=`24.625` probability=`3.9624181e-06`
- id=`330` token=`Ġ"` score=`23.5` probability=`1.2864088e-06`
- id=`35267` token=`ĠWalt` score=`21.25` probability=`1.3558649e-07`
- id=`3164` token=`Ġwin` score=`20.875` probability=`9.3187141e-08`

#### zp top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`39.75` probability=`0.99875656`
- id=`279` token=`Ġthe` score=`33` probability=`0.0011694237`
- id=`12190` token=`ĠWin` score=`29.625` probability=`4.0015479e-05`
- id=`3070` token=`Ġ**` score=`29.125` probability=`2.4270615e-05` [selected:open_book]
- id=`7343` token=`Ġstories` score=`28` probability=`7.8795149e-06`
- id=`467` token=`ĠW` score=`26.125` probability=`1.2083627e-06`
- id=`5766` token=`Ġcharacters` score=`25.125` probability=`4.4453181e-07`
- id=`330` token=`Ġ"` score=`23.75` probability=`1.1239524e-07`
- id=`13808` token=`ĠPo` score=`22.75` probability=`4.1347899e-08`
- id=`3164` token=`Ġwin` score=`21.875` probability=`1.7236369e-08`

#### zm top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`40.75` probability=`0.9999446`
- id=`12190` token=`ĠWin` score=`30.375` probability=`3.1201156e-05`
- id=`3070` token=`Ġ**` score=`30` probability=`2.144422e-05`
- id=`279` token=`Ġthe` score=`27.875` probability=`2.5611469e-06`
- id=`5766` token=`Ġcharacters` score=`24.625` probability=`9.9306441e-08`
- id=`353` token=`Ġ*` score=`23.875` probability=`4.6909041e-08`
- id=`330` token=`Ġ"` score=`22.75` probability=`1.5229136e-08`
- id=`467` token=`ĠW` score=`22.625` probability=`1.3439665e-08`
- id=`3164` token=`Ġwin` score=`22.25` probability=`9.2369379e-09`
- id=`35267` token=`ĠWalt` score=`20.875` probability=`2.3354636e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`7343` token=`Ġstories` score=`15.9375` probability=`0.94162798`
- id=`68235` token=`stories` score=`12.210938` probability=`0.02267012`
- id=`36465` token=`Ġtales` score=`10.90625` probability=`0.0061494354`
- id=`57278` token=`Ġnarratives` score=`10.28125` probability=`0.0032915556`
- id=`29029` token=`ĠStories` score=`10.15625` probability=`0.0029047876`
- id=`92431` token=`Stories` score=`9.625` probability=`0.0017076365`
- id=`44219` token=`Ġpoems` score=`9.34375` probability=`0.0012889917`
- id=`101108` token=`æķħäºĭ` score=`8.828125` probability=`0.00076969209`
- id=`22844` token=`Ġessays` score=`8.5703125` probability=`0.00059477195`
- id=`104413` token=`çļĦæķħäºĭ` score=`8.515625` probability=`0.00056311876`

#### zp_minus_zm top-10 (score, probability)

- id=`7343` token=`Ġstories` score=`16.5625` probability=`0.89752941`
- id=`68235` token=`stories` score=`13.959961` probability=`0.066493675`
- id=`36465` token=`Ġtales` score=`12` probability=`0.0093665599`
- id=`92431` token=`Stories` score=`10.046875` probability=`0.0013284607`
- id=`57278` token=`Ġnarratives` score=`9.59375` probability=`0.00084442098`
- id=`29029` token=`ĠStories` score=`9.5625` probability=`0.00081844088`
- id=`101108` token=`æķħäºĭ` score=`9.5234375` probability=`0.0007870869`
- id=`104413` token=`çļĦæķħäºĭ` score=`9.390625` probability=`0.00068919632`
- id=`47829` token=`Ġstorytelling` score=`9.1875` probability=`0.00056250564`
- id=`44219` token=`Ġpoems` score=`9.09375` probability=`0.00051216722`

#### CAD top-10 (score, probability)

- id=`7343` token=`Ġstories` score=`43.9375` probability=`0.76492749`
- id=`40531` token=`ĠWinn` score=`42.75` probability=`0.2332897`
- id=`279` token=`Ġthe` score=`37.875` probability=`0.0017811889`
- id=`12190` token=`ĠWin` score=`30.75` probability=`1.4333815e-06`
- id=`36465` token=`Ġtales` score=`27.90625` probability=`8.3432807e-08`
- id=`467` token=`ĠW` score=`27.5` probability=`5.5578231e-08`
- id=`68235` token=`stories` score=`26.398438` probability=`1.8471502e-08`
- id=`29029` token=`ĠStories` score=`25.96875` probability=`1.2019635e-08`
- id=`5766` token=`Ġcharacters` score=`25.625` probability=`8.5231978e-09`
- id=`13808` token=`ĠPo` score=`24.875` probability=`4.0260736e-09`

#### MICD top-10 (score, probability)

- id=`40531` token=`ĠWinn` score=`35.75` probability=`0.66635451` [selected:micd]
- id=`3070` token=`Ġ**` score=`34.875` probability=`0.27777789`
- id=`279` token=`Ġthe` score=`33.25` probability=`0.054697709`
- id=`7343` token=`Ġstories` score=`28.625` probability=`0.00053623747`
- id=`467` token=`ĠW` score=`28.25` probability=`0.00036855027`
- id=`12190` token=`ĠWin` score=`27.75` probability=`0.00022353704`
- id=`5766` token=`Ġcharacters` score=`25.125` probability=`1.6192969e-05`
- id=`353` token=`Ġ*` score=`25` probability=`1.4290245e-05`
- id=`330` token=`Ġ"` score=`24.5` probability=`8.6674715e-06`
- id=`13808` token=`ĠPo` score=`22.875` probability=`1.7067263e-06`

### Decoding step 9

Selected: closed_book=`4024` `Ġoriginal`; open_book=`19789` `two`; cad=`19789` `two`; micd=`645` `ie`
Gold token: null
#### z0 top-10 (score, probability)

- id=`645` token=`ie` score=`38` probability=`0.99999904`
- id=`72` token=`i` score=`23.875` probability=`7.3382081e-07`
- id=`3891` token=`iet` score=`22.625` probability=`2.1024318e-07`
- id=`550` token=`ies` score=`18.875` probability=`4.9444457e-09`
- id=`279` token=`Ġthe` score=`18.25` probability=`2.6465711e-09`
- id=`10810` token=`nie` score=`17.625` probability=`1.4166074e-09`
- id=`292` token=`ic` score=`17.5` probability=`1.2501517e-09`
- id=`13029` token=`iel` score=`17.375` probability=`1.103255e-09`
- id=`5371` token=`IE` score=`16.875` probability=`6.6915796e-10`
- id=`865` token=`ick` score=`16.75` probability=`5.9052983e-10`

#### zp top-10 (score, probability)

- id=`645` token=`ie` score=`35.5` probability=`0.99999437`
- id=`72` token=`i` score=`23` probability=`3.7266322e-06`
- id=`3891` token=`iet` score=`22.25` probability=`1.7603364e-06`
- id=`1238` token=`ible` score=`18.625` probability=`4.6911376e-08`
- id=`550` token=`ies` score=`17.125` probability=`1.0467343e-08`
- id=`1541` token=`ily` score=`17` probability=`9.2373977e-09`
- id=`865` token=`ick` score=`16.875` probability=`8.1519748e-09`
- id=`632` token=`ite` score=`16.75` probability=`7.1940925e-09`
- id=`10810` token=`nie` score=`16.5` probability=`5.6027649e-09`
- id=`275` token=`it` score=`16.5` probability=`5.6027649e-09`

#### zm top-10 (score, probability)

- id=`645` token=`ie` score=`39.5` probability=`0.99999971`
- id=`72` token=`i` score=`24.375` probability=`2.6995777e-07`
- id=`3891` token=`iet` score=`21.375` probability=`1.3440406e-08`
- id=`10810` token=`nie` score=`19.375` probability=`1.8189612e-09`
- id=`292` token=`ic` score=`19` probability=`1.2501525e-09`
- id=`550` token=`ies` score=`18.875` probability=`1.1032557e-09`
- id=`5371` token=`IE` score=`18.25` probability=`5.9053023e-10`
- id=`3591` token=`ien` score=`18` probability=`4.599054e-10`
- id=`13029` token=`iel` score=`17.125` probability=`1.917171e-10`
- id=`19155` token=`ieve` score=`17` probability=`1.6918974e-10`

#### zp_minus_z0 top-10 (score, probability)

- id=`64918` token=`achu` score=`6.140625` probability=`0.0012934972`
- id=`103750` token=`åŁł` score=`6.078125` probability=`0.0012151281`
- id=`3045` token=`uest` score=`5.9570312` probability=`0.0010765439`
- id=`101328` token=`ä½ıæĪ¿` score=`5.953125` probability=`0.0010723468`
- id=`83814` token=`ĠPistol` score=`5.9091797` probability=`0.0010262427`
- id=`78361` token=`yte` score=`5.84375` probability=`0.00096124548`
- id=`61055` token=`jmp` score=`5.78125` probability=`0.00090300656`
- id=`23605` token=`ĠPow` score=`5.7472992` probability=`0.00087286335`
- id=`107615` token=`æ¡ĥèĬ±` score=`5.703125` probability=`0.00083514454`
- id=`83934` token=`ĠPork` score=`5.65625` probability=`0.00079690049`

#### zp_minus_zm top-10 (score, probability)

- id=`78361` token=`yte` score=`8.65625` probability=`0.0091261746`
- id=`50526` token=`otle` score=`8.5078125` probability=`0.0078672543`
- id=`3045` token=`uest` score=`8.2382812` probability=`0.0060085164`
- id=`28041` token=`rito` score=`7.34375` probability=`0.0024562766`
- id=`32904` token=`Po` score=`7.265625` probability=`0.0022716845`
- id=`103750` token=`åŁł` score=`7.140625` probability=`0.0020047545`
- id=`13808` token=`ĠPo` score=`7.03125` probability=`0.0017970503`
- id=`99676` token=`æ¯Ľ` score=`7.015625` probability=`0.0017691897`
- id=`74919` token=`ingt` score=`6.9960938` probability=`0.0017349704`
- id=`135163` token=`à¹Ĥà¸Ľ` score=`6.9921875` probability=`0.0017282064`

#### CAD top-10 (score, probability)

- id=`645` token=`ie` score=`33` probability=`0.99993288`
- id=`1238` token=`ible` score=`22.625` probability=`3.1200791e-05`
- id=`72` token=`i` score=`22.125` probability=`1.8924236e-05`
- id=`3891` token=`iet` score=`21.875` probability=`1.473821e-05`
- id=`7272` token=`iger` score=`17.6875` probability=`2.237879e-07`
- id=`1541` token=`ily` score=`17.375` probability=`1.6372672e-07`
- id=`32362` token=`itu` score=`17.3125` probability=`1.5380702e-07`
- id=`349` token=`ate` score=`17.125` probability=`1.275105e-07`
- id=`865` token=`ick` score=`17` probability=`1.1252762e-07`
- id=`533` token=`ive` score=`17` probability=`1.1252762e-07`

#### MICD top-10 (score, probability)

- id=`645` token=`ie` score=`34` probability=`0.99996062` [selected:micd]
- id=`3891` token=`iet` score=`23.5` probability=`2.7535365e-05`
- id=`72` token=`i` score=`22.5` probability=`1.0129695e-05`
- id=`1238` token=`ible` score=`20.0625` probability=`8.8512285e-07`
- id=`1541` token=`ily` score=`18.0625` probability=`1.1978835e-07`
- id=`632` token=`ite` score=`17.625` probability=`7.7341173e-08`
- id=`7256` token=`ige` score=`17.5625` probability=`7.2655308e-08`
- id=`46884` token=`ipeg` score=`17.4375` probability=`6.4118085e-08`
- id=`865` token=`ick` score=`17.25` probability=`5.3155759e-08`
- id=`98189` token=`innie` score=`17.1875` probability=`4.9935214e-08`

### Decoding step 10

Selected: closed_book=`40531` `ĠWinn`; open_book=`334` `**`; cad=`334` `**`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`41.75` probability=`0.99999577`
- id=`10603` token=`-the` score=`29.375` probability=`4.2228334e-06`
- id=`576` token=`ĠThe` score=`22` probability=`2.6465624e-09`
- id=`16068` token=`_the` score=`22` probability=`2.6465624e-09`
- id=`1782` token=`the` score=`18.75` probability=`1.0261836e-10`
- id=`353` token=`Ġ*` score=`17.875` probability=`4.2777698e-11`
- id=`41801` token=`.the` score=`17.375` probability=`2.5945985e-11`
- id=`11` token=`,` score=`16.75` probability=`1.3887885e-11`
- id=`4102` token=`Âł` score=`16.5` probability=`1.0815896e-11`
- id=`13808` token=`ĠPo` score=`16.25` probability=`8.4234281e-12`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`40.25` probability=`0.81757443`
- id=`10603` token=`-the` score=`38.75` probability=`0.18242551`
- id=`65006` token=`-The` score=`23.125` probability=`2.9869936e-08`
- id=`16068` token=`_the` score=`22.875` probability=`2.326273e-08`
- id=`1782` token=`the` score=`21.625` probability=`6.6648837e-09`
- id=`481` token=`Ġ-` score=`19` probability=`4.8280255e-10`
- id=`41801` token=`.the` score=`18.875` probability=`4.2607176e-10`
- id=`13808` token=`ĠPo` score=`18.5` probability=`2.9283455e-10`
- id=`576` token=`ĠThe` score=`18.375` probability=`2.5842558e-10`
- id=`9299` token=`-P` score=`18.375` probability=`2.5842558e-10`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`43` probability=`0.99999385`
- id=`10603` token=`-the` score=`31` probability=`6.1441746e-06`
- id=`16068` token=`_the` score=`23` probability=`2.061141e-09`
- id=`576` token=`ĠThe` score=`21.75` probability=`5.9052677e-10`
- id=`1782` token=`the` score=`19.25` probability=`4.8473389e-11`
- id=`41801` token=`.the` score=`17.375` probability=`7.433635e-12`
- id=`353` token=`Ġ*` score=`16.375` probability=`2.7346815e-12`
- id=`11` token=`,` score=`16.25` probability=`2.4133479e-12`
- id=`198` token=`Ċ` score=`15.875` probability=`1.6586682e-12`
- id=`4102` token=`Âł` score=`15.75` probability=`1.4637695e-12`

#### zp_minus_z0 top-10 (score, probability)

- id=`9299` token=`-P` score=`10.3125` probability=`0.022288864`
- id=`10603` token=`-the` score=`9.375` probability=`0.0087284445`
- id=`56549` token=`-<?` score=`9.3007812` probability=`0.0081040863`
- id=`34581` token=`-U` score=`9.21875` probability=`0.0074658342`
- id=`481` token=`Ġ-` score=`9.1875` probability=`0.0072361346`
- id=`90377` token=`-One` score=`8.90625` probability=`0.005462121`
- id=`19999` token=`{-` score=`8.7011719` probability=`0.0044493546`
- id=`75350` token=`-Cal` score=`8.6015625` probability=`0.0040275154`
- id=`21389` token=`-$` score=`8.53125` probability=`0.0037540572`
- id=`79629` token=`-Dec` score=`8.46875` probability=`0.0035266104`

#### zp_minus_zm top-10 (score, probability)

- id=`9299` token=`-P` score=`10` probability=`0.018500221`
- id=`56549` token=`-<?` score=`9.6132812` probability=`0.012566869`
- id=`481` token=`Ġ-` score=`8.75` probability=`0.0053004021`
- id=`6284` token=`-old` score=`8.7177734` probability=`0.0051323114`
- id=`79629` token=`-Dec` score=`8.5` probability=`0.0041279573`
- id=`34581` token=`-U` score=`8.484375` probability=`0.0040639593`
- id=`86171` token=`-Co` score=`8.265625` probability=`0.003265483`
- id=`97518` token=`-IS` score=`8.2265625` probability=`0.0031403843`
- id=`27651` token=`-"` score=`8.1953125` probability=`0.0030437649`
- id=`90377` token=`-One` score=`8.171875` probability=`0.0029732561`

#### CAD top-10 (score, probability)

- id=`10603` token=`-the` score=`48.125` probability=`0.99991513`
- id=`279` token=`Ġthe` score=`38.75` probability=`8.4811037e-05`
- id=`65006` token=`-The` score=`31.3125` probability=`4.9932943e-08`
- id=`9299` token=`-P` score=`28.6875` probability=`3.6171303e-09`
- id=`481` token=`Ġ-` score=`28.1875` probability=`2.1939004e-09`
- id=`1782` token=`the` score=`24.5` probability=`5.4923222e-11`
- id=`16068` token=`_the` score=`23.75` probability=`2.5943893e-11`
- id=`313` token=`--` score=`22.53125` probability=`7.6690001e-12`
- id=`146871` token=`ËĹ` score=`21.375` probability=`2.413158e-12`
- id=`21477` token=`-I` score=`21.25` probability=`2.1296044e-12`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`39` probability=`0.86703566` [selected:micd]
- id=`10603` token=`-the` score=`37.125` probability=`0.13296422`
- id=`65006` token=`-The` score=`22.4375` probability=`5.5594855e-08`
- id=`16068` token=`_the` score=`21.875` probability=`3.1676993e-08`
- id=`1782` token=`the` score=`21.125` probability=`1.4963152e-08`
- id=`13808` token=`ĠPo` score=`20.25` probability=`6.2375699e-09`
- id=`3070` token=`Ġ**` score=`19.9375` probability=`4.5635036e-09`
- id=`41801` token=`.the` score=`18.875` probability=`1.5771046e-09`
- id=`576` token=`ĠThe` score=`18.625` probability=`1.2282503e-09`
- id=`481` token=`Ġ-` score=`18.5625` probability=`1.1538344e-09`

### Decoding step 11

Selected: closed_book=`645` `ie`; open_book=`1887` `Ġmain`; cad=`3946` `Ġofficial`; micd=`13808` `ĠPo`
Gold token: null
#### z0 top-10 (score, probability)

- id=`13808` token=`ĠPo` score=`36.25` probability=`0.9999977`
- id=`32904` token=`Po` score=`22.75` probability=`1.3709559e-06`
- id=`48554` token=`ĠPig` score=`21.5` probability=`3.9278545e-07`
- id=`12932` token=`ĠPO` score=`20.75` probability=`1.8553871e-07`
- id=`393` token=`ĠP` score=`20.625` probability=`1.6373734e-07`
- id=`23985` token=`ĠBear` score=`20.375` probability=`1.2751877e-07`
- id=`44673` token=`ĠPoor` score=`17.75` probability=`9.2374284e-09`
- id=`3070` token=`Ġ**` score=`17.625` probability=`8.152002e-09`
- id=`19801` token=`ĠPor` score=`17.5` probability=`7.1941165e-09`
- id=`61814` token=`_po` score=`17.375` probability=`6.3487855e-09`

#### zp top-10 (score, probability)

- id=`13808` token=`ĠPo` score=`40.75` probability=`0.99999874`
- id=`32904` token=`Po` score=`27.125` probability=`1.2098656e-06`
- id=`23985` token=`ĠBear` score=`23.125` probability=`2.2159462e-08`
- id=`393` token=`ĠP` score=`23` probability=`1.9555656e-08`
- id=`48554` token=`ĠPig` score=`20.5` probability=`1.605226e-09`
- id=`12932` token=`ĠPO` score=`20` probability=`9.7361881e-10`
- id=`89023` token=`ĠPou` score=`19.75` probability=`7.5825509e-10`
- id=`19801` token=`ĠPor` score=`19.625` probability=`6.6915777e-10`
- id=`61814` token=`_po` score=`19.625` probability=`6.6915777e-10`
- id=`81595` token=`ĠPoe` score=`19.125` probability=`4.058647e-10`

#### zm top-10 (score, probability)

- id=`13808` token=`ĠPo` score=`35.5` probability=`0.99999418`
- id=`32904` token=`Po` score=`22.5` probability=`2.2603163e-06`
- id=`23985` token=`ĠBear` score=`22.375` probability=`1.9947221e-06`
- id=`48554` token=`ĠPig` score=`22` probability=`1.3709511e-06`
- id=`393` token=`ĠP` score=`19.625` probability=`1.2751832e-07`
- id=`12932` token=`ĠPO` score=`17.875` probability=`2.2159361e-08`
- id=`44673` token=`ĠPoor` score=`17.125` probability=`1.0467341e-08`
- id=`7420` token=`ĠPower` score=`16.625` probability=`6.3487632e-09`
- id=`19801` token=`ĠPor` score=`15.6875` probability=`2.4862114e-09`
- id=`61814` token=`_po` score=`15.5625` probability=`2.1940739e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`92875` token=`ĠPsychic` score=`8.921875` probability=`0.0058841614`
- id=`28199` token=`Ġreck` score=`8.875` probability=`0.0056147061`
- id=`108328` token=`åľ¨æł¡` score=`8.875` probability=`0.0056147061`
- id=`17393` token=`.addAction` score=`8.734375` probability=`0.0048781412`
- id=`119425` token=`æĲĢ` score=`8.4375` probability=`0.0036251267`
- id=`117465` token=`åºĶæĶ¶` score=`8.3691406` probability=`0.0033855957`
- id=`90342` token=`Ġflop` score=`8.25` probability=`0.0030053356`
- id=`129224` token=`ãĥŃãĥ¼` score=`8.2216797` probability=`0.0029214174`
- id=`16472` token=`ĠPorn` score=`8.125` probability=`0.0026521993`
- id=`36838` token=`Ġadditionally` score=`7.9296875` probability=`0.0021816397`

#### zp_minus_zm top-10 (score, probability)

- id=`28199` token=`Ġreck` score=`8.5` probability=`0.0039060164`
- id=`108328` token=`åľ¨æł¡` score=`8.375` probability=`0.0034470474`
- id=`90342` token=`Ġflop` score=`8.125` probability=`0.0026845632`
- id=`138440` token=`ÑģÐ¾Ñģ` score=`7.9921875` probability=`0.0023506821`
- id=`68035` token=`ĠPony` score=`7.96875` probability=`0.0022962286`
- id=`92875` token=`ĠPsychic` score=`7.921875` probability=`0.0021910766`
- id=`99611` token=`ç»¼` score=`7.78125` probability=`0.0019036404`
- id=`65994` token=`Ġostr` score=`7.75` probability=`0.0018450715`
- id=`111227` token=`æ¸ħç®Ĺ` score=`7.6875` probability=`0.0017332843`
- id=`71810` token=`_NOP` score=`7.484375` probability=`0.0014146654`

#### CAD top-10 (score, probability)

- id=`13808` token=`ĠPo` score=`45.25` probability=`0.99999892`
- id=`32904` token=`Po` score=`31.5` probability=`1.0677029e-06`
- id=`23985` token=`ĠBear` score=`25.875` probability=`3.8507378e-09`
- id=`393` token=`ĠP` score=`25.375` probability=`2.3355905e-09`
- id=`89023` token=`ĠPou` score=`24.4375` probability=`9.1463039e-10`
- id=`81595` token=`ĠPoe` score=`22.625` probability=`1.4930931e-10`
- id=`32705` token=`\P` score=`22.1875` probability=`9.6401334e-11`
- id=`55896` token=`ĠPolar` score=`22` probability=`7.9919513e-11`
- id=`61814` token=`_po` score=`21.875` probability=`7.0528723e-11`
- id=`19801` token=`ĠPor` score=`21.75` probability=`6.2241379e-11`

#### MICD top-10 (score, probability)

- id=`13808` token=`ĠPo` score=`41.5` probability=`0.99999922` [selected:micd]
- id=`32904` token=`Po` score=`27.375` probability=`7.3382095e-07`
- id=`393` token=`ĠP` score=`24` probability=`2.5109972e-08`
- id=`12932` token=`ĠPO` score=`22.875` probability=`8.1520144e-09`
- id=`61814` token=`_po` score=`21.4375` probability=`1.9362731e-09`
- id=`19801` token=`ĠPor` score=`21.4375` probability=`1.9362731e-09`
- id=`23985` token=`ĠBear` score=`21.125` probability=`1.4166077e-09`
- id=`81595` token=`ĠPoe` score=`20.875` probability=`1.1032552e-09`
- id=`48554` token=`ĠPig` score=`20` probability=`4.5990518e-10`
- id=`89023` token=`ĠPou` score=`19.3125` probability=`2.3125485e-10`

### Decoding step 12

Selected: closed_book=`279` `Ġthe`; open_book=`6467` `Ġbooks`; cad=`353` `Ġ*`; micd=`2267` `oh`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2267` token=`oh` score=`44.75` probability=`0.99999955`
- id=`1466` token=`ah` score=`30.125` probability=`4.4508505e-07`
- id=`46761` token=`OH` score=`26` probability=`7.1941298e-09`
- id=`14019` token=`Ġoh` score=`24.25` probability=`1.2501523e-09`
- id=`11908` token=`Oh` score=`23.125` probability=`4.0586503e-10`
- id=`2636` token=`eh` score=`22.875` probability=`3.16088e-10`
- id=`453` token=`op` score=`22.25` probability=`1.6918972e-10`
- id=`8670` token=`ĠOh` score=`21.875` probability=`1.1628228e-10`
- id=`383` token=`he` score=`20.25` probability=`2.2897338e-11`
- id=`3103` token=`ohn` score=`19.125` probability=`7.4336773e-12`

#### zp top-10 (score, probability)

- id=`2267` token=`oh` score=`46` probability=`0.99999985`
- id=`1466` token=`ah` score=`30.25` probability=`1.44498e-07`
- id=`46761` token=`OH` score=`26.5` probability=`3.3982673e-09`
- id=`14019` token=`Ġoh` score=`23.625` probability=`1.9171712e-10`
- id=`11908` token=`Oh` score=`23.125` probability=`1.1628231e-10`
- id=`2636` token=`eh` score=`22.625` probability=`7.0528788e-11`
- id=`453` token=`op` score=`22.625` probability=`7.0528788e-11`
- id=`8670` token=`ĠOh` score=`20.25` probability=`6.5601992e-12`
- id=`674` token=`ob` score=`19.625` probability=`3.5114216e-12`
- id=`538` token=`og` score=`19.25` probability=`2.4133624e-12`

#### zm top-10 (score, probability)

- id=`2267` token=`oh` score=`42.75` probability=`0.99999925`
- id=`1466` token=`ah` score=`28.625` probability=`7.3382097e-07`
- id=`46761` token=`OH` score=`24.375` probability=`1.0467394e-08`
- id=`453` token=`op` score=`23.125` probability=`2.9989586e-09`
- id=`2636` token=`eh` score=`22.25` probability=`1.2501519e-09`
- id=`14019` token=`Ġoh` score=`22` probability=`9.736193e-10`
- id=`11908` token=`Oh` score=`21.125` probability=`4.0586491e-10`
- id=`3103` token=`ohn` score=`19.875` probability=`1.1628224e-10`
- id=`383` token=`he` score=`19.875` probability=`1.1628224e-10`
- id=`8670` token=`ĠOh` score=`19.5` probability=`7.9919539e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`151643` token=`<|endoftext|>` score=`4.4375` probability=`0.00053646875`
- id=`21012` token=`éĿ` score=`4.25` probability=`0.00044474821`
- id=`83859` token=`ĠsetSize` score=`4.1875` probability=`0.00041780228`
- id=`1975` token=`over` score=`4.09375` probability=`0.00038041331`
- id=`36629` token=`å®¹` score=`4.0390625` probability=`0.00036016808`
- id=`146169` token=`âĪİ` score=`4.0234375` probability=`0.00035458419`
- id=`38061` token=`Ġranch` score=`4.0097656` probability=`0.00034976935`
- id=`6259` token=`Ġstuff` score=`4.0078125` probability=`0.00034908687`
- id=`84278` token=`Ġoverrun` score=`3.96875` probability=`0.00033571357`
- id=`121235` token=`ç¨Ķ` score=`3.875` probability=`0.00030567068`

#### zp_minus_zm top-10 (score, probability)

- id=`21012` token=`éĿ` score=`4.1875` probability=`0.00052713931`
- id=`30271` token=`ĠLIB` score=`4.0625` probability=`0.00046519881`
- id=`2335` token=`Ġconf` score=`4.0625` probability=`0.00046519881`
- id=`46484` token=`Ġopaque` score=`4.03125` probability=`0.00045088615`
- id=`146169` token=`âĪİ` score=`3.9765625` probability=`0.00042689043`
- id=`102036` token=`é¬¼` score=`3.9375` probability=`0.00041053651`
- id=`80951` token=`Rgb` score=`3.8984375` probability=`0.0003948091`
- id=`5688` token=`ĠLib` score=`3.8125` probability=`0.0003622972`
- id=`119112` token=`èį§` score=`3.78125` probability=`0.00035115049`
- id=`52052` token=`":-` score=`3.703125` probability=`0.00032476111`

#### CAD top-10 (score, probability)

- id=`2267` token=`oh` score=`47.25` probability=`0.99999995`
- id=`1466` token=`ah` score=`30.375` probability=`4.6911638e-08`
- id=`46761` token=`OH` score=`27` probability=`1.605228e-09`
- id=`11908` token=`Oh` score=`23.125` probability=`3.3315444e-11`
- id=`453` token=`op` score=`23` probability=`2.9400776e-11`
- id=`14019` token=`Ġoh` score=`23` probability=`2.9400776e-11`
- id=`2636` token=`eh` score=`22.375` probability=`1.5737101e-11`
- id=`674` token=`ob` score=`21.625` probability=`7.4336803e-12`
- id=`859` token=`ov` score=`21.25` probability=`5.1090888e-12`
- id=`43744` token=`Ġuh` score=`20.125` probability=`1.6586783e-12`

#### MICD top-10 (score, probability)

- id=`2267` token=`oh` score=`48` probability=`0.99999991` [selected:micd]
- id=`1466` token=`ah` score=`31.75` probability=`8.7642474e-08`
- id=`46761` token=`OH` score=`28.125` probability=`2.3355928e-09`
- id=`14019` token=`Ġoh` score=`25.875` probability=`2.4616967e-10`
- id=`11908` token=`Oh` score=`25.125` probability=`1.1628232e-10`
- id=`2636` token=`eh` score=`23.25` probability=`1.7832471e-11`
- id=`8670` token=`ĠOh` score=`22.625` probability=`9.5450341e-12`
- id=`453` token=`op` score=`21.75` probability=`3.9789622e-12`
- id=`674` token=`ob` score=`20.25` probability=`8.8782647e-13`
- id=`22327` token=`Ġah` score=`19.75` probability=`5.3849397e-13`

### Decoding step 13

Selected: closed_book=`13808` `ĠPo`; open_book=`16445` `Ġfeaturing`; cad=`54` `W`; micd=`1447` `:ĊĊ`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1447` token=`:ĊĊ` score=`35.75` probability=`0.97088175`
- id=`25` token=`:` score=`31` probability=`0.008399773`
- id=`382` token=`.ĊĊ` score=`30.75` probability=`0.0065417498`
- id=`304` token=`Ġin` score=`30.625` probability=`0.0057730739`
- id=`11` token=`,` score=`30.5` probability=`0.0050947199`
- id=`13` token=`.` score=`29.5` probability=`0.0018742427`
- id=`5326` token=`Ġwritten` score=`28.5` probability=`0.00068949536`
- id=`553` token=`Ġby` score=`28.125` probability=`0.00047388277`
- id=`429` token=`Ġthat` score=`27.25` probability=`0.00019754373`
- id=`323` token=`Ġand` score=`25.75` probability=`4.4077963e-05`

#### zp top-10 (score, probability)

- id=`13` token=`.` score=`37.5` probability=`0.80149212`
- id=`1447` token=`:ĊĊ` score=`35.5` probability=`0.10847016`
- id=`25` token=`:` score=`35.25` probability=`0.084476648`
- id=`3118` token=`Ġbased` score=`32.25` probability=`0.0042058447`
- id=`382` token=`.ĊĊ` score=`30.5` probability=`0.00073086621`
- id=`11` token=`,` score=`30.125` probability=`0.00050231651`
- id=`438` token=`Ġas` score=`27.875` probability=`5.2943771e-05`
- id=`304` token=`Ġin` score=`27.375` probability=`3.211202e-05`
- id=`9733` token=`Ġmentioned` score=`27.125` probability=`2.5008867e-05`
- id=`553` token=`Ġby` score=`25.5` probability=`4.9245378e-06`

#### zm top-10 (score, probability)

- id=`1447` token=`:ĊĊ` score=`37.5` probability=`0.49798849`
- id=`13` token=`.` score=`37` probability=`0.30204529`
- id=`25` token=`:` score=`36.5` probability=`0.18319973`
- id=`11` token=`,` score=`33.5` probability=`0.0091209774`
- id=`382` token=`.ĊĊ` score=`32.75` probability=`0.0043084446`
- id=`5326` token=`Ġwritten` score=`32.25` probability=`0.0026132038`
- id=`553` token=`Ġby` score=`30.75` probability=`0.00058308457`
- id=`304` token=`Ġin` score=`28.75` probability=`7.8911916e-05`
- id=`429` token=`Ġthat` score=`27.5` probability=`2.2608642e-05`
- id=`323` token=`Ġand` score=`27.25` probability=`1.7607628e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`9733` token=`Ġmentioned` score=`15.375` probability=`0.46037081`
- id=`3118` token=`Ġbased` score=`14.875` probability=`0.27922901`
- id=`104210` token=`åŁºäºİ` score=`13.15625` probability=`0.050063004`
- id=`20205` token=`ĠBased` score=`12.9375` probability=`0.040226753`
- id=`28715` token=`Based` score=`12.75` probability=`0.03334915`
- id=`29939` token=`based` score=`12.546875` probability=`0.027218783`
- id=`36591` token=`mentioned` score=`12.273438` probability=`0.020706958`
- id=`66679` token=`_based` score=`12.125` probability=`0.017850514`
- id=`85148` token=`ĠMention` score=`10.921875` probability=`0.0053596961`
- id=`104496` token=`æıĲåĪ°` score=`10.265625` probability=`0.0027805737`

#### zp_minus_zm top-10 (score, probability)

- id=`9733` token=`Ġmentioned` score=`12.8125` probability=`0.34275553`
- id=`3118` token=`Ġbased` score=`11.25` probability=`0.071845461`
- id=`36591` token=`mentioned` score=`11.183594` probability=`0.067229436`
- id=`104210` token=`åŁºäºİ` score=`10.90625` probability=`0.050946061`
- id=`20205` token=`ĠBased` score=`10.375` probability=`0.029949644`
- id=`104496` token=`æıĲåĪ°` score=`10.328125` probability=`0.02857815`
- id=`29939` token=`based` score=`9.9375` probability=`0.019336944`
- id=`66679` token=`_based` score=`9.90625` probability=`0.018742008`
- id=`28715` token=`Based` score=`9.8125` probability=`0.017064793`
- id=`85148` token=`ĠMention` score=`9.6171875` probability=`0.014037116`

#### CAD top-10 (score, probability)

- id=`3118` token=`Ġbased` score=`47.125` probability=`0.82835263`
- id=`13` token=`.` score=`45.5` probability=`0.1631123`
- id=`9733` token=`Ġmentioned` score=`42.5` probability=`0.0081208834`
- id=`25` token=`:` score=`39.5` probability=`0.00040431498`
- id=`1447` token=`:ĊĊ` score=`35.25` probability=`5.7672434e-06`
- id=`438` token=`Ġas` score=`34.5` probability=`2.7242529e-06`
- id=`4092` token=`Ġaccording` score=`33.6875` probability=`1.2088799e-06`
- id=`10007` token=`Ġlisted` score=`30.5` probability=`4.9896432e-08`
- id=`382` token=`.ĊĊ` score=`30.25` probability=`3.885938e-08`
- id=`20205` token=`ĠBased` score=`30.0625` probability=`3.2215558e-08`

#### MICD top-10 (score, probability)

- id=`1447` token=`:ĊĊ` score=`33.75` probability=`0.93801298` [selected:micd]
- id=`13` token=`.` score=`30` probability=`0.022059951`
- id=`25` token=`:` score=`29.75` probability=`0.017180307`
- id=`304` token=`Ġin` score=`29.25` probability=`0.010420383`
- id=`3118` token=`Ġbased` score=`28.625` probability=`0.0055776291`
- id=`382` token=`.ĊĊ` score=`28.5` probability=`0.0049222404`
- id=`11` token=`,` score=`27.125` probability=`0.0012445373`
- id=`438` token=`Ġas` score=`26` probability=`0.0004040421`
- id=`9733` token=`Ġmentioned` score=`24.5625` probability=`9.596841e-05`
- id=`24849` token=`Ġtitled` score=`23.375` probability=`2.9268711e-05`

### Decoding step 14

Selected: closed_book=`2267` `oh`; open_book=`40531` `ĠWinn`; cad=`98189` `innie`; micd=`16` `1`
Gold token: null
#### z0 top-10 (score, probability)

- id=`16` token=`1` score=`36` probability=`0.9999997`
- id=`14374` token=`###` score=`20.875` probability=`2.6995777e-07`
- id=`44364` token=`---ĊĊ` score=`17.875` probability=`1.3440406e-08`
- id=`17` token=`2` score=`17.25` probability=`7.1941308e-09`
- id=`785` token=`The` score=`16.875` probability=`4.944449e-09`
- id=`220` token=`Ġ` score=`15.5625` probability=`1.3307804e-09`
- id=`9485` token=`These` score=`15.4375` probability=`1.1744096e-09`
- id=`11209` token=`However` score=`15.25` probability=`9.7361973e-10`
- id=`12` token=`-` score=`15.0625` probability=`8.0715911e-10`
- id=`19` token=`4` score=`14.375` probability=`4.0586509e-10`

#### zp top-10 (score, probability)

- id=`16` token=`1` score=`34.5` probability=`0.99999998`
- id=`17` token=`2` score=`15.9375` probability=`8.6777807e-09`
- id=`12` token=`-` score=`15.6875` probability=`6.7582624e-09`
- id=`785` token=`The` score=`13.875` probability=`1.103256e-09`
- id=`19` token=`4` score=`12.6875` probability=`3.3647407e-10`
- id=`9485` token=`These` score=`12.5` probability=`2.789468e-10`
- id=`18` token=`3` score=`12.375` probability=`2.4616969e-10`
- id=`15` token=`0` score=`12.375` probability=`2.4616969e-10`
- id=`10022` token=`"The` score=`12` probability=`1.6918979e-10`
- id=`9` token=`*` score=`11.9375` probability=`1.589391e-10`

#### zm top-10 (score, probability)

- id=`16` token=`1` score=`34.25` probability=`0.99999993`
- id=`785` token=`The` score=`16.375` probability=`1.7257827e-08`
- id=`17` token=`2` score=`16.25` probability=`1.5229979e-08`
- id=`12` token=`-` score=`15.25` probability=`5.602796e-09`
- id=`14374` token=`###` score=`14.8125` probability=`3.617437e-09`
- id=`15` token=`0` score=`14.75` probability=`3.3982676e-09`
- id=`9485` token=`These` score=`14.375` probability=`2.3355929e-09`
- id=`11209` token=`However` score=`14.3125` probability=`2.1940865e-09`
- id=`1986` token=`This` score=`14` probability=`1.6052279e-09`
- id=`44364` token=`---ĊĊ` score=`13.9375` probability=`1.5079721e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`21604` token=`<P` score=`5.59375` probability=`0.0016810521`
- id=`89393` token=`ãĢĤ<` score=`4.78125` probability=`0.00074596235`
- id=`55672` token=`..<` score=`4.6738281` probability=`0.00066998361`
- id=`15161` token=`<List` score=`4.4960938` probability=`0.00056088668`
- id=`83731` token=`<data` score=`4.1699219` probability=`0.00040478133`
- id=`95662` token=`<Service` score=`4.0625` probability=`0.00036355301`
- id=`16805` token=`<tag` score=`3.90625` probability=`0.00031096337`
- id=`49996` token=`<Person` score=`3.8984375` probability=`0.00030854344`
- id=`29061` token=`<D` score=`3.8125` probability=`0.00028313537`
- id=`101363` token=`æĭ³` score=`3.75` probability=`0.00026598107`

#### zp_minus_zm top-10 (score, probability)

- id=`86932` token=`!<` score=`2.3759766` probability=`0.00017817974`
- id=`15161` token=`<List` score=`1.734375` probability=`9.3802475e-05`
- id=`112049` token=`æľīæľŁ` score=`1.671875` probability=`8.811927e-05`
- id=`111540` token=`æķ°æį®åĪĨæŀĲ` score=`1.640625` probability=`8.5408125e-05`
- id=`42561` token=`Ġovert` score=`1.6289062` probability=`8.441309e-05`
- id=`10120` token=`<pre` score=`1.546875` probability=`7.7764983e-05`
- id=`7492` token=`Ĥ¬` score=`1.53125` probability=`7.6559349e-05`
- id=`60420` token=`Ġ"|"` score=`1.5117188` probability=`7.5078557e-05`
- id=`69321` token=`,<` score=`1.4609375` probability=`7.136116e-05`
- id=`113042` token=`è¯įè¯Ń` score=`1.4453125` probability=`7.0254807e-05`

#### CAD top-10 (score, probability)

- id=`16` token=`1` score=`33` probability=`0.99999991`
- id=`12` token=`-` score=`16.3125` probability=`5.6586234e-08`
- id=`21604` token=`<P` score=`15.34375` probability=`2.1477712e-08`
- id=`17` token=`2` score=`14.625` probability=`1.0467401e-08`
- id=`9480` token=`<br` score=`11.5` probability=`4.5990549e-10`
- id=`15` token=`0` score=`11.4375` probability=`4.3204123e-10`
- id=`10022` token=`"The` score=`11.25` probability=`3.5817476e-10`
- id=`19646` token=`<ul` score=`11.125` probability=`3.1608812e-10`
- id=`19` token=`4` score=`11` probability=`2.7894678e-10`
- id=`27` token=`<` score=`10.96875` probability=`2.7036449e-10`

#### MICD top-10 (score, probability)

- id=`16` token=`1` score=`36.25` probability=`0.99999999` [selected:micd]
- id=`14374` token=`###` score=`17.5` probability=`7.1941329e-09`
- id=`17` token=`2` score=`16.9375` probability=`4.0990934e-09`
- id=`12` token=`-` score=`15.5` probability=`9.7362002e-10`
- id=`785` token=`The` score=`14.375` probability=`3.1608814e-10`
- id=`44364` token=`---ĊĊ` score=`14.0625` probability=`2.3125502e-10`
- id=`9485` token=`These` score=`13.5625` probability=`1.4026326e-10`
- id=`19` token=`4` score=`13.5` probability=`1.3176514e-10`
- id=`18` token=`3` score=`13.0625` probability=`8.5073969e-11`
- id=`220` token=`Ġ` score=`12.75` probability=`6.2241445e-11`

## Sample 2: Random sample

- `index`: 195
- `example_id`: `3477191010172976862`
- `negative_example_id`: `-5501481664893105662`
- `question`: what is small business tax rate in canada
- `gold answer aliases`: ["10.5%"]
- `canonical gold answer`: 10.5%
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<P> In Canada , the small business tax rate is the tax rate paid by a small business . As of 2016 , the small business tax rate is 10.5 % . </P>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `In Canada, small businesses are generally taxed at the **federal corporate tax`; contains_answer=`False`; exact_match=`False`
- **open_book**: `The small business tax rate in Canada, as of 2016`; contains_answer=`False`; exact_match=`False`
- **cad**: `The small business tax rate in Canada, as of 2016`; contains_answer=`False`; exact_match=`False`
- **micd**: `As of 2016, the small business tax rate in Canada`; contains_answer=`False`; exact_match=`False`

Canonical gold token alignment: `10.5%` -> `[16, 15, 13, 20, 4]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`641` `In`; open_book=`785` `The`; cad=`785` `The`; micd=`2121` `As`
Gold token: `16` `1`
#### z0 top-10 (score, probability)

- id=`641` token=`In` score=`39.25` probability=`0.94925832` [selected:closed_book]
- id=`785` token=`The` score=`36.25` probability=`0.047260789`
- id=`2121` token=`As` score=`33.5` probability=`0.0030212812`
- id=`35931` token=`Canada` score=`31.5` probability=`0.00040888594`
- id=`25307` token=`Small` score=`29.375` probability=`4.8834462e-05`
- id=`3862` token=`There` score=`25.75` probability=`1.3013943e-06`
- id=`33714` token=`Currently` score=`24.25` probability=`2.9038032e-07`
- id=`9004` token=`small` score=`22.75` probability=`6.4792608e-08`
- id=`6864` token=`ĠCanada` score=`22.5` probability=`5.0460534e-08`
- id=`258` token=`in` score=`22.375` probability=`4.4531265e-08`
- Gold token `16`: score=`12.25`, probability=`1.7841584e-12` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`785` token=`The` score=`35` probability=`0.95256154` [selected:open_book]
- id=`2121` token=`As` score=`32` probability=`0.047425247`
- id=`28715` token=`Based` score=`23.5` probability=`9.6495376e-06`
- id=`641` token=`In` score=`22` probability=`2.1531029e-06`
- id=`300` token=`as` score=`20.625` probability=`5.4438966e-07`
- id=`11190` token=`According` score=`20.5` probability=`4.8042219e-07`
- id=`1782` token=`the` score=`19.125` probability=`1.2146975e-07`
- id=`576` token=`ĠThe` score=`18.125` probability=`4.4686224e-08`
- id=`11568` token=`.The` score=`18.125` probability=`4.4686224e-08`
- id=`25307` token=`Small` score=`17.375` probability=`2.1108278e-08`
- Gold token `16`: score=`14.75`, probability=`1.5290785e-09` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`43.25` probability=`0.9999994`
- id=`1986` token=`This` score=`28.75` probability=`5.0434736e-07`
- id=`4064` token=`None` score=`26.5` probability=`5.3157821e-08`
- id=`28715` token=`Based` score=`25.5` probability=`1.9555669e-08`
- id=`3862` token=`There` score=`24.75` probability=`9.2374442e-09`
- id=`40` token=`I` score=`24.5` probability=`7.1941287e-09`
- id=`51682` token=`Wave` score=`21.5` probability=`3.5817458e-10`
- id=`2132` token=`It` score=`21.125` probability=`2.4616955e-10`
- id=`576` token=`ĠThe` score=`20.875` probability=`1.9171704e-10`
- id=`2623` token=`Not` score=`20.875` probability=`1.9171704e-10`
- Gold token `16`: score=`11.125`, probability=`1.117608e-14` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`3118` token=`Ġbased` score=`15.546875` probability=`0.064045573`
- id=`66679` token=`_based` score=`15.4375` probability=`0.05741008`
- id=`80159` token=`artisanlib` score=`14.875` probability=`0.032711278`
- id=`138150` token=`Ð¸Ð½Ð´Ð¸Ð²` score=`14` probability=`0.013636089`
- id=`138151` token=`Ð¸Ð½Ð´Ð¸Ð²Ð¸Ð´` score=`14` probability=`0.013636089`
- id=`133866` token=`ĠÐĲÐ»ÐµÐºÑģÐ°Ð½` score=`13.71875` probability=`0.01029306`
- id=`104210` token=`åŁºäºİ` score=`13.609375` probability=`0.0092266395`
- id=`141356` token=`ÐµÑģÑĤÐµÑģÑĤÐ²ÐµÐ½Ð½` score=`13.5625` probability=`0.008804121`
- id=`137477` token=`ÑģÐ»ÑĥÑĪÐ°` score=`13.507812` probability=`0.0083355742`
- id=`127569` token=`Ø§ÙĨØªØ®` score=`13.40625` probability=`0.0075305637`
- Gold token `16`: score=`2.5`, probability=`1.3813486e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`438` token=`Ġas` score=`18.101562` probability=`0.63020493`
- id=`300` token=`as` score=`16.5625` probability=`0.13523075`
- id=`1634` token=`ĠAs` score=`16.414062` probability=`0.11657619`
- id=`60451` token=`ĉas` score=`15.21875` probability=`0.035277048`
- id=`32434` token=`-as` score=`14.416016` probability=`0.015807716`
- id=`11898` token=`_as` score=`13.484375` probability=`0.0062267688`
- id=`5357` token=`.as` score=`13.304688` probability=`0.0052026601`
- id=`38955` token=`aso` score=`12.65625` probability=`0.0027202738`
- id=`2121` token=`As` score=`12` probability=`0.0014112595`
- id=`75422` token=`asString` score=`11.6875` probability=`0.0010324995`
- Gold token `16`: score=`3.625`, probability=`3.253798e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`785` token=`The` score=`33.75` probability=`0.53474188` [selected:cad]
- id=`28715` token=`Based` score=`33.5625` probability=`0.44331659`
- id=`2121` token=`As` score=`30.5` probability=`0.020734193`
- id=`3118` token=`Ġbased` score=`27.234375` probability=`0.00079148778`
- id=`29939` token=`based` score=`25.75` probability=`0.00017938592`
- id=`66679` token=`_based` score=`24.8125` probability=`7.0248534e-05`
- id=`104210` token=`åŁºäºİ` score=`24.421875` probability=`4.7532536e-05`
- id=`20205` token=`ĠBased` score=`24.399414` probability=`4.6476811e-05`
- id=`11190` token=`According` score=`23.875` probability=`2.7509721e-05`
- id=`1475` token=`ased` score=`23.359375` probability=`1.6426805e-05`
- Gold token `16`: score=`17.25`, probability=`3.649936e-08` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`2121` token=`As` score=`45.5` probability=`0.98891988` [selected:micd]
- id=`641` token=`In` score=`41` probability=`0.010985908`
- id=`300` token=`as` score=`36.1875` probability=`8.9288133e-05`
- id=`1634` token=`ĠAs` score=`32.664062` probability=`2.633809e-06`
- id=`438` token=`Ġas` score=`32.476562` probability=`2.1835044e-06`
- id=`35931` token=`Canada` score=`28.5` probability=`4.0940667e-08`
- id=`785` token=`The` score=`28` probability=`2.483177e-08`
- id=`33714` token=`Currently` score=`27.0625` probability=`9.7242608e-09`
- id=`32434` token=`-as` score=`27.041016` probability=`9.5175694e-09`
- id=`25307` token=`Small` score=`27` probability=`9.1350976e-09`
- Gold token `16`: score=`15.875`, probability=`1.3464402e-13` (**not in top-k**)

### Decoding step 1

Selected: closed_book=`6864` `ĠCanada`; open_book=`2613` `Ġsmall`; cad=`2613` `Ġsmall`; micd=`315` `Ġof`
Gold token: `15` `0`
#### z0 top-10 (score, probability)

- id=`315` token=`Ġof` score=`40.25` probability=`0.99999685`
- id=`458` token=`Ġan` score=`27.5` probability=`2.9023113e-06`
- id=`264` token=`Ġa` score=`24.5` probability=`1.4449757e-07`
- id=`279` token=`Ġthe` score=`24` probability=`8.7642206e-08`
- id=`9675` token=`Ġbusinesses` score=`20.625` probability=`2.9989514e-09`
- id=`27333` token=`ylum` score=`20.5` probability=`2.6465653e-09`
- id=`3742` token=`Ġtax` score=`20.5` probability=`2.6465653e-09`
- id=`1052` token=`Ġthere` score=`20.125` probability=`1.818956e-09`
- id=`2613` token=`Ġsmall` score=`19.875` probability=`1.4166043e-09`
- id=`2562` token=`Ġbusiness` score=`19.5` probability=`9.7361696e-10`
- Gold token `15`: score=`6.40625`, probability=`2.0037556e-15` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`315` token=`Ġof` score=`47.25` probability=`0.99999999`
- id=`10982` token=`Ġstated` score=`27.875` probability=`3.8507419e-09`
- id=`817` token=`Ġper` score=`26.375` probability=`8.5921666e-10`
- id=`9733` token=`Ġmentioned` score=`25.25` probability=`2.7894681e-10`
- id=`279` token=`Ġthe` score=`22.875` probability=`2.5946095e-11`
- id=`59735` token=`Ġcá»§a` score=`22.875` probability=`2.5946095e-11`
- id=`264` token=`Ġa` score=`22.75` probability=`2.2897348e-11`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`21.625` probability=`7.4336806e-12`
- id=`4940` token=`ĠOf` score=`21.5` probability=`6.5602001e-12`
- id=`1055` token=`of` score=`21.375` probability=`5.7893563e-12`
- Gold token `15`: score=`9.3125`, probability=`3.3415894e-17` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`33` probability=`0.88363411`
- id=`817` token=`Ġper` score=`30.375` probability=`0.064010241`
- id=`419` token=`Ġthis` score=`29.5` probability=`0.026683438`
- id=`315` token=`Ġof` score=`28.75` probability=`0.012604364`
- id=`458` token=`Ġan` score=`28.125` probability=`0.0067466297`
- id=`10982` token=`Ġstated` score=`27.5` probability=`0.0036112107`
- id=`9733` token=`Ġmentioned` score=`26.125` probability=`0.00091305704`
- id=`14078` token=`Ġdiscussed` score=`25.25` probability=`0.0003806188`
- id=`697` token=`Ġyour` score=`25.125` probability=`0.00033589491`
- id=`264` token=`Ġa` score=`24.875` probability=`0.00026159522`
- Gold token `15`: score=`4.75`, probability=`4.7583169e-13` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`10982` token=`Ġstated` score=`17.8125` probability=`0.9564046`
- id=`9733` token=`Ġmentioned` score=`14.1875` probability=`0.025487319`
- id=`817` token=`Ġper` score=`12.9375` probability=`0.0073022392`
- id=`5189` token=`Ġspecified` score=`12.46875` probability=`0.0045696245`
- id=`134321` token=`ĠÑĥÐºÐ°Ð·Ð°Ð½` score=`10.773438` probability=`0.0008387174`
- id=`16317` token=`Ġindicated` score=`10.5625` probability=`0.00067921405`
- id=`7481` token=`Ġdescribed` score=`10.125` probability=`0.00043853355`
- id=`3118` token=`Ġbased` score=`9.875` probability=`0.00034153027`
- id=`7228` token=`Ġannounced` score=`9.4375` probability=`0.00022050852`
- id=`2661` token=`Ġgiven` score=`9.25` probability=`0.00018280798`
- Gold token `15`: score=`2.90625`, probability=`3.2132131e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`315` token=`Ġof` score=`18.5` probability=`0.91538859`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`14.25` probability=`0.013057317`
- id=`33955` token=`Ġ(%)` score=`13.78125` probability=`0.0081710601`
- id=`4940` token=`ĠOf` score=`13` probability=`0.0037409839`
- id=`79036` token=`Ġ%>` score=`12.75` probability=`0.0029134812`
- id=`43223` token=`ĉof` score=`12.6875` probability=`0.0027369623`
- id=`11756` token=`Ġfo` score=`12.578125` probability=`0.0024533972`
- id=`113396` token=`çĪ¶åŃĲ` score=`12.5` probability=`0.0022690214`
- id=`55348` token=`ĠPercent` score=`12.40625` probability=`0.0020659675`
- id=`74633` token=`Ġoi` score=`12.1875` probability=`0.0016600516`
- Gold token `15`: score=`4.5625`, probability=`8.1026327e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`315` token=`Ġof` score=`54.25` probability=`0.9998082`
- id=`10982` token=`Ġstated` score=`45.6875` probability=`0.00019110418`
- id=`9733` token=`Ġmentioned` score=`39.4375` probability=`3.6891786e-07`
- id=`817` token=`Ġper` score=`39.3125` probability=`3.2556887e-07`
- id=`5189` token=`Ġspecified` score=`32.46875` probability=`3.4708833e-10`
- id=`16317` token=`Ġindicated` score=`30.5625` probability=`5.1590074e-11`
- id=`7481` token=`Ġdescribed` score=`29.25` probability=`1.388528e-11`
- id=`3118` token=`Ġbased` score=`27.625` probability=`2.7341738e-12`
- id=`10342` token=`Ġnoted` score=`27.3125` probability=`2.0003643e-12`
- id=`59735` token=`Ġcá»§a` score=`26.25` probability=`6.9130739e-13`
- Gold token `15`: score=`12.21875`, probability=`5.5715592e-19` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`315` token=`Ġof` score=`58.75` probability=`1` [selected:micd]
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`33.375` probability=`9.5450349e-12`
- id=`59735` token=`Ġcá»§a` score=`31.0625` probability=`9.4508644e-13`
- id=`4940` token=`ĠOf` score=`30.125` probability=`3.7010117e-13`
- id=`1055` token=`of` score=`27.6875` probability=`3.233908e-14`
- id=`43223` token=`ĉof` score=`27.25` probability=`2.0879679e-14`
- id=`11756` token=`Ġfo` score=`26.828125` probability=`1.3693228e-14`
- id=`3575` token=`_of` score=`26.125` probability=`6.7786393e-15`
- id=`10229` token=`.of` score=`26.125` probability=`6.7786393e-15`
- id=`1007` token=`Ġoff` score=`24.9375` probability=`2.0673682e-15`
- Gold token `15`: score=`10.96875`, probability=`1.7736454e-21` (**not in top-k**)

### Decoding step 2

Selected: closed_book=`11` `,`; open_book=`2562` `Ġbusiness`; cad=`2562` `Ġbusiness`; micd=`220` `Ġ`
Gold token: `13` `.`
#### z0 top-10 (score, probability)

- id=`220` token=`Ġ` score=`40` probability=`0.98535148`
- id=`279` token=`Ġthe` score=`35.75` probability=`0.014055284`
- id=`3070` token=`Ġ**` score=`32.5` probability=`0.0005449825`
- id=`1431` token=`Ġnow` score=`29.75` probability=`3.4839566e-05`
- id=`3742` token=`Ġtax` score=`27.875` probability=`5.3428205e-06`
- id=`6058` token=`ĠJanuary` score=`27.75` probability=`4.7150225e-06`
- id=`3213` token=`Ġrecent` score=`26.375` probability=`1.1921444e-06`
- id=`5768` token=`ĠJuly` score=`25.875` probability=`7.2307212e-07`
- id=`5813` token=`ĠApril` score=`25.375` probability=`4.3856541e-07`
- id=`6652` token=`ĠDecember` score=`24.75` probability=`2.3474715e-07`
- Gold token `13`: score=`11.1875`, probability=`3.0233012e-13` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`220` token=`Ġ` score=`40.75` probability=`0.99999997`
- id=`279` token=`Ġthe` score=`23.5` probability=`3.2241866e-08`
- id=`6058` token=`ĠJanuary` score=`18` probability=`1.3176514e-10`
- id=`5813` token=`ĠApril` score=`17.5` probability=`7.9919596e-11`
- id=`3070` token=`Ġ**` score=`17.125` probability=`5.4927882e-11`
- id=`6652` token=`ĠDecember` score=`16.875` probability=`4.2777877e-11`
- id=`400` token=`Ġ$` score=`16.75` probability=`3.7751344e-11`
- id=`3217` token=`ĠMay` score=`16.25` probability=`2.2897348e-11`
- id=`5534` token=`ĠJune` score=`16.125` probability=`2.0206838e-11`
- id=`5470` token=`ĠMarch` score=`15.6875` probability=`1.3046515e-11`
- Gold token `13`: score=`10.0625`, probability=`4.7053082e-14` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`847` token=`Ġmy` score=`35.25` probability=`0.44685115`
- id=`279` token=`Ġthe` score=`35.25` probability=`0.44685115`
- id=`220` token=`Ġ` score=`33.5` probability=`0.077651086`
- id=`1431` token=`Ġnow` score=`32.5` probability=`0.028566238`
- id=`3213` token=`Ġrecent` score=`26.25` probability=`5.5145812e-05`
- id=`6058` token=`ĠJanuary` score=`23.875` probability=`5.1293596e-06`
- id=`419` token=`Ġthis` score=`23.625` probability=`3.9947493e-06`
- id=`6527` token=`ĠOctober` score=`23.375` probability=`3.1111138e-06`
- id=`6652` token=`ĠDecember` score=`23` probability=`2.1382352e-06`
- id=`5768` token=`ĠJuly` score=`23` probability=`2.1382352e-06`
- Gold token `13`: score=`9.25`, probability=`2.2830023e-12` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`102526` token=`çģĮ` score=`12.8125` probability=`0.027380968`
- id=`99169` token=`æĤ` score=`12.703125` probability=`0.024544141`
- id=`72481` token=`Ġsquirt` score=`12.375` probability=`0.017678482`
- id=`119838` token=`æĿµ` score=`12.34375` probability=`0.017134572`
- id=`108101` token=`çļĦèº«å½±` score=`11.96875` probability=`0.011776408`
- id=`119458` token=`èľĪ` score=`11.96875` probability=`0.011776408`
- id=`63482` token=`formats` score=`11.828125` probability=`0.01023152`
- id=`36797` token=`Collider` score=`11.6875` probability=`0.0088892989`
- id=`107428` token=`åħ»æĪĲ` score=`11.453125` probability=`0.0070320143`
- id=`75545` token=`spam` score=`11.34375` probability=`0.0063034568`
- Gold token `13`: score=`-1.125`, probability=`2.4236475e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`83166` token=`Ġstringify` score=`8.1875` probability=`0.0084164652`
- id=`108101` token=`çļĦèº«å½±` score=`8.09375` probability=`0.0076632788`
- id=`99993` token=`è¿¹` score=`8.0625` probability=`0.0074275045`
- id=`48466` token=`ionario` score=`7.96875` probability=`0.0067628198`
- id=`106348` token=`çļĦæĪĲç»©` score=`7.890625` probability=`0.0062545859`
- id=`109318` token=`çļĦåĬ¨ä½ľ` score=`7.78125` probability=`0.0056065745`
- id=`109388` token=`çļĦåľ°åĽ¾` score=`7.71875` probability=`0.0052668894`
- id=`77858` token=`Assembler` score=`7.71875` probability=`0.0052668894`
- id=`45089` token=`Ġnostalg` score=`7.71875` probability=`0.0052668894`
- id=`112461` token=`ä¸ºä¸»ä½ĵ` score=`7.6875` probability=`0.0051048442`
- Gold token `13`: score=`0.8125`, probability=`5.2748235e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`220` token=`Ġ` score=`41.5` probability=`1`
- id=`400` token=`Ġ$` score=`14` probability=`1.1399919e-12`
- id=`12421` token=`Ġsad` score=`13.9375` probability=`1.0709232e-12`
- id=`57934` token=`getCode` score=`13.84375` probability=`9.750867e-13`
- id=`429` token=`Ġthat` score=`13.3125` probability=`5.732239e-13`
- id=`89538` token=`.Css` score=`13.21875` probability=`5.219263e-13`
- id=`120408` token=`éĵį` score=`13.015625` probability=`4.2598383e-13`
- id=`93920` token=`Ġæŀ` score=`12.890625` probability=`3.7592941e-13`
- id=`119031` token=`çļĭ` score=`12.5` probability=`2.5436656e-13`
- id=`110761` token=`æ±¡æŁĵéĺ²æ²»` score=`11.84375` probability=`1.3196364e-13`
- Gold token `13`: score=`8.9375`, probability=`7.215824e-15` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`220` token=`Ġ` score=`47.25` probability=`0.99999955` [selected:micd]
- id=`3070` token=`Ġ**` score=`32.625` probability=`4.4508505e-07`
- id=`279` token=`Ġthe` score=`24` probability=`7.9919563e-11`
- id=`353` token=`Ġ*` score=`21.9375` probability=`1.0160632e-11`
- id=`6058` token=`ĠJanuary` score=`21.875` probability=`9.5450307e-12`
- id=`5813` token=`ĠApril` score=`20.625` probability=`2.7346971e-12`
- id=`4124` token=`Ġearly` score=`19.125` probability=`6.101934e-13`
- id=`6652` token=`ĠDecember` score=`18.625` probability=`3.70101e-13`
- id=`5768` token=`ĠJuly` score=`18.1875` probability=`2.3895517e-13`
- id=`5534` token=`ĠJune` score=`18.125` probability=`2.2447761e-13`
- Gold token `13`: score=`12`, probability=`4.9104277e-16` (**not in top-k**)

### Decoding step 3

Selected: closed_book=`2613` `Ġsmall`; open_book=`3742` `Ġtax`; cad=`3742` `Ġtax`; micd=`17` `2`
Gold token: `20` `5`
#### z0 top-10 (score, probability)

- id=`17` token=`2` score=`49.5` probability=`1`
- id=`16` token=`1` score=`28.625` probability=`8.5921666e-10`
- id=`18` token=`3` score=`22.25` probability=`1.4637785e-12`
- id=`15` token=`0` score=`20.625` probability=`2.8823508e-13`
- id=`19` token=`4` score=`20` probability=`1.5428112e-13`
- id=`24` token=`9` score=`19` probability=`5.6756852e-14`
- id=`20` token=`5` score=`18.25` probability=`2.6810039e-14` [gold]
- id=`22` token=`7` score=`18.125` probability=`2.3659776e-14`
- id=`24918` token=`ï¼Ĵ` score=`17.75` probability=`1.626111e-14`
- id=`21` token=`6` score=`17.5` probability=`1.2664166e-14`
- Gold token `20`: score=`18.25`, probability=`2.6810039e-14`

#### zp top-10 (score, probability)

- id=`17` token=`2` score=`53.25` probability=`1`
- id=`16` token=`1` score=`24.75` probability=`4.1937957e-13`
- id=`18` token=`3` score=`23.375` probability=`1.0603576e-13`
- id=`15` token=`0` score=`21.125` probability=`1.1176087e-14`
- id=`19` token=`4` score=`18.125` probability=`5.564246e-16`
- id=`24918` token=`ï¼Ĵ` score=`17.875` probability=`4.3334392e-16`
- id=`31807` token=`âĤĤ` score=`17.625` probability=`3.3748858e-16`
- id=`220` token=`Ġ` score=`16.375` probability=`9.6692097e-17`
- id=`20` token=`5` score=`15.1875` probability=`2.9489424e-17` [gold]
- id=`29456` token=`Â²` score=`15.125` probability=`2.770275e-17`
- Gold token `20`: score=`15.1875`, probability=`2.9489424e-17`

#### zm top-10 (score, probability)

- id=`17` token=`2` score=`46.25` probability=`0.99999993`
- id=`16` token=`1` score=`29.75` probability=`6.8256029e-08`
- id=`18` token=`3` score=`24.875` probability=`5.2114121e-10`
- id=`15` token=`0` score=`23.125` probability=`9.0560764e-11`
- id=`24` token=`9` score=`23.125` probability=`9.0560764e-11`
- id=`19` token=`4` score=`22.875` probability=`7.0528794e-11`
- id=`20` token=`5` score=`22.125` probability=`3.3315443e-11` [gold]
- id=`22` token=`7` score=`21.75` probability=`2.2897347e-11`
- id=`23` token=`8` score=`21` probability=`1.0815941e-11`
- id=`21` token=`6` score=`20.125` probability=`4.5087549e-12`
- Gold token `20`: score=`22.125`, probability=`3.3315443e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`111830` token=`èľĺèĽĽ` score=`11.148438` probability=`0.02403844`
- id=`72748` token=`ĠColonial` score=`10.679688` probability=`0.015042871`
- id=`71491` token=`Ġsulfur` score=`10.59375` probability=`0.013804115`
- id=`137939` token=`ĠdÃº` score=`10.375` probability=`0.011091918`
- id=`73828` token=`ĠCunningham` score=`10.046875` probability=`0.0079892086`
- id=`10276` token=`Ġdump` score=`10.03125` probability=`0.0078653474`
- id=`99065` token=`ĠLinden` score=`9.984375` probability=`0.007505167`
- id=`100773` token=`èĥ¶` score=`9.890625` probability=`0.0068335323`
- id=`39523` token=`ĠManning` score=`9.8828125` probability=`0.0067803533`
- id=`66736` token=`ĠSandwich` score=`9.796875` probability=`0.006222002`
- Gold token `20`: score=`-3.0625`, probability=`1.6187305e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`10935` token=`Ġresolution` score=`12.519531` probability=`0.039061347`
- id=`4379` token=`Ġrate` score=`12.15625` probability=`0.027162902`
- id=`115801` token=`åĪĨè¾¨çİĩ` score=`11.84375` probability=`0.019872804`
- id=`108105` token=`å¤įèĭı` score=`11.75` probability=`0.018094394`
- id=`112595` token=`çª¦` score=`11.585938` probability=`0.015356513`
- id=`100550` token=`æĻ¶` score=`11.546875` probability=`0.014768214`
- id=`107098` token=`åĪĨæīĭ` score=`11.203125` probability=`0.010472232`
- id=`100773` token=`èĥ¶` score=`11.203125` probability=`0.010472232`
- id=`33993` token=`Ġrestoration` score=`11.140625` probability=`0.0098377513`
- id=`55652` token=`Ġredemption` score=`11.054688` probability=`0.009027628`
- Gold token `20`: score=`-6.9375`, probability=`1.3856894e-10` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`17` token=`2` score=`57` probability=`1`
- id=`18` token=`3` score=`24.5` probability=`7.6812047e-15`
- id=`15` token=`0` score=`21.625` probability=`4.3334392e-16`
- id=`16` token=`1` score=`20.875` probability=`2.0469717e-16`
- id=`31807` token=`âĤĤ` score=`18.5` probability=`1.9039803e-17`
- id=`24918` token=`ï¼Ĵ` score=`18` probability=`1.1548224e-17`
- id=`73828` token=`ĠCunningham` score=`17.609375` probability=`7.8139193e-18`
- id=`29456` token=`Â²` score=`17.3125` probability=`5.8068118e-18`
- id=`43856` token=`ĠTwenty` score=`16.921875` probability=`3.9290854e-18`
- id=`148560` token=`ËĦ` score=`16.90625` probability=`3.8681706e-18`
- Gold token `20`: score=`12.125`, probability=`3.2436585e-20` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`17` token=`2` score=`56.5` probability=`1` [selected:micd]
- id=`220` token=`Ġ` score=`25` probability=`2.0879679e-14`
- id=`16` token=`1` score=`23.625` probability=`5.2792096e-15`
- id=`18` token=`3` score=`20.75` probability=`2.9783263e-16`
- id=`3070` token=`Ġ**` score=`19.664062` probability=`1.0054387e-16`
- id=`24918` token=`ï¼Ĵ` score=`19.25` probability=`6.6455442e-17`
- id=`15` token=`0` score=`18.625` probability=`3.5571035e-17`
- id=`31807` token=`âĤĤ` score=`18.5` probability=`3.1391328e-17`
- id=`29456` token=`Â²` score=`17.6875` probability=`1.3929817e-17`
- id=`378` token=`âĢ` score=`16.5625` probability=`4.5223496e-18`
- Gold token `20`: score=`11.3125`, probability=`2.3731113e-20` (**not in top-k**)

### Decoding step 4

Selected: closed_book=`9675` `Ġbusinesses`; open_book=`4379` `Ġrate`; cad=`4379` `Ġrate`; micd=`15` `0`
Gold token: `4` `%`
#### z0 top-10 (score, probability)

- id=`15` token=`0` score=`38.25` probability=`1`
- id=`220` token=`Ġ` score=`17.25` probability=`7.5825604e-10`
- id=`16` token=`1` score=`17` probability=`5.905304e-10`
- id=`13` token=`.` score=`15.9375` probability=`2.0408184e-10`
- id=`20` token=`5` score=`15.75` probability=`1.6918979e-10`
- id=`19` token=`4` score=`15.5` probability=`1.3176514e-10`
- id=`17` token=`2` score=`15.0625` probability=`8.507397e-11`
- id=`18` token=`3` score=`15` probability=`7.9919599e-11`
- id=`2624` token=`oo` score=`15` probability=`7.9919599e-11`
- id=`23` token=`8` score=`14.8125` probability=`6.6255674e-11`
- Gold token `4`: score=`6.625`, probability=`1.8426252e-14` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`15` token=`0` score=`43` probability=`1`
- id=`16` token=`1` score=`16.25` probability=`2.4133628e-12`
- id=`17` token=`2` score=`15.0625` probability=`7.3603406e-13`
- id=`18` token=`3` score=`13.0625` probability=`9.9611378e-14`
- id=`220` token=`Ġ` score=`12.875` probability=`8.2580733e-14`
- id=`13` token=`.` score=`12.875` probability=`8.2580733e-14`
- id=`20` token=`5` score=`12.875` probability=`8.2580733e-14`
- id=`26022` token=`ï¼Ĳ` score=`12.75` probability=`7.2877241e-14`
- id=`19` token=`4` score=`12.75` probability=`7.2877241e-14`
- id=`103720` token=`åıŃ` score=`12.5625` probability=`6.0417355e-14`
- Gold token `4`: score=`7.375`, probability=`3.3748858e-16` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`15` token=`0` score=`48.25` probability=`1`
- id=`16` token=`1` score=`22` probability=`3.9789625e-12`
- id=`13` token=`.` score=`21.875` probability=`3.5114221e-12`
- id=`24` token=`9` score=`20` probability=`5.3849402e-13`
- id=`19` token=`4` score=`19.375` probability=`2.8823508e-13`
- id=`22` token=`7` score=`19.25` probability=`2.5436656e-13`
- id=`20` token=`5` score=`18.75` probability=`1.5428112e-13`
- id=`21` token=`6` score=`18.5` probability=`1.2015426e-13`
- id=`18` token=`3` score=`18.125` probability=`8.2580733e-14`
- id=`26022` token=`ï¼Ĳ` score=`17.75` probability=`5.6756852e-14`
- Gold token `4`: score=`8.875`, probability=`7.9369707e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`60848` token=`ĠSofa` score=`15.867188` probability=`0.15213083`
- id=`71927` token=`contexts` score=`15.125` probability=`0.072425134`
- id=`76743` token=`Ġcontexto` score=`14.703125` probability=`0.047497563`
- id=`29853` token=`Ġtextures` score=`14.359375` probability=`0.033680815`
- id=`2147` token=`context` score=`13.4375` probability=`0.013397303`
- id=`34528` token=`<context` score=`13.4375` probability=`0.013397303`
- id=`108312` token=`çĶ¨åĬĽ` score=`13.421875` probability=`0.013189597`
- id=`108780` token=`ä»¥èī²` score=`13.375` probability=`0.012585601`
- id=`105283` token=`æ²¡æľīä»»ä½ķ` score=`13.265625` probability=`0.01128166`
- id=`49233` token=`getContext` score=`13.15625` probability=`0.010112815`
- Gold token `4`: score=`0.75`, probability=`4.139102e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`18207` token=`ĠSport` score=`12.46875` probability=`0.023406959`
- id=`5635` token=`Ġctx` score=`12.28125` probability=`0.019405051`
- id=`107143` token=`è¿ľç¦»` score=`12.125` probability=`0.016598019`
- id=`107160` token=`æĺĬ` score=`11.6875` probability=`0.010716487`
- id=`110530` token=`æĹłå£°` score=`11.21875` probability=`0.006706206`
- id=`15147` token=`_ctx` score=`11.125` probability=`0.0061060701`
- id=`110898` token=`æł½åŁ¹` score=`11.0625` probability=`0.005736122`
- id=`76743` token=`Ġcontexto` score=`11.015625` probability=`0.0054734459`
- id=`76039` token=`graf` score=`11` probability=`0.0053885879`
- id=`115671` token=`æŀľåĽŃ` score=`10.984375` probability=`0.0053050456`
- Gold token `4`: score=`-1.5`, probability=`2.0081398e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`15` token=`0` score=`47.75` probability=`1`
- id=`2266` token=`Ġcontext` score=`20.234375` probability=`1.1223179e-12`
- id=`71927` token=`contexts` score=`20` probability=`8.8782655e-13`
- id=`2147` token=`context` score=`19.5625` probability=`5.732239e-13`
- id=`1972` token=`Context` score=`18.890625` probability=`2.9277412e-13`
- id=`37597` token=`Ġcontexts` score=`18.59375` probability=`2.1757125e-13`
- id=`41089` token=`__$` score=`18.316406` probability=`1.6487418e-13`
- id=`87336` token=`ĠCONTEXT` score=`17.25` probability=`5.6756852e-14`
- id=`9328` token=`.Context` score=`17.246094` probability=`5.6535578e-14`
- id=`76743` token=`Ġcontexto` score=`16.90625` probability=`4.0246635e-14`
- Gold token `4`: score=`8.125`, probability=`6.181319e-18` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`15` token=`0` score=`33` probability=`0.99999997` [selected:micd]
- id=`15692` token=`âĢĭ` score=`14.15625` probability=`6.5503324e-09`
- id=`34263` token=`Ġretained` score=`13.421875` probability=`3.1428839e-09`
- id=`1294` token=`[]` score=`13.201172` probability=`2.5204506e-09`
- id=`220` token=`Ġ` score=`12.75` probability=`1.605228e-09`
- id=`58353` token=`Ġtaxable` score=`12.640625` probability=`1.4389171e-09`
- id=`17` token=`2` score=`12.625` probability=`1.4166087e-09`
- id=`2624` token=`oo` score=`12.4375` probability=`1.1744099e-09`
- id=`699` token=`($` score=`12.375` probability=`1.103256e-09`
- id=`26311` token=`()(` score=`12.070312` probability=`8.1348996e-10`
- Gold token `4`: score=`5.125`, probability=`7.8350415e-13` (**not in top-k**)

### Decoding step 5

Selected: closed_book=`525` `Ġare`; open_book=`304` `Ġin`; cad=`304` `Ġin`; micd=`16` `1`
Gold token: null
#### z0 top-10 (score, probability)

- id=`17` token=`2` score=`43.25` probability=`0.99999999`
- id=`16` token=`1` score=`24.875` probability=`1.0467402e-08`
- id=`18` token=`3` score=`19.625` probability=`5.4927883e-11`
- id=`15` token=`0` score=`19` probability=`2.9400777e-11`
- id=`19` token=`4` score=`16.625` probability=`2.7346983e-12`
- id=`20` token=`5` score=`15.375` probability=`7.8350417e-13`
- id=`22` token=`7` score=`13.75` probability=`1.5428112e-13`
- id=`21` token=`6` score=`13.25` probability=`9.3576229e-14`
- id=`24` token=`9` score=`12.5625` probability=`4.7053083e-14`
- id=`23` token=`8` score=`12.125` probability=`3.0379754e-14`

#### zp top-10 (score, probability)

- id=`16` token=`1` score=`37.75` probability=`0.99999988`
- id=`17` token=`2` score=`21.75` probability=`1.1253516e-07`
- id=`15` token=`0` score=`18` probability=`2.6465733e-09`
- id=`18` token=`3` score=`14.875` probability=`1.1628232e-10`
- id=`21` token=`6` score=`14.375` probability=`7.052879e-11`
- id=`19` token=`4` score=`12.5` probability=`1.081594e-11`
- id=`20` token=`5` score=`11.9375` probability=`6.162737e-12`
- id=`24` token=`9` score=`11.1875` probability=`2.9110708e-12`
- id=`22` token=`7` score=`10.625` probability=`1.6586782e-12`
- id=`23` token=`8` score=`9.1875` probability=`3.939706e-13`

#### zm top-10 (score, probability)

- id=`17` token=`2` score=`48` probability=`0.99999998`
- id=`16` token=`1` score=`30.125` probability=`1.7257828e-08`
- id=`18` token=`3` score=`25.75` probability=`2.1724399e-10`
- id=`15` token=`0` score=`25` probability=`1.0261879e-10`
- id=`19` token=`4` score=`23.625` probability=`2.5946095e-11`
- id=`20` token=`5` score=`22.125` probability=`5.7893562e-12`
- id=`22` token=`7` score=`20.25` probability=`8.8782653e-13`
- id=`21` token=`6` score=`19.625` probability=`4.752193e-13`
- id=`24` token=`9` score=`18.75` probability=`1.9810088e-13`
- id=`23` token=`8` score=`18.125` probability=`1.0603576e-13`

#### zp_minus_z0 top-10 (score, probability)

- id=`32233` token=`Ġcoronavirus` score=`20.28125` probability=`0.45259647`
- id=`69820` token=`ĠCoronavirus` score=`20.125` probability=`0.38712628`
- id=`99585` token=`çĸ«` score=`18.53125` probability=`0.078649474`
- id=`77963` token=`COVID` score=`17.8125` probability=`0.038330692`
- id=`100202` token=`çĸ«æĥħ` score=`16.625` probability=`0.011690201`
- id=`83017` token=`Ġcovid` score=`15.8125` probability=`0.0051874951`
- id=`27422` token=`Ġpandemic` score=`15.5625` probability=`0.0040400252`
- id=`19966` token=`ĠCOVID` score=`15.359375` probability=`0.0032973725`
- id=`58039` token=`Ġsixteen` score=`15.28125` probability=`0.0030495711`
- id=`100932` token=`æĸ°åĨł` score=`14.9375` probability=`0.0021624697`

#### zp_minus_zm top-10 (score, probability)

- id=`32233` token=`Ġcoronavirus` score=`20.03125` probability=`0.38414804`
- id=`99585` token=`çĸ«` score=`19.65625` probability=`0.26402083`
- id=`69820` token=`ĠCoronavirus` score=`19.5` probability=`0.22582898`
- id=`100202` token=`çĸ«æĥħ` score=`18.25` probability=`0.064701086`
- id=`77963` token=`COVID` score=`17.5625` probability=`0.032533749`
- id=`83017` token=`Ġcovid` score=`15.4375` probability=`0.0038856023`
- id=`116386` token=`æĸ°åĨłçĸ«æĥħ` score=`15.09375` probability=`0.0027553046`
- id=`100932` token=`æĸ°åĨł` score=`14.8125` probability=`0.002079813`
- id=`36974` token=`ĠCovid` score=`14.46875` probability=`0.0014748083`
- id=`12217` token=`Ġpand` score=`14.375` probability=`0.0013428282`

#### CAD top-10 (score, probability)

- id=`16` token=`1` score=`50.625` probability=`1`
- id=`58039` token=`Ġsixteen` score=`24.15625` probability=`3.1971862e-12`
- id=`30986` token=`âĤģ` score=`21.84375` probability=`3.165643e-13`
- id=`59497` token=`Â¹` score=`18.484375` probability=`1.1002818e-14`
- id=`32233` token=`Ġcoronavirus` score=`17.0625` probability=`2.6545533e-15`
- id=`15` token=`0` score=`17` probability=`2.4937221e-15`
- id=`69820` token=`ĠCoronavirus` score=`16.25` probability=`1.1779509e-15`
- id=`102853` token=`åįģåħŃ` score=`16.125` probability=`1.039538e-15`
- id=`20109` token=`ï¼ĳ` score=`15.875` probability=`8.0959302e-16`
- id=`17142` token=`!,` score=`15.8125` probability=`7.6054226e-16`

#### MICD top-10 (score, probability)

- id=`16` token=`1` score=`32.5` probability=`0.99999981` [selected:micd]
- id=`17` token=`2` score=`17` probability=`1.855391e-07`
- id=`15` token=`0` score=`12` probability=`1.2501526e-09`
- id=`18` token=`3` score=`8.75` probability=`4.8473678e-11`
- id=`334` token=`**` score=`8.28125` probability=`3.0334053e-11`
- id=`21` token=`6` score=`8` probability=`2.2897344e-11`
- id=`58039` token=`Ġsixteen` score=`7.3125` probability=`1.1513508e-11`
- id=`30986` token=`âĤģ` score=`7.21875` probability=`1.0483168e-11`
- id=`117602` token=`åįģåħŃæĿ¡` score=`6.71875` probability=`6.3583628e-12`
- id=`36397` token=`<U` score=`6.6015625` probability=`5.655245e-12`

### Decoding step 6

Selected: closed_book=`8789` `Ġgenerally`; open_book=`6864` `ĠCanada`; cad=`6864` `ĠCanada`; micd=`21` `6`
Gold token: null
#### z0 top-10 (score, probability)

- id=`24` token=`9` score=`38.25` probability=`0.81656393`
- id=`23` token=`8` score=`36` probability=`0.086065205`
- id=`22` token=`7` score=`35.5` probability=`0.052201186`
- id=`21` token=`6` score=`34.75` probability=`0.024658094`
- id=`20` token=`5` score=`33.75` probability=`0.0090712059`
- id=`19` token=`4` score=`33` probability=`0.0042849343`
- id=`18` token=`3` score=`32.5` probability=`0.002598944`
- id=`16` token=`1` score=`32.25` probability=`0.0020240596`
- id=`17` token=`2` score=`32` probability=`0.0015763392`
- id=`15` token=`0` score=`31.5` probability=`0.00095609807`

#### zp top-10 (score, probability)

- id=`21` token=`6` score=`45.75` probability=`1`
- id=`23` token=`8` score=`25.125` probability=`1.103256e-09`
- id=`22` token=`7` score=`24.625` probability=`6.6915861e-10`
- id=`20` token=`5` score=`23.875` probability=`3.1608814e-10`
- id=`24` token=`9` score=`21.625` probability=`3.3315445e-11`
- id=`19` token=`4` score=`21.375` probability=`2.5946095e-11`
- id=`59496` token=`ï¼ĸ` score=`18.375` probability=`1.29178e-12`
- id=`18` token=`3` score=`16.5` probability=`1.9810088e-13`
- id=`17` token=`2` score=`16.5` probability=`1.9810088e-13`
- id=`15` token=`0` score=`15.625` probability=`8.2580733e-14`

#### zm top-10 (score, probability)

- id=`24` token=`9` score=`41.25` probability=`0.51517657`
- id=`21` token=`6` score=`39.75` probability=`0.11495143`
- id=`22` token=`7` score=`39.5` probability=`0.089524264`
- id=`20` token=`5` score=`39.5` probability=`0.089524264`
- id=`19` token=`4` score=`39.25` probability=`0.069721567`
- id=`23` token=`8` score=`39` probability=`0.054299211`
- id=`18` token=`3` score=`38.5` probability=`0.032934136`
- id=`17` token=`2` score=`38` probability=`0.019975563`
- id=`16` token=`1` score=`37.25` probability=`0.009435788`
- id=`15` token=`0` score=`36.5` probability=`0.0044571507`

#### zp_minus_z0 top-10 (score, probability)

- id=`109707` token=`æĮīæĹ¶` score=`16.375` probability=`0.23516782`
- id=`85424` token=`resher` score=`16.3125` probability=`0.22091973`
- id=`108709` token=`åħŃä¸ª` score=`15.59375` probability=`0.10766768`
- id=`255` token=`Ń` score=`14.75` probability=`0.04630729`
- id=`117602` token=`åįģåħŃæĿ¡` score=`14.283203` probability=`0.029035015`
- id=`118899` token=`åħŃä¸ªæľĪ` score=`14.21875` probability=`0.027222652`
- id=`41460` token=`Six` score=`13.953125` probability=`0.020872331`
- id=`58195` token=`spread` score=`13.59375` probability=`0.014571235`
- id=`97638` token=`ĠSIX` score=`13.4375` probability=`0.012463438`
- id=`80710` token=`_via` score=`13.40625` probability=`0.012079978`

#### zp_minus_zm top-10 (score, probability)

- id=`109707` token=`æĮīæĹ¶` score=`20.25` probability=`0.34981495`
- id=`58195` token=`spread` score=`20.09375` probability=`0.29921258`
- id=`108709` token=`åħŃä¸ª` score=`19.1875` probability=`0.12089281`
- id=`1721` token=`ync` score=`18.5` probability=`0.060788724`
- id=`85424` token=`resher` score=`17.875` probability=`0.032537859`
- id=`116821` token=`æĬĹåĩ»çĸ«æĥħ` score=`16.78125` probability=`0.010898818`
- id=`62238` token=`]&` score=`16.640625` probability=`0.0094690568`
- id=`101914` token=`æİ¨èįĲ` score=`16.46875` probability=`0.0079737453`
- id=`41460` token=`Six` score=`16.1875` probability=`0.0060188987`
- id=`117602` token=`åįģåħŃæĿ¡` score=`16.03125` probability=`0.0051482369`

#### CAD top-10 (score, probability)

- id=`21` token=`6` score=`56.75` probability=`1`
- id=`59496` token=`ï¼ĸ` score=`29.21875` probability=`1.104918e-12`
- id=`117602` token=`åįģåħŃæĿ¡` score=`28.283203` probability=`4.3353803e-13`
- id=`52374` token=`Ġsixty` score=`27.75` probability=`2.5436656e-13`
- id=`4743` token=`Ġsix` score=`27.296875` probability=`1.6168523e-13`
- id=`108709` token=`åħŃä¸ª` score=`27.09375` probability=`1.3196364e-13`
- id=`118899` token=`åħŃä¸ªæľĪ` score=`26.03125` probability=`4.5605412e-14`
- id=`54441` token=`-six` score=`25.996094` probability=`4.4029953e-14`
- id=`255` token=`Ń` score=`25.3125` probability=`2.2226303e-14`
- id=`41460` token=`Six` score=`24.765625` probability=`1.2863597e-14`

#### MICD top-10 (score, probability)

- id=`21` token=`6` score=`40.75` probability=`0.99999999` [selected:micd]
- id=`23` token=`8` score=`22.125` probability=`8.1520206e-09`
- id=`22` token=`7` score=`20.625` probability=`1.8189617e-09`
- id=`24` token=`9` score=`18.625` probability=`2.4616969e-10`
- id=`20` token=`5` score=`18.125` probability=`1.4930947e-10`
- id=`59496` token=`ï¼ĸ` score=`17.15625` probability=`5.6671481e-11`
- id=`52374` token=`Ġsixty` score=`16.144531` probability=`2.0605383e-11`
- id=`14994` token=`ĠSmall` score=`16.12793` probability=`2.0266125e-11`
- id=`117602` token=`åįģåħŃæĿ¡` score=`15.748047` probability=`1.3860845e-11`
- id=`25307` token=`Small` score=`15.363281` probability=`9.4338318e-12`

### Decoding step 7

Selected: closed_book=`71415` `Ġtaxed`; open_book=`11` `,`; cad=`11` `,`; micd=`11` `,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`11` token=`,` score=`32.75` probability=`0.98089779`
- id=`304` token=`Ġin` score=`28.75` probability=`0.01796577`
- id=`320` token=`Ġ(` score=`25.5` probability=`0.00069660849`
- id=`323` token=`Ġand` score=`24.25` probability=`0.00019958167`
- id=`4142` token=`âĢĵ` score=`24.125` probability=`0.00017613021`
- id=`12` token=`-` score=`22.5` probability=`3.4682094e-05`
- id=`1212` token=`Ġunder` score=`21.125` probability=`8.7690067e-06`
- id=`311` token=`Ġto` score=`20.5` probability=`4.6937111e-06`
- id=`6864` token=`ĠCanada` score=`20.25` probability=`3.6554659e-06`
- id=`476` token=`Ġor` score=`19.75` probability=`2.2171521e-06`

#### zp top-10 (score, probability)

- id=`11` token=`,` score=`34.75` probability=`0.99999987` [selected:open_book]
- id=`1154` token=`Ġ,` score=`18.875` probability=`1.2751904e-07`
- id=`304` token=`Ġin` score=`14` probability=`9.736199e-10`
- id=`323` token=`Ġand` score=`13.375` probability=`5.2114118e-10`
- id=`13` token=`.` score=`13` probability=`3.5817475e-10`
- id=`3837` token=`ï¼Į` score=`12.6875` probability=`2.6204624e-10`
- id=`320` token=`Ġ(` score=`12.0625` probability=`1.4026325e-10`
- id=`68785` token=`ØĮ` score=`11.5` probability=`7.9919589e-11`
- id=`2572` token=`.,` score=`10.375` probability=`2.5946092e-11`
- id=`16` token=`1` score=`10.3125` probability=`2.4374097e-11`

#### zm top-10 (score, probability)

- id=`11` token=`,` score=`34.5` probability=`0.99908194`
- id=`304` token=`Ġin` score=`26.875` probability=`0.00048764714`
- id=`323` token=`Ġand` score=`26` probability=`0.00020328157`
- id=`320` token=`Ġ(` score=`25.5` probability=`0.00012329651`
- id=`12` token=`-` score=`24.5` probability=`4.535825e-05`
- id=`279` token=`Ġthe` score=`23.625` probability=`1.8908132e-05`
- id=`4142` token=`âĢĵ` score=`23.5` probability=`1.6686368e-05`
- id=`476` token=`Ġor` score=`22.625` probability=`6.9559129e-06`
- id=`311` token=`Ġto` score=`21.5` probability=`2.2582543e-06`
- id=`6864` token=`ĠCanada` score=`21.375` probability=`1.9929024e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`26203` token=`records` score=`3.5078125` probability=`0.0050385415`
- id=`1154` token=`Ġ,` score=`3.125` probability=`0.0034359868`
- id=`114553` token=`æī¾åĽŀ` score=`3.109375` probability=`0.0033827168`
- id=`102866` token=`çºªå½ķ` score=`3.0898438` probability=`0.0033172891`
- id=`23109` token=`Ġadoles` score=`2.9453125` probability=`0.0028708744`
- id=`105636` token=`è®°è½½` score=`2.90625` probability=`0.002760893`
- id=`82543` token=`/providers` score=`2.8945312` probability=`0.0027287276`
- id=`49672` token=`Ġlite` score=`2.6953125` probability=`0.0022358393`
- id=`17441` token=`Ġvess` score=`2.65625` probability=`0.0021501856`
- id=`65577` token=`è®°å½ķ` score=`2.59375` probability=`0.0020199124`

#### zp_minus_zm top-10 (score, probability)

- id=`82543` token=`/providers` score=`1.1210938` probability=`0.0078560639`
- id=`98731` token=`enor` score=`0.5859375` probability=`0.0046003365`
- id=`11` token=`,` score=`0.25` probability=`0.0032877122`
- id=`25424` token=`/forms` score=`-0.28125` probability=`0.0019327463`
- id=`120645` token=`åĸı` score=`-0.359375` probability=`0.0017874981`
- id=`64090` token=`ListOf` score=`-0.390625` probability=`0.0017325026`
- id=`17441` token=`Ġvess` score=`-0.40625` probability=`0.0017056426`
- id=`12237` token=`Ġadvoc` score=`-0.43139648` probability=`0.0016632865`
- id=`95726` token=`/utility` score=`-0.4375` probability=`0.0016531655`
- id=`85971` token=`,',` score=`-0.53125` probability=`0.0015052243`

#### CAD top-10 (score, probability)

- id=`11` token=`,` score=`36.75` probability=`0.99999961` [selected:cad]
- id=`1154` token=`Ġ,` score=`22` probability=`3.927862e-07`
- id=`3837` token=`ï¼Į` score=`12.6875` probability=`3.5464093e-11`
- id=`68785` token=`ØĮ` score=`10.1875` probability=`2.91107e-12`
- id=`13` token=`.` score=`9.875` probability=`2.1297843e-12`
- id=`2572` token=`.,` score=`8.75` probability=`6.9143974e-13`
- id=`7424` token=`Ġrecords` score=`8.5` probability=`5.3849381e-13`
- id=`4779` token=`,$` score=`8.25` probability=`4.193794e-13`
- id=`10631` token=`,,` score=`8.125` probability=`3.7010102e-13`
- id=`54876` token=`$,` score=`8.0625` probability=`3.4767774e-13`

#### MICD top-10 (score, probability)

- id=`11` token=`,` score=`33` probability=`0.99999994` [selected:micd]
- id=`304` token=`Ġin` score=`15.875` probability=`3.653482e-08`
- id=`1154` token=`Ġ,` score=`15.125` probability=`1.7257827e-08`
- id=`320` token=`Ġ(` score=`12.0625` probability=`8.0715931e-10`
- id=`323` token=`Ġand` score=`11.625` probability=`5.2114122e-10`
- id=`97219` token=`**,` score=`10.75` probability=`2.1724398e-10`
- id=`3837` token=`ï¼Į` score=`9.625` probability=`7.0528795e-11`
- id=`69979` token=`,**` score=`9.125` probability=`4.2777876e-11`
- id=`12314` token=`*,` score=`9` probability=`3.7751343e-11`
- id=`16` token=`1` score=`9` probability=`3.7751343e-11`

### Decoding step 8

Selected: closed_book=`518` `Ġat`; open_book=`438` `Ġas`; cad=`438` `Ġas`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`26.75` probability=`0.73209969`
- id=`6864` token=`ĠCanada` score=`25.5` probability=`0.20975007`
- id=`2613` token=`Ġsmall` score=`23.375` probability=`0.025051074`
- id=`304` token=`Ġin` score=`22.875` probability=`0.015194244`
- id=`11888` token=`ĠCanadian` score=`22.125` probability=`0.0071772528`
- id=`979` token=`Ġwhen` score=`20.875` probability=`0.0020563174`
- id=`9675` token=`Ġbusinesses` score=`20.875` probability=`0.0020563174`
- id=`3070` token=`Ġ**` score=`20.5` probability=`0.0014132849`
- id=`1052` token=`Ġthere` score=`20.125` probability=`0.00097133554`
- id=`678` token=`Ġall` score=`20.125` probability=`0.00097133554`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`32.25` probability=`0.99999942`
- id=`6864` token=`ĠCanada` score=`17.375` probability=`3.4663254e-07`
- id=`323` token=`Ġand` score=`15.5` probability=`5.3157822e-08`
- id=`264` token=`Ġa` score=`15.1875` probability=`3.8891093e-08`
- id=`2613` token=`Ġsmall` score=`15.0625` probability=`3.4321269e-08`
- id=`304` token=`Ġin` score=`14.4375` probability=`1.8370852e-08`
- id=`3070` token=`Ġ**` score=`14` probability=`1.1861113e-08`
- id=`220` token=`Ġ` score=`13.875` probability=`1.0467396e-08`
- id=`576` token=`ĠThe` score=`13.6875` probability=`8.6777759e-09`
- id=`432` token=`Ġit` score=`13.6875` probability=`8.6777759e-09`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`27.875` probability=`0.95534248`
- id=`2613` token=`Ġsmall` score=`23.875` probability=`0.017497708`
- id=`6864` token=`ĠCanada` score=`23.875` probability=`0.017497708`
- id=`304` token=`Ġin` score=`22.625` probability=`0.0050131772`
- id=`264` token=`Ġa` score=`20.75` probability=`0.00076879563`
- id=`979` token=`Ġwhen` score=`20.75` probability=`0.00076879563`
- id=`369` token=`Ġfor` score=`20.375` probability=`0.00052838499`
- id=`1052` token=`Ġthere` score=`20.25` probability=`0.00046629812`
- id=`11888` token=`ĠCanadian` score=`20.125` probability=`0.00041150665`
- id=`6775` token=`Ġfederal` score=`19.75` probability=`0.00028282411`

#### zp_minus_z0 top-10 (score, probability)

- id=`117962` token=`æĺ¯éŁ©åĽ½` score=`8.5625` probability=`0.016296828`
- id=`82142` token=`ĠNSK` score=`7.6796875` probability=`0.0067406608`
- id=`62201` token=`<State` score=`7.53125` probability=`0.0058108128`
- id=`110441` token=`ä¸ľçĽŁ` score=`7.015625` probability=`0.0034697948`
- id=`110814` token=`æĪĳå¦Ī` score=`6.765625` probability=`0.0027022789`
- id=`82770` token=`Ġnig` score=`6.7070312` probability=`0.0025484917`
- id=`93277` token=`Ġkuk` score=`6.671875` probability=`0.002460453`
- id=`118548` token=`ä¾¦å¯Ł` score=`6.65625` probability=`0.0024223072`
- id=`110411` token=`çļĦæ¯įäº²` score=`6.515625` probability=`0.0021045369`
- id=`113074` token=`æ´ĽæĿīçŁ¶` score=`6.515625` probability=`0.0021045369`

#### zp_minus_zm top-10 (score, probability)

- id=`117962` token=`æĺ¯éŁ©åĽ½` score=`5.1640625` probability=`0.013429973`
- id=`82756` token=`ithe` score=`4.421875` probability=`0.0063936258`
- id=`279` token=`Ġthe` score=`4.375` probability=`0.0061008403`
- id=`15765` token=`thew` score=`3.765625` probability=`0.0033169694`
- id=`77867` token=`ĠisNaN` score=`3.515625` probability=`0.0025832583`
- id=`62201` token=`<State` score=`3.2841797` probability=`0.0020495212`
- id=`43958` token=`isNaN` score=`2.9946289` probability=`0.0015342711`
- id=`44069` token=`.ba` score=`2.9140625` probability=`0.0014155088`
- id=`53894` token=`eken` score=`2.890625` probability=`0.0013827185`
- id=`119424` token=`æı©` score=`2.828125` probability=`0.0012989439`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`37.75` probability=`1`
- id=`15765` token=`thew` score=`13.273438` probability=`2.3440343e-11`
- id=`323` token=`Ġand` score=`13.25` probability=`2.2897348e-11`
- id=`220` token=`Ġ` score=`13.0625` probability=`1.8982569e-11`
- id=`75580` token=`ĠthÃ©` score=`12.890625` probability=`1.5984925e-11`
- id=`566` token=`Ġhe` score=`12.875` probability=`1.5737102e-11`
- id=`432` token=`Ġit` score=`12.8125` probability=`1.4783639e-11`
- id=`400` token=`Ġ$` score=`12.8125` probability=`1.4783639e-11`
- id=`6375` token=`thes` score=`12.765625` probability=`1.4106647e-11`
- id=`429` token=`Ġthat` score=`12.5625` probability=`1.151351e-11`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`31.125` probability=`0.99998807` [selected:micd]
- id=`3070` token=`Ġ**` score=`19.125` probability=`6.1441391e-06`
- id=`6864` token=`ĠCanada` score=`19` probability=`5.4221837e-06`
- id=`323` token=`Ġand` score=`14.75` probability=`7.7343296e-08`
- id=`304` token=`Ġin` score=`14.6875` probability=`7.2657303e-08`
- id=`264` token=`Ġa` score=`14.5625` probability=`6.4119845e-08`
- id=`2613` token=`Ġsmall` score=`14.5625` probability=`6.4119845e-08`
- id=`1052` token=`Ġthere` score=`13.1875` probability=`1.6212036e-08`
- id=`576` token=`ĠThe` score=`12.8125` probability=`1.1142358e-08`
- id=`11888` token=`ĠCanadian` score=`12.4375` probability=`7.6580234e-09`

### Decoding step 9

Selected: closed_book=`279` `Ġthe`; open_book=`315` `Ġof`; cad=`315` `Ġof`; micd=`2613` `Ġsmall`
Gold token: null
#### z0 top-10 (score, probability)

- id=`6775` token=`Ġfederal` score=`28.75` probability=`0.73581972`
- id=`11888` token=`ĠCanadian` score=`27.5` probability=`0.21081588`
- id=`2613` token=`Ġsmall` score=`25.125` probability=`0.019608931`
- id=`3070` token=`Ġ**` score=`24.75` probability=`0.013477008`
- id=`6864` token=`ĠCanada` score=`24.5` probability=`0.010495905`
- id=`12137` token=`ĠFederal` score=`23.25` probability=`0.003007127`
- id=`14994` token=`ĠSmall` score=`22.625` probability=`0.0016095991`
- id=`4586` token=`Ġgeneral` score=`22.125` probability=`0.00097627121`
- id=`7911` token=`Ġincome` score=`21.875` probability=`0.00076032078`
- id=`10212` token=`ĠGovernment` score=`21.875` probability=`0.00076032078`

#### zp top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`49.25` probability=`0.99999999`
- id=`14994` token=`ĠSmall` score=`30.75` probability=`9.2374496e-09`
- id=`9004` token=`small` score=`29.125` probability=`1.8189617e-09`
- id=`3070` token=`Ġ**` score=`27.125` probability=`2.4616969e-10`
- id=`11888` token=`ĠCanadian` score=`25.375` probability=`4.2777878e-11`
- id=`3742` token=`Ġtax` score=`25.125` probability=`3.3315445e-11`
- id=`6775` token=`Ġfederal` score=`24.5` probability=`1.7832473e-11`
- id=`31966` token=`_small` score=`24.375` probability=`1.5737102e-11`
- id=`33759` token=`-small` score=`23.5` probability=`6.5602001e-12`
- id=`25307` token=`Small` score=`23.125` probability=`4.5087552e-12`

#### zm top-10 (score, probability)

- id=`6775` token=`Ġfederal` score=`28` probability=`0.85735129`
- id=`2613` token=`Ġsmall` score=`26` probability=`0.11602988`
- id=`11888` token=`ĠCanadian` score=`23.625` probability=`0.01079246`
- id=`7192` token=`Ġmaximum` score=`23` probability=`0.0057767876`
- id=`6770` token=`Ġbasic` score=`21.875` probability=`0.0018754483`
- id=`4586` token=`Ġgeneral` score=`21.75` probability=`0.0016550773`
- id=`12137` token=`ĠFederal` score=`21.625` probability=`0.0014606006`
- id=`12870` token=`Ġcorporate` score=`21.375` probability=`0.0011375169`
- id=`14994` token=`ĠSmall` score=`21.25` probability=`0.0010038552`
- id=`3742` token=`Ġtax` score=`21.125` probability=`0.00088589906`

#### zp_minus_z0 top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`24.125` probability=`0.99888271`
- id=`71825` token=`.small` score=`16.5` probability=`0.0004875499`
- id=`9004` token=`small` score=`16.0625` probability=`0.00031478588`
- id=`97387` token=`<small` score=`14.78125` probability=`8.7412881e-05`
- id=`33759` token=`-small` score=`14.125` probability=`4.5349205e-05`
- id=`30709` token=`å°ı` score=`13.75` probability=`3.1168022e-05`
- id=`31966` token=`_small` score=`13.6875` probability=`2.9279647e-05`
- id=`96816` token=`/small` score=`13` probability=`1.4722731e-05`
- id=`118906` token=`å°ıé¢Ŀ` score=`12.96875` probability=`1.426976e-05`
- id=`133894` token=`ĠpequeÃ±o` score=`12.421875` probability=`8.2587038e-06`

#### zp_minus_zm top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`23.25` probability=`0.99942328`
- id=`9004` token=`small` score=`14.875` probability=`0.0002304269`
- id=`33759` token=`-small` score=`13.75` probability=`7.4808661e-05`
- id=`71825` token=`.small` score=`13.5625` probability=`6.2018558e-05`
- id=`97387` token=`<small` score=`13.125` probability=`4.0042191e-05`
- id=`118906` token=`å°ıé¢Ŀ` score=`12.8125` probability=`2.9295493e-05`
- id=`31966` token=`_small` score=`12.125` probability=`1.4730699e-05`
- id=`3070` token=`Ġ**` score=`11.8125` probability=`1.0777209e-05`
- id=`1525` token=`Ġsm` score=`11.78125` probability=`1.044563e-05`
- id=`96816` token=`/small` score=`11.75` probability=`1.0124251e-05`

#### CAD top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`73.375` probability=`1`
- id=`9004` token=`small` score=`45.1875` probability=`5.732239e-13`
- id=`14994` token=`ĠSmall` score=`38.875` probability=`1.039538e-15`
- id=`71825` token=`.small` score=`38.625` probability=`8.0959302e-16`
- id=`31966` token=`_small` score=`38.0625` probability=`4.612922e-16`
- id=`33759` token=`-small` score=`37.625` probability=`2.9783263e-16`
- id=`97387` token=`<small` score=`37.53125` probability=`2.7117969e-16`
- id=`30709` token=`å°ı` score=`36.25` probability=`7.5303881e-17`
- id=`96816` token=`/small` score=`34.875` probability=`1.9039803e-17`
- id=`25307` token=`Small` score=`32.5` probability=`1.7709775e-18`

#### MICD top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`48.375` probability=`0.99999249` [selected:micd]
- id=`3070` token=`Ġ**` score=`36.5625` probability=`7.4112792e-06`
- id=`14994` token=`ĠSmall` score=`32.125` probability=`8.7641824e-08`
- id=`11888` token=`ĠCanadian` score=`29.25` probability=`4.9444134e-09`
- id=`9004` token=`small` score=`27.9375` probability=`1.3307708e-09`
- id=`3742` token=`Ġtax` score=`25.75` probability=`1.4930835e-10`
- id=`6864` token=`ĠCanada` score=`25.375` probability=`1.0261803e-10`
- id=`6775` token=`Ġfederal` score=`25.25` probability=`9.056009e-11`
- id=`353` token=`Ġ*` score=`23.1875` probability=`1.1513423e-11`
- id=`33759` token=`-small` score=`23.125` probability=`1.081586e-11`

### Decoding step 10

Selected: closed_book=`3070` `Ġ**`; open_book=`220` `Ġ`; cad=`220` `Ġ`; micd=`2562` `Ġbusiness`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`37.5` probability=`0.9998329`
- id=`64013` token=`-business` score=`28.75` probability=`0.00015843485`
- id=`9675` token=`Ġbusinesses` score=`25.25` probability=`4.7843178e-06`
- id=`8025` token=`ĠBusiness` score=`24.875` probability=`3.2882103e-06`
- id=`26151` token=`business` score=`22.875` probability=`4.4501088e-07`
- id=`65998` token=`_business` score=`21.25` probability=`8.7627837e-08`
- id=`26595` token=`ĠBUSINESS` score=`19.375` probability=`1.3438164e-08`
- id=`11372` token=`Ġprofit` score=`18.375` probability=`4.9436243e-09`
- id=`132199` token=`ĠÐ±Ð¸Ð·Ð½ÐµÑģ` score=`18.125` probability=`3.8500985e-09`
- id=`12870` token=`Ġcorporate` score=`17.875` probability=`2.9984597e-09`

#### zp top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`53.5` probability=`1`
- id=`8025` token=`ĠBusiness` score=`31.375` probability=`2.461697e-10`
- id=`26151` token=`business` score=`30.375` probability=`9.056077e-11`
- id=`9675` token=`Ġbusinesses` score=`30.25` probability=`7.9919599e-11`
- id=`36758` token=`.business` score=`28` probability=`8.4234638e-12`
- id=`132199` token=`ĠÐ±Ð¸Ð·Ð½ÐµÑģ` score=`27.125` probability=`3.5114221e-12`
- id=`64013` token=`-business` score=`26.75` probability=`2.4133628e-12`
- id=`65998` token=`_business` score=`26.625` probability=`2.1297852e-12`
- id=`5828` token=`Ġbus` score=`26` probability=`1.1399919e-12`
- id=`22727` token=`Business` score=`22.5` probability=`3.4424771e-14`

#### zm top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`38.25` probability=`0.99999205`
- id=`9675` token=`Ġbusinesses` score=`26` probability=`4.7850794e-06`
- id=`64013` token=`-business` score=`25` probability=`1.7603323e-06`
- id=`8025` token=`ĠBusiness` score=`24.625` probability=`1.2098575e-06`
- id=`26151` token=`business` score=`22` probability=`8.7641786e-08`
- id=`3742` token=`Ġtax` score=`21.25` probability=`4.1399048e-08`
- id=`12870` token=`Ġcorporate` score=`20.125` probability=`1.3440303e-08`
- id=`11372` token=`Ġprofit` score=`19.875` probability=`1.0467319e-08`
- id=`65998` token=`_business` score=`19.5` probability=`7.1940758e-09`
- id=`323` token=`Ġand` score=`18.875` probability=`3.8507113e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`16` probability=`0.83301366`
- id=`16809` token=`ĠUr` score=`11.367188` probability=`0.0081030257`
- id=`103923` token=`ä¸ļåĬ¡` score=`10.84375` probability=`0.0048008838`
- id=`47375` token=`ĠHaus` score=`10.625` probability=`0.0038576185`
- id=`36758` token=`.business` score=`10.375` probability=`0.0030043163`
- id=`15006` token=`ĠMur` score=`10.261719` probability=`0.0026825525`
- id=`39063` token=`ĠMarsh` score=`10.25` probability=`0.0026512999`
- id=`18939` token=`ĠMatthew` score=`10.21875` probability=`0.0025697279`
- id=`56571` token=`duk` score=`10.125` probability=`0.0023397639`
- id=`10244` token=`ĠMary` score=`10.046875` probability=`0.0021639279`

#### zp_minus_zm top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`15.25` probability=`0.85595275`
- id=`103923` token=`ä¸ļåĬ¡` score=`12.09375` probability=`0.036450864`
- id=`36758` token=`.business` score=`11.125` probability=`0.013835188`
- id=`129578` token=`bÃ¼` score=`9.5390625` probability=`0.0028328341`
- id=`5828` token=`Ġbus` score=`9.125` probability=`0.001872389`
- id=`95704` token=`Ġbarang` score=`9.0117188` probability=`0.0016718552`
- id=`56571` token=`duk` score=`8.875` probability=`0.001458218`
- id=`47375` token=`ĠHaus` score=`8.8125` probability=`0.0013698691`
- id=`8049` token=`Ġbattle` score=`8.6484375` probability=`0.0011625928`
- id=`132199` token=`ĠÐ±Ð¸Ð·Ð½ÐµÑģ` score=`8.5` probability=`0.0010022176`

#### CAD top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`69.5` probability=`1`
- id=`36758` token=`.business` score=`38.375` probability=`3.0379754e-14`
- id=`26151` token=`business` score=`37.875` probability=`1.8426252e-14`
- id=`8025` token=`ĠBusiness` score=`37.875` probability=`1.8426252e-14`
- id=`132199` token=`ĠÐ±Ð¸Ð·Ð½ÐµÑģ` score=`36.125` probability=`3.2020025e-15`
- id=`9675` token=`Ġbusinesses` score=`35.25` probability=`1.3347932e-15`
- id=`5828` token=`Ġbus` score=`35.125` probability=`1.1779509e-15`
- id=`65998` token=`_business` score=`32` probability=`5.175555e-17`
- id=`103923` token=`ä¸ļåĬ¡` score=`28.71875` probability=`1.9450383e-18`
- id=`22727` token=`Business` score=`27.375` probability=`5.0739356e-19`

#### MICD top-10 (score, probability)

- id=`2562` token=`Ġbusiness` score=`52.75` probability=`1` [selected:micd]
- id=`8025` token=`ĠBusiness` score=`31.625` probability=`6.6915861e-10`
- id=`26151` token=`business` score=`31.25` probability=`4.5990554e-10`
- id=`64013` token=`-business` score=`30.5` probability=`2.1724399e-10`
- id=`9675` token=`Ġbusinesses` score=`29.5` probability=`7.9919599e-11`
- id=`36758` token=`.business` score=`28.75` probability=`3.7751345e-11`
- id=`65998` token=`_business` score=`28.375` probability=`2.5946095e-11`
- id=`132199` token=`ĠÐ±Ð¸Ð·Ð½ÐµÑģ` score=`26.625` probability=`4.5087552e-12`
- id=`5828` token=`Ġbus` score=`26` probability=`2.4133628e-12`
- id=`22727` token=`Business` score=`23.5` probability=`1.9810088e-13`

### Decoding step 11

Selected: closed_book=`69` `f`; open_book=`17` `2`; cad=`17` `2`; micd=`3742` `Ġtax`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`28.625` probability=`0.9789394`
- id=`7911` token=`Ġincome` score=`24.625` probability=`0.0179299`
- id=`38843` token=`Ġdeduction` score=`22.625` probability=`0.0024265482`
- id=`12870` token=`Ġcorporate` score=`20` probability=`0.00017577856`
- id=`4379` token=`Ġrate` score=`19.875` probability=`0.00015512403`
- id=`6775` token=`Ġfederal` score=`19.75` probability=`0.00013689648`
- id=`17136` token=`Ġprovision` score=`19.125` probability=`7.3275405e-05`
- id=`50627` token=`Ġtaxation` score=`18.25` probability=`3.0545733e-05`
- id=`26669` token=`Ġcorporation` score=`17.875` probability=`2.0993755e-05`
- id=`304` token=`Ġin` score=`17.75` probability=`1.8526924e-05`

#### zp top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`54.5` probability=`1`
- id=`7911` token=`Ġincome` score=`28.375` probability=`4.5087552e-12`
- id=`84088` token=`ç¨İ` score=`27.5` probability=`1.8795288e-12`
- id=`17616` token=`tax` score=`27.375` probability=`1.6586784e-12`
- id=`15190` token=`ĠTax` score=`27.25` probability=`1.4637785e-12`
- id=`24579` token=`_tax` score=`25.75` probability=`3.2661313e-13`
- id=`68142` token=`.tax` score=`25.75` probability=`3.2661313e-13`
- id=`50627` token=`Ġtaxation` score=`25.375` probability=`2.2447771e-13`
- id=`110423` token=`ç¨ħ` score=`24.125` probability=`6.4313939e-14`
- id=`13125` token=`Ġtaxes` score=`24.125` probability=`6.4313939e-14`

#### zm top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`30.125` probability=`0.98660799`
- id=`7911` token=`Ġincome` score=`25.75` probability=`0.012419562`
- id=`38843` token=`Ġdeduction` score=`22.75` probability=`0.00061833357`
- id=`6775` token=`Ġfederal` score=`21.625` probability=`0.00020074352`
- id=`12870` token=`Ġcorporate` score=`20.75` probability=`8.3682348e-05`
- id=`26669` token=`Ġcorporation` score=`19.375` probability=`2.1158211e-05`
- id=`50627` token=`Ġtaxation` score=`18.125` probability=`6.061929e-06`
- id=`17136` token=`Ġprovision` score=`18` probability=`5.3496335e-06`
- id=`4379` token=`Ġrate` score=`17.875` probability=`4.721035e-06`
- id=`320` token=`Ġ(` score=`17.625` probability=`3.6767458e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`25.875` probability=`0.9999313`
- id=`15243` token=`Ġtea` score=`14.09375` probability=`7.6460705e-06`
- id=`84088` token=`ç¨İ` score=`13.8125` probability=`5.7715568e-06`
- id=`32505` token=`Ġtaxi` score=`13.5` probability=`4.2225612e-06`
- id=`89503` token=`Ġtaxis` score=`13.015625` probability=`2.6014445e-06`
- id=`71415` token=`Ġtaxed` score=`13` probability=`2.5611128e-06`
- id=`15190` token=`ĠTax` score=`12.875` probability=`2.2601741e-06`
- id=`17616` token=`tax` score=`12.6875` probability=`1.8737502e-06`
- id=`39063` token=`ĠMarsh` score=`12.5625` probability=`1.6535787e-06`
- id=`1013` token=`Ġte` score=`12.3125` probability=`1.2878084e-06`

#### zp_minus_zm top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`24.375` probability=`0.99984853`
- id=`32505` token=`Ġtaxi` score=`13.125` probability=`1.3005327e-05`
- id=`84088` token=`ç¨İ` score=`13.0625` probability=`1.2217374e-05`
- id=`15243` token=`Ġtea` score=`12.832031` probability=`9.7025654e-06`
- id=`15190` token=`ĠTax` score=`12.1875` probability=`5.0929594e-06`
- id=`89503` token=`Ġtaxis` score=`12.177734` probability=`5.0434655e-06`
- id=`17616` token=`tax` score=`11.75` probability=`3.2882617e-06`
- id=`25507` token=`Ġtooth` score=`11.738281` probability=`3.2499523e-06`
- id=`55052` token=`Ġtep` score=`11.375` probability=`2.259987e-06`
- id=`59288` token=`Ġtac` score=`11.328125` probability=`2.1564947e-06`

#### CAD top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`80.375` probability=`1`
- id=`84088` token=`ç¨İ` score=`41.3125` probability=`1.0848553e-17`
- id=`15190` token=`ĠTax` score=`40.125` probability=`3.3086216e-18`
- id=`17616` token=`tax` score=`40.0625` probability=`3.1081624e-18`
- id=`24579` token=`_tax` score=`37.375` probability=`2.115131e-19`
- id=`68142` token=`.tax` score=`36.375` probability=`7.7811322e-20`
- id=`32505` token=`Ġtaxi` score=`36.125` probability=`6.0599519e-20`
- id=`13125` token=`Ġtaxes` score=`36.125` probability=`6.0599519e-20`
- id=`110423` token=`ç¨ħ` score=`35.25` probability=`2.5261638e-20`
- id=`57044` token=`-tax` score=`33.6875` probability=`5.2951269e-21`

#### MICD top-10 (score, probability)

- id=`3742` token=`Ġtax` score=`53` probability=`1` [selected:micd]
- id=`7911` token=`Ġincome` score=`27.25` probability=`6.5602002e-12`
- id=`84088` token=`ç¨İ` score=`26.75` probability=`3.9789625e-12`
- id=`15190` token=`ĠTax` score=`26.5625` probability=`3.2986758e-12`
- id=`17616` token=`tax` score=`26.4375` probability=`2.9110712e-12`
- id=`50627` token=`Ġtaxation` score=`25.5` probability=`1.1399919e-12`
- id=`68142` token=`.tax` score=`25.1875` probability=`8.3403586e-13`
- id=`24579` token=`_tax` score=`24.5625` probability=`4.4642722e-13`
- id=`110423` token=`ç¨ħ` score=`24.3125` probability=`3.4767787e-13`
- id=`58353` token=`Ġtaxable` score=`23.875` probability=`2.2447771e-13`

### Decoding step 12

Selected: closed_book=`5077` `ederal`; open_book=`15` `0`; cad=`15` `0`; micd=`4379` `Ġrate`
Gold token: null
#### z0 top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`37.25` probability=`0.99803192`
- id=`320` token=`Ġ(` score=`31` probability=`0.0019266549`
- id=`6668` token=`Ġcredit` score=`26.25` probability=`1.6668831e-05`
- id=`35110` token=`Ġincentive` score=`26` probability=`1.2981698e-05`
- id=`38843` token=`Ġdeduction` score=`25.25` probability=`6.1321201e-06`
- id=`17484` token=`Ġregime` score=`24.25` probability=`2.2558809e-06`
- id=`7813` token=`Ġrates` score=`23.625` probability=`1.207486e-06`
- id=`707` token=`Ġdef` score=`22.75` probability=`5.0335507e-07`
- id=`304` token=`Ġin` score=`22.5` probability=`3.9201332e-07`
- id=`17136` token=`Ġprovision` score=`22.125` probability=`2.6942655e-07`

#### zp top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`54.25` probability=`1`
- id=`19775` token=`ĠRate` score=`26.25` probability=`6.9144001e-13`
- id=`52447` token=`.rate` score=`25.75` probability=`4.1937957e-13`
- id=`7698` token=`rate` score=`25.5` probability=`3.2661313e-13`
- id=`7813` token=`Ġrates` score=`25.25` probability=`2.5436656e-13`
- id=`9246` token=`_rate` score=`24.25` probability=`9.357623e-14`
- id=`95355` token=`çİĩ` score=`23.75` probability=`5.6756852e-14`
- id=`43026` token=`-rate` score=`22` probability=`9.862862e-15`
- id=`11564` token=`Rate` score=`21.5` probability=`5.9821282e-15`
- id=`111326` token=`çİĩä¸º` score=`21.5` probability=`5.9821282e-15`

#### zm top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`38.25` probability=`0.99995824`
- id=`320` token=`Ġ(` score=`28.125` probability=`4.0063624e-05`
- id=`7813` token=`Ġrates` score=`24.25` probability=`8.3149399e-07`
- id=`6668` token=`Ġcredit` score=`23` probability=`2.3822702e-07`
- id=`38843` token=`Ġdeduction` score=`22.625` probability=`1.6373088e-07`
- id=`198` token=`Ċ` score=`22.375` probability=`1.2751373e-07`
- id=`304` token=`Ġin` score=`21.75` probability=`6.8253183e-08`
- id=`44698` token=`Ġexemption` score=`21.625` probability=`6.0233223e-08`
- id=`35110` token=`Ġincentive` score=`21.375` probability=`4.6909681e-08`
- id=`17136` token=`Ġprovision` score=`21.375` probability=`4.6909681e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`17` probability=`0.94989638`
- id=`11244` token=`Ġrat` score=`11.625` probability=`0.0043988929`
- id=`38819` token=`Ġrall` score=`10.992188` probability=`0.0023362344`
- id=`19653` token=`Ġrice` score=`10.65625` probability=`0.0016696314`
- id=`41089` token=`__$` score=`10.507812` probability=`0.0014393123`
- id=`147266` token=`âģ¿` score=`10.4375` probability=`0.0013415866`
- id=`46001` token=`Ġrude` score=`10.371094` probability=`0.0012553905`
- id=`8848` token=`Ġrare` score=`10.25` probability=`0.0011122143`
- id=`52447` token=`.rate` score=`10.1875` probability=`0.0010448287`
- id=`95355` token=`çİĩ` score=`10.125` probability=`0.00098152569`

#### zp_minus_zm top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`16` probability=`0.9613669`
- id=`11244` token=`Ġrat` score=`10.5` probability=`0.0039288868`
- id=`19653` token=`Ġrice` score=`9.890625` probability=`0.0021360987`
- id=`10728` token=`Ġrating` score=`9.75` probability=`0.0018558747`
- id=`52447` token=`.rate` score=`9.625` probability=`0.0016378037`
- id=`8848` token=`Ġrare` score=`9.25` probability=`0.0011256449`
- id=`6957` token=`Ġrace` score=`8.90625` probability=`0.00079820177`
- id=`21628` token=`Ġrated` score=`8.84375` probability=`0.00074984117`
- id=`147266` token=`âģ¿` score=`8.75` probability=`0.00068273815`
- id=`3070` token=`Ġ**` score=`8.5625` probability=`0.00056600981`

#### CAD top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`71.25` probability=`1`
- id=`52447` token=`.rate` score=`35.9375` probability=`4.612922e-16`
- id=`19775` token=`ĠRate` score=`34.5` probability=`1.095665e-16`
- id=`7698` token=`rate` score=`34` probability=`6.6455442e-17`
- id=`95355` token=`çİĩ` score=`33.875` probability=`5.8646721e-17`
- id=`11244` token=`Ġrat` score=`31.75` probability=`7.004352e-18`
- id=`9246` token=`_rate` score=`31.25` probability=`4.2483543e-18`
- id=`10728` token=`Ġrating` score=`30.3125` probability=`1.6636794e-18`
- id=`76723` token=`(rate` score=`28.4375` probability=`2.551335e-19`
- id=`11564` token=`Rate` score=`27.5625` probability=`1.0635547e-19`

#### MICD top-10 (score, probability)

- id=`4379` token=`Ġrate` score=`53.25` probability=`1` [selected:micd]
- id=`19775` token=`ĠRate` score=`26.5` probability=`2.4133628e-12`
- id=`7698` token=`rate` score=`25.25` probability=`6.9144001e-13`
- id=`52447` token=`.rate` score=`25.1875` probability=`6.4954778e-13`
- id=`7813` token=`Ġrates` score=`24.625` probability=`3.7010117e-13`
- id=`9246` token=`_rate` score=`23.875` probability=`1.7482341e-13`
- id=`320` token=`Ġ(` score=`23.875` probability=`1.7482341e-13`
- id=`43026` token=`-rate` score=`23.625` probability=`1.3615261e-13`
- id=`3070` token=`Ġ**` score=`22.5` probability=`4.4202281e-14`
- id=`95355` token=`çİĩ` score=`21.9375` probability=`2.5185701e-14`

### Decoding step 13

Selected: closed_book=`12870` `Ġcorporate`; open_book=`16` `1`; cad=`16` `1`; micd=`304` `Ġin`
Gold token: null
#### z0 top-10 (score, probability)

- id=`304` token=`Ġin` score=`31.5` probability=`0.9965673`
- id=`320` token=`Ġ(` score=`25.25` probability=`0.0019238275`
- id=`369` token=`Ġfor` score=`24.875` probability=`0.001322226`
- id=`572` token=`Ġwas` score=`21.5` probability=`4.5244085e-05`
- id=`374` token=`Ġis` score=`21.375` probability=`3.9927765e-05`
- id=`4379` token=`Ġrate` score=`20.5` probability=`1.6644369e-05`
- id=`323` token=`Ġand` score=`20` probability=`1.009532e-05`
- id=`5497` token=`Ġchanged` score=`19.875` probability=`8.9090886e-06`
- id=`518` token=`Ġat` score=`19.875` probability=`8.9090886e-06`
- id=`702` token=`Ġhas` score=`19.75` probability=`7.8622431e-06`

#### zp top-10 (score, probability)

- id=`304` token=`Ġin` score=`36.5` probability=`0.99999999`
- id=`5805` token=`ĠÐ²` score=`17.25` probability=`4.3634622e-09`
- id=`6864` token=`ĠCanada` score=`15.875` probability=`1.103256e-09`
- id=`77273` token=`ĠÙģÙĬ` score=`15.4375` probability=`7.1231562e-10`
- id=`369` token=`Ġfor` score=`15.375` probability=`6.691586e-10`
- id=`389` token=`Ġon` score=`15.3125` probability=`6.2861633e-10`
- id=`758` token=`ĠIn` score=`14.6875` probability=`3.3647408e-10`
- id=`374` token=`Ġis` score=`14.625` probability=`3.1608814e-10`
- id=`320` token=`Ġ(` score=`14.5` probability=`2.7894681e-10`
- id=`13` token=`.` score=`14.0625` probability=`1.8010159e-10`

#### zm top-10 (score, probability)

- id=`304` token=`Ġin` score=`29.5` probability=`0.98666305`
- id=`369` token=`Ġfor` score=`25` probability=`0.010960836`
- id=`320` token=`Ġ(` score=`23.25` probability=`0.0019047078`
- id=`374` token=`Ġis` score=`20.625` probability=`0.00013797657`
- id=`572` token=`Ġwas` score=`20.5` probability=`0.00012176389`
- id=`4379` token=`Ġrate` score=`19.5` probability=`4.4794433e-05`
- id=`518` token=`Ġat` score=`19.125` probability=`3.0786734e-05`
- id=`389` token=`Ġon` score=`19.125` probability=`3.0786734e-05`
- id=`11` token=`,` score=`17.75` probability=`7.7841053e-06`
- id=`6864` token=`ĠCanada` score=`17.75` probability=`7.7841053e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`304` token=`Ġin` score=`5` probability=`0.034434949`
- id=`151643` token=`<|endoftext|>` score=`3.7148438` probability=`0.0095249603`
- id=`77273` token=`ĠÙģÙĬ` score=`3.5625` probability=`0.0081790172`
- id=`18493` token=`åľ¨` score=`3.375` probability=`0.0067806434`
- id=`5805` token=`ĠÐ²` score=`2.5` probability=`0.0028265927`
- id=`65723` token=`ĠXK` score=`2.203125` probability=`0.0021005453`
- id=`96236` token=`InSeconds` score=`2.1953125` probability=`0.0020841988`
- id=`122218` token=`åĳĻ` score=`2.0625` probability=`0.0018249854`
- id=`57277` token=`.STATE` score=`2` probability=`0.0017144151`
- id=`86686` token=`ĠISSN` score=`1.9179688` probability=`0.0015793932`

#### zp_minus_zm top-10 (score, probability)

- id=`304` token=`Ġin` score=`7` probability=`0.52809938`
- id=`77273` token=`ĠÙģÙĬ` score=`3.125` probability=`0.010960353`
- id=`18493` token=`åľ¨` score=`2.90625` probability=`0.0088068911`
- id=`5805` token=`ĠÐ²` score=`2.75` probability=`0.0075329331`
- id=`106368` token=`åľ¨åĨħçļĦ` score=`1.296875` probability=`0.001761489`
- id=`124202` token=`à¹ĥà¸Ļ` score=`1.1875` probability=`0.0015789886`
- id=`151643` token=`<|endoftext|>` score=`1.0625` probability=`0.0013934525`
- id=`108995` token=`åľ¨é¦Ļæ¸¯` score=`0.9375` probability=`0.0012297175`
- id=`107873` token=`åľ¨ä¼łå¥ĩ` score=`0.90625` probability=`0.0011918831`
- id=`78994` token=`inoa` score=`0.640625` probability=`0.00091384847`

#### CAD top-10 (score, probability)

- id=`304` token=`Ġin` score=`41.5` probability=`1`
- id=`5805` token=`ĠÐ²` score=`19.75` probability=`3.5817479e-10`
- id=`77273` token=`ĠÙģÙĬ` score=`19` probability=`1.6918979e-10`
- id=`13` token=`.` score=`14.75` probability=`2.4133628e-12`
- id=`124202` token=`à¹ĥà¸Ļ` score=`14.1875` probability=`1.3750927e-12`
- id=`258` token=`in` score=`14` probability=`1.1399919e-12`
- id=`758` token=`ĠIn` score=`13.8125` probability=`9.4508644e-13`
- id=`18493` token=`åľ¨` score=`13.1875` probability=`5.0586832e-13`
- id=`6864` token=`ĠCanada` score=`12.875` probability=`3.7010117e-13`
- id=`389` token=`Ġon` score=`11.5` probability=`9.357623e-14`

#### MICD top-10 (score, probability)

- id=`304` token=`Ġin` score=`38.5` probability=`1` [selected:micd]
- id=`5805` token=`ĠÐ²` score=`17.5` probability=`7.5825604e-10`
- id=`6864` token=`ĠCanada` score=`17` probability=`4.5990554e-10`
- id=`320` token=`Ġ(` score=`16.5` probability=`2.7894681e-10`
- id=`323` token=`Ġand` score=`16.3125` probability=`2.3125503e-10`
- id=`3070` token=`Ġ**` score=`15.5` probability=`1.026188e-10`
- id=`374` token=`Ġis` score=`15.375` probability=`9.056077e-11`
- id=`389` token=`Ġon` score=`15.3125` probability=`8.507397e-11`
- id=`369` token=`Ġfor` score=`15.25` probability=`7.9919599e-11`
- id=`77273` token=`ĠÙģÙĬ` score=`15` probability=`6.2241446e-11`

### Decoding step 14

Selected: closed_book=`3742` `Ġtax`; open_book=`21` `6`; cad=`21` `6`; micd=`6864` `ĠCanada`
Gold token: null
#### z0 top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`38.5` probability=`0.99991452`
- id=`3070` token=`Ġ**` score=`29.125` probability=`8.4810985e-05`
- id=`35931` token=`Canada` score=`23.625` probability=`3.4660311e-07`
- id=`20551` token=`ĠOntario` score=`22.125` probability=`7.7337607e-08`
- id=`279` token=`Ġthe` score=`22.125` probability=`7.7337607e-08`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`21.625` probability=`4.690763e-08`
- id=`353` token=`Ġ*` score=`21.5` probability=`4.1395838e-08`
- id=`11888` token=`ĠCanadian` score=`21` probability=`2.5107845e-08`
- id=`32554` token=`ĠAlberta` score=`21` probability=`2.5107845e-08`
- id=`31763` token=`Ġcanada` score=`20.25` probability=`1.1860106e-08`

#### zp top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`57` probability=`1`
- id=`35931` token=`Canada` score=`36.25` probability=`9.7362003e-10`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`33.75` probability=`7.9919599e-11`
- id=`31763` token=`Ġcanada` score=`31` probability=`5.109089e-12`
- id=`11888` token=`ĠCanadian` score=`27.75` probability=`1.9810088e-13`
- id=`20551` token=`ĠOntario` score=`25.875` probability=`3.0379754e-14`
- id=`105273` token=`åĬłæĭ¿` score=`23.375` probability=`2.4937221e-15`
- id=`63240` token=`ĠManitoba` score=`23.25` probability=`2.200702e-15`
- id=`2980` token=`ĠCan` score=`23.125` probability=`1.9421127e-15`
- id=`32554` token=`ĠAlberta` score=`22.625` probability=`1.1779509e-15`

#### zm top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`33.5` probability=`0.99998755`
- id=`279` token=`Ġthe` score=`21` probability=`3.7266068e-06`
- id=`35931` token=`Canada` score=`21` probability=`3.7266068e-06`
- id=`11888` token=`ĠCanadian` score=`19.875` probability=`1.2098521e-06`
- id=`20551` token=`ĠOntario` score=`19.875` probability=`1.2098521e-06`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`19.5` probability=`8.3151837e-07`
- id=`31763` token=`Ġcanada` score=`19.125` probability=`5.7149366e-07`
- id=`32554` token=`ĠAlberta` score=`18.875` probability=`4.4507971e-07`
- id=`3070` token=`Ġ**` score=`17.375` probability=`9.9310707e-08`
- id=`63240` token=`ĠManitoba` score=`16.875` probability=`6.0234988e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`18.5` probability=`0.99457359`
- id=`35931` token=`Canada` score=`12.625` probability=`0.0027935525`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`12.125` probability=`0.0016943753`
- id=`31763` token=`Ġcanada` score=`10.75` probability=`0.00042840516`
- id=`151643` token=`<|endoftext|>` score=`9` probability=`7.4445653e-05`
- id=`25698` token=`ĠCanvas` score=`8.53125` probability=`4.6586899e-05`
- id=`23190` token=`ĠSweden` score=`7.75` probability=`2.1329037e-05`
- id=`31677` token=`ĠCuba` score=`7` probability=`1.0075124e-05`
- id=`7043` token=`ĠCalifornia` score=`7` probability=`1.0075124e-05`
- id=`68790` token=`ĠCanberra` score=`6.8984375` probability=`9.1021156e-06`

#### zp_minus_zm top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`23.5` probability=`0.99963252`
- id=`35931` token=`Canada` score=`15.25` probability=`0.00026116255`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`14.25` probability=`9.6076333e-05`
- id=`31763` token=`Ġcanada` score=`11.875` probability=`8.936491e-06`
- id=`105273` token=`åĬłæĭ¿` score=`7.9375` probability=`1.7423384e-07`
- id=`11888` token=`ĠCanadian` score=`7.875` probability=`1.6367754e-07`
- id=`35162` token=`ĠCanadians` score=`7.5` probability=`1.1249382e-07`
- id=`6323` token=`ĠJapan` score=`7` probability=`6.8230951e-08`
- id=`53280` token=`.Can` score=`6.9375` probability=`6.4097047e-08`
- id=`5616` token=`ĠChina` score=`6.75` probability=`5.3138318e-08`

#### CAD top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`75.5` probability=`1`
- id=`35931` token=`Canada` score=`48.875` probability=`2.7346983e-12`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`45.875` probability=`1.3615261e-13`
- id=`31763` token=`Ġcanada` score=`41.75` probability=`2.200702e-15`
- id=`11888` token=`ĠCanadian` score=`34.5` probability=`1.5628822e-18`
- id=`20551` token=`ĠOntario` score=`29.625` probability=`1.1932753e-20`
- id=`105273` token=`åĬłæĭ¿` score=`29.625` probability=`1.1932753e-20`
- id=`63240` token=`ĠManitoba` score=`28.5` probability=`3.8739976e-21`
- id=`2980` token=`ĠCan` score=`28.125` probability=`2.662557e-21`
- id=`6323` token=`ĠJapan` score=`28` probability=`2.3496983e-21`

#### MICD top-10 (score, probability)

- id=`6864` token=`ĠCanada` score=`62` probability=`1` [selected:micd]
- id=`35931` token=`Canada` score=`38.875` probability=`9.056077e-11`
- id=`105274` token=`åĬłæĭ¿å¤§` score=`35.875` probability=`4.5087552e-12`
- id=`3070` token=`Ġ**` score=`34.25` probability=`8.8782655e-13`
- id=`31763` token=`Ġcanada` score=`32.125` probability=`1.0603576e-13`
- id=`11888` token=`ĠCanadian` score=`28.875` probability=`4.1114526e-15`
- id=`20551` token=`ĠOntario` score=`28.125` probability=`1.9421127e-15`
- id=`105273` token=`åĬłæĭ¿` score=`25.0625` probability=`9.0833819e-17`
- id=`32554` token=`ĠAlberta` score=`24.75` probability=`6.6455442e-17`
- id=`2980` token=`ĠCan` score=`24.75` probability=`6.6455442e-17`

## Sample 3: Random sample

- `index`: 81
- `example_id`: `2186635546724071017`
- `negative_example_id`: `-5501481664893105662`
- `question`: where is the island in and then there were none
- `gold answer aliases`: ["off the Devon coast of England"]
- `canonical gold answer`: off the Devon coast of England
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<P> On a hot , early August day sometime in the late 1930s , eight people arrive on a small , isolated island off the Devon coast of England . Each appears to have an invitation tailored to his or her personal circumstances , such as an offer of employment or an unexpected late summer holiday . They are met by Thomas and Ethel Rogers , the butler and cook - housekeeper , who state that their hosts , Mr Ulick Norman Owen and his wife Mrs Una Nancy Owen , whom they have not yet met in person , have not arrived , but left instructions , which strikes all the guests as odd . </P>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `In the novel *And Then There Were None* by Agatha Christie,`; contains_answer=`False`; exact_match=`False`
- **open_book**: `In *And Then There Were None*, the island is located off the Devon`; contains_answer=`False`; exact_match=`False`
- **cad**: `The island in *And Then There Were None* is off the Devon coast`; contains_answer=`False`; exact_match=`False`
- **micd**: `In *And Then There Were None* by Agatha Christie, the island`; contains_answer=`False`; exact_match=`False`

Canonical gold token alignment: `off the Devon coast of England` -> `[1847, 279, 59334, 13648, 315, 9448]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`641` `In`; open_book=`641` `In`; cad=`785` `The`; micd=`641` `In`
Gold token: `1847` `off`
#### z0 top-10 (score, probability)

- id=`641` token=`In` score=`46.5` probability=`0.99956938` [selected:closed_book]
- id=`785` token=`The` score=`38.75` probability=`0.00043055705`
- id=`9` token=`*` score=`29.5` probability=`4.138155e-08`
- id=`64110` token=`*"` score=`27.625` probability=`6.3460662e-09`
- id=`32603` token=`"In` score=`27.625` probability=`6.3460662e-09`
- id=`1` token=`"` score=`27.375` probability=`4.9423213e-09`
- id=`10022` token=`"The` score=`26.125` probability=`1.4159988e-09`
- id=`258` token=`in` score=`24.875` probability=`4.0569044e-10`
- id=`334` token=`**` score=`24.625` probability=`3.1595203e-10`
- id=`758` token=`ĠIn` score=`24.375` probability=`2.4606369e-10`
- Gold token `1847`: score=`5.03125`, probability=`9.7760553e-19` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`641` token=`In` score=`42.5` probability=`0.97068636` [selected:open_book]
- id=`785` token=`The` score=`39` probability=`0.029312188`
- id=`32603` token=`"In` score=`28.5` probability=`8.0715359e-07`
- id=`10022` token=`"The` score=`27.625` probability=`3.3647168e-07`
- id=`28715` token=`Based` score=`27.25` probability=`2.3125337e-07`
- id=`1` token=`"` score=`25.25` probability=`3.1296741e-08`
- id=`1782` token=`the` score=`24.625` probability=`1.6751938e-08`
- id=`258` token=`in` score=`24.375` probability=`1.3046423e-08`
- id=`334` token=`**` score=`22.625` probability=`2.2671283e-09`
- id=`3862` token=`There` score=`22.625` probability=`2.2671283e-09`
- Gold token `1847`: score=`7.625`, probability=`6.9351981e-16` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`45.75` probability=`0.99999161`
- id=`28715` token=`Based` score=`34` probability=`7.8892586e-06`
- id=`3862` token=`There` score=`31.125` probability=`4.4508152e-07`
- id=`4064` token=`None` score=`28.5` probability=`3.2241597e-08`
- id=`1` token=`"` score=`27.75` probability=`1.5229852e-08`
- id=`10022` token=`"The` score=`26.375` probability=`3.8507096e-09`
- id=`1986` token=`This` score=`25.875` probability=`2.3355734e-09`
- id=`641` token=`In` score=`25.5` probability=`1.6052146e-09`
- id=`2623` token=`Not` score=`24.625` probability=`6.6915299e-10`
- id=`576` token=`ĠThe` score=`24.125` probability=`4.0586181e-10`
- Gold token `1847`: score=`6.59375`, probability=`9.8776367e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`3118` token=`Ġbased` score=`10.625` probability=`0.0072716986`
- id=`66679` token=`_based` score=`10.375` probability=`0.0056632045`
- id=`70526` token=`-Th` score=`9.6875` probability=`0.0028476381`
- id=`29939` token=`based` score=`9.4375` probability=`0.0022177428`
- id=`20205` token=`ĠBased` score=`9.390625` probability=`0.0021161849`
- id=`28715` token=`Based` score=`9.375` probability=`0.0020833765`
- id=`104210` token=`åŁºäºİ` score=`9.140625` probability=`0.0016480865`
- id=`20340` token=`[T` score=`9.1328125` probability=`0.001635261`
- id=`32622` token=`[B` score=`9.078125` probability=`0.001548234`
- id=`18483` token=`[b` score=`9.0625` probability=`0.0015242308`
- Gold token `1847`: score=`2.59375`, probability=`2.3643312e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`758` token=`ĠIn` score=`17.84375` probability=`0.60169519`
- id=`641` token=`In` score=`17` probability=`0.25878588`
- id=`1243` token=`_in` score=`14.8125` probability=`0.029034971`
- id=`3419` token=`-in` score=`14.460938` probability=`0.020428653`
- id=`31500` token=`-In` score=`14.40625` probability=`0.01934146`
- id=`304` token=`Ġin` score=`14.078125` probability=`0.013931131`
- id=`65330` token=`>In` score=`13.40625` probability=`0.0071153256`
- id=`70167` token=`ĉIn` score=`13.078125` probability=`0.0051249768`
- id=`258` token=`in` score=`13.0625` probability=`0.0050455214`
- id=`131693` token=`ĠÄ°n` score=`12.351562` probability=`0.0024782768`
- Gold token `1847`: score=`1.03125`, probability=`3.0046962e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`785` token=`The` score=`39.25` probability=`0.64728076` [selected:cad]
- id=`641` token=`In` score=`38.5` probability=`0.30575378`
- id=`28715` token=`Based` score=`36.625` probability=`0.046888861`
- id=`32603` token=`"In` score=`29.375` probability=`3.3299268e-05`
- id=`10022` token=`"The` score=`29.125` probability=`2.5933496e-05`
- id=`1782` token=`the` score=`28.375` probability=`1.2250116e-05`
- id=`29939` token=`based` score=`27.1875` probability=`3.7360744e-06`
- id=`9064` token=`Where` score=`24.75` probability=`3.2645454e-07`
- id=`2870` token=`where` score=`24.125` probability=`1.7473852e-07`
- id=`16141` token=`Answer` score=`24` probability=`1.5420621e-07`
- Gold token `1847`: score=`10.21875`, probability=`1.5958094e-13` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`641` token=`In` score=`63.5` probability=`1` [selected:micd]
- id=`758` token=`ĠIn` score=`42.21875` probability=`5.7236169e-10`
- id=`32603` token=`"In` score=`39` probability=`2.2897348e-11`
- id=`1243` token=`_in` score=`38.1875` probability=`1.0160637e-11`
- id=`258` token=`in` score=`37.9375` probability=`7.9131119e-12`
- id=`304` token=`Ġin` score=`32.328125` probability=`2.8988564e-14`
- id=`65330` token=`>In` score=`32.28125` probability=`2.7661081e-14`
- id=`785` token=`The` score=`32` probability=`2.0879679e-14`
- id=`9` token=`*` score=`31.75` probability=`1.626111e-14`
- id=`86093` token=`InThe` score=`31.3125` probability=`1.0498962e-14`
- Gold token `1847`: score=`6.0625`, probability=`1.1355616e-25` (**not in top-k**)

### Decoding step 1

Selected: closed_book=`279` `Ġthe`; open_book=`353` `Ġ*`; cad=`12922` `Ġisland`; micd=`353` `Ġ*`
Gold token: `279` `Ġthe`
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`34.75` probability=`0.97611043` [selected:closed_book, gold]
- id=`353` token=`Ġ*` score=`31` probability=`0.022955917`
- id=`4598` token=`ĠAg` score=`27.75` probability=`0.0008900975`
- id=`91204` token=`Ġ*"` score=`24.375` probability=`3.0457462e-05`
- id=`330` token=`Ġ"` score=`23.125` probability=`8.7262088e-06`
- id=`3070` token=`Ġ**` score=`22` probability=`2.8329852e-06`
- id=`716` token=`Ġ_` score=`20.875` probability=`9.1973564e-07`
- id=`27586` token=`ĠArthur` score=`19.625` probability=`2.6350867e-07`
- id=`9042` token=`Ag` score=`18.125` probability=`5.8796733e-08`
- id=`22531` token=`Ġmystery` score=`18.125` probability=`5.8796733e-08`
- Gold token `279`: score=`34.75`, probability=`0.97611043`

#### zp top-10 (score, probability)

- id=`353` token=`Ġ*` score=`38.5` probability=`0.97841528` [selected:open_book]
- id=`330` token=`Ġ"` score=`34.25` probability=`0.013956344`
- id=`279` token=`Ġthe` score=`33.5` probability=`0.0065925103` [gold]
- id=`91204` token=`Ġ*"` score=`31.625` probability=`0.0010109942`
- id=`716` token=`Ġ_` score=`27.625` probability=`1.8517005e-05`
- id=`15630` token=`Ġ"*` score=`26.375` probability=`5.3052107e-06`
- id=`3070` token=`Ġ**` score=`24.625` probability=`9.2190738e-07`
- id=`1036` token=`ĠâĢľ` score=`21.375` probability=`3.5746228e-08`
- id=`4598` token=`ĠAg` score=`20.875` probability=`2.1681183e-08`
- id=`1597` token=`ĠAnd` score=`20.125` probability=`1.0241466e-08`
- Gold token `279`: score=`33.5`, probability=`0.0065925103`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`35` probability=`0.92211494` [gold]
- id=`353` token=`Ġ*` score=`32` probability=`0.0459094`
- id=`330` token=`Ġ"` score=`31.625` probability=`0.031553038`
- id=`91204` token=`Ġ*"` score=`27.25` probability=`0.00039719413`
- id=`4598` token=`ĠAg` score=`23.5` probability=`9.3411107e-06`
- id=`15630` token=`Ġ"*` score=`23.375` probability=`8.2435012e-06`
- id=`716` token=`Ġ_` score=`23.125` probability=`6.4200452e-06`
- id=`264` token=`Ġa` score=`20.75` probability=`5.9715723e-07`
- id=`1036` token=`ĠâĢľ` score=`19.25` probability=`1.3324379e-07`
- id=`1591` token=`Ġ""` score=`19` probability=`1.0377037e-07`
- Gold token `279`: score=`35`, probability=`0.92211494`

#### zp_minus_z0 top-10 (score, probability)

- id=`68367` token=`_then` score=`11.8125` probability=`0.040137873`
- id=`330` token=`Ġ"` score=`11.125` probability=`0.02018259`
- id=`65893` token=`Ġ"*"` score=`10.625` probability=`0.01224136`
- id=`61700` token=`anden` score=`10.53125` probability=`0.011145885`
- id=`13399` token=`Ġ"&` score=`10.40625` probability=`0.0098362088`
- id=`73833` token=`ĠOnes` score=`10.375` probability=`0.0095335805`
- id=`5005` token=`ĠThen` score=`10.289062` probability=`0.0087485052`
- id=`9817` token=`anda` score=`10.222656` probability=`0.0081864194`
- id=`22925` token=`ande` score=`10.109375` probability=`0.0073096497`
- id=`59311` token=`ĠBAB` score=`10.105469` probability=`0.0072811521`
- Gold token `279`: score=`-1.25`, probability=`8.5228076e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`72363` token=`ĠâĢĭâĢĭ` score=`8.609375` probability=`0.02122445`
- id=`110411` token=`çļĦæ¯įäº²` score=`7.84375` probability=`0.0098702861`
- id=`107152` token=`çļĦå¿ĥçĲĨ` score=`7.21875` probability=`0.0052831834`
- id=`109570` token=`çļĦéĤ£ç§į` score=`7.15625` probability=`0.0049630915`
- id=`131122` token=`ĠÐ¸Ð¼ÐµÐ½Ð½Ð¾` score=`7.09375` probability=`0.004662393`
- id=`39005` token=`*np` score=`7.078125` probability=`0.0045901093`
- id=`17160` token=`Ġ***` score=`7` probability=`0.0042451571`
- id=`140852` token=`Ð¸ÑĢÐ¾Ð²ÐºÐ¸` score=`6.765625` probability=`0.0033581957`
- id=`107802` token=`åŃĹä½ĵ` score=`6.71875` probability=`0.0032044127`
- id=`109406` token=`é¦ĸåħĪæĺ¯` score=`6.6796875` probability=`0.0030816536`
- Gold token `279`: score=`-1.5`, probability=`8.637552e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`46` probability=`0.65098451`
- id=`330` token=`Ġ"` score=`45.375` probability=`0.3484469`
- id=`91204` token=`Ġ*"` score=`38.875` probability=`0.00052386873`
- id=`15630` token=`Ġ"*` score=`36.25` probability=`3.7948923e-05`
- id=`716` token=`Ġ_` score=`34.375` probability=`5.8196559e-06`
- id=`279` token=`Ġthe` score=`32.25` probability=`6.9505878e-07` [gold]
- id=`1036` token=`ĠâĢľ` score=`30.75` probability=`1.5508858e-07`
- id=`1597` token=`ĠAnd` score=`29.5` probability=`4.4433621e-08`
- id=`3036` token=`And` score=`28.625` probability=`1.8522689e-08`
- id=`67961` token=`Ġ"**` score=`27.75` probability=`7.7214055e-09`
- Gold token `279`: score=`32.25`, probability=`6.9505878e-07`

#### MICD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`37.5` probability=`0.98570834` [selected:micd]
- id=`279` token=`Ġthe` score=`33.25` probability=`0.014060374` [gold]
- id=`91204` token=`Ġ*"` score=`28.75` probability=`0.00015619665`
- id=`3070` token=`Ġ**` score=`27.75` probability=`5.7461536e-05`
- id=`330` token=`Ġ"` score=`25.75` probability=`7.7765733e-06`
- id=`716` token=`Ġ_` score=`25.375` probability=`5.3447554e-06`
- id=`4598` token=`ĠAg` score=`25.125` probability=`4.1624997e-06`
- id=`17160` token=`Ġ***` score=`22.3125` probability=`2.4997754e-07`
- id=`22531` token=`Ġmystery` score=`19.5625` probability=`1.5980529e-08`
- id=`15630` token=`Ġ"*` score=`19.5` probability=`1.5012318e-08`
- Gold token `279`: score=`33.25`, probability=`0.014060374`

### Decoding step 2

Selected: closed_book=`11514` `Ġnovel`; open_book=`3036` `And`; cad=`304` `Ġin`; micd=`3036` `And`
Gold token: `59334` `ĠDevon`
#### z0 top-10 (score, probability)

- id=`3036` token=`And` score=`37.5` probability=`0.99999971`
- id=`437` token=`and` score=`21` probability=`6.8256014e-08`
- id=`1597` token=`ĠAnd` score=`21` probability=`6.8256014e-08`
- id=`45916` token=`"And` score=`20.75` probability=`5.3157837e-08`
- id=`12209` token=`Then` score=`20.5` probability=`4.1399365e-08`
- id=`785` token=`The` score=`19.75` probability=`1.9555675e-08`
- id=`1` token=`"` score=`18.75` probability=`7.194131e-09`
- id=`3976` token=`AND` score=`18.625` probability=`6.3487983e-09`
- id=`40498` token=`Andrew` score=`18.625` probability=`6.3487983e-09`
- id=`8378` token=`_and` score=`18` probability=`3.3982668e-09`
- Gold token `59334`: score=`-0.58203125`, probability=`2.8919038e-17` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`3036` token=`And` score=`35.75` probability=`0.99981623` [selected:open_book]
- id=`12209` token=`Then` score=`27.125` probability=`0.00017952721`
- id=`785` token=`The` score=`22.625` probability=`1.9943671e-06`
- id=`437` token=`and` score=`22.25` probability=`1.3707071e-06`
- id=`1597` token=`ĠAnd` score=`21.125` probability=`4.4500345e-07`
- id=`3862` token=`There` score=`20.625` probability=`2.6990824e-07`
- id=`16141` token=`Answer` score=`18.375` probability=`2.8448119e-08`
- id=`8378` token=`_and` score=`18.25` probability=`2.5105377e-08`
- id=`12522` token=`Once` score=`18` probability=`1.9552087e-08`
- id=`6` token=`'` score=`17.375` probability=`1.0465478e-08`
- Gold token `59334`: score=`-3.265625`, probability=`1.1367096e-17` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`3036` token=`And` score=`35.25` probability=`0.99996176`
- id=`12209` token=`Then` score=`25` probability=`3.5356149e-05`
- id=`437` token=`and` score=`22` probability=`1.760279e-06`
- id=`785` token=`The` score=`20.625` probability=`4.4506823e-07`
- id=`1597` token=`ĠAnd` score=`20.375` probability=`3.4661949e-07`
- id=`45916` token=`"And` score=`18.875` probability=`7.7341262e-08`
- id=`1` token=`"` score=`18.625` probability=`6.0233435e-08`
- id=`3976` token=`AND` score=`17.75` probability=`2.5109031e-08`
- id=`641` token=`In` score=`17.75` probability=`2.5109031e-08`
- id=`6` token=`'` score=`17.625` probability=`2.2158642e-08`
- Gold token `59334`: score=`-2.484375`, probability=`4.0940444e-17` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`114175` token=`æİĲ` score=`10.875` probability=`0.034895719`
- id=`8099` token=`Ġans` score=`9.828125` probability=`0.012249549`
- id=`101778` token=`åīĬ` score=`9.3164062` probability=`0.0073431683`
- id=`43579` token=`ĉans` score=`9.3125` probability=`0.00731454`
- id=`68367` token=`_then` score=`9.1875` probability=`0.0064550589`
- id=`22294` token=`Ġramp` score=`8.796875` probability=`0.0043677113`
- id=`133625` token=`ç«ĭãģ¦` score=`8.703125` probability=`0.0039768464`
- id=`596` token=`ans` score=`8.6855469` probability=`0.0039075517`
- id=`67752` token=`_ANS` score=`8.6367188` probability=`0.0037213366`
- id=`36233` token=`antics` score=`8.609375` probability=`0.0036209599`
- Gold token `59334`: score=`-2.6835938`, probability=`4.5117985e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`17389` token=`Ġsingles` score=`7.75` probability=`0.0035371379`
- id=`23787` token=`:NS` score=`6.7304688` probability=`0.001276072`
- id=`103719` token=`åĸĩ` score=`6.6875` probability=`0.0012224021`
- id=`113223` token=`æľĢåĲİä¸Ģä¸ª` score=`6.6254883` probability=`0.0011489014`
- id=`47295` token=`ĠLAST` score=`6.59375` probability=`0.0011130098`
- id=`1537` token=`Ġlast` score=`6.5625` probability=`0.0010787661`
- id=`7856` token=`ĠNE` score=`6.40625` probability=`0.00092271754`
- id=`26750` token=`Ġmutual` score=`6.3125` probability=`0.00084014388`
- id=`120613` token=`æ£Ĥ` score=`6.3046875` probability=`0.00083360583`
- id=`116011` token=`ç²īèī²` score=`6.1875` probability=`0.00074142437`
- Gold token `59334`: score=`-0.78125`, probability=`6.9755296e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`3036` token=`And` score=`34` probability=`0.56190537`
- id=`12209` token=`Then` score=`33.75` probability=`0.43761234`
- id=`3862` token=`There` score=`26.5625` probability=`0.00033082473`
- id=`785` token=`The` score=`25.5` probability=`0.00011432997`
- id=`437` token=`and` score=`23.5` probability=`1.5472879e-05`
- id=`16141` token=`Answer` score=`22.8125` probability=`7.780252e-06`
- id=`12522` token=`Once` score=`22.3125` probability=`4.7189614e-06`
- id=`5005` token=`ĠThen` score=`21.6875` probability=`2.525878e-06`
- id=`68367` token=`_then` score=`21.625` probability=`2.3728428e-06`
- id=`1597` token=`ĠAnd` score=`21.25` probability=`1.6308294e-06`
- Gold token `59334`: score=`-5.9492188`, probability=`2.5115274e-18` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`3036` token=`And` score=`38` probability=`0.99999952` [selected:micd]
- id=`12209` token=`Then` score=`22.625` probability=`2.1024328e-07`
- id=`1597` token=`ĠAnd` score=`21.75` probability=`8.764244e-08`
- id=`785` token=`The` score=`21.75` probability=`8.764244e-08`
- id=`437` token=`and` score=`21.25` probability=`5.3157827e-08`
- id=`8378` token=`_and` score=`20` probability=`1.5229972e-08`
- id=`3862` token=`There` score=`19.0625` probability=`5.9641429e-09`
- id=`45916` token=`"And` score=`19` probability=`5.6027937e-09`
- id=`3976` token=`AND` score=`18.125` probability=`2.3355919e-09`
- id=`71486` token=`Alright` score=`18` probability=`2.0611526e-09`
- Gold token `59334`: score=`-1.3632812`, probability=`8.0305253e-18` (**not in top-k**)

### Decoding step 3

Selected: closed_book=`353` `Ġ*`; open_book=`5005` `ĠThen`; cad=`353` `Ġ*`; micd=`5005` `ĠThen`
Gold token: `13648` `Ġcoast`
#### z0 top-10 (score, probability)

- id=`5005` token=`ĠThen` score=`44` probability=`0.99999956`
- id=`12209` token=`Then` score=`29.125` probability=`3.4663259e-07`
- id=`1221` token=`Ġthen` score=`27.75` probability=`8.7642444e-08`
- id=`68367` token=`_then` score=`23.625` probability=`1.4166082e-09`
- id=`24117` token=`ĠTHEN` score=`20.25` probability=`4.8473666e-11`
- id=`3197` token=`ĠWhen` score=`20` probability=`3.7751329e-11`
- id=`97965` token=`.Then` score=`19.875` probability=`3.3315431e-11`
- id=`9646` token=`ĠOnce` score=`18.875` probability=`1.2256062e-11`
- id=`17375` token=`ĠFinally` score=`18.625` probability=`9.5450308e-12`
- id=`5692` token=`ĠHere` score=`17.875` probability=`4.5087533e-12`
- Gold token `13648`: score=`-8.625`, probability=`1.3971811e-23` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`5005` token=`ĠThen` score=`44.5` probability=`0.99999667` [selected:open_book]
- id=`12209` token=`Then` score=`31.625` probability=`2.5612803e-06`
- id=`1221` token=`Ġthen` score=`30.375` probability=`7.3381908e-07`
- id=`68367` token=`_then` score=`27.125` probability=`2.8453253e-08`
- id=`97965` token=`.Then` score=`24.625` probability=`2.3355853e-09`
- id=`24117` token=`ĠTHEN` score=`23.25` probability=`5.9052844e-10`
- id=`2619` token=`ĠThere` score=`21.5` probability=`1.0261845e-10`
- id=`138265` token=`ĠÐ·Ð°ÑĤÐµÐ¼` score=`20.875` probability=`5.4927701e-11`
- id=`17375` token=`ĠFinally` score=`20.375` probability=`3.3315335e-11`
- id=`3391` token=`then` score=`19.125` probability=`9.5450032e-12`
- Gold token `13648`: score=`-9.3125`, probability=`4.2611493e-24` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`5005` token=`ĠThen` score=`45.75` probability=`0.9999981`
- id=`1221` token=`Ġthen` score=`32` probability=`1.067702e-06`
- id=`12209` token=`Then` score=`31.75` probability=`8.3152714e-07`
- id=`68367` token=`_then` score=`25.75` probability=`2.0611497e-09`
- id=`24117` token=`ĠTHEN` score=`23.5` probability=`2.1724358e-10`
- id=`97965` token=`.Then` score=`22.5` probability=`7.9919447e-11`
- id=`4695` token=`ĠNow` score=`20.75` probability=`1.3887917e-11`
- id=`9646` token=`ĠOnce` score=`20.625` probability=`1.2256044e-11`
- id=`17375` token=`ĠFinally` score=`20.5` probability=`1.0815921e-11`
- id=`3197` token=`ĠWhen` score=`19` probability=`2.4133582e-12`
- Gold token `13648`: score=`-8.9375`, probability=`1.7763138e-24` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`120075` token=`éĥ¦` score=`10.40332` probability=`0.015201418`
- id=`75693` token=`(today` score=`9.53125` probability=`0.0063554861`
- id=`18532` token=`there` score=`9.3945312` probability=`0.0055433535`
- id=`40262` token=`ĠTODAY` score=`8.828125` probability=`0.0031461938`
- id=`96640` token=`Liquid` score=`8.625` probability=`0.0025678485`
- id=`107647` token=`çŁ£` score=`8.375` probability=`0.0019998424`
- id=`113877` token=`åīįèº«` score=`8.328125` probability=`0.001908263`
- id=`61107` token=`ĠTHERE` score=`8.25` probability=`0.0017648548`
- id=`34209` token=`Ġhey` score=`8.234375` probability=`0.0017374932`
- id=`41258` token=`ĠLiquid` score=`8.15625` probability=`0.0016069185`
- Gold token `13648`: score=`-0.6875`, probability=`2.318473e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`68118` token=`thermal` score=`6.875` probability=`0.0016708876`
- id=`109213` token=`æĥłæ°ĳ` score=`6.4609375` probability=`0.0011043893`
- id=`97666` token=`Ġhysteria` score=`6.4375` probability=`0.0010788061`
- id=`75163` token=`ĠTrem` score=`6.40625` probability=`0.0010456148`
- id=`102341` token=`èİ²` score=`6.2304688` probability=`0.00087706317`
- id=`54627` token=`HING` score=`6.1875` probability=`0.00084017506`
- id=`86972` token=`ĠlastIndex` score=`6.09375` probability=`0.00076498809`
- id=`81488` token=`_TRAIN` score=`6.0625` probability=`0.00074145189`
- id=`31711` token=`ĠTObject` score=`6.0058594` probability=`0.00070062279`
- id=`120075` token=`éĥ¦` score=`5.9033203` probability=`0.00063234212`
- Gold token `13648`: score=`-0.375`, probability=`1.1866216e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`5005` token=`ĠThen` score=`45` probability=`0.99997418`
- id=`12209` token=`Then` score=`34.125` probability=`1.8925018e-05`
- id=`1221` token=`Ġthen` score=`33` probability=`6.1440537e-06`
- id=`68367` token=`_then` score=`30.625` probability=`5.7148602e-07`
- id=`97965` token=`.Then` score=`29.375` probability=`1.6373348e-07`
- id=`24117` token=`ĠTHEN` score=`26.25` probability=`7.1939473e-09`
- id=`2619` token=`ĠThere` score=`26.125` probability=`6.3486362e-09`
- id=`138265` token=`ĠÐ·Ð°ÑĤÐµÐ¼` score=`25.25` probability=`2.6465053e-09`
- id=`24620` token=`.then` score=`24.75` probability=`1.6051866e-09`
- id=`3391` token=`then` score=`24.25` probability=`9.7359489e-10`
- Gold token `13648`: score=`-10`, probability=`1.2995479e-24` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`5005` token=`ĠThen` score=`42.75` probability=`0.99999885` [selected:micd]
- id=`12209` token=`Then` score=`29` probability=`1.0677028e-06`
- id=`1221` token=`Ġthen` score=`26.125` probability=`6.0235669e-08`
- id=`68367` token=`_then` score=`25` probability=`1.9555659e-08`
- id=`97965` token=`.Then` score=`22` probability=`9.7361891e-10`
- id=`24117` token=`ĠTHEN` score=`20` probability=`1.3176499e-10`
- id=`2619` token=`ĠThere` score=`19.5` probability=`7.9919507e-11`
- id=`3197` token=`ĠWhen` score=`18.625` probability=`3.3315407e-11`
- id=`17375` token=`ĠFinally` score=`18.5` probability=`2.9400744e-11`
- id=`138265` token=`ĠÐ·Ð°ÑĤÐµÐ¼` score=`18.375` probability=`2.5946065e-11`
- Gold token `13648`: score=`-9`, probability=`3.3516608e-23` (**not in top-k**)

### Decoding step 4

Selected: closed_book=`3036` `And`; open_book=`2619` `ĠThere`; cad=`3036` `And`; micd=`2619` `ĠThere`
Gold token: `315` `Ġof`
#### z0 top-10 (score, probability)

- id=`2619` token=`ĠThere` score=`40.75` probability=`0.99999971`
- id=`3862` token=`There` score=`25.625` probability=`2.6995777e-07`
- id=`2240` token=`ĠNone` score=`22.375` probability=`1.0467399e-08`
- id=`52307` token=`.There` score=`20.875` probability=`2.3355924e-09`
- id=`2379` token=`ĠThey` score=`20.625` probability=`1.8189612e-09`
- id=`2308` token=`ĠNo` score=`20.625` probability=`1.8189612e-09`
- id=`1112` token=`...` score=`19.75` probability=`7.5825582e-10`
- id=`10967` token=`ĠWhere` score=`18.875` probability=`3.1608805e-10`
- id=`2009` token=`ĠAll` score=`17.625` probability=`9.0560744e-11`
- id=`1052` token=`Ġthere` score=`17.5` probability=`7.9919576e-11`
- Gold token `315`: score=`6.9375`, probability=`2.0673676e-15` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`2619` token=`ĠThere` score=`40.25` probability=`0.99999962` [selected:open_book]
- id=`3862` token=`There` score=`25.375` probability=`3.4663261e-07`
- id=`2379` token=`ĠThey` score=`22` probability=`1.1861116e-08`
- id=`2240` token=`ĠNone` score=`21.25` probability=`5.6027943e-09`
- id=`1205` token=`ĠWe` score=`20.875` probability=`3.8507405e-09`
- id=`52307` token=`.There` score=`20.75` probability=`3.3982665e-09`
- id=`38970` token=`ĠWere` score=`19.875` probability=`1.4166083e-09`
- id=`10967` token=`ĠWhere` score=`19` probability=`5.9053018e-10`
- id=`1112` token=`...` score=`18.375` probability=`3.1608803e-10`
- id=`3776` token=`ĠOne` score=`18.25` probability=`2.789467e-10`
- Gold token `315`: score=`7.5625`, probability=`6.36794e-15` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`2619` token=`ĠThere` score=`40.75` probability=`0.99999975`
- id=`3862` token=`There` score=`24.375` probability=`7.73442e-08`
- id=`2379` token=`ĠThey` score=`24.25` probability=`6.8256017e-08`
- id=`2240` token=`ĠNone` score=`24.125` probability=`6.0235724e-08`
- id=`1205` token=`ĠWe` score=`23.125` probability=`2.2159484e-08`
- id=`12064` token=`ĠNothing` score=`21.75` probability=`5.6027951e-09`
- id=`2308` token=`ĠNo` score=`21.625` probability=`4.9444493e-09`
- id=`38970` token=`ĠWere` score=`21.25` probability=`3.398267e-09`
- id=`10967` token=`ĠWhere` score=`20.25` probability=`1.2501526e-09`
- id=`52307` token=`.There` score=`19.75` probability=`7.5825586e-10`
- Gold token `315`: score=`8.25`, probability=`7.6812028e-15` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`45258` token=`auen` score=`5.625` probability=`0.00047495191`
- id=`89149` token=`Ġjugg` score=`5.5` probability=`0.00041914359`
- id=`68558` token=`HELL` score=`5.46875` probability=`0.0004062479`
- id=`114917` token=`äººæŃ»äº¡` score=`5.34375` probability=`0.00035851251`
- id=`9043` token=`ĠTwo` score=`5.3125` probability=`0.00034748224`
- id=`114074` token=`èº«äº¡` score=`5.265625` probability=`0.00033156987`
- id=`32467` token=`assis` score=`5.25` probability=`0.00032642936`
- id=`101494` token=`èĴ¸` score=`5.21875` probability=`0.00031638618`
- id=`23241` token=`_two` score=`5.15625` probability=`0.00029721731`
- id=`40929` token=`awan` score=`5.1484375` probability=`0.00029490435`
- Gold token `315`: score=`0.625`, probability=`3.2002008e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`59935` token=`Ġaffidavit` score=`4.25` probability=`0.00042101093`
- id=`115572` token=`å¿ĥè¡Ģ` score=`4.1777344` probability=`0.00039165963`
- id=`101818` token=`åĸī` score=`4.125` probability=`0.00037154084`
- id=`52350` token=`xec` score=`4` probability=`0.00032788364`
- id=`9264` token=`xFF` score=`3.953125` probability=`0.00031286876`
- id=`1115` token=`Ġ<<` score=`3.859375` probability=`0.00028487025`
- id=`85298` token=`]|[` score=`3.78125` probability=`0.00026346191`
- id=`75241` token=`Ġ***Ċ` score=`3.7734375` probability=`0.00026141163`
- id=`82989` token=`_Two` score=`3.703125` probability=`0.00024366243`
- id=`90006` token=`ĠTHAN` score=`3.6875` probability=`0.0002398848`
- Gold token `315`: score=`-0.6875`, probability=`3.019704e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`2619` token=`ĠThere` score=`39.75` probability=`0.99999917`
- id=`3862` token=`There` score=`25.125` probability=`4.4508488e-07`
- id=`1205` token=`ĠWe` score=`24.375` probability=`2.1024321e-07`
- id=`2379` token=`ĠThey` score=`23.375` probability=`7.7344154e-08`
- id=`38970` token=`ĠWere` score=`22.625` probability=`3.6534792e-08`
- id=`9043` token=`ĠTwo` score=`22.1875` probability=`2.3588634e-08`
- id=`14513` token=`ĠThree` score=`21.8125` probability=`1.6212216e-08`
- id=`52307` token=`.There` score=`20.625` probability=`4.9444464e-09`
- id=`3776` token=`ĠOne` score=`20.375` probability=`3.8507387e-09`
- id=`2240` token=`ĠNone` score=`20.125` probability=`2.9989583e-09`
- Gold token `315`: score=`8.1875`, probability=`1.9614627e-14` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`2619` token=`ĠThere` score=`40.25` probability=`0.99999878` [selected:micd]
- id=`3862` token=`There` score=`26.625` probability=`1.2098657e-06`
- id=`52307` token=`.There` score=`21.875` probability=`1.0467389e-08`
- id=`1112` token=`...` score=`19.875` probability=`1.4166071e-09`
- id=`2240` token=`ĠNone` score=`19.5` probability=`9.7361884e-10`
- id=`2379` token=`ĠThey` score=`18.375` probability=`3.1608776e-10`
- id=`2009` token=`ĠAll` score=`17.625` probability=`1.4930928e-10`
- id=`10967` token=`ĠWhere` score=`17.625` probability=`1.4930928e-10`
- id=`4102` token=`Âł` score=`16.1875` probability=`3.5464064e-11`
- id=`220` token=`Ġ` score=`16.125` probability=`3.3315405e-11`
- Gold token `315`: score=`6.25`, probability=`1.7139063e-15` (**not in top-k**)

### Decoding step 5

Selected: closed_book=`5005` `ĠThen`; open_book=`38970` `ĠWere`; cad=`5005` `ĠThen`; micd=`38970` `ĠWere`
Gold token: `9448` `ĠEngland`
#### z0 top-10 (score, probability)

- id=`38970` token=`ĠWere` score=`42.25` probability=`0.99987591`
- id=`88453` token=`Were` score=`33.25` probability=`0.00012339449`
- id=`1033` token=`Ġwere` score=`27.75` probability=`5.0428508e-07`
- id=`2240` token=`ĠNone` score=`26.75` probability=`1.8551611e-07`
- id=`14804` token=`ĠWas` score=`22.75` probability=`3.3978461e-09`
- id=`129482` token=`ĠÐ±ÑĭÐ»Ð¸` score=`22.5` probability=`2.6462452e-09`
- id=`26717` token=`(None` score=`21.75` probability=`1.2499977e-09`
- id=`4841` token=`ĠWill` score=`20.625` probability=`4.0581485e-10`
- id=`2619` token=`ĠThere` score=`19.5` probability=`1.3174879e-10`
- id=`10967` token=`ĠWhere` score=`19.25` probability=`1.0260606e-10`
- Gold token `9448`: score=`0.017333984`, probability=`4.5554606e-19` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`38970` token=`ĠWere` score=`41.75` probability=`0.99990317` [selected:open_book]
- id=`88453` token=`Were` score=`32.5` probability=`9.6102346e-05`
- id=`2240` token=`ĠNone` score=`26.875` probability=`3.4659918e-07`
- id=`1033` token=`Ġwere` score=`26.75` probability=`3.058727e-07`
- id=`14804` token=`ĠWas` score=`25.25` probability=`6.8249425e-08`
- id=`129482` token=`ĠÐ±ÑĭÐ»Ð¸` score=`22.25` probability=`3.3979388e-09`
- id=`26717` token=`(None` score=`21.875` probability=`2.3353669e-09`
- id=`2308` token=`ĠNo` score=`19.75` probability=`2.789198e-10`
- id=`12064` token=`ĠNothing` score=`19.25` probability=`1.6917341e-10`
- id=`53759` token=`ĠWent` score=`19.125` probability=`1.4929501e-10`
- Gold token `9448`: score=`0.090332031`, probability=`8.0796775e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`38970` token=`ĠWere` score=`42.75` probability=`0.99995402`
- id=`88453` token=`Were` score=`32.75` probability=`4.5397842e-05`
- id=`1033` token=`Ġwere` score=`27.625` probability=`2.6994544e-07`
- id=`14804` token=`ĠWas` score=`27.125` probability=`1.6373018e-07`
- id=`2240` token=`ĠNone` score=`27` probability=`1.4449138e-07`
- id=`129482` token=`ĠÐ±ÑĭÐ»Ð¸` score=`22.625` probability=`1.8188781e-09`
- id=`26717` token=`(None` score=`21.375` probability=`5.2111729e-10`
- id=`4841` token=`ĠWill` score=`20.5` probability=`2.17234e-10`
- id=`53759` token=`ĠWent` score=`20.125` probability=`1.493026e-10`
- id=`18885` token=`ĠWould` score=`19.625` probability=`9.0556606e-11`
- Gold token `9448`: score=`0.72265625`, probability=`5.5941815e-19` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`105468` token=`æĹłå¥Ī` score=`5.6484375` probability=`0.00065199786`
- id=`30313` token=`inspace` score=`5.234375` probability=`0.00043094427`
- id=`65206` token=`Ġvolcano` score=`4.96875` probability=`0.00033041644`
- id=`114805` token=`æĹłç¼ĺ` score=`4.921875` probability=`0.00031528557`
- id=`111196` token=`è¿Ľåĩº` score=`4.9003906` probability=`0.0003085841`
- id=`115615` token=`çģ«çĥ§` score=`4.78125` probability=`0.00027392485`
- id=`95396` token=`_stuff` score=`4.75` probability=`0.00026549707`
- id=`16721` token=`Ġvisiting` score=`4.6875` probability=`0.00024941141`
- id=`78620` token=`.removeAttribute` score=`4.65625` probability=`0.00024173783`
- id=`45754` token=`ĠAnimator` score=`4.640625` probability=`0.00023799003`
- Gold token `9448`: score=`0.072998047`, probability=`2.4709479e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`109490` token=`çĶļä¹Ī` score=`4.1367188` probability=`0.00020703954`
- id=`77739` token=`ĠRESERVED` score=`4.0625` probability=`0.0001922297`
- id=`52236` token=`Ġubiqu` score=`3.875` probability=`0.00015936402`
- id=`49713` token=`vat` score=`3.8125` probability=`0.00014970864`
- id=`104389` token=`äººå®¶` score=`3.765625` probability=`0.00014285299`
- id=`42405` token=`vb` score=`3.7109375` probability=`0.00013525049`
- id=`26461` token=`ĠUb` score=`3.6875` probability=`0.00013211741`
- id=`127990` token=`Ã©v` score=`3.6875` probability=`0.00013211741`
- id=`44675` token=`vic` score=`3.6875` probability=`0.00013211741`
- id=`17910` token=`Ġub` score=`3.6328125` probability=`0.00012508625`
- Gold token `9448`: score=`-0.63232422`, probability=`1.7574551e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`38970` token=`ĠWere` score=`41.25` probability=`0.99992294`
- id=`88453` token=`Were` score=`31.75` probability=`7.4846062e-05`
- id=`14804` token=`ĠWas` score=`27.75` probability=`1.3708534e-06`
- id=`2240` token=`ĠNone` score=`27` probability=`6.4754531e-07`
- id=`1033` token=`Ġwere` score=`25.75` probability=`1.8552484e-07`
- id=`26717` token=`(None` score=`22` probability=`4.363126e-09`
- id=`129482` token=`ĠÐ±ÑĭÐ»Ð¸` score=`22` probability=`4.363126e-09`
- id=`2308` token=`ĠNo` score=`21` probability=`1.6051043e-09`
- id=`36458` token=`ĠNobody` score=`20.6875` probability=`1.1743194e-09`
- id=`12064` token=`ĠNothing` score=`20.625` probability=`1.103171e-09`
- Gold token `9448`: score=`0.16333008`, probability=`1.4330208e-18` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`38970` token=`ĠWere` score=`41.25` probability=`0.99973778` [selected:micd]
- id=`88453` token=`Were` score=`33` probability=`0.00026119005`
- id=`1033` token=`Ġwere` score=`26.875` probability=`5.7135091e-07`
- id=`2240` token=`ĠNone` score=`26.625` probability=`4.4496854e-07`
- id=`26717` token=`(None` score=`22.25` probability=`5.6013273e-09`
- id=`129482` token=`ĠÐ±ÑĭÐ»Ð¸` score=`22.125` probability=`4.943154e-09`
- id=`14804` token=`ĠWas` score=`20.875` probability=`1.4162373e-09`
- id=`12064` token=`ĠNothing` score=`20` probability=`5.9037555e-10`
- id=`10967` token=`ĠWhere` score=`19.125` probability=`2.4610514e-10`
- id=`2308` token=`ĠNo` score=`19` probability=`2.1718703e-10`
- Gold token `9448`: score=`-0.61499023`, probability=`6.5788784e-19` (**not in top-k**)

### Decoding step 6

Selected: closed_book=`2619` `ĠThere`; open_book=`2240` `ĠNone`; cad=`2619` `ĠThere`; micd=`2240` `ĠNone`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2240` token=`ĠNone` score=`50.25` probability=`0.99999916`
- id=`4064` token=`None` score=`36.25` probability=`8.3152802e-07`
- id=`26717` token=`(None` score=`30.875` probability=`3.8507387e-09`
- id=`18475` token=`.None` score=`29.125` probability=`6.6915805e-10`
- id=`52523` token=`_None` score=`29` probability=`5.9052991e-10`
- id=`84754` token=`ĉNone` score=`28.75` probability=`4.5990515e-10`
- id=`31488` token=`_none` score=`28.25` probability=`2.7894658e-10`
- id=`66634` token=`,None` score=`27.25` probability=`1.0261871e-10`
- id=`42869` token=`ĠNONE` score=`26.75` probability=`6.2241394e-11`
- id=`14904` token=`_NONE` score=`26.75` probability=`6.2241394e-11`

#### zp top-10 (score, probability)

- id=`2240` token=`ĠNone` score=`51` probability=`0.99999949` [selected:open_book]
- id=`4064` token=`None` score=`36.5` probability=`5.043474e-07`
- id=`26717` token=`(None` score=`31.75` probability=`4.36346e-09`
- id=`52523` token=`_None` score=`31` probability=`2.0611526e-09`
- id=`18475` token=`.None` score=`30.375` probability=`1.1032555e-09`
- id=`84754` token=`ĉNone` score=`30.25` probability=`9.7361953e-10`
- id=`37066` token=`ĠNine` score=`29` probability=`2.7894667e-10`
- id=`31488` token=`_none` score=`28.875` probability=`2.4616957e-10`
- id=`66634` token=`,None` score=`28.375` probability=`1.4930939e-10`
- id=`14904` token=`_NONE` score=`27.75` probability=`7.9919558e-11`

#### zm top-10 (score, probability)

- id=`2240` token=`ĠNone` score=`50.5` probability=`0.99999949`
- id=`4064` token=`None` score=`36` probability=`5.043474e-07`
- id=`26717` token=`(None` score=`31.5` probability=`5.6027936e-09`
- id=`52523` token=`_None` score=`30.5` probability=`2.0611526e-09`
- id=`18475` token=`.None` score=`29.125` probability=`5.2114098e-10`
- id=`84754` token=`ĉNone` score=`29` probability=`4.599053e-10`
- id=`31488` token=`_none` score=`28` probability=`1.6918971e-10`
- id=`37066` token=`ĠNine` score=`27.625` probability=`1.1628227e-10`
- id=`66634` token=`,None` score=`27.375` probability=`9.0560723e-11`
- id=`14904` token=`_NONE` score=`27.25` probability=`7.9919558e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`101790` token=`èĥĢ` score=`4.5234375` probability=`0.00024714728`
- id=`92818` token=`ĠClamp` score=`4.328125` probability=`0.00020329781`
- id=`10701` token=`friend` score=`4.25` probability=`0.00018801974`
- id=`105665` token=`ä½łè¯´` score=`4.21875` probability=`0.00018223498`
- id=`95164` token=`Ġconforms` score=`4.15625` probability=`0.00017119392`
- id=`96937` token=`antasy` score=`4.125` probability=`0.00016592684`
- id=`108166` token=`æĪĳçľĭ` score=`4.125` probability=`0.00016592684`
- id=`109138` token=`æĿĳåŃĲ` score=`4.09375` probability=`0.0001608218`
- id=`27689` token=`atings` score=`4.0625` probability=`0.00015587384`
- id=`88800` token=`ĠNeedle` score=`4.0625` probability=`0.00015587384`

#### zp_minus_zm top-10 (score, probability)

- id=`107280` token=`åįĹåĮĹ` score=`3.625` probability=`0.00015636368`
- id=`106175` token=`æŀģä¸º` score=`3.4375` probability=`0.00012963004`
- id=`13207` token=`Ġdire` score=`3.40625` probability=`0.00012564174`
- id=`39843` token=`Ġnails` score=`3.3125` probability=`0.00011439811`
- id=`26204` token=`Ġwings` score=`3.28125` probability=`0.00011087845`
- id=`85189` token=`Ġnrows` score=`3.25` probability=`0.00010746708`
- id=`109579` token=`çºµæ¨ª` score=`3.203125` probability=`0.0001025458`
- id=`5135` token=`Ġsoon` score=`3.1875` probability=`0.00010095598`
- id=`105307` token=`å°ļæľª` score=`3.1875` probability=`0.00010095598`
- id=`2581` token=`Ġnever` score=`3.1679688` probability=`9.9003312e-05`

#### CAD top-10 (score, probability)

- id=`2240` token=`ĠNone` score=`51.75` probability=`0.99999968`
- id=`4064` token=`None` score=`36.75` probability=`3.0590222e-07`
- id=`52523` token=`_None` score=`33` probability=`7.1941307e-09`
- id=`26717` token=`(None` score=`32.625` probability=`4.9444489e-09`
- id=`84754` token=`ĉNone` score=`31.75` probability=`2.061153e-09`
- id=`18475` token=`.None` score=`31.625` probability=`1.8189611e-09`
- id=`37066` token=`ĠNine` score=`31.5` probability=`1.6052275e-09`
- id=`31488` token=`_none` score=`29.5` probability=`2.1724392e-10`
- id=`66634` token=`,None` score=`29.5` probability=`2.1724392e-10`
- id=`14904` token=`_NONE` score=`28.75` probability=`1.0261876e-10`

#### MICD top-10 (score, probability)

- id=`2240` token=`ĠNone` score=`50.75` probability=`0.99999916` [selected:micd]
- id=`4064` token=`None` score=`36.75` probability=`8.3152802e-07`
- id=`26717` token=`(None` score=`31.125` probability=`2.9989583e-09`
- id=`18475` token=`.None` score=`30.375` probability=`1.4166076e-09`
- id=`84754` token=`ĉNone` score=`30` probability=`9.7361922e-10`
- id=`52523` token=`_None` score=`29.5` probability=`5.905299e-10`
- id=`31488` token=`_none` score=`29.125` probability=`4.0586487e-10`
- id=`66634` token=`,None` score=`28.25` probability=`1.6918965e-10`
- id=`37066` token=`ĠNine` score=`27.875` probability=`1.1628223e-10`
- id=`42869` token=`ĠNONE` score=`27.375` probability=`7.0528739e-11`

### Decoding step 7

Selected: closed_book=`38970` `ĠWere`; open_book=`12314` `*,`; cad=`38970` `ĠWere`; micd=`9` `*`
Gold token: null
#### z0 top-10 (score, probability)

- id=`9` token=`*` score=`55.25` probability=`0.95257409`
- id=`12314` token=`*,` score=`52.25` probability=`0.047425871`
- id=`28007` token=`,*` score=`38.25` probability=`3.9435974e-08`
- id=`19922` token=`*.` score=`29.875` probability=`9.0923529e-12`
- id=`353` token=`Ġ*` score=`29.25` probability=`4.8667858e-12`
- id=`79305` token=`*',` score=`28.5` probability=`2.2989068e-12`
- id=`80103` token=`*:` score=`27` probability=`5.1295545e-13`
- id=`334` token=`**` score=`26.875` probability=`4.526816e-13`
- id=`6599` token=`*(` score=`26.875` probability=`4.526816e-13`
- id=`97219` token=`**,` score=`26.625` probability=`3.5254878e-13`

#### zp top-10 (score, probability)

- id=`12314` token=`*,` score=`56.5` probability=`0.92414175` [selected:open_book]
- id=`9` token=`*` score=`54` probability=`0.075858174`
- id=`28007` token=`,*` score=`40.25` probability=`8.0994076e-08`
- id=`19922` token=`*.` score=`32.25` probability=`2.7170486e-11`
- id=`79305` token=`*',` score=`30.5` probability=`4.7215225e-12`
- id=`80103` token=`*:` score=`30` probability=`2.8637481e-12`
- id=`52816` token=`.*,` score=`29.375` probability=`1.5328539e-12`
- id=`11777` token=`Ġ*,` score=`28.875` probability=`9.297229e-13`
- id=`353` token=`Ġ*` score=`28` probability=`3.8756616e-13`
- id=`6599` token=`*(` score=`27.625` probability=`2.6637007e-13`

#### zm top-10 (score, probability)

- id=`9` token=`*` score=`50` probability=`0.62245908`
- id=`12314` token=`*,` score=`49.5` probability=`0.37754052`
- id=`28007` token=`,*` score=`35.75` probability=`4.0310152e-07`
- id=`19922` token=`*.` score=`27.375` probability=`9.2939034e-11`
- id=`79305` token=`*',` score=`26.125` probability=`2.6627479e-11`
- id=`80103` token=`*:` score=`26` probability=`2.3498668e-11`
- id=`52816` token=`.*,` score=`26` probability=`2.3498668e-11`
- id=`353` token=`Ġ*` score=`24.75` probability=`6.732481e-12`
- id=`54280` token=`*[` score=`24.625` probability=`5.9413937e-12`
- id=`6599` token=`*(` score=`24.25` probability=`4.0834562e-12`

#### zp_minus_z0 top-10 (score, probability)

- id=`99695` token=`æģ¶` score=`6.375` probability=`0.00063178618`
- id=`107646` token=`åĲİåĨį` score=`6.0859375` probability=`0.00047318598`
- id=`108939` token=`åľ¨è¿Ļç§į` score=`6.0625` probability=`0.00046222464`
- id=`100137` token=`è¿Ļç§į` score=`5.984375` probability=`0.00042748791`
- id=`106334` token=`è¿Ļç§įæĥħåĨµ` score=`5.78125` probability=`0.00034890546`
- id=`18532` token=`there` score=`5.71875` probability=`0.00032776635`
- id=`8826` token=`Ġregarding` score=`5.703125` probability=`0.0003226848`
- id=`111673` token=`å¾Ĺå¤ª` score=`5.6484375` probability=`0.00030551183`
- id=`104326` token=`æİ¥ä¸ĭæĿ¥` score=`5.5859375` probability=`0.00028700181`
- id=`14445` token=`_pair` score=`5.5625` probability=`0.00028035342`

#### zp_minus_zm top-10 (score, probability)

- id=`12314` token=`*,` score=`7` probability=`0.0074625897`
- id=`1780` token=`ween` score=`5.6796875` probability=`0.0019928983`
- id=`4609` token=`Ġ(*` score=`5.25` probability=`0.0012968036`
- id=`11777` token=`Ġ*,` score=`5.125` probability=`0.0011444252`
- id=`97932` token=`Ġ*[` score=`5.0625` probability=`0.001075088`
- id=`15507` token=`.should` score=`4.9619141` probability=`0.00097221002`
- id=`19922` token=`*.` score=`4.875` probability=`0.00089127924`
- id=`4319` token=`Ġ('` score=`4.859375` probability=`0.00087746124`
- id=`12861` token=`Ġ*(` score=`4.8125` probability=`0.00083727936`
- id=`508` token=`Ġ[` score=`4.8125` probability=`0.00083727936`

#### CAD top-10 (score, probability)

- id=`12314` token=`*,` score=`60.75` probability=`0.99966464`
- id=`9` token=`*` score=`52.75` probability=`0.00033535013`
- id=`28007` token=`,*` score=`42.25` probability=`9.2343518e-09`
- id=`19922` token=`*.` score=`34.625` probability=`4.5072432e-12`
- id=`52816` token=`.*,` score=`33.625` probability=`1.6581221e-12`
- id=`80103` token=`*:` score=`33` probability=`8.8752881e-13`
- id=`11777` token=`Ġ*,` score=`32.625` probability=`6.0998903e-13`
- id=`79305` token=`*',` score=`32.5` probability=`5.3831343e-13`
- id=`54280` token=`*[` score=`29.5` probability=`2.6801048e-14`
- id=`6599` token=`*(` score=`28.375` probability=`8.7010263e-15`

#### MICD top-10 (score, probability)

- id=`12314` token=`*,` score=`59.25` probability=`0.49999998`
- id=`9` token=`*` score=`59.25` probability=`0.49999998` [selected:micd]
- id=`28007` token=`,*` score=`42.75` probability=`3.4128016e-08`
- id=`19922` token=`*.` score=`34.75` probability=`1.1448674e-11`
- id=`79305` token=`*',` score=`32.875` probability=`1.755711e-12`
- id=`353` token=`Ġ*` score=`32.5` probability=`1.2066813e-12`
- id=`80103` token=`*:` score=`31` probability=`2.69247e-13`
- id=`6599` token=`*(` score=`30.25` probability=`1.2718328e-13`
- id=`11777` token=`Ġ*,` score=`30.25` probability=`1.2718328e-13`
- id=`97219` token=`**,` score=`30` probability=`9.9050437e-14`

### Decoding step 8

Selected: closed_book=`2240` `ĠNone`; open_book=`279` `Ġthe`; cad=`2240` `ĠNone`; micd=`553` `Ġby`
Gold token: null
#### z0 top-10 (score, probability)

- id=`553` token=`Ġby` score=`44.5` probability=`0.99999622`
- id=`320` token=`Ġ(` score=`32` probability=`3.7266391e-06`
- id=`1694` token=`by` score=`27.375` probability=`3.6534684e-08`
- id=`4609` token=`Ġ(*` score=`26.5` probability=`1.5229922e-08`
- id=`3489` token=`Ġ("` score=`22.5` probability=`2.7894576e-10`
- id=`3216` token=`ĠBy` score=`21.25` probability=`7.9919297e-11`
- id=`1959` token=`ĠâĢĶ` score=`21` probability=`6.2241211e-11`
- id=`51316` token=`Ġoleh` score=`20.625` probability=`4.2777717e-11`
- id=`12861` token=`Ġ*(` score=`20.375` probability=`3.331532e-11`
- id=`1359` token=`By` score=`19.375` probability=`1.2256021e-11`

#### zp top-10 (score, probability)

- id=`553` token=`Ġby` score=`45.75` probability=`0.98201165`
- id=`320` token=`Ġ(` score=`41.75` probability=`0.017986171`
- id=`3489` token=`Ġ("` score=`32.25` probability=`1.3462978e-06`
- id=`4609` token=`Ġ(*` score=`31.75` probability=`8.1657089e-07`
- id=`1694` token=`by` score=`27.25` probability=`9.0712832e-09`
- id=`279` token=`Ġthe` score=`25` probability=`9.5610622e-10` [selected:open_book]
- id=`12861` token=`Ġ*(` score=`24.125` probability=`3.9856437e-10`
- id=`1959` token=`ĠâĢĶ` score=`23.875` probability=`3.1040224e-10`
- id=`4319` token=`Ġ('` score=`23.75` probability=`2.7392902e-10`
- id=`26087` token=`Ġ(âĢľ` score=`23.625` probability=`2.4174151e-10`

#### zm top-10 (score, probability)

- id=`553` token=`Ġby` score=`29.25` probability=`0.99636471`
- id=`320` token=`Ġ(` score=`23.625` probability=`0.0035934522`
- id=`1694` token=`by` score=`18.125` probability=`1.4685618e-05`
- id=`3489` token=`Ġ("` score=`17.75` probability=`1.0093268e-05`
- id=`279` token=`Ġthe` score=`17.5` probability=`7.8606448e-06`
- id=`1052` token=`Ġthere` score=`16.25` probability=`2.2521125e-06`
- id=`4609` token=`Ġ(*` score=`16` probability=`1.7539469e-06`
- id=`323` token=`Ġand` score=`15.625` probability=`1.2054689e-06`
- id=`1335` token=`,"` score=`14.5` probability=`3.9135846e-07`
- id=`374` token=`Ġis` score=`14.4375` probability=`3.6764725e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`320` token=`Ġ(` score=`9.75` probability=`0.017987208`
- id=`3489` token=`Ġ("` score=`9.75` probability=`0.017987208`
- id=`279` token=`Ġthe` score=`9.4375` probability=`0.013159723`
- id=`1052` token=`Ġthere` score=`9.375` probability=`0.012362415`
- id=`1380` token=`Ġwhere` score=`8.6875` probability=`0.0062162129`
- id=`1493` token=`Ġthese` score=`8.296875` probability=`0.0042061`
- id=`3118` token=`Ġbased` score=`8.25` probability=`0.0040134887`
- id=`64360` token=`Ġ(_.` score=`8.21875` probability=`0.0038900066`
- id=`41318` token=`Ġwherein` score=`7.828125` probability=`0.0026321101`
- id=`36814` token=`_where` score=`7.734375` probability=`0.0023965635`

#### zp_minus_zm top-10 (score, probability)

- id=`320` token=`Ġ(` score=`18.125` probability=`0.7548975`
- id=`553` token=`Ġby` score=`16.5` probability=`0.14864813`
- id=`4609` token=`Ġ(*` score=`15.75` probability=`0.070216405`
- id=`3489` token=`Ġ("` score=`14.5` probability=`0.020117337`
- id=`12861` token=`Ġ*(` score=`12.1875` probability=`0.0019918861`
- id=`4319` token=`Ġ('` score=`11.3125` probability=`0.00083034166`
- id=`4071` token=`(*` score=`10.875` probability=`0.00053610887`
- id=`26087` token=`Ġ(âĢľ` score=`10.8125` probability=`0.00050362768`
- id=`76496` token=`Ġ(**` score=`10.6875` probability=`0.00044444986`
- id=`1959` token=`ĠâĢĶ` score=`10.0625` probability=`0.00023789687`

#### CAD top-10 (score, probability)

- id=`320` token=`Ġ(` score=`51.5` probability=`0.98893931`
- id=`553` token=`Ġby` score=`47` probability=`0.010986123`
- id=`3489` token=`Ġ("` score=`42` probability=`7.4023917e-05`
- id=`4609` token=`Ġ(*` score=`37` probability=`4.9876923e-07`
- id=`279` token=`Ġthe` score=`34.4375` probability=`3.8460953e-08`
- id=`4319` token=`Ġ('` score=`31.125` probability=`1.4009401e-09`
- id=`1154` token=`Ġ,` score=`30.25` probability=`5.8399873e-10`
- id=`26087` token=`Ġ(âĢľ` score=`29.375` probability=`2.4344689e-10`
- id=`1052` token=`Ġthere` score=`28.625` probability=`1.1499617e-10`
- id=`1335` token=`,"` score=`28.625` probability=`1.1499617e-10`

#### MICD top-10 (score, probability)

- id=`553` token=`Ġby` score=`61` probability=`0.99998107` [selected:micd]
- id=`320` token=`Ġ(` score=`50.125` probability=`1.8925148e-05`
- id=`4609` token=`Ġ(*` score=`42.25` probability=`7.1939968e-09`
- id=`3489` token=`Ġ("` score=`37` probability=`3.7750631e-11`
- id=`1694` token=`by` score=`36.5` probability=`2.2896915e-11`
- id=`12861` token=`Ġ*(` score=`32.5625` probability=`4.4641877e-13`
- id=`1959` token=`ĠâĢĶ` score=`31.0625` probability=`9.9609492e-14`
- id=`2293` token=`âĢĶ` score=`29.125` probability=`1.4350108e-14`
- id=`76496` token=`Ġ(**` score=`29.0625` probability=`1.3480679e-14`
- id=`26087` token=`Ġ(âĢľ` score=`28.6875` probability=`9.265126e-15`

### Decoding step 9

Selected: closed_book=`9` `*`; open_book=`12922` `Ġisland`; cad=`9` `*`; micd=`4598` `ĠAg`
Gold token: null
#### z0 top-10 (score, probability)

- id=`4598` token=`ĠAg` score=`29` probability=`0.99970315`
- id=`362` token=`ĠA` score=`20.125` probability=`0.00013980012`
- id=`49850` token=`.Ag` score=`19.25` probability=`5.8277359e-05`
- id=`9042` token=`Ag` score=`18.75` probability=`3.5347005e-05`
- id=`27586` token=`ĠArthur` score=`18.5` probability=`2.7528275e-05`
- id=`3070` token=`Ġ**` score=`17.5` probability=`1.0127086e-05`
- id=`83955` token=`ĠAngus` score=`17.375` probability=`8.9371225e-06`
- id=`15082` token=`ĠAG` score=`16.25` probability=`2.9014589e-06`
- id=`16759` token=`ĠSir` score=`16` probability=`2.2596584e-06`
- id=`25282` token=`ĠAlan` score=`15.6875` probability=`1.6532014e-06`

#### zp top-10 (score, probability)

- id=`4598` token=`ĠAg` score=`29.25` probability=`0.99973693`
- id=`362` token=`ĠA` score=`20.125` probability=`0.00010888012`
- id=`49850` token=`.Ag` score=`20` probability=`9.6086368e-05`
- id=`9042` token=`Ag` score=`19.25` probability=`4.5387987e-05`
- id=`83955` token=`ĠAngus` score=`16.5` probability=`2.9015569e-06`
- id=`27586` token=`ĠArthur` score=`16.375` probability=`2.560615e-06`
- id=`75237` token=`ĠShirley` score=`15.5` probability=`1.0674231e-06`
- id=`15082` token=`ĠAG` score=`15.4375` probability=`1.0027512e-06`
- id=`25282` token=`ĠAlan` score=`15.0625` probability=`6.8918017e-07`
- id=`16759` token=`ĠSir` score=`14.625` probability=`4.4496816e-07`

#### zm top-10 (score, probability)

- id=`4598` token=`ĠAg` score=`29.875` probability=`0.99985134`
- id=`362` token=`ĠA` score=`20` probability=`5.1437212e-05`
- id=`49850` token=`.Ag` score=`20` probability=`5.1437212e-05`
- id=`9042` token=`Ag` score=`19.625` probability=`3.5352244e-05`
- id=`27586` token=`ĠArthur` score=`17.25` probability=`3.288271e-06`
- id=`83955` token=`ĠAngus` score=`16.875` probability=`2.2599934e-06`
- id=`15082` token=`ĠAG` score=`15.8125` probability=`7.8103281e-07`
- id=`16759` token=`ĠSir` score=`15.5625` probability=`6.0826897e-07`
- id=`75237` token=`ĠShirley` score=`15.4375` probability=`5.3679548e-07`
- id=`25282` token=`ĠAlan` score=`14.75` probability=`2.6991772e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`90707` token=`<d` score=`3.4375` probability=`0.00016229691`
- id=`50931` token=`adget` score=`3.15625` probability=`0.00012250814`
- id=`5139` token=`ĠPe` score=`3.109375` probability=`0.00011689808`
- id=`65845` token=`chw` score=`2.875` probability=`9.2473993e-05`
- id=`10197` token=`Pe` score=`2.875` probability=`9.2473993e-05`
- id=`104792` token=`å¤¹` score=`2.8125` probability=`8.6871277e-05`
- id=`25378` token=`TOP` score=`2.78125` probability=`8.4198529e-05`
- id=`30094` token=`ĠDir` score=`2.75` probability=`8.1608013e-05`
- id=`61303` token=`BAT` score=`2.75` probability=`8.1608013e-05`
- id=`98409` token=`charm` score=`2.734375` probability=`8.0342798e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`90194` token=`Ġ<%=` score=`2.59375` probability=`8.9660842e-05`
- id=`19647` token=`Ġdd` score=`2.5` probability=`8.1637126e-05`
- id=`109892` token=`å¨ĥå¨ĥ` score=`2.5` probability=`8.1637126e-05`
- id=`4103` token=`DD` score=`2.4375` probability=`7.6690982e-05`
- id=`92265` token=`ĉdd` score=`2.3125` probability=`6.7679554e-05`
- id=`101259` token=`ä»£çĲĨ` score=`2.2773438` probability=`6.5341534e-05`
- id=`67226` token=`Ġ[<` score=`2.2734375` probability=`6.5086791e-05`
- id=`43174` token=`_dd` score=`2.1875` probability=`5.9726997e-05`
- id=`80461` token=`Ġ*</` score=`2.1660156` probability=`5.8457486e-05`
- id=`34837` token=`<u` score=`2.078125` probability=`5.3538934e-05`

#### CAD top-10 (score, probability)

- id=`4598` token=`ĠAg` score=`29.5` probability=`0.99969145`
- id=`49850` token=`.Ag` score=`20.75` probability=`0.00015841243`
- id=`362` token=`ĠA` score=`20.125` probability=`8.4792065e-05`
- id=`9042` token=`Ag` score=`19.75` probability=`5.8276677e-05`
- id=`75237` token=`ĠShirley` score=`16.625` probability=`2.5604985e-06`
- id=`83955` token=`ĠAngus` score=`15.625` probability=`9.4195475e-07`
- id=`467` token=`ĠW` score=`15.0625` probability=`5.3670964e-07`
- id=`15082` token=`ĠAG` score=`14.625` probability=`3.4652579e-07`
- id=`25282` token=`ĠAlan` score=`14.4375` probability=`2.8727997e-07`
- id=`27586` token=`ĠArthur` score=`14.25` probability=`2.3816346e-07`

#### MICD top-10 (score, probability)

- id=`4598` token=`ĠAg` score=`28.375` probability=`0.99936745` [selected:micd]
- id=`362` token=`ĠA` score=`20.25` probability=`0.00029585747`
- id=`3070` token=`Ġ**` score=`19.3125` probability=`0.00011585945`
- id=`49850` token=`.Ag` score=`19.25` probability=`0.00010883988`
- id=`9042` token=`Ag` score=`18.375` probability=`4.5371212e-05`
- id=`27586` token=`ĠArthur` score=`17.625` probability=`2.1431843e-05`
- id=`83955` token=`ĠAngus` score=`17` probability=`1.1471639e-05`
- id=`353` token=`Ġ*` score=`16.8125` probability=`9.5103227e-06`
- id=`25282` token=`ĠAlan` score=`16` probability=`4.2201801e-06`
- id=`15082` token=`ĠAG` score=`15.875` probability=`3.7242959e-06`

### Decoding step 10

Selected: closed_book=`553` `Ġby`; open_book=`374` `Ġis`; cad=`374` `Ġis`; micd=`65726` `atha`
Gold token: null
#### z0 top-10 (score, probability)

- id=`65726` token=`atha` score=`44.25` probability=`0.99999985`
- id=`587` token=`ath` score=`28.5` probability=`1.44498e-07`
- id=`4827` token=`ATH` score=`24` probability=`1.6052278e-09`
- id=`4873` token=`nes` score=`23.5` probability=`9.7361989e-10`
- id=`459` token=`ata` score=`23.125` probability=`6.6915851e-10`
- id=`19135` token=`athy` score=`22.75` probability=`4.5990547e-10`
- id=`68936` token=`athe` score=`22.625` probability=`4.0586515e-10`
- id=`68376` token=`atham` score=`19.875` probability=`2.5946091e-11`
- id=`23941` token=`athon` score=`19.375` probability=`1.57371e-11`
- id=`66531` token=`athi` score=`18.5` probability=`6.5601992e-12`

#### zp top-10 (score, probability)

- id=`65726` token=`atha` score=`43.75` probability=`0.99999979`
- id=`587` token=`ath` score=`28.375` probability=`2.1024334e-07`
- id=`4827` token=`ATH` score=`23.625` probability=`1.8189613e-09`
- id=`4873` token=`nes` score=`22.5` probability=`5.9053027e-10`
- id=`68936` token=`athe` score=`22.375` probability=`5.2114114e-10`
- id=`19135` token=`athy` score=`22` probability=`3.5817472e-10`
- id=`459` token=`ata` score=`21.75` probability=`2.7894675e-10`
- id=`23941` token=`athon` score=`19.25` probability=`2.2897344e-11`
- id=`277` token=`ar` score=`18.875` probability=`1.5737099e-11`
- id=`68376` token=`atham` score=`18.875` probability=`1.5737099e-11`

#### zm top-10 (score, probability)

- id=`65726` token=`atha` score=`44` probability=`0.99999948`
- id=`587` token=`ath` score=`29.5` probability=`5.043474e-07`
- id=`4827` token=`ATH` score=`25.625` probability=`1.0467396e-08`
- id=`68936` token=`athe` score=`23.25` probability=`9.7361953e-10`
- id=`19135` token=`athy` score=`23.25` probability=`9.7361953e-10`
- id=`4873` token=`nes` score=`22.875` probability=`6.6915826e-10`
- id=`459` token=`ata` score=`22.875` probability=`6.6915826e-10`
- id=`68376` token=`atham` score=`20.25` probability=`4.8473662e-11`
- id=`66531` token=`athi` score=`20.25` probability=`4.8473662e-11`
- id=`23941` token=`athon` score=`20` probability=`3.7751326e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`16711` token=`.ar` score=`2.3125` probability=`6.5165612e-05`
- id=`2583` token=`arse` score=`2.1875` probability=`5.7508451e-05`
- id=`52118` token=`orde` score=`2.1328125` probability=`5.4447907e-05`
- id=`15513` token=`GO` score=`2.109375` probability=`5.3186622e-05`
- id=`60040` token=`ourage` score=`2.0820312` probability=`5.1752004e-05`
- id=`95755` token=`ĠAUX` score=`1.9375` probability=`4.4787626e-05`
- id=`98244` token=`ordination` score=`1.9375` probability=`4.4787626e-05`
- id=`92732` token=`-grow` score=`1.90625` probability=`4.3409656e-05`
- id=`115112` token=`æĸĩç«łæĿ¥æºĲ` score=`1.90625` probability=`4.3409656e-05`
- id=`61738` token=`crm` score=`1.875` probability=`4.2074081e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`4365` token=`ORM` score=`3.0664062` probability=`0.00014920759`
- id=`73126` token=`ORB` score=`2.84375` probability=`0.00011942426`
- id=`43744` token=`Ġuh` score=`2.796875` probability=`0.00011395542`
- id=`46107` token=`JB` score=`2.78125` probability=`0.00011218871`
- id=`38978` token=`jb` score=`2.6875` probability=`0.00010214898`
- id=`60367` token=`.mvc` score=`2.671875` probability=`0.00010056531`
- id=`106859` token=`ä¸İåħ¶` score=`2.625` probability=`9.5960086e-05`
- id=`44262` token=`.lb` score=`2.625` probability=`9.5960086e-05`
- id=`21958` token=`ĠOrange` score=`2.5703125` probability=`9.0853183e-05`
- id=`27612` token=`ĠUber` score=`2.5625` probability=`9.0146158e-05`

#### CAD top-10 (score, probability)

- id=`65726` token=`atha` score=`43.25` probability=`0.99999969`
- id=`587` token=`ath` score=`28.25` probability=`3.0590223e-07`
- id=`4827` token=`ATH` score=`23.25` probability=`2.061153e-09`
- id=`68936` token=`athe` score=`22.125` probability=`6.691584e-10`
- id=`4873` token=`nes` score=`21.5` probability=`3.5817468e-10`
- id=`19135` token=`athy` score=`21.25` probability=`2.7894672e-10`
- id=`459` token=`ata` score=`20.375` probability=`1.1628229e-10`
- id=`277` token=`ar` score=`20` probability=`7.9919574e-11`
- id=`23941` token=`athon` score=`19.125` probability=`3.3315435e-11`
- id=`68376` token=`atham` score=`17.875` probability=`9.545032e-12`

#### MICD top-10 (score, probability)

- id=`65726` token=`atha` score=`44` probability=`0.99999994` [selected:micd]
- id=`587` token=`ath` score=`27.375` probability=`6.0235735e-08`
- id=`4873` token=`nes` score=`23.125` probability=`8.5921661e-10`
- id=`459` token=`ata` score=`22` probability=`2.7894679e-10`
- id=`4827` token=`ATH` score=`22` probability=`2.7894679e-10`
- id=`68936` token=`athe` score=`21.75` probability=`2.1724398e-10`
- id=`19135` token=`athy` score=`21.5` probability=`1.6918978e-10`
- id=`277` token=`ar` score=`19.125` probability=`1.5737101e-11`
- id=`23941` token=`athon` score=`18.625` probability=`9.5450343e-12`
- id=`68376` token=`atham` score=`18.5` probability=`8.4234632e-12`

### Decoding step 11

Selected: closed_book=`4598` `ĠAg`; open_book=`7407` `Ġlocated`; cad=`1007` `Ġoff`; micd=`43306` `ĠChristie`
Gold token: null
#### z0 top-10 (score, probability)

- id=`43306` token=`ĠChristie` score=`38.5` probability=`0.99998317`
- id=`3686` token=`ĠChrist` score=`27.5` probability=`1.670142e-05`
- id=`19315` token=`Christ` score=`22.25` probability=`8.7641007e-08`
- id=`45893` token=`ĠChristine` score=`21` probability=`2.5109569e-08`
- id=`34118` token=`ĠCrist` score=`19.75` probability=`7.1940119e-09`
- id=`83565` token=`ĠCHRIST` score=`18.875` probability=`2.9989103e-09`
- id=`8876` token=`ĠChristian` score=`18.625` probability=`2.3355537e-09`
- id=`11266` token=`ĠChris` score=`18.375` probability=`1.8189311e-09`
- id=`114997` token=`åħĭéĩĮæĸ¯` score=`18.25` probability=`1.605201e-09`
- id=`59671` token=`ĠChristina` score=`17.25` probability=`5.9052046e-10`

#### zp top-10 (score, probability)

- id=`43306` token=`ĠChristie` score=`39.25` probability=`0.99998844`
- id=`3686` token=`ĠChrist` score=`27.875` probability=`1.1478767e-05`
- id=`19315` token=`Christ` score=`22.5` probability=`5.3157238e-08`
- id=`45893` token=`ĠChristine` score=`21.5` probability=`1.9555455e-08`
- id=`34118` token=`ĠCrist` score=`19.875` probability=`3.8506974e-09`
- id=`8876` token=`ĠChristian` score=`19.125` probability=`1.8189407e-09`
- id=`11266` token=`ĠChris` score=`18.75` probability=`1.2501384e-09`
- id=`83565` token=`ĠCHRIST` score=`18.625` probability=`1.1032433e-09`
- id=`114997` token=`åħĭéĩĮæĸ¯` score=`18.5` probability=`9.7360877e-10`
- id=`59671` token=`ĠChristina` score=`16.75` probability=`1.6918784e-10`

#### zm top-10 (score, probability)

- id=`43306` token=`ĠChristie` score=`39.5` probability=`0.99999202`
- id=`3686` token=`ĠChrist` score=`27.75` probability=`7.8892619e-06`
- id=`19315` token=`Christ` score=`23` probability=`6.8255489e-08`
- id=`34118` token=`ĠCrist` score=`20.875` probability=`8.1519557e-09`
- id=`45893` token=`ĠChristine` score=`20.75` probability=`7.1940756e-09`
- id=`114997` token=`åħĭéĩĮæĸ¯` score=`18.875` probability=`1.1032472e-09`
- id=`83565` token=`ĠCHRIST` score=`18.625` probability=`8.5920981e-10`
- id=`8876` token=`ĠChristian` score=`18.375` probability=`6.6915327e-10`
- id=`11266` token=`ĠChris` score=`17.875` probability=`4.0586198e-10`
- id=`431` token=`ĠR` score=`17.25` probability=`2.1724226e-10`

#### zp_minus_z0 top-10 (score, probability)

- id=`2503` token=`Ġ...` score=`2.09375` probability=`5.0812762e-05`
- id=`21174` token=`Ġ,ĊĊ` score=`2.0546875` probability=`4.8866155e-05`
- id=`54538` token=`Ġ..Ċ` score=`2.0234375` probability=`4.7362702e-05`
- id=`5241` token=`Ġ..` score=`1.9765625` probability=`4.5193806e-05`
- id=`79141` token=`Ġ.čĊ` score=`1.921875` probability=`4.2788635e-05`
- id=`13493` token=`Ġ,Ċ` score=`1.9140625` probability=`4.2455651e-05`
- id=`55819` token=`Ġ,čĊ` score=`1.90625` probability=`4.2125259e-05`
- id=`59482` token=`Ġ..ĊĊ` score=`1.8984375` probability=`4.1797438e-05`
- id=`62033` token=`Ġ;čĊčĊ` score=`1.8125` probability=`3.8355485e-05`
- id=`62965` token=`Ġ.ĊĊĊĊ` score=`1.8125` probability=`3.8355485e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`17358` token=`ĠCat` score=`3.125` probability=`0.00011069163`
- id=`107619` token=`åĴĴ` score=`3.03125` probability=`0.00010078588`
- id=`57298` token=`ĠChevy` score=`3.015625` probability=`9.9223338e-05`
- id=`1679` token=`oken` score=`3` probability=`9.7685023e-05`
- id=`106007` token=`çłį` score=`2.9375` probability=`9.1766586e-05`
- id=`78091` token=`ĠCarly` score=`2.875` probability=`8.620673e-05`
- id=`40789` token=`ĠCalif` score=`2.875` probability=`8.620673e-05`
- id=`12859` token=`Ġscheme` score=`2.84375` probability=`8.3554428e-05`
- id=`57606` token=`ĠWesley` score=`2.7421875` probability=`7.5485135e-05`
- id=`108825` token=`åĢ¾æĸľ` score=`2.71875` probability=`7.3736524e-05`

#### CAD top-10 (score, probability)

- id=`43306` token=`ĠChristie` score=`40` probability=`0.99999206`
- id=`3686` token=`ĠChrist` score=`28.25` probability=`7.8892622e-06`
- id=`19315` token=`Christ` score=`22.75` probability=`3.2241611e-08`
- id=`45893` token=`ĠChristine` score=`22` probability=`1.5229859e-08`
- id=`34118` token=`ĠCrist` score=`20` probability=`2.0611373e-09`
- id=`8876` token=`ĠChristian` score=`19.625` probability=`1.4165975e-09`
- id=`11266` token=`ĠChris` score=`19.125` probability=`8.5920984e-10`
- id=`114997` token=`åħĭéĩĮæĸ¯` score=`18.75` probability=`5.9052571e-10`
- id=`83565` token=`ĠCHRIST` score=`18.375` probability=`4.0586199e-10`
- id=`24563` token=`ĠCarter` score=`17.6875` probability=`2.0408022e-10`

#### MICD top-10 (score, probability)

- id=`43306` token=`ĠChristie` score=`38.25` probability=`0.99997554` [selected:micd]
- id=`3686` token=`ĠChrist` score=`27.625` probability=`2.4300237e-05`
- id=`19315` token=`Christ` score=`21.75` probability=`6.8254364e-08`
- id=`45893` token=`ĠChristine` score=`21.75` probability=`6.8254364e-08`
- id=`8876` token=`ĠChristian` score=`19.375` probability=`6.3486448e-09`
- id=`11266` token=`ĠChris` score=`19.25` probability=`5.6026594e-09`
- id=`83565` token=`ĠCHRIST` score=`18.875` probability=`3.8506477e-09`
- id=`34118` token=`ĠCrist` score=`18.75` probability=`3.3981847e-09`
- id=`114997` token=`åħĭéĩĮæĸ¯` score=`17.875` probability=`1.4165741e-09`
- id=`59671` token=`ĠChristina` score=`17.75` probability=`1.2501223e-09`

### Decoding step 12

Selected: closed_book=`65726` `atha`; open_book=`1007` `Ġoff`; cad=`279` `Ġthe`; micd=`11` `,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`11` token=`,` score=`43.25` probability=`1`
- id=`320` token=`Ġ(` score=`21.5` probability=`3.5817479e-10`
- id=`3554` token=`,ĊĊ` score=`20.625` probability=`1.4930947e-10`
- id=`69979` token=`,**` score=`20.125` probability=`9.056077e-11`
- id=`28007` token=`,*` score=`20` probability=`7.9919599e-11`
- id=`1959` token=`ĠâĢĶ` score=`19.875` probability=`7.0528798e-11`
- id=`12314` token=`*,` score=`18.875` probability=`2.5946095e-11`
- id=`1335` token=`,"` score=`18.125` probability=`1.2256067e-11`
- id=`21677` token=`âĢĶthe` score=`18.125` probability=`1.2256067e-11`
- id=`97219` token=`**,` score=`18.125` probability=`1.2256067e-11`

#### zp top-10 (score, probability)

- id=`11` token=`,` score=`49.75` probability=`1`
- id=`320` token=`Ġ(` score=`24.875` probability=`1.5737102e-11`
- id=`69979` token=`,**` score=`24.375` probability=`9.5450349e-12`
- id=`28007` token=`,*` score=`24` probability=`6.5602002e-12`
- id=`3554` token=`,ĊĊ` score=`22.625` probability=`1.6586784e-12`
- id=`738` token=`Ġset` score=`21.875` probability=`7.8350418e-13`
- id=`1335` token=`,"` score=`21.125` probability=`3.7010117e-13`
- id=`1154` token=`Ġ,` score=`21` probability=`3.2661313e-13`
- id=`12314` token=`*,` score=`20.625` probability=`2.2447771e-13`
- id=`97219` token=`**,` score=`20.375` probability=`1.7482341e-13`

#### zm top-10 (score, probability)

- id=`11` token=`,` score=`31` probability=`0.99999805`
- id=`320` token=`Ġ(` score=`16.625` probability=`5.7149966e-07`
- id=`1052` token=`Ġthere` score=`16.5` probability=`5.0434668e-07`
- id=`323` token=`Ġand` score=`15.5` probability=`1.8553877e-07`
- id=`13` token=`.` score=`15` probability=`1.1253495e-07`
- id=`1335` token=`,"` score=`14.3125` probability=`5.6586129e-08`
- id=`594` token=`'s` score=`14.1875` probability=`4.9937084e-08`
- id=`11514` token=`Ġnovel` score=`14.125` probability=`4.6911549e-08`
- id=`3554` token=`,ĊĊ` score=`13.875` probability=`3.6534751e-08`
- id=`28007` token=`,*` score=`13.875` probability=`3.6534751e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`11` token=`,` score=`6.5` probability=`0.0023431408`
- id=`738` token=`Ġset` score=`6.1875` probability=`0.0017142785`
- id=`80389` token=`;set` score=`5.6679688` probability=`0.0010196516`
- id=`52388` token=`,...Ċ` score=`5.1875` probability=`0.0006306478`
- id=`88332` token=`ĠsetLocation` score=`5.0625` probability=`0.00055654473`
- id=`4419` token=`Ġfeatures` score=`5` probability=`0.00052282539`
- id=`13` token=`.` score=`4.9375` probability=`0.000491149`
- id=`17515` token=`,.` score=`4.9375` probability=`0.000491149`
- id=`4202` token=`.Set` score=`4.875` probability=`0.00046139179`
- id=`62638` token=`,the` score=`4.75` probability=`0.00040717683`

#### zp_minus_zm top-10 (score, probability)

- id=`11` token=`,` score=`18.75` probability=`0.99869784`
- id=`69979` token=`,**` score=`10.625` probability=`0.00029565923`
- id=`738` token=`Ġset` score=`10.3125` probability=`0.00021630892`
- id=`28007` token=`,*` score=`10.125` probability=`0.00017932639`
- id=`95510` token=`,set` score=`9.8125` probability=`0.00013119799`
- id=`3554` token=`,ĊĊ` score=`8.75` probability=`4.5340812e-05`
- id=`54729` token=`,{"` score=`8.75` probability=`4.5340812e-05`
- id=`320` token=`Ġ(` score=`8.25` probability=`2.7500593e-05`
- id=`1154` token=`Ġ,` score=`8.1875` probability=`2.5834416e-05`
- id=`97219` token=`**,` score=`7.75` probability=`1.6679953e-05`

#### CAD top-10 (score, probability)

- id=`11` token=`,` score=`56.25` probability=`1`
- id=`69979` token=`,**` score=`28.625` probability=`1.0060393e-12`
- id=`320` token=`Ġ(` score=`28.25` probability=`6.9144001e-13`
- id=`738` token=`Ġset` score=`28.0625` probability=`5.732239e-13`
- id=`28007` token=`,*` score=`28` probability=`5.3849402e-13`
- id=`1154` token=`Ġ,` score=`25.75` probability=`5.6756852e-14`
- id=`3554` token=`,ĊĊ` score=`24.625` probability=`1.8426252e-14`
- id=`13` token=`.` score=`24.4375` probability=`1.52759e-14`
- id=`1335` token=`,"` score=`24.125` probability=`1.1176087e-14`
- id=`345` token=`,Ċ` score=`23.875` probability=`8.7039452e-15`

#### MICD top-10 (score, probability)

- id=`11` token=`,` score=`62` probability=`1` [selected:micd]
- id=`69979` token=`,**` score=`30.75` probability=`2.6810039e-14`
- id=`28007` token=`,*` score=`30.125` probability=`1.435038e-14`
- id=`320` token=`Ġ(` score=`29.75` probability=`9.862862e-15`
- id=`3554` token=`,ĊĊ` score=`29.375` probability=`6.7786393e-15`
- id=`1959` token=`ĠâĢĶ` score=`27.4375` probability=`9.7655559e-16`
- id=`12314` token=`*,` score=`26.4375` probability=`3.5925472e-16`
- id=`738` token=`Ġset` score=`26` probability=`2.3195228e-16`
- id=`97219` token=`**,` score=`25.875` probability=`2.0469717e-16`
- id=`1335` token=`,"` score=`24.9375` probability=`8.0160564e-17`

### Decoding step 13

Selected: closed_book=`43306` `ĠChristie`; open_book=`279` `Ġthe`; cad=`59334` `ĠDevon`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`36.75` probability=`0.99956383`
- id=`3070` token=`Ġ**` score=`29` probability=`0.00043055466`
- id=`1052` token=`Ġthere` score=`24.625` probability=`5.4198833e-06`
- id=`264` token=`Ġa` score=`19.875` probability=`4.6891179e-08`
- id=`353` token=`Ġ*` score=`19.375` probability=`2.8440938e-08`
- id=`330` token=`Ġ"` score=`19.375` probability=`2.8440938e-08`
- id=`892` token=`Ġwhich` score=`19.25` probability=`2.5099039e-08`
- id=`432` token=`Ġit` score=`18.625` probability=`1.3434548e-08`
- id=`678` token=`Ġall` score=`18` probability=`7.1909952e-09`
- id=`576` token=`ĠThe` score=`17.625` probability=`4.9422939e-09`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`44.5` probability=`0.99999994` [selected:open_book]
- id=`3070` token=`Ġ**` score=`27.875` probability=`6.0235735e-08`
- id=`1052` token=`Ġthere` score=`20` probability=`2.2897347e-11`
- id=`353` token=`Ġ*` score=`19` probability=`8.4234632e-12`
- id=`576` token=`ĠThe` score=`18.375` probability=`4.508755e-12`
- id=`1782` token=`the` score=`18.25` probability=`3.9789623e-12`
- id=`432` token=`Ġit` score=`18.125` probability=`3.5114219e-12`
- id=`2303` token=`ĠĠĊ` score=`17.625` probability=`2.129785e-12`
- id=`7892` token=`Ġalthough` score=`17.125` probability=`1.2917799e-12`
- id=`323` token=`Ġand` score=`16.75` probability=`8.8782649e-13`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`29.125` probability=`0.9967489`
- id=`1052` token=`Ġthere` score=`23` probability=`0.0021803794`
- id=`3070` token=`Ġ**` score=`22.25` probability=`0.0010299383`
- id=`330` token=`Ġ"` score=`17.625` probability=`1.009716e-05`
- id=`432` token=`Ġit` score=`17.25` probability=`6.9396695e-06`
- id=`264` token=`Ġa` score=`16.875` probability=`4.7695605e-06`
- id=`678` token=`Ġall` score=`16.375` probability=`2.8928847e-06`
- id=`353` token=`Ġ*` score=`15.3125` probability=`9.9975419e-07`
- id=`825` token=`Ġone` score=`15.3125` probability=`9.9975419e-07`
- id=`458` token=`Ġan` score=`15.3125` probability=`9.9975419e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`7.75` probability=`0.050222714`
- id=`86654` token=`<W` score=`3.2265625` probability=`0.00054499967`
- id=`23370` token=`<R` score=`3.1113281` probability=`0.00048568041`
- id=`15765` token=`thew` score=`3.0625` probability=`0.00046253521`
- id=`1782` token=`the` score=`3.0625` probability=`0.00046253521`
- id=`29945` token=`ildo` score=`3.015625` probability=`0.00044135418`
- id=`62638` token=`,the` score=`2.9375` probability=`0.00040818589`
- id=`57385` token=`Ġtup` score=`2.90625` probability=`0.00039562733`
- id=`77850` token=`.Restr` score=`2.8554688` probability=`0.00037603846`
- id=`15000` token=`.Not` score=`2.8320312` probability=`0.00036732754`

#### zp_minus_zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`15.375` probability=`0.99708025`
- id=`2303` token=`ĠĠĊ` score=`6.9375` probability=`0.00021595856`
- id=`1782` token=`the` score=`6.8125` probability=`0.00019058276`
- id=`18611` token=`ĠĠĊĊ` score=`5.75` probability=`6.5863639e-05`
- id=`3070` token=`Ġ**` score=`5.625` probability=`5.8124458e-05`
- id=`15765` token=`thew` score=`4.875` probability=`2.745605e-05`
- id=`4102` token=`Âł` score=`4.6875` probability=`2.2761865e-05`
- id=`32088` token=`ĉthe` score=`4.5625` probability=`2.0087275e-05`
- id=`16068` token=`_the` score=`4.5` probability=`1.8870249e-05`
- id=`12861` token=`Ġ*(` score=`3.9375` probability=`1.0751944e-05`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`52.25` probability=`1`
- id=`3070` token=`Ġ**` score=`26.75` probability=`8.4234638e-12`
- id=`1782` token=`the` score=`21.3125` probability=`3.6644978e-14`
- id=`2303` token=`ĠĠĊ` score=`20` probability=`9.862862e-15`
- id=`576` token=`ĠThe` score=`19.125` probability=`4.1114526e-15`
- id=`353` token=`Ġ*` score=`18.625` probability=`2.4937221e-15`
- id=`304` token=`Ġin` score=`18.25` probability=`1.7139084e-15`
- id=`1380` token=`Ġwhere` score=`18.25` probability=`1.7139084e-15`
- id=`323` token=`Ġand` score=`17.9375` probability=`1.2539222e-15`
- id=`432` token=`Ġit` score=`17.625` probability=`9.1738908e-16`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`52.125` probability=`0.99999997` [selected:micd]
- id=`3070` token=`Ġ**` score=`34.625` probability=`2.5109991e-08`
- id=`353` token=`Ġ*` score=`23.0625` probability=`2.3895527e-13`
- id=`2303` token=`ĠĠĊ` score=`22.1875` probability=`9.9611375e-14`
- id=`1782` token=`the` score=`22` probability=`8.2580731e-14`
- id=`1052` token=`Ġthere` score=`21.625` probability=`5.6756851e-14`
- id=`576` token=`ĠThe` score=`21.125` probability=`3.442477e-14`
- id=`892` token=`Ġwhich` score=`20.375` probability=`1.626111e-14`
- id=`7892` token=`Ġalthough` score=`20.125` probability=`1.2664165e-14`
- id=`264` token=`Ġa` score=`19.625` probability=`7.6812045e-15`

### Decoding step 14

Selected: closed_book=`11` `,`; open_book=`59334` `ĠDevon`; cad=`13648` `Ġcoast`; micd=`12922` `Ġisland`
Gold token: null
#### z0 top-10 (score, probability)

- id=`12922` token=`Ġisland` score=`38.5` probability=`0.98418978`
- id=`3364` token=`Ġstory` score=`34.25` probability=`0.014038713`
- id=`6243` token=`Ġsetting` score=`31.875` probability=`0.0013058037`
- id=`3070` token=`Ġ**` score=`30` probability=`0.00020025149`
- id=`330` token=`Ġ"` score=`29.875` probability=`0.00017672132`
- id=`24203` token=`Ġisolated` score=`27.875` probability=`2.391663e-05`
- id=`25382` token=`Ġmysterious` score=`27.5` probability=`1.6437643e-05`
- id=`11514` token=`Ġnovel` score=`27.5` probability=`1.6437643e-05`
- id=`1887` token=`Ġmain` score=`26.875` probability=`8.7984364e-06`
- id=`43582` token=`Ġfictional` score=`26.75` probability=`7.7645929e-06`

#### zp top-10 (score, probability)

- id=`12922` token=`Ġisland` score=`44.75` probability=`0.99983902`
- id=`24203` token=`Ġisolated` score=`36` probability=`0.00015843582`
- id=`6243` token=`Ġsetting` score=`30.875` probability=`9.420938e-07`
- id=`2613` token=`Ġsmall` score=`30.875` probability=`9.420938e-07`
- id=`43582` token=`Ġfictional` score=`29.625` probability=`2.6991439e-07`
- id=`3728` token=`Ġlocation` score=`28.5` probability=`8.7628373e-08`
- id=`25382` token=`Ġmysterious` score=`28.375` probability=`7.7331768e-08`
- id=`10720` token=`ĠIsland` score=`27.75` probability=`4.1392713e-08`
- id=`8699` token=`Ġremote` score=`27.625` probability=`3.6528941e-08`
- id=`3364` token=`Ġstory` score=`27.5` probability=`3.2236677e-08`

#### zm top-10 (score, probability)

- id=`12922` token=`Ġisland` score=`32.5` probability=`0.79792446`
- id=`3364` token=`Ġstory` score=`30.75` probability=`0.13865848`
- id=`6243` token=`Ġsetting` score=`29.75` probability=`0.051009604`
- id=`3728` token=`Ġlocation` score=`27.75` probability=`0.0069033992`
- id=`330` token=`Ġ"` score=`27.375` probability=`0.0047446322`
- id=`11514` token=`Ġnovel` score=`24.625` probability=`0.00030331419`
- id=`3070` token=`Ġ**` score=`24.125` probability=`0.00018396936`
- id=`3151` token=`Ġspecific` score=`23.375` probability=`8.6900971e-05`
- id=`24203` token=`Ġisolated` score=`22.625` probability=`4.1049112e-05`
- id=`43582` token=`Ġfictional` score=`22.375` probability=`3.1969081e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`12.875` probability=`0.43685561`
- id=`9004` token=`small` score=`11.8125` probability=`0.15097326`
- id=`14994` token=`ĠSmall` score=`10.59375` probability=`0.04462761`
- id=`31966` token=`_small` score=`10.257812` probability=`0.031893915`
- id=`71825` token=`.small` score=`10.21875` probability=`0.030672078`
- id=`25307` token=`Small` score=`10.117188` probability=`0.027709913`
- id=`90183` token=`.Small` score=`10.109375` probability=`0.027494273`
- id=`33759` token=`-small` score=`9.796875` probability=`0.02011524`
- id=`30709` token=`å°ı` score=`9.609375` probability=`0.01667612`
- id=`96816` token=`/small` score=`9.53125` probability=`0.015422889`

#### zp_minus_zm top-10 (score, probability)

- id=`2613` token=`Ġsmall` score=`14.875` probability=`0.70293078`
- id=`24203` token=`Ġisolated` score=`13.375` probability=`0.15684506`
- id=`12922` token=`Ġisland` score=`12.25` probability=`0.050920135`
- id=`9004` token=`small` score=`11.59375` probability=`0.026417018`
- id=`88015` token=`Ġsecluded` score=`10.125` probability=`0.0060815428`
- id=`14994` token=`ĠSmall` score=`9.9375` probability=`0.0050417761`
- id=`8699` token=`Ġremote` score=`9.875` probability=`0.0047363103`
- id=`96816` token=`/small` score=`9.84375` probability=`0.0045905894`
- id=`31966` token=`_small` score=`9.84375` probability=`0.0045905894`
- id=`33759` token=`-small` score=`9.0898438` probability=`0.0021599869`

#### CAD top-10 (score, probability)

- id=`12922` token=`Ġisland` score=`51` probability=`0.99825949`
- id=`24203` token=`Ġisolated` score=`44.125` probability=`0.0010314992`
- id=`2613` token=`Ġsmall` score=`43.75` probability=`0.00070893832`
- id=`88015` token=`Ġsecluded` score=`33.75` probability=`3.218575e-08`
- id=`8699` token=`Ġremote` score=`32.625` probability=`1.0449183e-08`
- id=`43582` token=`Ġfictional` score=`32.5` probability=`9.2213718e-09`
- id=`3728` token=`Ġlocation` score=`32.375` probability=`8.137832e-09`
- id=`99825` token=`å²Ľ` score=`32` probability=`5.5930447e-09`
- id=`3151` token=`Ġspecific` score=`31.375` probability=`2.9937411e-09`
- id=`30298` token=`Ġisolation` score=`31.125` probability=`2.3315279e-09`

#### MICD top-10 (score, probability)

- id=`12922` token=`Ġisland` score=`50.75` probability=`0.99992495` [selected:micd]
- id=`24203` token=`Ġisolated` score=`41.25` probability=`7.4846212e-05`
- id=`25382` token=`Ġmysterious` score=`34.5` probability=`8.7635904e-08`
- id=`43582` token=`Ġfictional` score=`34` probability=`5.3153863e-08`
- id=`6243` token=`Ġsetting` score=`33` probability=`1.9554213e-08`
- id=`2613` token=`Ġsmall` score=`32.875` probability=`1.7256533e-08`
- id=`8699` token=`Ġremote` score=`32.5` probability=`1.186023e-08`
- id=`10720` token=`ĠIsland` score=`31.625` probability=`4.9440794e-09`
- id=`3070` token=`Ġ**` score=`31.25` probability=`3.3980128e-09`
- id=`88015` token=`Ġsecluded` score=`31.125` probability=`2.9987357e-09`

## Sample 4: A: open_book contains_answer=True, MICD=False

- `index`: 5
- `example_id`: `212435016090205927`
- `negative_example_id`: `-5501481664893105662`
- `question`: who played g baby in the movie hardball
- `gold answer aliases`: ["DeWayne Warren"]
- `canonical gold answer`: DeWayne Warren
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<Li> DeWayne Warren as Jarius `` G - Baby '' Evans </Li>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `In the movie *Hardball* (1998), the character`; contains_answer=`False`; exact_match=`False`
- **open_book**: `DeWayne Warren played the character G-Baby (also known as J`; contains_answer=`True`; exact_match=`False`
- **cad**: `DeWayne Warren played the role of Jarius "G-Baby"`; contains_answer=`True`; exact_match=`False`
- **micd**: `In the movie *Hardball*, the character G-Baby, also known`; contains_answer=`False`; exact_match=`False`

Canonical gold token alignment: `DeWayne Warren` -> `[1912, 35054, 811, 25631]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`641` `In`; open_book=`1912` `De`; cad=`1912` `De`; micd=`641` `In`
Gold token: `1912` `De`
#### z0 top-10 (score, probability)

- id=`641` token=`In` score=`41.5` probability=`0.67855804` [selected:closed_book]
- id=`785` token=`The` score=`40.75` probability=`0.32052812`
- id=`3862` token=`There` score=`34.75` probability=`0.00079450978`
- id=`2121` token=`As` score=`31.75` probability=`3.9556313e-05`
- id=`1` token=`"` score=`31.625` probability=`3.4908323e-05`
- id=`2132` token=`It` score=`31.625` probability=`3.4908323e-05`
- id=`38` token=`G` score=`30.25` probability=`8.8262064e-06`
- id=`40` token=`I` score=`27.25` probability=`4.3943094e-07`
- id=`89199` token=`"G` score=`27.125` probability=`3.8779644e-07`
- id=`59719` token=`"g` score=`25.5` probability=`7.6361648e-08`
- Gold token `1912`: score=`14.875`, probability=`1.8556515e-12` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`1912` token=`De` score=`43.75` probability=`0.97525438` [selected:open_book, gold]
- id=`785` token=`The` score=`39.5` probability=`0.013911257`
- id=`641` token=`In` score=`39.25` probability=`0.010834098`
- id=`28715` token=`Based` score=`28.25` probability=`1.8094786e-07`
- id=`1581` token=`ĠDe` score=`26.75` probability=`4.0374924e-08`
- id=`35` token=`D` score=`26.5` probability=`3.1444022e-08`
- id=`79866` token=`Dean` score=`23.875` probability=`2.2777973e-09`
- id=`41` token=`J` score=`23.5` probability=`1.5655057e-09`
- id=`22286` token=`David` score=`23.25` probability=`1.2192171e-09`
- id=`24597` token=`_De` score=`23.125` probability=`1.0759553e-09`
- Gold token `1912`: score=`43.75`, probability=`0.97525438`

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`43.5` probability=`0.99905334`
- id=`4064` token=`None` score=`36.5` probability=`0.00091101872`
- id=`40` token=`I` score=`33.25` probability=`3.5324029e-05`
- id=`28715` token=`Based` score=`28.125` probability=`2.1004436e-07`
- id=`2623` token=`Not` score=`26.75` probability=`5.310753e-08`
- id=`3862` token=`There` score=`26.375` probability=`3.6500236e-08`
- id=`2132` token=`It` score=`24.75` probability=`7.1873226e-09`
- id=`1986` token=`This` score=`24.5` probability=`5.5974925e-09`
- id=`6697` token=`none` score=`23.125` probability=`1.4152677e-09`
- id=`2753` token=`No` score=`23` probability=`1.2489694e-09`
- Gold token `1912`: score=`5.5`, probability=`3.1361611e-17` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`1581` token=`ĠDe` score=`29.421875` probability=`0.63269912`
- id=`1912` token=`De` score=`28.875` probability=`0.36617816` [gold]
- id=`99462` token=`å¾·` score=`22.34375` probability=`0.00053358868`
- id=`8934` token=`.De` score=`22.296875` probability=`0.00050915387`
- id=`2259` token=`_de` score=`19.734375` probability=`3.9261731e-05`
- id=`24597` token=`_De` score=`19.625` probability=`3.5193988e-05`
- id=`3385` token=`ĠDE` score=`16.375` probability=`1.364619e-06`
- id=`129762` token=`ĠÐĶÐµ` score=`16.203125` probability=`1.1491244e-06`
- id=`2881` token=`_DE` score=`15.28125` probability=`4.5709011e-07`
- id=`73891` token=`Deque` score=`15.0625` probability=`3.6728222e-07`
- Gold token `1912`: score=`28.875`, probability=`0.36617816`

#### zp_minus_zm top-10 (score, probability)

- id=`1912` token=`De` score=`38.25` probability=`0.86703506` [gold]
- id=`1581` token=`ĠDe` score=`36.375` probability=`0.13296413`
- id=`2259` token=`_de` score=`23.65625` probability=`3.9815444e-07`
- id=`99462` token=`å¾·` score=`23.15625` probability=`2.4149287e-07`
- id=`8934` token=`.De` score=`21.890625` probability=`6.8116193e-08`
- id=`24597` token=`_De` score=`21.695312` probability=`5.6030852e-08`
- id=`54904` token=`ĠDee` score=`20.71875` probability=`2.1101412e-08`
- id=`129762` token=`ĠÐĶÐµ` score=`19.375` probability=`5.5046323e-09`
- id=`73891` token=`Deque` score=`19.070312` probability=`4.0588613e-09`
- id=`758` token=`ĠIn` score=`18.711182` probability=`2.8342337e-09`
- Gold token `1912`: score=`38.25`, probability=`0.86703506`

#### CAD top-10 (score, probability)

- id=`1912` token=`De` score=`72.625` probability=`0.99999993` [selected:cad, gold]
- id=`1581` token=`ĠDe` score=`56.171875` probability=`7.1531704e-08`
- id=`8934` token=`.De` score=`43.546875` probability=`2.352506e-13`
- id=`24597` token=`_De` score=`42.75` probability=`1.0603575e-13`
- id=`2259` token=`_de` score=`40.859375` probability=`1.6009004e-14`
- id=`99462` token=`å¾·` score=`39.34375` probability=`3.5167115e-15`
- id=`785` token=`The` score=`38.25` probability=`1.1779508e-15`
- id=`641` token=`In` score=`37` probability=`3.3748856e-16`
- id=`450` token=`de` score=`36.375` probability=`1.8064461e-16`
- id=`73891` token=`Deque` score=`35.8125` probability=`1.0292819e-16`
- Gold token `1912`: score=`72.625`, probability=`0.99999993`

#### MICD top-10 (score, probability)

- id=`641` token=`In` score=`58.75` probability=`0.99640639` [selected:micd]
- id=`1912` token=`De` score=`53.125` probability=`0.0035936026` [gold]
- id=`758` token=`ĠIn` score=`39.211182` probability=`3.2571331e-09`
- id=`18870` token=`Actor` score=`36.90625` probability=`3.2494991e-10`
- id=`785` token=`The` score=`36.75` probability=`2.7794438e-10`
- id=`35` token=`D` score=`34` probability=`1.776839e-11`
- id=`1581` token=`ĠDe` score=`33.703125` probability=`1.3204346e-11`
- id=`12089` token=`Ġactor` score=`33.148438` probability=`7.5826181e-12`
- id=`5621` token=`actor` score=`32.96875` probability=`6.3355146e-12`
- id=`71541` token=`Domin` score=`32.9375` probability=`6.1405913e-12`
- Gold token `1912`: score=`53.125`, probability=`0.0035936026`

### Decoding step 1

Selected: closed_book=`279` `Ġthe`; open_book=`35054` `Way`; cad=`35054` `Way`; micd=`279` `Ġthe`
Gold token: `35054` `Way`
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42` probability=`0.99999976` [selected:closed_book]
- id=`353` token=`Ġ*` score=`26.75` probability=`2.3823691e-07`
- id=`330` token=`Ġ"` score=`22.375` probability=`2.9989601e-09`
- id=`576` token=`ĠThe` score=`21.25` probability=`9.7361979e-10`
- id=`8729` token=`Ġreality` score=`20` probability=`2.7894674e-10`
- id=`5700` token=`Ġmovie` score=`19.625` probability=`1.917171e-10`
- id=`264` token=`Ġa` score=`19.5` probability=`1.6918975e-10`
- id=`220` token=`Ġ` score=`19` probability=`1.0261877e-10`
- id=`9508` token=`Ġmovies` score=`19` probability=`1.0261877e-10`
- id=`16390` token=`ĠDisney` score=`18.625` probability=`7.0528781e-11`
- Gold token `35054`: score=`4.1875`, probability=`3.786516e-17` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42.75` probability=`0.99999879`
- id=`353` token=`Ġ*` score=`29.125` probability=`1.2098657e-06`
- id=`330` token=`Ġ"` score=`21.125` probability=`4.0586472e-10`
- id=`3070` token=`Ġ**` score=`21.125` probability=`4.0586472e-10`
- id=`576` token=`ĠThe` score=`20.5` probability=`2.1724373e-10`
- id=`91204` token=`Ġ*"` score=`19.25` probability=`6.2241371e-11`
- id=`264` token=`Ġa` score=`18.125` probability=`2.0206815e-11`
- id=`419` token=`Ġthis` score=`18` probability=`1.7832451e-11`
- id=`2033` token=`Ġresponse` score=`17.5` probability=`1.0815928e-11`
- id=`10844` token=`cred` score=`17.5` probability=`1.0815928e-11`
- Gold token `35054`: score=`0.921875`, probability=`6.8277184e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`39.25` probability=`0.99994512`
- id=`353` token=`Ġ*` score=`28.75` probability=`2.7534938e-05`
- id=`330` token=`Ġ"` score=`28.25` probability=`1.6700784e-05`
- id=`419` token=`Ġthis` score=`27.125` probability=`5.4219508e-06`
- id=`2033` token=`Ġresponse` score=`26.375` probability=`2.5611482e-06`
- id=`264` token=`Ġa` score=`26` probability=`1.7602497e-06`
- id=`35921` token=`accur` score=`24.375` probability=`3.4661372e-07`
- id=`1973` token=`Ġorder` score=`23.75` probability=`1.8552895e-07`
- id=`458` token=`Ġan` score=`22.25` probability=`4.1397105e-08`
- id=`220` token=`Ġ` score=`22.125` probability=`3.6532817e-08`
- Gold token `35054`: score=`4.03125`, probability=`5.0660256e-16` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`2266` token=`Ġcontext` score=`6.5625` probability=`0.0046417696`
- id=`37597` token=`Ġcontexts` score=`6.4335938` probability=`0.0040803771`
- id=`34528` token=`<context` score=`6.046875` probability=`0.0027717272`
- id=`76743` token=`Ġcontexto` score=`5.96875` probability=`0.0025634286`
- id=`9328` token=`.Context` score=`5.703125` probability=`0.0019654489`
- id=`32399` token=`<_` score=`5.6445312` probability=`0.0018535949`
- id=`5635` token=`Ġctx` score=`5.484375` probability=`0.0015792826`
- id=`1972` token=`Context` score=`5.375` probability=`0.0014156597`
- id=`70694` token=`=context` score=`5.359375` probability=`0.001393712`
- id=`48617` token=`Ġ{_` score=`5.3203125` probability=`0.0013403197`
- Gold token `35054`: score=`-3.265625`, probability=`2.5025521e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`103105` token=`ç¾¡` score=`10.589844` probability=`0.014559567`
- id=`114635` token=`éĶ¥` score=`10.167969` probability=`0.0095483969`
- id=`115346` token=`åĽĽèĤ¢` score=`10.140625` probability=`0.0092908452`
- id=`109318` token=`çļĦåĬ¨ä½ľ` score=`10.125` probability=`0.009146804`
- id=`117065` token=`éĢĢè´§` score=`9.9765625` probability=`0.0078850379`
- id=`45331` token=`ÂŃing` score=`9.75` probability=`0.0062865003`
- id=`114666` token=`æº¢ä»·` score=`9.6737061` probability=`0.005824718`
- id=`112853` token=`çļĦä¼ĺçĤ¹` score=`9.6171875` probability=`0.0055046436`
- id=`111771` token=`å¤´é¡¶` score=`9.4765625` probability=`0.0047825172`
- id=`79945` token=`Ġsoften` score=`9.4277344` probability=`0.0045546054`
- Gold token `35054`: score=`-3.109375`, probability=`1.6355105e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`43.5` probability=`0.99999385`
- id=`353` token=`Ġ*` score=`31.5` probability=`6.1441746e-06`
- id=`3070` token=`Ġ**` score=`24.375` probability=`4.9444201e-09`
- id=`716` token=`Ġ_` score=`20.8125` probability=`1.402624e-10`
- id=`91204` token=`Ġ*"` score=`20.25` probability=`7.9919107e-11`
- id=`2266` token=`Ġcontext` score=`19.9375` probability=`5.8470068e-11`
- id=`330` token=`Ġ"` score=`19.875` probability=`5.4927546e-11`
- id=`576` token=`ĠThe` score=`19.75` probability=`4.8473389e-11`
- id=`2033` token=`Ġresponse` score=`18.625` probability=`1.5737005e-11`
- id=`419` token=`Ġthis` score=`17.75` probability=`6.5601598e-12`
- Gold token `35054`: score=`-2.34375`, probability=`1.2311463e-20` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`45.5` probability=`0.99999999` [selected:micd]
- id=`353` token=`Ġ*` score=`27.125` probability=`1.0467402e-08`
- id=`576` token=`ĠThe` score=`21.75` probability=`4.8473687e-11`
- id=`68572` token=`Ġrehears` score=`18.875` probability=`2.7346983e-12`
- id=`3070` token=`Ġ**` score=`18.75` probability=`2.4133627e-12`
- id=`91204` token=`Ġ*"` score=`18.75` probability=`2.4133627e-12`
- id=`21340` token=`Ġconfusion` score=`18.65625` probability=`2.1973918e-12`
- id=`19510` token=`depend` score=`18.15625` probability=`1.3327855e-12`
- id=`108379` token=`ä¸Ĭæĺł` score=`17.84375` probability=`9.7508669e-13`
- id=`566` token=`Ġhe` score=`17.6875` probability=`8.3403585e-13`
- Gold token `35054`: score=`1.078125`, probability=`5.1029911e-20` (**not in top-k**)

### Decoding step 2

Selected: closed_book=`5700` `Ġmovie`; open_book=`811` `ne`; cad=`811` `ne`; micd=`5700` `Ġmovie`
Gold token: `811` `ne`
#### z0 top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`43.5` probability=`0.99956862` [selected:closed_book]
- id=`220` token=`Ġ` score=`35.75` probability=`0.00043055673`
- id=`4531` token=`Ġfilm` score=`29.375` probability=`7.3350496e-07`
- id=`5883` token=`ĠTV` score=`26.375` probability=`3.6519062e-08`
- id=`100378` token=`çĶµå½±` score=`26` probability=`2.509916e-08`
- id=`22358` token=`Ġcomedy` score=`25.375` probability=`1.3434612e-08`
- id=`9508` token=`Ġmovies` score=`24.75` probability=`7.1910296e-09`
- id=`12425` token=`Ġtelevision` score=`24.25` probability=`4.3615799e-09`
- id=`353` token=`Ġ*` score=`23.25` probability=`1.6045356e-09`
- id=`20032` token=`movie` score=`22.375` probability=`6.6886995e-10`
- Gold token `811`: score=`-3.890625`, probability=`2.6201471e-21` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`51.75` probability=`1`
- id=`220` token=`Ġ` score=`31.25` probability=`1.2501529e-09`
- id=`4531` token=`Ġfilm` score=`30.875` probability=`8.5921666e-10`
- id=`100378` token=`çĶµå½±` score=`30` probability=`3.5817479e-10`
- id=`9508` token=`Ġmovies` score=`29.375` probability=`1.9171715e-10`
- id=`2266` token=`Ġcontext` score=`28.25` probability=`6.2241446e-11`
- id=`20032` token=`movie` score=`26.5` probability=`1.0815942e-11`
- id=`353` token=`Ġ*` score=`26.25` probability=`8.4234637e-12`
- id=`3070` token=`Ġ**` score=`24.625` probability=`1.6586784e-12`
- id=`5883` token=`ĠTV` score=`24.375` probability=`1.29178e-12`
- Gold token `811`: score=`-6.53125`, probability=`4.8839895e-26` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`40.25` probability=`0.60223292`
- id=`2266` token=`Ġcontext` score=`39.75` probability=`0.36527273`
- id=`3897` token=`Ġprovided` score=`37.25` probability=`0.029983412`
- id=`2661` token=`Ġgiven` score=`34.75` probability=`0.0024611883`
- id=`1467` token=`Ġtext` score=`30.625` probability=`3.9781404e-05`
- id=`21085` token=`Ġpassage` score=`28.625` probability=`5.3838276e-06`
- id=`4531` token=`Ġfilm` score=`27.875` probability=`2.5431401e-06`
- id=`11652` token=`Ġsentence` score=`27.375` probability=`1.5424924e-06`
- id=`2805` token=`Ġshort` score=`24.625` probability=`9.8608242e-08`
- id=`353` token=`Ġ*` score=`24.125` probability=`5.9808922e-08`
- Gold token `811`: score=`-2.40625`, probability=`1.7963481e-19` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`2266` token=`Ġcontext` score=`13.9375` probability=`0.67564554`
- id=`37597` token=`Ġcontexts` score=`10.882812` probability=`0.031848207`
- id=`9608` token=`ĠContext` score=`9.78125` probability=`0.010584796`
- id=`2147` token=`context` score=`9.4375` probability=`0.007505744`
- id=`76743` token=`Ġcontexto` score=`9.3203125` probability=`0.0066757469`
- id=`87336` token=`ĠCONTEXT` score=`8.9375` probability=`0.0045524639`
- id=`1972` token=`Context` score=`8.9375` probability=`0.0045524639`
- id=`65151` token=`Ġcontextual` score=`8.8352051` probability=`0.0041097971`
- id=`28413` token=`ĉcontext` score=`8.53125` probability=`0.0030325947`
- id=`70694` token=`=context` score=`8.3125` probability=`0.0024367583`
- Gold token `811`: score=`-2.640625`, probability=`4.2651146e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`11.5` probability=`0.084119286`
- id=`100378` token=`çĶµå½±` score=`10.875` probability=`0.045025809`
- id=`110411` token=`çļĦæ¯įäº²` score=`10.625` probability=`0.035066135`
- id=`116170` token=`ç»°` score=`10.34375` probability=`0.026469308`
- id=`90696` token=`ĠparamName` score=`10.0625` probability=`0.019980082`
- id=`43346` token=`.movie` score=`10` probability=`0.01876955`
- id=`27194` token=`&nbsp` score=`9.90625` probability=`0.017089869`
- id=`98539` token=`romo` score=`9.2421875` probability=`0.0087971109`
- id=`22441` token=`ãĢĢ` score=`9.1940002` probability=`0.0083832537`
- id=`21307` token=`Ġsynd` score=`9.0878906` probability=`0.0075392785`
- Gold token `811`: score=`-4.125`, probability=`1.3773499e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`60` probability=`0.99999998`
- id=`2266` token=`Ġcontext` score=`42.1875` probability=`1.8370862e-08`
- id=`100378` token=`çĶµå½±` score=`34` probability=`5.1090889e-12`
- id=`9508` token=`Ġmovies` score=`34` probability=`5.1090889e-12`
- id=`4531` token=`Ġfilm` score=`32.375` probability=`1.0060393e-12`
- id=`20032` token=`movie` score=`30.625` probability=`1.7482341e-13`
- id=`3070` token=`Ġ**` score=`29.875` probability=`8.2580731e-14`
- id=`43346` token=`.movie` score=`29.875` probability=`8.2580731e-14`
- id=`353` token=`Ġ*` score=`29.25` probability=`4.420228e-14`
- id=`42604` token=`(movie` score=`28.125` probability=`1.4350379e-14`
- Gold token `811`: score=`-9.171875`, probability=`9.0998949e-31` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`55` probability=`0.99998525` [selected:micd]
- id=`220` token=`Ġ` score=`43.875` probability=`1.4738982e-05`
- id=`100378` token=`çĶµå½±` score=`36.875` probability=`1.3440212e-08`
- id=`4531` token=`Ġfilm` score=`32.375` probability=`1.4930726e-10`
- id=`9508` token=`Ġmovies` score=`32` probability=`1.0261728e-10`
- id=`20032` token=`movie` score=`30.125` probability=`1.573687e-11`
- id=`16390` token=`ĠDisney` score=`28.875` probability=`4.5086887e-12`
- id=`3271` token=`Ġmove` score=`28.8125` probability=`4.2355211e-12`
- id=`5883` token=`ĠTV` score=`28.75` probability=`3.9789038e-12`
- id=`105720` token=`çĶµè§Ĩåī§` score=`28.6875` probability=`3.7378342e-12`
- Gold token `811`: score=`-8.015625`, probability=`4.2919572e-28` (**not in top-k**)

### Decoding step 3

Selected: closed_book=`353` `Ġ*`; open_book=`25631` `ĠWarren`; cad=`25631` `ĠWarren`; micd=`353` `Ġ*`
Gold token: `25631` `ĠWarren`
#### z0 top-10 (score, probability)

- id=`353` token=`Ġ*` score=`42.75` probability=`0.99889691` [selected:closed_book]
- id=`3070` token=`Ġ**` score=`35.75` probability=`0.00091087608`
- id=`91204` token=`Ġ*"` score=`33.5` probability=`9.6005632e-05`
- id=`330` token=`Ġ"` score=`33.5` probability=`9.6005632e-05`
- id=`716` token=`Ġ_` score=`26.5` probability=`8.7545805e-08`
- id=`17160` token=`Ġ***` score=`26.25` probability=`6.8180741e-08`
- id=`97932` token=`Ġ*[` score=`25` probability=`1.9534109e-08`
- id=`15630` token=`Ġ"*` score=`24.875` probability=`1.7238791e-08`
- id=`67961` token=`Ġ"**` score=`24` probability=`7.1861972e-09`
- id=`11232` token=`ĠHard` score=`22.25` probability=`1.2487738e-09`
- Gold token `25631`: score=`3.4375`, probability=`8.4395414e-18` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`353` token=`Ġ*` score=`46.75` probability=`0.99954565`
- id=`3070` token=`Ġ**` score=`39` probability=`0.00043054683`
- id=`91204` token=`Ġ*"` score=`36` probability=`2.1435665e-05`
- id=`330` token=`Ġ"` score=`33.75` probability=`2.2593024e-06`
- id=`716` token=`Ġ_` score=`30.625` probability=`9.9266821e-08`
- id=`17160` token=`Ġ***` score=`27.875` probability=`6.3459155e-09`
- id=`97932` token=`Ġ*[` score=`25.875` probability=`8.5882628e-10`
- id=`15630` token=`Ġ"*` score=`25.625` probability=`6.6885458e-10`
- id=`11232` token=`ĠHard` score=`24` probability=`1.3170528e-10`
- id=`67961` token=`Ġ"**` score=`24` probability=`1.3170528e-10`
- Gold token `25631`: score=`3.296875`, probability=`1.3438482e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`353` token=`Ġ*` score=`32.75` probability=`0.87959005`
- id=`330` token=`Ġ"` score=`30.75` probability=`0.11903957`
- id=`91204` token=`Ġ*"` score=`26` probability=`0.0010298941`
- id=`3070` token=`Ġ**` score=`24.5` probability=`0.00022980043`
- id=`11232` token=`ĠHard` score=`23` probability=`5.1275406e-05`
- id=`15630` token=`Ġ"*` score=`22.625` probability=`3.5241037e-05`
- id=`716` token=`Ġ_` score=`21.75` probability=`1.469065e-05`
- id=`2588` token=`Ġhard` score=`20.25` probability=`3.277927e-06`
- id=`67961` token=`Ġ"**` score=`19.125` probability=`1.0641871e-06`
- id=`1591` token=`Ġ""` score=`18.5` probability=`5.6961831e-07`
- Gold token `25631`: score=`6.625`, probability=`3.9658562e-12` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`716` token=`Ġ_` score=`4.125` probability=`0.00078418723`
- id=`353` token=`Ġ*` score=`4` probability=`0.0006920428`
- id=`19332` token=`Ġ*_` score=`3.375` probability=`0.00037042382`
- id=`3070` token=`Ġ**` score=`3.25` probability=`0.00032689787`
- id=`77712` token=`_hard` score=`3.25` probability=`0.00032689787`
- id=`32186` token=`Ġ_$` score=`3.0625` probability=`0.00027100785`
- id=`32399` token=`<_` score=`3.03125` probability=`0.00026266982`
- id=`77745` token=`Ġ*&` score=`2.875` probability=`0.0002246734`
- id=`98372` token=`Ġ*}ĊĊ` score=`2.8125` probability=`0.00021106113`
- id=`2588` token=`Ġhard` score=`2.75` probability=`0.00019827358`
- Gold token `25631`: score=`-0.140625`, probability=`1.101241e-05` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`14.5` probability=`0.5979053`
- id=`353` token=`Ġ*` score=`14` probability=`0.3626479`
- id=`17160` token=`Ġ***` score=`11.125` probability=`0.020459194`
- id=`91204` token=`Ġ*"` score=`10` probability=`0.0066421279`
- id=`716` token=`Ġ_` score=`8.875` probability=`0.0021563832`
- id=`53564` token=`ĠâĢİ` score=`8.21875` probability=`0.0011187169`
- id=`19332` token=`Ġ*_` score=`8` probability=`0.00089891426`
- id=`97932` token=`Ġ*[` score=`7.875` probability=`0.00079328905`
- id=`11777` token=`Ġ*,` score=`7.5625` probability=`0.00058038267`
- id=`37062` token=`Ġ*__` score=`7.4375` probability=`0.00051218591`
- Gold token `25631`: score=`-3.328125`, probability=`1.0813744e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`50.75` probability=`0.99979162`
- id=`3070` token=`Ġ**` score=`42.25` probability=`0.00020342597`
- id=`91204` token=`Ġ*"` score=`38.5` probability=`4.7841203e-06`
- id=`716` token=`Ġ_` score=`34.75` probability=`1.1251173e-07`
- id=`330` token=`Ġ"` score=`34` probability=`5.3146776e-08`
- id=`17160` token=`Ġ***` score=`29.5` probability=`5.9040735e-10`
- id=`97932` token=`Ġ*[` score=`26.75` probability=`3.7743479e-11`
- id=`15630` token=`Ġ"*` score=`26.375` probability=`2.5940688e-11`
- id=`11777` token=`Ġ*,` score=`25.875` probability=`1.5733823e-11`
- id=`11232` token=`ĠHard` score=`25.75` probability=`1.388505e-11`
- Gold token `25631`: score=`3.15625`, probability=`2.1389789e-21` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`56.75` probability=`0.99849706` [selected:micd]
- id=`3070` token=`Ġ**` score=`50.25` probability=`0.0015011796`
- id=`91204` token=`Ġ*"` score=`43.5` probability=`1.7577006e-06`
- id=`17160` token=`Ġ***` score=`37.375` probability=`3.8449545e-09`
- id=`330` token=`Ġ"` score=`36.5` probability=`1.6028155e-09`
- id=`716` token=`Ġ_` score=`35.375` probability=`5.20358e-10`
- id=`97932` token=`Ġ*[` score=`32.875` probability=`4.2713586e-11`
- id=`67961` token=`Ġ"**` score=`28.875` probability=`7.8232662e-13`
- id=`11777` token=`Ġ*,` score=`28.4375` probability=`5.0510803e-13`
- id=`74022` token=`Ġ"***` score=`28.375` probability=`4.7450508e-13`
- Gold token `25631`: score=`0.109375`, probability=`2.5155671e-25` (**not in top-k**)

### Decoding step 4

Selected: closed_book=`26907` `Hard`; open_book=`6342` `Ġplayed`; cad=`6342` `Ġplayed`; micd=`26907` `Hard`
Gold token: null
#### z0 top-10 (score, probability)

- id=`26907` token=`Hard` score=`49` probability=`0.99999999` [selected:closed_book]
- id=`11232` token=`ĠHard` score=`30.625` probability=`1.0467402e-08`
- id=`77712` token=`_hard` score=`27.25` probability=`3.5817479e-10`
- id=`785` token=`The` score=`27.25` probability=`3.5817479e-10`
- id=`39` token=`H` score=`27.125` probability=`3.1608814e-10`
- id=`18703` token=`hard` score=`26.5` probability=`1.6918979e-10`
- id=`26490` token=`Har` score=`25.125` probability=`4.2777878e-11`
- id=`99927` token=`ç¡¬` score=`25` probability=`3.7751345e-11`
- id=`38` token=`G` score=`23` probability=`5.109089e-12`
- id=`36730` token=`Easy` score=`22.125` probability=`2.1297851e-12`

#### zp top-10 (score, probability)

- id=`26907` token=`Hard` score=`50.5` probability=`0.99999999`
- id=`11232` token=`ĠHard` score=`31.625` probability=`6.3488001e-09`
- id=`77712` token=`_hard` score=`29.625` probability=`8.5921666e-10`
- id=`18703` token=`hard` score=`28.25` probability=`2.1724399e-10`
- id=`785` token=`The` score=`28` probability=`1.6918979e-10`
- id=`39` token=`H` score=`27` probability=`6.2241446e-11`
- id=`99927` token=`ç¡¬` score=`26` probability=`2.2897348e-11`
- id=`26490` token=`Har` score=`24.875` probability=`7.4336806e-12`
- id=`38` token=`G` score=`22.625` probability=`7.8350417e-13`
- id=`11976` token=`High` score=`21.375` probability=`2.244777e-13`

#### zm top-10 (score, probability)

- id=`26907` token=`Hard` score=`43.75` probability=`0.99999982`
- id=`11232` token=`ĠHard` score=`28` probability=`1.44498e-07`
- id=`785` token=`The` score=`25.625` probability=`1.3440408e-08`
- id=`18703` token=`hard` score=`25.125` probability=`8.1520192e-09`
- id=`39` token=`H` score=`25` probability=`7.1941317e-09`
- id=`77712` token=`_hard` score=`24.875` probability=`6.348799e-09`
- id=`26490` token=`Har` score=`22.625` probability=`6.6915849e-10`
- id=`99927` token=`ç¡¬` score=`21.75` probability=`2.7894676e-10`
- id=`38` token=`G` score=`21.125` probability=`1.4930944e-10`
- id=`33` token=`B` score=`20.25` probability=`6.2241435e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`45421` token=`Li` score=`3.03125` probability=`0.00013297508`
- id=`14030` token=`atos` score=`2.8632812` probability=`0.00011241451`
- id=`49477` token=`odus` score=`2.7451172` probability=`9.9885939e-05`
- id=`85036` token=`lien` score=`2.703125` probability=`9.5778357e-05`
- id=`33265` token=`Ġcps` score=`2.625` probability=`8.8580499e-05`
- id=`108094` token=`è¡Ĺå¤´` score=`2.625` probability=`8.8580499e-05`
- id=`100956` token=`ä»ĩ` score=`2.625` probability=`8.8580499e-05`
- id=`19963` token=`heat` score=`2.6210938` probability=`8.8235157e-05`
- id=`19696` token=`oses` score=`2.59375` probability=`8.5855164e-05`
- id=`12817` token=`owed` score=`2.5820312` probability=`8.4854921e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`26907` token=`Hard` score=`6.75` probability=`0.014255724`
- id=`77712` token=`_hard` score=`4.75` probability=`0.0019293024`
- id=`97293` token=`Detroit` score=`4.625` probability=`0.0017026034`
- id=`99927` token=`ç¡¬` score=`4.25` probability=`0.0011701811`
- id=`74488` token=`Girls` score=`3.875` probability=`0.0008042529`
- id=`38015` token=`Hope` score=`3.875` probability=`0.0008042529`
- id=`45421` token=`Li` score=`3.84375` probability=`0.00077950864`
- id=`34830` token=`Dest` score=`3.8125` probability=`0.00075552568`
- id=`61306` token=`Heat` score=`3.6875` probability=`0.00066674907`
- id=`1912` token=`De` score=`3.6875` probability=`0.00066674907`

#### CAD top-10 (score, probability)

- id=`26907` token=`Hard` score=`52` probability=`0.99999999`
- id=`11232` token=`ĠHard` score=`32.625` probability=`3.8507419e-09`
- id=`77712` token=`_hard` score=`32` probability=`2.0611536e-09`
- id=`18703` token=`hard` score=`30` probability=`2.7894681e-10`
- id=`785` token=`The` score=`28.75` probability=`7.9919598e-11`
- id=`99927` token=`ç¡¬` score=`27` probability=`1.3887944e-11`
- id=`39` token=`H` score=`26.875` probability=`1.2256067e-11`
- id=`26490` token=`Har` score=`24.625` probability=`1.29178e-12`
- id=`70745` token=`-hard` score=`22.375` probability=`1.3615261e-13`
- id=`38015` token=`Hope` score=`22.25` probability=`1.2015426e-13`

#### MICD top-10 (score, probability)

- id=`26907` token=`Hard` score=`55.75` probability=`1` [selected:micd]
- id=`11232` token=`ĠHard` score=`34.25` probability=`4.5990554e-10`
- id=`77712` token=`_hard` score=`32` probability=`4.8473687e-11`
- id=`18703` token=`hard` score=`29.625` probability=`4.5087552e-12`
- id=`785` token=`The` score=`29.625` probability=`4.5087552e-12`
- id=`99927` token=`ç¡¬` score=`29.25` probability=`3.0988191e-12`
- id=`39` token=`H` score=`29.125` probability=`2.7346983e-12`
- id=`26490` token=`Har` score=`27.375` probability=`4.7521931e-13`
- id=`36730` token=`Easy` score=`24.625` probability=`3.0379754e-14`
- id=`38` token=`G` score=`24.5` probability=`2.6810039e-14`

### Decoding step 5

Selected: closed_book=`3959` `ball`; open_book=`279` `Ġthe`; cad=`279` `Ġthe`; micd=`3959` `ball`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.99988484` [selected:closed_book]
- id=`35907` token=`Ball` score=`26.5` probability=`7.484321e-05`
- id=`12836` token=`ĠBall` score=`25.875` probability=`4.0060683e-05`
- id=`77959` token=`çĲĥ` score=`20.25` probability=`1.4448138e-07`
- id=`2153` token=`core` score=`18.375` probability=`2.2156938e-08`
- id=`65` token=`b` score=`18.25` probability=`1.9553429e-08`
- id=`67202` token=`-ball` score=`18` probability=`1.5228226e-08`
- id=`55808` token=`_ball` score=`17.625` probability=`1.0466196e-08`
- id=`45518` token=`balls` score=`17.625` probability=`1.0466196e-08`
- id=`19420` token=`ĠBal` score=`17` probability=`5.6021512e-09`

#### zp top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.9998161`
- id=`12836` token=`ĠBall` score=`26.875` probability=`0.00010888874`
- id=`35907` token=`Ball` score=`26.5` probability=`7.4838065e-05`
- id=`67202` token=`-ball` score=`19.125` probability=`4.6903013e-08`
- id=`77959` token=`çĲĥ` score=`18.625` probability=`2.8448116e-08`
- id=`55808` token=`_ball` score=`18.5` probability=`2.5105374e-08`
- id=`65` token=`b` score=`18.375` probability=`2.2155415e-08`
- id=`19420` token=`ĠBal` score=`17.75` probability=`1.1858939e-08`
- id=`2153` token=`core` score=`17.125` probability=`6.3476326e-09`
- id=`45518` token=`balls` score=`17.125` probability=`6.3476326e-09`

#### zm top-10 (score, probability)

- id=`3959` token=`ball` score=`35` probability=`0.99970111`
- id=`35907` token=`Ball` score=`26.25` probability=`0.00015841396`
- id=`12836` token=`ĠBall` score=`26.125` probability=`0.00013979983`
- id=`77959` token=`çĲĥ` score=`19.625` probability=`2.1018055e-07`
- id=`67202` token=`-ball` score=`19` probability=`1.1250154e-07`
- id=`2153` token=`core` score=`19` probability=`1.1250154e-07`
- id=`55808` token=`_ball` score=`17.875` probability=`3.6523902e-08`
- id=`65` token=`b` score=`17.875` probability=`3.6523902e-08`
- id=`19420` token=`ĠBal` score=`17.875` probability=`3.6523902e-08`
- id=`45518` token=`balls` score=`17.5` probability=`2.5102486e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`102954` token=`åĿ¤` score=`4.5234375` probability=`0.00034011033`
- id=`87550` token=`krit` score=`4` probability=`0.0002015087`
- id=`96215` token=`ĠDuis` score=`3.96875` probability=`0.00019530893`
- id=`118756` token=`æİĴåĲįç¬¬ä¸Ģ` score=`3.90625` probability=`0.00018347576`
- id=`27773` token=`æŀľ` score=`3.90625` probability=`0.00018347576`
- id=`119931` token=`åĴİ` score=`3.8125` probability=`0.00016705658`
- id=`68395` token=`ĠVoor` score=`3.8007812` probability=`0.00016511031`
- id=`9167` token=`ĠMass` score=`3.71875` probability=`0.00015210675`
- id=`40125` token=`.FC` score=`3.7109375` probability=`0.00015092304`
- id=`33120` token=`-brand` score=`3.59375` probability=`0.00013423373`

#### zp_minus_zm top-10 (score, probability)

- id=`64998` token=`ĠMonter` score=`5.375` probability=`0.00094316246`
- id=`3090` token=`IV` score=`4.7773438` probability=`0.00051883312`
- id=`100750` token=`èĴĻ` score=`4.578125` probability=`0.00042511663`
- id=`16824` token=`ĠIV` score=`4.359375` probability=`0.00034159081`
- id=`53438` token=`.MM` score=`4.265625` probability=`0.00031102197`
- id=`38254` token=`ĠMF` score=`4.2265625` probability=`0.0002991069`
- id=`99305` token=`åĽ¢` score=`4.203125` probability=`0.0002921781`
- id=`91340` token=`IVA` score=`4.15625` probability=`0.00027879829`
- id=`102954` token=`åĿ¤` score=`4.0859375` probability=`0.00025986858`
- id=`50457` token=`KK` score=`4.078125` probability=`0.00025784627`

#### CAD top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.99962894`
- id=`12836` token=`ĠBall` score=`27.875` probability=`0.00029593488`
- id=`35907` token=`Ball` score=`26.5` probability=`7.4824055e-05`
- id=`67202` token=`-ball` score=`20.25` probability=`1.4444441e-07`
- id=`55808` token=`_ball` score=`19.375` probability=`6.0213387e-08`
- id=`19420` token=`ĠBal` score=`18.5` probability=`2.5100674e-08`
- id=`65` token=`b` score=`18.5` probability=`2.5100674e-08`
- id=`1419` token=`back` score=`17.125` probability=`6.3464443e-09`
- id=`77959` token=`çĲĥ` score=`17` probability=`5.6007175e-09`
- id=`42063` token=`ĠSell` score=`16.875` probability=`4.9426158e-09`

#### MICD top-10 (score, probability)

- id=`3959` token=`ball` score=`37` probability=`0.99993338` [selected:micd]
- id=`35907` token=`Ball` score=`26.75` probability=`3.5355145e-05`
- id=`12836` token=`ĠBall` score=`26.625` probability=`3.1200806e-05`
- id=`77959` token=`çĲĥ` score=`19.25` probability=`1.9554378e-08`
- id=`65` token=`b` score=`18.75` probability=`1.186033e-08`
- id=`55808` token=`_ball` score=`18.25` probability=`7.1936538e-09`
- id=`67202` token=`-ball` score=`18.125` probability=`6.3483772e-09`
- id=`1419` token=`back` score=`17.375` probability=`2.998761e-09`
- id=`45518` token=`balls` score=`17.25` probability=`2.6463973e-09`
- id=`19420` token=`ĠBal` score=`16.875` probability=`1.8188405e-09`

### Decoding step 6

Selected: closed_book=`9` `*`; open_book=`3668` `Ġcharacter`; cad=`3476` `Ġrole`; micd=`12314` `*,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`9` token=`*` score=`44.5` probability=`0.98201315` [selected:closed_book]
- id=`12314` token=`*,` score=`40.5` probability=`0.017986198`
- id=`25` token=`:` score=`30.25` probability=`6.3594702e-07`
- id=`80103` token=`*:` score=`25.625` probability=`6.2346052e-09`
- id=`6599` token=`*(` score=`25.375` probability=`4.8555154e-09`
- id=`28007` token=`,*` score=`25.125` probability=`3.7814792e-09`
- id=`353` token=`Ġ*` score=`22.75` probability=`3.5173236e-10`
- id=`19922` token=`*.` score=`22.75` probability=`3.5173236e-10`
- id=`334` token=`**` score=`21` probability=`6.1121919e-11`
- id=`320` token=`Ġ(` score=`20.75` probability=`4.7601798e-11`

#### zp top-10 (score, probability)

- id=`12314` token=`*,` score=`44.5` probability=`0.99979654`
- id=`9` token=`*` score=`36` probability=`0.00020342697`
- id=`28007` token=`,*` score=`27.125` probability=`2.8447559e-08`
- id=`97219` token=`**,` score=`25.5` probability=`5.6016565e-09`
- id=`25` token=`:` score=`23.25` probability=`5.9041025e-10`
- id=`80103` token=`*:` score=`22.75` probability=`3.5810192e-10`
- id=`11777` token=`Ġ*,` score=`22.5` probability=`2.7889005e-10`
- id=`19922` token=`*.` score=`22` probability=`1.6915537e-10`
- id=`6599` token=`*(` score=`21.5` probability=`1.0259792e-10`
- id=`52816` token=`.*,` score=`20.125` probability=`2.5940816e-11`

#### zm top-10 (score, probability)

- id=`12314` token=`*,` score=`36.75` probability=`0.93990672`
- id=`9` token=`*` score=`34` probability=`0.060086227`
- id=`28007` token=`,*` score=`24.375` probability=`3.9690863e-06`
- id=`25` token=`:` score=`23.875` probability=`2.4073725e-06`
- id=`80103` token=`*:` score=`21.875` probability=`3.2580244e-07`
- id=`19922` token=`*.` score=`21.125` probability=`1.5389818e-07`
- id=`97219` token=`**,` score=`20.5` probability=`8.2375758e-08`
- id=`6599` token=`*(` score=`19.75` probability=`3.8911553e-08`
- id=`11` token=`,` score=`18.5` probability=`1.1148347e-08`
- id=`11777` token=`Ġ*,` score=`18.375` probability=`9.8383813e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`93954` token=`--,` score=`7.9394531` probability=`0.002306691`
- id=`54497` token=`~,` score=`7.875` probability=`0.0021627074`
- id=`22432` token=`++,` score=`7.25` probability=`0.0011576139`
- id=`69979` token=`,**` score=`7.203125` probability=`0.0011046029`
- id=`26000` token=`,sizeof` score=`7.171875` probability=`0.0010706178`
- id=`82978` token=`Ġ",",` score=`7.046875` probability=`0.00094481691`
- id=`85971` token=`,',` score=`7.046875` probability=`0.00094481691`
- id=`58867` token=`evil` score=`7.046875` probability=`0.00094481691`
- id=`99695` token=`æģ¶` score=`7` probability=`0.00090155059`
- id=`91114` token=`,buf` score=`6.9882812` probability=`0.00089104721`

#### zp_minus_zm top-10 (score, probability)

- id=`12314` token=`*,` score=`7.75` probability=`0.03761913`
- id=`78238` token=`âĢİ` score=`5.25` probability=`0.0030879663`
- id=`97219` token=`**,` score=`5` probability=`0.0024049105`
- id=`5760` token=`ÂŃ` score=`4.859375` probability=`0.0020894225`
- id=`27194` token=`&nbsp` score=`4.5625` probability=`0.0015527269`
- id=`11777` token=`Ġ*,` score=`4.125` probability=`0.0010025159`
- id=`49855` token=`ĠÂŃ` score=`3.703125` probability=`0.00065746595`
- id=`53564` token=`ĠâĢİ` score=`3.671875` probability=`0.00063723785`
- id=`378` token=`âĢ` score=`3.625` probability=`0.00060805661`
- id=`15692` token=`âĢĭ` score=`3.5` probability=`0.00053660807`

#### CAD top-10 (score, probability)

- id=`12314` token=`*,` score=`48.5` probability=`0.99999993`
- id=`97219` token=`**,` score=`31.875` probability=`6.0235734e-08`
- id=`28007` token=`,*` score=`29.125` probability=`3.8507417e-09`
- id=`9` token=`*` score=`27.5` probability=`7.5825599e-10`
- id=`11777` token=`Ġ*,` score=`26.875` probability=`4.0586519e-10`
- id=`6878` token=`_,` score=`24.3125` probability=`3.1296963e-11`
- id=`52816` token=`.*,` score=`24.3125` probability=`3.1296963e-11`
- id=`60778` token=`#,` score=`22.75` probability=`6.5601997e-12`
- id=`1335` token=`,"` score=`22.375` probability=`4.5087549e-12`
- id=`54876` token=`$,` score=`22.125` probability=`3.5114219e-12`

#### MICD top-10 (score, probability)

- id=`12314` token=`*,` score=`48.25` probability=`0.85195279` [selected:micd]
- id=`9` token=`*` score=`46.5` probability=`0.1480472`
- id=`25` token=`:` score=`29.625` probability=`6.9451368e-09`
- id=`28007` token=`,*` score=`27.875` probability=`1.2068838e-09`
- id=`6599` token=`*(` score=`27.125` probability=`5.7009155e-10`
- id=`80103` token=`*:` score=`26.5` probability=`3.0514802e-10`
- id=`97219` token=`**,` score=`24.125` probability=`2.8383187e-11`
- id=`19922` token=`*.` score=`23.625` probability=`1.7215273e-11`
- id=`4806` token=`)*` score=`22.875` probability=`8.1319192e-12`
- id=`11777` token=`Ġ*,` score=`22.25` probability=`4.3527027e-12`

### Decoding step 7

Selected: closed_book=`320` `Ġ(`; open_book=`479` `ĠG`; cad=`315` `Ġof`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`37` probability=`0.99938205`
- id=`892` token=`Ġwhich` score=`28.875` probability=`0.00029586179`
- id=`479` token=`ĠG` score=`28.75` probability=`0.00026109711`
- id=`330` token=`Ġ"` score=`27.125` probability=`5.141307e-05`
- id=`3070` token=`Ġ**` score=`24.625` probability=`4.2202418e-06`
- id=`5880` token=`Ġreleased` score=`24.5` probability=`3.7243503e-06`
- id=`1083` token=`Ġalso` score=`22.875` probability=`7.3336805e-07`
- id=`1052` token=`Ġthere` score=`22.5` probability=`5.04036e-07`
- id=`264` token=`Ġa` score=`21` probability=`1.1246563e-07`
- id=`6342` token=`Ġplayed` score=`20.125` probability=`4.6882651e-08`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42.75` probability=`0.99978343`
- id=`479` token=`ĠG` score=`34.25` probability=`0.0002034243` [selected:open_book]
- id=`3070` token=`Ġ**` score=`31.5` probability=`1.3004481e-05`
- id=`619` token=`ĠJ` score=`26.25` probability=`6.8241252e-08`
- id=`330` token=`Ġ"` score=`26.25` probability=`6.8241252e-08`
- id=`1581` token=`ĠDe` score=`23` probability=`2.6460005e-09`
- id=`892` token=`Ġwhich` score=`19.75` probability=`1.0259657e-10`
- id=`353` token=`Ġ*` score=`19.125` probability=`5.4915988e-11`
- id=`38` token=`G` score=`18.875` probability=`4.2768614e-11`
- id=`3668` token=`Ġcharacter` score=`18.625` probability=`3.330823e-11`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`33` probability=`0.99898431`
- id=`479` token=`ĠG` score=`25.875` probability=`0.00080391565`
- id=`330` token=`Ġ"` score=`23.875` probability=`0.00010879815`
- id=`892` token=`Ġwhich` score=`23.25` probability=`5.8235454e-05`
- id=`1052` token=`Ġthere` score=`22.625` probability=`3.1171192e-05`
- id=`3070` token=`Ġ**` score=`20` probability=`2.2580336e-06`
- id=`6342` token=`Ġplayed` score=`19.625` probability=`1.5519223e-06`
- id=`264` token=`Ġa` score=`19.5` probability=`1.3695666e-06`
- id=`1083` token=`Ġalso` score=`19.5` probability=`1.3695666e-06`
- id=`432` token=`Ġit` score=`19.375` probability=`1.2086383e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`8934` token=`.De` score=`11.875` probability=`0.1704749`
- id=`1912` token=`De` score=`11.734375` probability=`0.14811116`
- id=`1581` token=`ĠDe` score=`11.6875` probability=`0.14132865`
- id=`619` token=`ĠJ` score=`11.1875` probability=`0.085720161`
- id=`24597` token=`_De` score=`10.609375` probability=`0.048084653`
- id=`2259` token=`_de` score=`10.547363` probability=`0.045193413`
- id=`85374` token=`<J` score=`9.40625` probability=`0.014437631`
- id=`41` token=`J` score=`9.1875` probability=`0.011600962`
- id=`2881` token=`_DE` score=`9` probability=`0.0096175356`
- id=`22549` token=`/de` score=`8.734375` probability=`0.0073740203`

#### zp_minus_zm top-10 (score, probability)

- id=`1581` token=`ĠDe` score=`11.875` probability=`0.27983549`
- id=`3070` token=`Ġ**` score=`11.5` probability=`0.19232793`
- id=`1912` token=`De` score=`11.359375` probability=`0.1670974`
- id=`619` token=`ĠJ` score=`10.5625` probability=`0.075316699`
- id=`8934` token=`.De` score=`10.21875` probability=`0.053407537`
- id=`2259` token=`_de` score=`10.070312` probability=`0.046040175`
- id=`279` token=`Ġthe` score=`9.75` probability=`0.033421583`
- id=`2303` token=`ĠĠĊ` score=`8.6875` probability=`0.01155019`
- id=`479` token=`ĠG` score=`8.375` probability=`0.0084502994`
- id=`24597` token=`_De` score=`8.1796875` probability=`0.0069510267`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`48.5` probability=`0.99978483`
- id=`479` token=`ĠG` score=`39.75` probability=`0.00015842723`
- id=`3070` token=`Ġ**` score=`38.375` probability=`4.0056676e-05`
- id=`619` token=`ĠJ` score=`37.4375` probability=`1.568642e-05`
- id=`1581` token=`ĠDe` score=`34.6875` probability=`1.0027993e-06`
- id=`330` token=`Ġ"` score=`25.375` probability=`9.0541284e-11`
- id=`1912` token=`De` score=`25.109375` probability=`6.942041e-11`
- id=`2303` token=`ĠĠĊ` score=`23.9375` probability=`2.150544e-11`
- id=`38` token=`G` score=`23.4375` probability=`1.3043709e-11`
- id=`2646` token=`_G` score=`21.5` probability=`1.8791244e-12`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`46.75` probability=`0.99990962` [selected:micd]
- id=`479` token=`ĠG` score=`37.125` probability=`6.6050538e-05`
- id=`3070` token=`Ġ**` score=`36.125` probability=`2.4298635e-05`
- id=`330` token=`Ġ"` score=`29.5` probability=`3.2238953e-08`
- id=`619` token=`ĠJ` score=`25.625` probability=`6.6909813e-10`
- id=`892` token=`Ġwhich` score=`25.375` probability=`5.2109415e-10`
- id=`1581` token=`ĠDe` score=`23.1875` probability=`5.8465143e-11`
- id=`353` token=`Ġ*` score=`21.625` probability=`1.225496e-11`
- id=`38` token=`G` score=`21` probability=`6.5596072e-12`
- id=`334` token=`**` score=`20.8125` probability=`5.4381054e-12`

### Decoding step 8

Selected: closed_book=`16` `1`; open_book=`7671` `-B`; cad=`619` `ĠJ`; micd=`3668` `Ġcharacter`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`45.75` probability=`0.99992495`
- id=`3476` token=`Ġrole` score=`36.25` probability=`7.4846212e-05`
- id=`12089` token=`Ġactor` score=`30.125` probability=`1.6372542e-07`
- id=`29399` token=`Ġnickname` score=`28.5` probability=`3.2239448e-08`
- id=`100780` token=`è§Ĵèī²` score=`26.75` probability=`5.6023759e-09`
- id=`19190` token=`character` score=`26` probability=`2.646375e-09`
- id=`330` token=`Ġ"` score=`24.5` probability=`5.9048608e-10`
- id=`43582` token=`Ġfictional` score=`24.125` probability=`4.0583475e-10`
- id=`5766` token=`Ġcharacters` score=`23.75` probability=`2.7892587e-10`
- id=`2781` token=`Ġplayer` score=`23.625` probability=`2.4615122e-10`

#### zp top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`49.5` probability=`0.99997214`
- id=`3476` token=`Ġrole` score=`39` probability=`2.7535682e-05`
- id=`100780` token=`è§Ĵèī²` score=`34.5` probability=`3.058938e-07`
- id=`12089` token=`Ġactor` score=`31.25` probability=`1.186079e-08`
- id=`19190` token=`character` score=`31.125` probability=`1.046711e-08`
- id=`15633` token=`ĠCharacter` score=`27.125` probability=`1.9171181e-10`
- id=`5766` token=`Ġcharacters` score=`26.375` probability=`9.0558246e-11`
- id=`107201` token=`çļĦè§Ĵèī²` score=`24.625` probability=`1.5736664e-11`
- id=`29399` token=`Ġnickname` score=`24.5` probability=`1.3887557e-11`
- id=`12404` token=`Character` score=`23.625` probability=`5.789195e-12`

#### zm top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`44.25` probability=`0.99801325`
- id=`3476` token=`Ġrole` score=`38` probability=`0.0019266188`
- id=`12089` token=`Ġactor` score=`34.5` probability=`5.8178847e-05`
- id=`2781` token=`Ġplayer` score=`31` probability=`1.7568489e-06`
- id=`29399` token=`Ġnickname` score=`27.375` probability=`4.6818438e-08`
- id=`330` token=`Ġ"` score=`27.375` probability=`4.6818438e-08`
- id=`23654` token=`Ġactress` score=`27` probability=`3.2177811e-08`
- id=`1697` token=`Ġperson` score=`26.625` probability=`2.2115464e-08`
- id=`33780` token=`Ġathlete` score=`26.25` probability=`1.5199722e-08`
- id=`100780` token=`è§Ĵèī²` score=`25.625` probability=`8.1358247e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`100780` token=`è§Ĵèī²` score=`7.75` probability=`0.022635817`
- id=`104013` token=`äººçī©` score=`6.3125` probability=`0.0053764777`
- id=`48391` token=`åŃĹç¬¦` score=`6.0625` probability=`0.0041872051`
- id=`47179` token=`.character` score=`5.875` probability=`0.0034713149`
- id=`94119` token=`.setCharacter` score=`5.625` probability=`0.0027034628`
- id=`12404` token=`Character` score=`5.5` probability=`0.0023857975`
- id=`54821` token=`-role` score=`5.34375` probability=`0.0020406808`
- id=`101839` token=`èĶ½` score=`5.2890625` probability=`0.0019320777`
- id=`40988` token=`_character` score=`5.1875` probability=`0.0017454868`
- id=`19190` token=`character` score=`5.125` probability=`0.0016397331`

#### zp_minus_zm top-10 (score, probability)

- id=`100780` token=`è§Ĵèī²` score=`8.875` probability=`0.083006886`
- id=`12404` token=`Character` score=`7.5` probability=`0.020987427`
- id=`108886` token=`çĺ¾` score=`6.8359375` probability=`0.010803402`
- id=`84529` token=`_Character` score=`6.625` probability=`0.0087488614`
- id=`15633` token=`ĠCharacter` score=`6.625` probability=`0.0087488614`
- id=`19190` token=`character` score=`6.625` probability=`0.0087488614`
- id=`68877` token=`_CHARACTER` score=`6.4375` probability=`0.0072530608`
- id=`65917` token=`_LT` score=`6.0703125` probability=`0.0050240484`
- id=`107201` token=`çļĦè§Ĵèī²` score=`5.875` probability=`0.0041326695`
- id=`47179` token=`.character` score=`5.625` probability=`0.0032185262`

#### CAD top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`53.25` probability=`0.99997313`
- id=`100780` token=`è§Ĵèī²` score=`42.25` probability=`1.6701252e-05`
- id=`3476` token=`Ġrole` score=`41.75` probability=`1.0129821e-05`
- id=`19190` token=`character` score=`36.25` probability=`4.1398265e-08`
- id=`12089` token=`Ġactor` score=`32.375` probability=`8.5919357e-10`
- id=`15633` token=`ĠCharacter` score=`31.875` probability=`5.2112724e-10`
- id=`107201` token=`çļĦè§Ĵèī²` score=`29.5` probability=`4.8472384e-11`
- id=`12404` token=`Character` score=`29.125` probability=`3.331455e-11`
- id=`5766` token=`Ġcharacters` score=`29` probability=`2.9399987e-11`
- id=`47179` token=`.character` score=`27.75` probability=`8.4232374e-12`

#### MICD top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`51` probability=`0.99999871` [selected:micd]
- id=`3476` token=`Ġrole` score=`37.25` probability=`1.0677026e-06`
- id=`100780` token=`è§Ĵèī²` score=`35.625` probability=`2.1024311e-07`
- id=`19190` token=`character` score=`32.625` probability=`1.0467388e-08`
- id=`15633` token=`ĠCharacter` score=`29` probability=`2.7894645e-10`
- id=`12089` token=`Ġactor` score=`26.875` probability=`3.3315402e-11`
- id=`12404` token=`Character` score=`25.625` probability=`9.5450226e-12`
- id=`29399` token=`Ġnickname` score=`25.625` probability=`9.5450226e-12`
- id=`107201` token=`çļĦè§Ĵèī²` score=`25.625` probability=`9.5450226e-12`
- id=`5766` token=`Ġcharacters` score=`25.5` probability=`8.4234529e-12`

### Decoding step 9

Selected: closed_book=`24` `9`; open_book=`6115` `aby`; cad=`40221` `arius`; micd=`479` `ĠG`
Gold token: null
#### z0 top-10 (score, probability)

- id=`330` token=`Ġ"` score=`35` probability=`0.81608025`
- id=`479` token=`ĠG` score=`33.5` probability=`0.18209212`
- id=`3070` token=`Ġ**` score=`28.875` probability=`0.0017851683`
- id=`6941` token=`Ġnamed` score=`24.375` probability=`1.9831429e-05`
- id=`13862` token=`Ġreferred` score=`23.375` probability=`7.2955748e-06`
- id=`3881` token=`Ġknown` score=`23.25` probability=`6.4383222e-06`
- id=`315` token=`Ġof` score=`22.5` probability=`3.0412481e-06`
- id=`89134` token=`Ġnicknamed` score=`21.375` probability=`9.8734869e-07`
- id=`16046` token=`ĠGreg` score=`21.375` probability=`9.8734869e-07`
- id=`1036` token=`ĠâĢľ` score=`21` probability=`6.7859417e-07`

#### zp top-10 (score, probability)

- id=`479` token=`ĠG` score=`43.25` probability=`0.85084742`
- id=`330` token=`Ġ"` score=`41.5` probability=`0.14785511`
- id=`3070` token=`Ġ**` score=`36.75` probability=`0.0012791974`
- id=`619` token=`ĠJ` score=`32.5` probability=`1.824677e-05`
- id=`9902` token=`Ġ``` score=`24.375` probability=`5.4018602e-09`
- id=`1036` token=`ĠâĢľ` score=`24.375` probability=`5.4018602e-09`
- id=`3881` token=`Ġknown` score=`24.25` probability=`4.7671249e-09`
- id=`6941` token=`Ġnamed` score=`24` probability=`3.7126406e-09`
- id=`67961` token=`Ġ"**` score=`23.625` probability=`2.5516581e-09`
- id=`89134` token=`Ġnicknamed` score=`23.375` probability=`1.9872333e-09`

#### zm top-10 (score, probability)

- id=`330` token=`Ġ"` score=`35.5` probability=`0.8174073`
- id=`479` token=`ĠG` score=`34` probability=`0.18238822`
- id=`6941` token=`Ġnamed` score=`26.125` probability=`6.9331045e-05`
- id=`315` token=`Ġof` score=`25.875` probability=`5.3995072e-05`
- id=`13862` token=`Ġreferred` score=`25.125` probability=`2.5505466e-05`
- id=`3070` token=`Ġ**` score=`25.125` probability=`2.5505466e-05`
- id=`3881` token=`Ġknown` score=`24.875` probability=`1.9863677e-05`
- id=`20617` token=`ĠBaby` score=`22.875` probability=`2.6882564e-06`
- id=`16626` token=`Ġcommonly` score=`22.125` probability=`1.2698424e-06`
- id=`89134` token=`Ġnicknamed` score=`22` probability=`1.120632e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`619` token=`ĠJ` score=`14.875` probability=`0.93308064`
- id=`104780` token=`è´¾` score=`10.148438` probability=`0.0082641686`
- id=`41` token=`J` score=`10.109375` probability=`0.0079475733`
- id=`9902` token=`Ġ``` score=`9.875` probability=`0.0062870479`
- id=`479` token=`ĠG` score=`9.75` probability=`0.0055483003`
- id=`3503` token=`.J` score=`9.046875` probability=`0.0027466078`
- id=`10598` token=`_J` score=`8.78125` probability=`0.0021058973`
- id=`85374` token=`<J` score=`8.625` probability=`0.0018012694`
- id=`144028` token=`ï¼ª` score=`8.234375` probability=`0.0012187998`
- id=`17100` token=`ĉJ` score=`8.171875` probability=`0.0011449565`

#### zp_minus_zm top-10 (score, probability)

- id=`619` token=`ĠJ` score=`16` probability=`0.95408995`
- id=`3070` token=`Ġ**` score=`11.625` probability=`0.01201022`
- id=`41` token=`J` score=`11` probability=`0.0064286075`
- id=`104780` token=`è´¾` score=`10.996094` probability=`0.0064035447`
- id=`65369` token=`ĠJObject` score=`9.546875` probability=`0.0015032553`
- id=`144028` token=`ï¼ª` score=`9.484375` probability=`0.0014121777`
- id=`10598` token=`_J` score=`9.421875` probability=`0.0013266181`
- id=`479` token=`ĠG` score=`9.25` probability=`0.0011171245`
- id=`40159` token=`ĠJama` score=`8.875` probability=`0.00076778767`
- id=`149869` token=`ðĿĲ½` score=`8.8671875` probability=`0.0007618127`

#### CAD top-10 (score, probability)

- id=`479` token=`ĠG` score=`53` probability=`0.98953558`
- id=`330` token=`Ġ"` score=`48` probability=`0.0066674383`
- id=`619` token=`ĠJ` score=`47.375` probability=`0.0035688226`
- id=`3070` token=`Ġ**` score=`44.625` probability=`0.00022814719`
- id=`9902` token=`Ġ``` score=`34.25` probability=`7.1188506e-09`
- id=`67961` token=`Ġ"**` score=`28.625` probability=`2.5674584e-11`
- id=`1036` token=`ĠâĢľ` score=`27.75` probability=`1.0702759e-11`
- id=`38` token=`G` score=`26.5625` probability=`3.2641571e-12`
- id=`1591` token=`Ġ""` score=`25.625` probability=`1.2782623e-12`
- id=`89134` token=`Ġnicknamed` score=`25.375` probability=`9.9551167e-13`

#### MICD top-10 (score, probability)

- id=`479` token=`ĠG` score=`42.75` probability=`0.78168834` [selected:micd]
- id=`330` token=`Ġ"` score=`41` probability=`0.13583707`
- id=`3070` token=`Ġ**` score=`40.5` probability=`0.082389345`
- id=`619` token=`ĠJ` score=`33.625` probability=`8.5132715e-05`
- id=`67961` token=`Ġ"**` score=`26.875` probability=`9.9680162e-08`
- id=`1036` token=`ĠâĢľ` score=`24.375` probability=`8.1822459e-09`
- id=`9902` token=`Ġ``` score=`23.25` probability=`2.6563863e-09`
- id=`89134` token=`Ġnicknamed` score=`22.75` probability=`1.6111798e-09`
- id=`3881` token=`Ġknown` score=`22.625` probability=`1.4218611e-09`
- id=`6941` token=`Ġnamed` score=`22.25` probability=`9.7722992e-10`

### Decoding step 10

Selected: closed_book=`24` `9`; open_book=`320` `Ġ(`; cad=`330` `Ġ"`; micd=`7671` `-B`
Gold token: null
#### z0 top-10 (score, probability)

- id=`13` token=`.` score=`35.5` probability=`0.65797123`
- id=`7671` token=`-B` score=`34.75` probability=`0.3108036`
- id=`20617` token=`ĠBaby` score=`31.875` probability=`0.017534339`
- id=`1785` token=`.B` score=`31.625` probability=`0.013655757`
- id=`12` token=`-` score=`25.5` probability=`2.9871848e-05`
- id=`330` token=`Ġ"` score=`22.375` probability=`1.3124774e-06`
- id=`425` token=`ĠB` score=`21.75` probability=`7.0251852e-07`
- id=`1668` token=`_B` score=`21.75` probability=`7.0251852e-07`
- id=`8770` token=`Ġbaby` score=`21.375` probability=`4.8283345e-07`
- id=`59760` token=`Baby` score=`21.25` probability=`4.2609902e-07`

#### zp top-10 (score, probability)

- id=`7671` token=`-B` score=`45` probability=`0.999959`
- id=`20617` token=`ĠBaby` score=`34.5` probability=`2.753532e-05`
- id=`481` token=`Ġ-` score=`33.75` probability=`1.3006764e-05`
- id=`13` token=`.` score=`29.875` probability=`2.6994678e-07`
- id=`1455` token=`-b` score=`28.625` probability=`7.7341048e-08`
- id=`12` token=`-` score=`28.375` probability=`6.0233268e-08`
- id=`1785` token=`.B` score=`27.5` probability=`2.5108962e-08`
- id=`59760` token=`Baby` score=`27` probability=`1.5229355e-08`
- id=`4142` token=`âĢĵ` score=`25.875` probability=`4.9442478e-09`
- id=`55964` token=`âĢĳ` score=`24.875` probability=`1.8188871e-09`

#### zm top-10 (score, probability)

- id=`13` token=`.` score=`34.75` probability=`0.61503567`
- id=`7671` token=`-B` score=`34.25` probability=`0.37303799`
- id=`1785` token=`.B` score=`30.625` probability=`0.0099411257`
- id=`20617` token=`ĠBaby` score=`29` probability=`0.0019575237`
- id=`12` token=`-` score=`24.375` probability=`1.9190887e-05`
- id=`8770` token=`Ġbaby` score=`22.125` probability=`2.0227046e-06`
- id=`330` token=`Ġ"` score=`22.125` probability=`2.0227046e-06`
- id=`30151` token=`-Man` score=`21.75` probability=`1.3901832e-06`
- id=`1668` token=`_B` score=`20.75` probability=`5.1141982e-07`
- id=`1455` token=`-b` score=`20.75` probability=`5.1141982e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`481` token=`Ġ-` score=`16.5` probability=`0.91785358`
- id=`82358` token=`Ġ-$` score=`12.265625` probability=`0.013298655`
- id=`27651` token=`-"` score=`11.8125` probability=`0.0084531392`
- id=`52173` token=`Ġ-:` score=`11.65625` probability=`0.0072303531`
- id=`85922` token=`Ġ-,` score=`11.5625` probability=`0.0065833114`
- id=`1365` token=`ĠâĢĵ` score=`10.5625` probability=`0.0024218649`
- id=`21974` token=`Ġ-ĊĊ` score=`10.421875` probability=`0.0021041527`
- id=`7671` token=`-B` score=`10.25` probability=`0.0017718742`
- id=`22512` token=`-'` score=`10.03125` probability=`0.0014237409`
- id=`8195` token=`Ġ-*` score=`9.828125` probability=`0.0011620235`

#### zp_minus_zm top-10 (score, probability)

- id=`481` token=`Ġ-` score=`16` probability=`0.81461979`
- id=`82358` token=`Ġ-$` score=`12.65625` probability=`0.028759596`
- id=`1365` token=`ĠâĢĵ` score=`12.25` probability=`0.019158021`
- id=`27651` token=`-"` score=`11.875` probability=`0.013167103`
- id=`4142` token=`âĢĵ` score=`11.75` probability=`0.011619927`
- id=`85922` token=`Ġ-,` score=`11.46875` probability=`0.0087711813`
- id=`7671` token=`-B` score=`10.75` probability=`0.0042747323`
- id=`22512` token=`-'` score=`10.40625` probability=`0.0030312391`
- id=`146287` token=`âģ»` score=`9.984375` probability=`0.0019879352`
- id=`83100` token=`_-_` score=`9.9804688` probability=`0.0019801849`

#### CAD top-10 (score, probability)

- id=`7671` token=`-B` score=`55.25` probability=`0.99330712`
- id=`481` token=`Ġ-` score=`50.25` probability=`0.0066928507`
- id=`20617` token=`ĠBaby` score=`37.125` probability=`1.3350455e-08`
- id=`1455` token=`-b` score=`36.875` probability=`1.0397345e-08`
- id=`4142` token=`âĢĵ` score=`35.125` probability=`1.8067876e-09`
- id=`27651` token=`-"` score=`35.0625` probability=`1.6973199e-09`
- id=`1365` token=`ĠâĢĵ` score=`34.8125` probability=`1.321874e-09`
- id=`59760` token=`Baby` score=`32.75` probability=`1.6805743e-10`
- id=`55964` token=`âĢĳ` score=`31.375` probability=`4.2491571e-11`
- id=`12` token=`-` score=`31.25` probability=`3.749868e-11`

#### MICD top-10 (score, probability)

- id=`7671` token=`-B` score=`45.5` probability=`0.99969841` [selected:micd]
- id=`20617` token=`ĠBaby` score=`37.375` probability=`0.00029595544`
- id=`481` token=`Ġ-` score=`33.25` probability=`4.7836742e-06`
- id=`13` token=`.` score=`30.625` probability=`3.465282e-07`
- id=`59760` token=`Baby` score=`30.375` probability=`2.6987643e-07`
- id=`12` token=`-` score=`29.5` probability=`1.1250123e-07`
- id=`1785` token=`.B` score=`28.5` probability=`4.1386891e-08`
- id=`4142` token=`âĢĵ` score=`28.375` probability=`3.6523803e-08`
- id=`1455` token=`-b` score=`28.25` probability=`3.2232143e-08`
- id=`55964` token=`âĢĳ` score=`26.875` probability=`8.1495621e-09`

### Decoding step 11

Selected: closed_book=`23` `8`; open_book=`18654` `also`; cad=`38` `G`; micd=`6115` `aby`
Gold token: null
#### z0 top-10 (score, probability)

- id=`6115` token=`aby` score=`37.25` probability=`0.99999626`
- id=`97041` token=`abies` score=`24.5` probability=`2.9023095e-06`
- id=`8229` token=`abe` score=`22.375` probability=`3.4663144e-07`
- id=`370` token=`ab` score=`21.625` probability=`1.637371e-07`
- id=`541` token=`all` score=`21.5` probability=`1.4449748e-07`
- id=`674` token=`ob` score=`20.875` probability=`7.7343929e-08`
- id=`2855` token=`omb` score=`19.75` probability=`2.5109898e-08`
- id=`1867` token=`AB` score=`19.25` probability=`1.5229923e-08`
- id=`437` token=`and` score=`19.125` probability=`1.344036e-08`
- id=`14385` token=`illy` score=`18.625` probability=`8.1519902e-09`

#### zp top-10 (score, probability)

- id=`6115` token=`aby` score=`40.75` probability=`0.99999977`
- id=`370` token=`ab` score=`24.625` probability=`9.9311921e-08`
- id=`97041` token=`abies` score=`24.125` probability=`6.0235725e-08`
- id=`8229` token=`abe` score=`23.875` probability=`4.691163e-08`
- id=`1867` token=`AB` score=`22` probability=`7.1941314e-09`
- id=`674` token=`ob` score=`21.375` probability=`3.8507411e-09`
- id=`352` token=`ay` score=`21.25` probability=`3.3982671e-09`
- id=`2855` token=`omb` score=`20.375` probability=`1.4166085e-09`
- id=`541` token=`all` score=`19.875` probability=`8.5921647e-10`
- id=`1108` token=`reak` score=`19.125` probability=`4.0586512e-10`

#### zm top-10 (score, probability)

- id=`6115` token=`aby` score=`35.25` probability=`0.99998726`
- id=`97041` token=`abies` score=`23.125` probability=`5.4221793e-06`
- id=`8229` token=`abe` score=`22.25` probability=`2.2603006e-06`
- id=`541` token=`all` score=`22.25` probability=`2.2603006e-06`
- id=`370` token=`ab` score=`21.875` probability=`1.5534804e-06`
- id=`674` token=`ob` score=`20.5` probability=`3.9278135e-07`
- id=`1867` token=`AB` score=`20.25` probability=`3.0589842e-07`
- id=`2855` token=`omb` score=`19.75` probability=`1.8553677e-07`
- id=`14385` token=`illy` score=`18.375` probability=`4.6911042e-08`
- id=`437` token=`and` score=`18.375` probability=`4.6911042e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`110984` token=`çĽ¸åħ³ä¿¡æģ¯` score=`5.46875` probability=`0.00087628476`
- id=`117116` token=`åİŁåĽłä¹ĭä¸Ģ` score=`5.3984375` probability=`0.00081678721`
- id=`6753` token=`Ġpet` score=`5.1445312` probability=`0.00063363454`
- id=`125415` token=`ï·` score=`5.125` probability=`0.00062137894`
- id=`53839` token=`Ìģ` score=`5.1171875` probability=`0.00061654333`
- id=`115204` token=`åĽŀå¤´çľĭ` score=`5` probability=`0.00054836499`
- id=`106131` token=`è¶³ä»¥` score=`4.984375` probability=`0.00053986338`
- id=`120259` token=`é¸©` score=`4.96875` probability=`0.00053149357`
- id=`107147` token=`çļĦæ¯Ķä¾ĭ` score=`4.9492188` probability=`0.00052121356`
- id=`13551` token=`Ġgarden` score=`4.9375` probability=`0.00051514124`

#### zp_minus_zm top-10 (score, probability)

- id=`103161` token=`åĲĦæł·` score=`6.0927734` probability=`0.0014561683`
- id=`110984` token=`çĽ¸åħ³ä¿¡æģ¯` score=`5.90625` probability=`0.0012083854`
- id=`106131` token=`è¶³ä»¥` score=`5.859375` probability=`0.0011530494`
- id=`125415` token=`ï·` score=`5.59375` probability=`0.00088407364`
- id=`103683` token=`å¤§çĲĨ` score=`5.5273438` probability=`0.00082727247`
- id=`6115` token=`aby` score=`5.5` probability=`0.00080495821`
- id=`111549` token=`å°ĳè®¸` score=`5.390625` probability=`0.00072155987`
- id=`115302` token=`ç¼ĿéļĻ` score=`5.3757324` probability=`0.00071089361`
- id=`107604` token=`è¯ĹæŃĮ` score=`5.375` probability=`0.00071037312`
- id=`117116` token=`åİŁåĽłä¹ĭä¸Ģ` score=`5.3359375` probability=`0.00068315916`

#### CAD top-10 (score, probability)

- id=`6115` token=`aby` score=`44.25` probability=`0.99999992`
- id=`370` token=`ab` score=`27.625` probability=`6.0235734e-08`
- id=`8229` token=`abe` score=`25.375` probability=`6.3487996e-09`
- id=`1867` token=`AB` score=`24.75` probability=`3.3982676e-09`
- id=`352` token=`ay` score=`24.75` probability=`3.3982676e-09`
- id=`97041` token=`abies` score=`23.75` probability=`1.2501528e-09`
- id=`78636` token=`abby` score=`22.5625` probability=`3.8127505e-10`
- id=`674` token=`ob` score=`21.875` probability=`1.9171714e-10`
- id=`64` token=`a` score=`21.125` probability=`9.0560763e-11`
- id=`2855` token=`omb` score=`21` probability=`7.9919593e-11`

#### MICD top-10 (score, probability)

- id=`6115` token=`aby` score=`42.75` probability=`0.99999995` [selected:micd]
- id=`97041` token=`abies` score=`25.5` probability=`3.2241866e-08`
- id=`370` token=`ab` score=`24.375` probability=`1.0467401e-08`
- id=`8229` token=`abe` score=`24` probability=`7.1941327e-09`
- id=`352` token=`ay` score=`21.875` probability=`8.5921662e-10`
- id=`674` token=`ob` score=`21.75` probability=`7.58256e-10`
- id=`1867` token=`AB` score=`21` probability=`3.5817477e-10`
- id=`2855` token=`omb` score=`20.375` probability=`1.9171714e-10`
- id=`1108` token=`reak` score=`19.25` probability=`6.2241443e-11`
- id=`541` token=`all` score=`19.125` probability=`5.4927881e-11`

### Decoding step 12

Selected: closed_book=`701` `),`; open_book=`3881` `Ġknown`; cad=`7671` `-B`; micd=`11` `,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`374` token=`Ġis` score=`33.5` probability=`0.85323556`
- id=`572` token=`Ġwas` score=`31.625` probability=`0.13084791`
- id=`320` token=`Ġ(` score=`29.375` probability=`0.013791268`
- id=`11` token=`,` score=`27.5` probability=`0.0021149595`
- id=`3489` token=`Ġ("` score=`21.875` probability=`7.627735e-06`
- id=`608` token=`Ġ/` score=`19.25` probability=`5.5255127e-07`
- id=`1558` token=`Ġdoes` score=`19` probability=`4.3032736e-07`
- id=`1959` token=`ĠâĢĶ` score=`18.75` probability=`3.3513929e-07`
- id=`1365` token=`ĠâĢĵ` score=`18.125` probability=`1.7938713e-07`
- id=`508` token=`Ġ[` score=`18` probability=`1.5830859e-07`

#### zp top-10 (score, probability)

- id=`11` token=`,` score=`42` probability=`0.55437143`
- id=`320` token=`Ġ(` score=`41.5` probability=`0.33624327`
- id=`572` token=`Ġwas` score=`40.25` probability=`0.096335309`
- id=`374` token=`Ġis` score=`38.25` probability=`0.013037566`
- id=`29463` token=`ĠEvans` score=`31.125` probability=`1.049176e-05`
- id=`3489` token=`Ġ("` score=`29.25` probability=`1.6089635e-06`
- id=`608` token=`Ġ/` score=`26.75` probability=`1.3207177e-07`
- id=`25646` token=`/E` score=`26.375` probability=`9.077151e-08`
- id=`1083` token=`Ġalso` score=`26.375` probability=`9.077151e-08`
- id=`37141` token=`Ġaka` score=`23.5` probability=`5.1209782e-09`

#### zm top-10 (score, probability)

- id=`374` token=`Ġis` score=`30.625` probability=`0.63380638`
- id=`572` token=`Ġwas` score=`30` probability=`0.33925211`
- id=`320` token=`Ġ(` score=`27.375` probability=`0.02457534`
- id=`11` token=`,` score=`25` probability=`0.0022858627`
- id=`1558` token=`Ġdoes` score=`20.875` probability=`3.694753e-05`
- id=`3489` token=`Ġ("` score=`20.125` probability=`1.7452777e-05`
- id=`6342` token=`Ġplayed` score=`19` probability=`5.6660872e-06`
- id=`1521` token=`Ġdid` score=`18.875` probability=`5.0003044e-06`
- id=`702` token=`Ġhas` score=`18.375` probability=`3.0328379e-06`
- id=`5710` token=`Ġwasn` score=`18.125` probability=`2.3619765e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`26.8125` probability=`0.99827834`
- id=`34112` token=`Ev` score=`19.867188` probability=`0.00096148111`
- id=`32647` token=`(ev` score=`18.140625` probability=`0.00017104256`
- id=`43943` token=`ĠEvan` score=`18.015625` probability=`0.00015094453`
- id=`3637` token=`Ġev` score=`17.882812` probability=`0.00013217145`
- id=`43713` token=`_ev` score=`17.53125` probability=`9.2994227e-05`
- id=`10424` token=`ĠEv` score=`16.75` probability=`4.257586e-05`
- id=`46010` token=`EV` score=`16.609375` probability=`3.6990548e-05`
- id=`81592` token=`,ev` score=`16.40625` probability=`3.0190805e-05`
- id=`74837` token=`ĉev` score=`16.1875` probability=`2.4258994e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`27.140625` probability=`0.99943718`
- id=`34112` token=`Ev` score=`18.78125` probability=`0.00023405885`
- id=`43943` token=`ĠEvan` score=`18.1875` probability=`0.00012925957`
- id=`32647` token=`(ev` score=`17.15625` probability=`4.608892e-05`
- id=`11` token=`,` score=`17` probability=`3.9421943e-05`
- id=`3637` token=`Ġev` score=`16.734375` probability=`3.0225852e-05`
- id=`10424` token=`ĠEv` score=`16.4375` probability=`2.2461946e-05`
- id=`43713` token=`_ev` score=`16.390625` probability=`2.1433338e-05`
- id=`90245` token=`-ev` score=`15.2854` probability=`7.0973606e-06`
- id=`81592` token=`,ev` score=`15.140625` probability=`6.1407543e-06`

#### CAD top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`57.9375` probability=`0.79933677`
- id=`11` token=`,` score=`56.5` probability=`0.18985912`
- id=`320` token=`Ġ(` score=`53.625` probability=`0.010711119`
- id=`572` token=`Ġwas` score=`48.875` probability=`9.2669336e-05`
- id=`374` token=`Ġis` score=`43` probability=`2.6028909e-07`
- id=`34112` token=`Ev` score=`40.742188` probability=`2.7220773e-08`
- id=`1083` token=`Ġalso` score=`40.1875` probability=`1.5631575e-08`
- id=`25646` token=`/E` score=`39.1875` probability=`5.7505351e-09`
- id=`43943` token=`ĠEvan` score=`39.015625` probability=`4.842436e-09`
- id=`10424` token=`ĠEv` score=`37.75` probability=`1.3658718e-09`

#### MICD top-10 (score, probability)

- id=`11` token=`,` score=`44.5` probability=`0.67817709` [selected:micd]
- id=`320` token=`Ġ(` score=`43.5` probability=`0.24948741`
- id=`572` token=`Ġwas` score=`41.875` probability=`0.049126984`
- id=`374` token=`Ġis` score=`41.125` probability=`0.023205944`
- id=`29463` token=`ĠEvans` score=`31.453125` probability=`1.4627069e-06`
- id=`3489` token=`Ġ("` score=`31` probability=`9.2975305e-07`
- id=`608` token=`Ġ/` score=`29.25` probability=`1.6156685e-07`
- id=`25646` token=`/E` score=`26.5` probability=`1.0328623e-08`
- id=`1083` token=`Ġalso` score=`25.3125` probability=`3.1500522e-09`
- id=`1959` token=`ĠâĢĶ` score=`24.5625` probability=`1.4879793e-09`

### Decoding step 13

Selected: closed_book=`279` `Ġthe`; open_book=`438` `Ġas`; cad=`6115` `aby`; micd=`1083` `Ġalso`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`35.5` probability=`0.94308489`
- id=`264` token=`Ġa` score=`32.5` probability=`0.046953432`
- id=`879` token=`Ġwho` score=`30.75` probability=`0.008159283`
- id=`6693` token=`Ġwhose` score=`28.5` probability=`0.0008599821`
- id=`2805` token=`Ġshort` score=`28` probability=`0.00052160551`
- id=`458` token=`Ġan` score=`26.875` probability=`0.00016934052`
- id=`476` token=`Ġor` score=`26.625` probability=`0.00013188253`
- id=`279` token=`Ġthe` score=`25.375` probability=`3.7784977e-05` [selected:closed_book]
- id=`892` token=`Ġwhich` score=`25.125` probability=`2.9426969e-05`
- id=`3881` token=`Ġknown` score=`24.625` probability=`1.7848359e-05`

#### zp top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`39.5` probability=`0.9046051`
- id=`6693` token=`Ġwhose` score=`37.25` probability=`0.095344676`
- id=`2480` token=`Ġfull` score=`29.625` probability=`4.6537283e-05`
- id=`2805` token=`Ġshort` score=`25.875` probability=`1.094452e-06`
- id=`476` token=`Ġor` score=`25.625` probability=`8.5236007e-07`
- id=`6941` token=`Ġnamed` score=`25.375` probability=`6.6381869e-07`
- id=`37141` token=`Ġaka` score=`24.625` probability=`3.1356575e-07`
- id=`13862` token=`Ġreferred` score=`24.5` probability=`2.767208e-07`
- id=`13214` token=`Ġoriginally` score=`24.125` probability=`1.9018724e-07`
- id=`89134` token=`Ġnicknamed` score=`23.25` probability=`7.9281837e-08`

#### zm top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`36` probability=`0.97177545`
- id=`264` token=`Ġa` score=`32.25` probability=`0.022853968`
- id=`879` token=`Ġwho` score=`30.125` probability=`0.0027295172`
- id=`476` token=`Ġor` score=`29.375` probability=`0.0012893326`
- id=`6693` token=`Ġwhose` score=`28.25` probability=`0.00041858502`
- id=`3881` token=`Ġknown` score=`27.875` probability=`0.000287689`
- id=`2805` token=`Ġshort` score=`27.875` probability=`0.000287689`
- id=`458` token=`Ġan` score=`26.875` probability=`0.00010583487`
- id=`3545` token=`Ġoften` score=`26.875` probability=`0.00010583487`
- id=`892` token=`Ġwhich` score=`26.625` probability=`8.2424278e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`35987` token=`åħ¨` score=`13.21875` probability=`0.8059873`
- id=`101599` token=`åĲįä¸º` score=`9.4296875` probability=`0.01822885`
- id=`21534` token=`.full` score=`9.40625` probability=`0.017806579`
- id=`16372` token=`_full` score=`9.375` probability=`0.017258728`
- id=`62975` token=`/full` score=`9.09375` probability=`0.013027571`
- id=`48008` token=`ĠfullName` score=`9` probability=`0.011861739`
- id=`6693` token=`Ġwhose` score=`8.75` probability=`0.0092379313`
- id=`2480` token=`Ġfull` score=`8.5` probability=`0.0071945082`
- id=`61036` token=`Ġfullname` score=`8.46875` probability=`0.0069731564`
- id=`94042` token=`ĉfull` score=`8.46875` probability=`0.0069731564`

#### zp_minus_zm top-10 (score, probability)

- id=`35987` token=`åħ¨` score=`13.34375` probability=`0.85773335`
- id=`62975` token=`/full` score=`9.75` probability=`0.023583405`
- id=`16372` token=`_full` score=`9.3125` probability=`0.015226591`
- id=`6693` token=`Ġwhose` score=`9` probability=`0.011140012`
- id=`48008` token=`ĠfullName` score=`8.90625` probability=`0.010143096`
- id=`101599` token=`åĲįä¸º` score=`8.7890625` probability=`0.0090214563`
- id=`21534` token=`.full` score=`8.65625` probability=`0.0078994511`
- id=`2480` token=`Ġfull` score=`8.625` probability=`0.0076564105`
- id=`94042` token=`ĉfull` score=`8.21875` probability=`0.005100269`
- id=`8878` token=`full` score=`8.1875` probability=`0.0049433502`

#### CAD top-10 (score, probability)

- id=`6693` token=`Ġwhose` score=`46` probability=`0.92380816`
- id=`1083` token=`Ġalso` score=`43.5` probability=`0.075830792`
- id=`2480` token=`Ġfull` score=`38.125` probability=`0.00035116623`
- id=`35987` token=`åħ¨` score=`34.34375` probability=`8.0045467e-06`
- id=`6941` token=`Ġnamed` score=`32.875` probability=`1.8427513e-06`
- id=`37141` token=`Ġaka` score=`27.25` probability=`6.6459988e-09`
- id=`18562` token=`Ġofficially` score=`27.25` probability=`6.6459988e-09`
- id=`13862` token=`Ġreferred` score=`27.25` probability=`6.6459988e-09`
- id=`89134` token=`Ġnicknamed` score=`26.375` probability=`2.7704645e-09`
- id=`85143` token=`whose` score=`25.9375` probability=`1.7887463e-09`

#### MICD top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`39` probability=`0.8175073` [selected:micd]
- id=`6693` token=`Ġwhose` score=`37.5` probability=`0.18241054`
- id=`2480` token=`Ġfull` score=`29.75` probability=`7.8571978e-05`
- id=`2805` token=`Ġshort` score=`26` probability=`1.8478358e-06`
- id=`37141` token=`Ġaka` score=`25.375` probability=`9.8907523e-07`
- id=`6941` token=`Ġnamed` score=`23.875` probability=`2.2069251e-07`
- id=`13214` token=`Ġoriginally` score=`23.5` probability=`1.516796e-07`
- id=`476` token=`Ġor` score=`22.875` probability=`8.1188239e-08`
- id=`18562` token=`Ġofficially` score=`22.75` probability=`7.1648369e-08`
- id=`18654` token=`also` score=`22.5` probability=`5.5799806e-08`

### Decoding step 14

Selected: closed_book=`3668` `Ġcharacter`; open_book=`619` `ĠJ`; cad=`1` `"`; micd=`3881` `Ġknown`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`43.5` probability=`0.99997682`
- id=`13862` token=`Ġreferred` score=`32.75` probability=`2.1444911e-05`
- id=`67818` token=`Ġspelled` score=`29.75` probability=`1.0676793e-06`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`5.7148752e-07`
- id=`6941` token=`Ġnamed` score=`26.875` probability=`6.0234342e-08`
- id=`89134` token=`Ġnicknamed` score=`26` probability=`2.5109409e-08`
- id=`7025` token=`Ġsometimes` score=`24.125` probability=`3.8506527e-09`
- id=`5326` token=`Ġwritten` score=`23.5` probability=`2.0611058e-09`
- id=`1414` token=`Ġknow` score=`22.875` probability=`1.1032305e-09`
- id=`44777` token=`Ġportrayed` score=`22.875` probability=`1.1032305e-09`

#### zp top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`44.75` probability=`0.9999207`
- id=`13862` token=`Ġreferred` score=`35` probability=`5.8290041e-05`
- id=`67818` token=`Ġspelled` score=`33.25` probability=`1.012929e-05`
- id=`6941` token=`Ġnamed` score=`33.25` probability=`1.012929e-05`
- id=`89134` token=`Ġnicknamed` score=`30.375` probability=`5.7145546e-07`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`1.6372473e-07`
- id=`5326` token=`Ġwritten` score=`25.125` probability=`2.998723e-09`
- id=`10007` token=`Ġlisted` score=`25` probability=`2.6463638e-09`
- id=`5278` token=`known` score=`25` probability=`2.6463638e-09`
- id=`48286` token=`ĠKnown` score=`24.625` probability=`1.8188175e-09`

#### zm top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`40.75` probability=`0.99983636`
- id=`13862` token=`Ġreferred` score=`32` probability=`0.00015843539`
- id=`2598` token=`Ġcalled` score=`28.25` probability=`3.7260433e-06`
- id=`67818` token=`Ġspelled` score=`26.875` probability=`9.4209129e-07`
- id=`6941` token=`Ġnamed` score=`26` probability=`3.9272208e-07`
- id=`89134` token=`Ġnicknamed` score=`24.25` probability=`6.8244864e-08`
- id=`7025` token=`Ġsometimes` score=`23.25` probability=`2.5105882e-08`
- id=`5326` token=`Ġwritten` score=`22.125` probability=`8.1506867e-09`
- id=`48204` token=`Ġstyl` score=`21.875` probability=`6.3477612e-09`
- id=`6342` token=`Ġplayed` score=`21.75` probability=`5.6018796e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`65111` token=`.named` score=`8.5625` probability=`0.088290064`
- id=`47875` token=`.names` score=`7.203125` probability=`0.022674764`
- id=`30245` token=`named` score=`6.53125` probability=`0.011581136`
- id=`6941` token=`Ġnamed` score=`6.375` probability=`0.0099058707`
- id=`101419` token=`åĲįåŃĹ` score=`6.3022461` probability=`0.0092107721`
- id=`101599` token=`åĲįä¸º` score=`6.28125` probability=`0.0090193979`
- id=`71834` token=`_named` score=`6.21875` probability=`0.0084729402`
- id=`9187` token=`_names` score=`5.9746094` probability=`0.0066375104`
- id=`31240` token=`listed` score=`5.9375` probability=`0.0063957108`
- id=`98932` token=`.Names` score=`5.8320312` probability=`0.0057555168`

#### zp_minus_zm top-10 (score, probability)

- id=`65111` token=`.named` score=`7.8125` probability=`0.11239598`
- id=`6941` token=`Ġnamed` score=`7.25` probability=`0.064041302`
- id=`100278` token=`æĭ¼` score=`6.59375` probability=`0.03322419`
- id=`67818` token=`Ġspelled` score=`6.375` probability=`0.026696386`
- id=`10007` token=`Ġlisted` score=`6.25` probability=`0.023559478`
- id=`89134` token=`Ġnicknamed` score=`6.125` probability=`0.020791167`
- id=`101599` token=`åĲįä¸º` score=`5.96875` probability=`0.017783627`
- id=`30245` token=`named` score=`5.9375` probability=`0.017236483`
- id=`71834` token=`_named` score=`5.6875` probability=`0.013423786`
- id=`109641` token=`åĲįåı«` score=`5.5625` probability=`0.01184645`

#### CAD top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`46` probability=`0.99803241`
- id=`6941` token=`Ġnamed` score=`39.625` probability=`0.0017002678`
- id=`13862` token=`Ġreferred` score=`37.25` probability=`0.00015814954`
- id=`67818` token=`Ġspelled` score=`36.75` probability=`9.5922543e-05`
- id=`89134` token=`Ġnicknamed` score=`34.75` probability=`1.2981705e-05`
- id=`10007` token=`Ġlisted` score=`29.875` probability=`9.9116538e-08`
- id=`48206` token=`Known` score=`29.75` probability=`8.7470037e-08`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`4.6819337e-08`
- id=`48286` token=`ĠKnown` score=`28` probability=`1.5200013e-08`
- id=`5278` token=`known` score=`27.75` probability=`1.1837782e-08`

#### MICD top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`47.5` probability=`0.99997884` [selected:micd]
- id=`67818` token=`Ġspelled` score=`36.125` probability=`1.1478657e-05`
- id=`13862` token=`Ġreferred` score=`35.75` probability=`7.8891579e-06`
- id=`6941` token=`Ġnamed` score=`34.125` probability=`1.5534673e-06`
- id=`89134` token=`Ġnicknamed` score=`32.125` probability=`2.1023894e-07`
- id=`2598` token=`Ġcalled` score=`30` probability=`2.510946e-08`
- id=`5326` token=`Ġwritten` score=`26.5` probability=`7.5824e-10`
- id=`10007` token=`Ġlisted` score=`26.375` probability=`6.6914445e-10`
- id=`5278` token=`known` score=`25.75` probability=`3.5816721e-10`
- id=`48286` token=`ĠKnown` score=`25.25` probability=`2.172394e-10`

## Sample 5: B: open_book=False, MICD=True

- `index`: 0
- `example_id`: `-8006002028754190814`
- `negative_example_id`: `-5501481664893105662`
- `question`: who had the most governmental power under the articles of confederation
- `gold answer aliases`: ["the states"]
- `canonical gold answer`: the states
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<P> The Articles of Confederation , formally the Articles of Confederation and Perpetual Union , was an agreement among the 13 original states of the United States of America that served as its first constitution . It was approved , after much debate ( between July 1776 and November 1777 ) , by the Second Continental Congress on November 15 , 1777 , and sent to the states for ratification . The Articles of Confederation came into force on March 1 , 1781 , after being ratified by all 13 states . A guiding principle of the Articles was to preserve the independence and sovereignty of the states . The federal government received only those powers which the colonies had recognized as belonging to king and parliament . </P>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `Under the Articles of Confederation, **the states retained the most governmental power`; contains_answer=`True`; exact_match=`False`
- **open_book**: `Under the Articles of Confederation, the **states** had the most governmental`; contains_answer=`False`; exact_match=`False`
- **cad**: `Under the Articles of Confederation, the states had the most governmental power.`; contains_answer=`True`; exact_match=`False`
- **micd**: `Under the Articles of Confederation, **the states had the most governmental power`; contains_answer=`True`; exact_match=`False`

Canonical gold token alignment: `the states` -> `[1782, 5302]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`16250` `Under`; open_book=`16250` `Under`; cad=`16250` `Under`; micd=`16250` `Under`
Gold token: `1782` `the`
#### z0 top-10 (score, probability)

- id=`16250` token=`Under` score=`50.25` probability=`0.99999997` [selected:closed_book]
- id=`9449` token=`ĠUnder` score=`32.25` probability=`1.5229979e-08`
- id=`785` token=`The` score=`31.75` probability=`9.2374494e-09`
- id=`7995` token=`under` score=`30.75` probability=`3.3982677e-09`
- id=`58228` token=`_under` score=`29.25` probability=`7.5825602e-10`
- id=`16014` token=`During` score=`28.25` probability=`2.789468e-10`
- id=`16141` token=`Answer` score=`26.75` probability=`6.2241444e-11`
- id=`641` token=`In` score=`24.375` probability=`5.7893562e-12`
- id=`334` token=`**` score=`24.25` probability=`5.1090889e-12`
- id=`71107` token=`-under` score=`24` probability=`3.9789624e-12`
- Gold token `1782`: score=`14.6875`, probability=`3.5925471e-16` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`16250` token=`Under` score=`50.75` probability=`0.99999912` [selected:open_book]
- id=`785` token=`The` score=`36.75` probability=`8.3152799e-07`
- id=`9449` token=`ĠUnder` score=`33.25` probability=`2.5109969e-08`
- id=`7995` token=`under` score=`33` probability=`1.9555664e-08`
- id=`58228` token=`_under` score=`30.75` probability=`2.0611518e-09`
- id=`28715` token=`Based` score=`29.625` probability=`6.6915802e-10`
- id=`71107` token=`-under` score=`27.875` probability=`1.1628223e-10`
- id=`1212` token=`Ġunder` score=`27.375` probability=`7.0528737e-11`
- id=`334` token=`**` score=`26.125` probability=`2.0206821e-11`
- id=`16014` token=`During` score=`25.5` probability=`1.0815932e-11`
- Gold token `1782`: score=`18.5`, probability=`9.8628534e-15` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`42.5` probability=`0.96266556`
- id=`4064` token=`None` score=`39.25` probability=`0.037326594`
- id=`28715` token=`Based` score=`30.75` probability=`7.5947813e-06`
- id=`16250` token=`Under` score=`26.75` probability=`1.3910327e-07`
- id=`3862` token=`There` score=`26` probability=`6.5707733e-08`
- id=`334` token=`**` score=`24.25` probability=`1.1418292e-08`
- id=`16141` token=`Answer` score=`24` probability=`8.8925746e-09`
- id=`2240` token=`ĠNone` score=`23.75` probability=`6.9255441e-09`
- id=`6697` token=`none` score=`23.5` probability=`5.3936192e-09`
- id=`1986` token=`This` score=`23.125` probability=`3.7069766e-09`
- Gold token `1782`: score=`14.5625`, probability=`7.0855464e-13` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`3118` token=`Ġbased` score=`13.25` probability=`0.14973492`
- id=`66679` token=`_based` score=`11.71875` probability=`0.032382447`
- id=`29939` token=`based` score=`9.5625` probability=`0.0037485403`
- id=`20205` token=`ĠBased` score=`9.453125` probability=`0.0033601698`
- id=`104210` token=`åŁºäºİ` score=`9.2578125` probability=`0.0027640003`
- id=`104603` token=`æľ¬åľ°` score=`9.234375` probability=`0.0026999723`
- id=`89596` token=`.setToolTipText` score=`8.8896484` probability=`0.0019126983`
- id=`90194` token=`Ġ<%=` score=`8.84375` probability=`0.0018268927`
- id=`143092` token=`ãģ«åŁºãģ¥` score=`8.78125` probability=`0.0017162068`
- id=`115231` token=`å½ĵåľ°äºº` score=`8.7788086` probability=`0.001712022`
- Gold token `1782`: score=`3.8125`, probability=`1.1930782e-05` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`16250` token=`Under` score=`24` probability=`0.98145471`
- id=`9449` token=`ĠUnder` score=`19.375` probability=`0.0096218434`
- id=`58228` token=`_under` score=`18` probability=`0.002432783`
- id=`7995` token=`under` score=`17.3125` probability=`0.0012232801`
- id=`71107` token=`-under` score=`17.125` probability=`0.0010141348`
- id=`56340` token=`cus` score=`16.796875` probability=`0.00073045392`
- id=`89165` token=`Ġtinder` score=`16.203125` probability=`0.00040339497`
- id=`19957` token=`Und` score=`16.1875` probability=`0.00039714091`
- id=`13205` token=`UND` score=`15.90625` probability=`0.00029977768`
- id=`58895` token=`Ġunde` score=`15.53125` probability=`0.00020603399`
- Gold token `1782`: score=`3.9375`, probability=`1.9003659e-09` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`16250` token=`Under` score=`51.25` probability=`0.99992243` [selected:cad]
- id=`785` token=`The` score=`41.75` probability=`7.4846024e-05`
- id=`28715` token=`Based` score=`38.375` probability=`2.5610901e-06`
- id=`7995` token=`under` score=`35.25` probability=`1.1252645e-07`
- id=`9449` token=`ĠUnder` score=`34.25` probability=`4.1396166e-08`
- id=`58228` token=`_under` score=`32.25` probability=`5.6023618e-09`
- id=`71107` token=`-under` score=`31.75` probability=`3.3980042e-09`
- id=`1212` token=`Ġunder` score=`30.875` probability=`1.4164989e-09`
- id=`334` token=`**` score=`28` probability=`7.9913399e-11`
- id=`92614` token=`_UNDER` score=`26.5` probability=`1.783109e-11`
- Gold token `1782`: score=`22.3125`, probability=`2.7075079e-13` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`16250` token=`Under` score=`74.25` probability=`1` [selected:micd]
- id=`9449` token=`ĠUnder` score=`51.625` probability=`1.4930947e-10`
- id=`7995` token=`under` score=`48.0625` probability=`4.2355836e-12`
- id=`58228` token=`_under` score=`47.25` probability=`1.8795288e-12`
- id=`71107` token=`-under` score=`41.125` probability=`4.1114526e-15`
- id=`19957` token=`Und` score=`39.8125` probability=`1.1065825e-15`
- id=`92614` token=`_UNDER` score=`38.6875` probability=`3.5925472e-16`
- id=`1212` token=`Ġunder` score=`38` probability=`1.8064462e-16`
- id=`56218` token=`ĠUNDER` score=`35.5625` probability=`1.5784551e-17`
- id=`16014` token=`During` score=`34.125` probability=`3.7491595e-18`
- Gold token `1782`: score=`18.625`, probability=`6.9561581e-25` (**not in top-k**)

### Decoding step 1

Selected: closed_book=`279` `Ġthe`; open_book=`279` `Ġthe`; cad=`279` `Ġthe`; micd=`279` `Ġthe`
Gold token: `5302` `Ġstates`
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42.5` probability=`0.99999996` [selected:closed_book]
- id=`3070` token=`Ġ**` score=`25.375` probability=`3.6534821e-08`
- id=`353` token=`Ġ*` score=`21.125` probability=`5.2114123e-10`
- id=`13355` token=`ĠArticle` score=`20` probability=`1.6918979e-10`
- id=`576` token=`ĠThe` score=`19.125` probability=`7.0528796e-11`
- id=`28361` token=`ĠArticles` score=`17.125` probability=`9.5450346e-12`
- id=`1782` token=`the` score=`16.75` probability=`6.5601999e-12`
- id=`16068` token=`_the` score=`15.9375` probability=`2.9110711e-12`
- id=`9709` token=`Ġarticles` score=`15.8125` probability=`2.5690112e-12`
- id=`264` token=`Ġa` score=`15.4375` probability=`1.7656539e-12`
- Gold token `5302`: score=`3.53125`, probability=`1.1914804e-17` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`39.75` probability=`1` [selected:open_book]
- id=`3070` token=`Ġ**` score=`15.75` probability=`3.7751345e-11`
- id=`16068` token=`_the` score=`15.375` probability=`2.5946095e-11`
- id=`27817` token=`neath` score=`15.1875` probability=`2.1510068e-11`
- id=`576` token=`ĠThe` score=`15.1875` probability=`2.1510068e-11`
- id=`1782` token=`the` score=`15.1875` probability=`2.1510068e-11`
- id=`264` token=`Ġa` score=`14.8125` probability=`1.4783639e-11`
- id=`13355` token=`ĠArticle` score=`14.5` probability=`1.0815942e-11`
- id=`28361` token=`ĠArticles` score=`12.8125` probability=`2.000748e-12`
- id=`323` token=`Ġand` score=`12.75` probability=`1.8795288e-12`
- Gold token `5302`: score=`1.6484375`, probability=`2.8359701e-17` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`44.25` probability=`0.99999997`
- id=`13355` token=`ĠArticle` score=`26.25` probability=`1.5229979e-08`
- id=`264` token=`Ġa` score=`26.125` probability=`1.344041e-08`
- id=`3070` token=`Ġ**` score=`22` probability=`2.1724399e-10`
- id=`419` token=`Ġthis` score=`21.625` probability=`1.4930946e-10`
- id=`576` token=`ĠThe` score=`21.5` probability=`1.3176514e-10`
- id=`27817` token=`neath` score=`20.5` probability=`4.8473686e-11`
- id=`458` token=`Ġan` score=`19.5` probability=`1.7832472e-11`
- id=`6857` token=`Ġnone` score=`18.375` probability=`5.7893562e-12`
- id=`1181` token=`Ġits` score=`17.625` probability=`2.7346982e-12`
- Gold token `5302`: score=`3.84375`, probability=`2.830014e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`114812` token=`æĪĳçĪ¸` score=`6.6875` probability=`0.0010580539`
- id=`50101` token=`Ġsns` score=`5.9375` probability=`0.00049978926`
- id=`87598` token=`Ġcanadian` score=`5.875` probability=`0.00046950856`
- id=`143948` token=`ìĦŃ` score=`5.84375` probability=`0.0004550633`
- id=`49586` token=`Ġhl` score=`5.84375` probability=`0.0004550633`
- id=`115231` token=`å½ĵåľ°äºº` score=`5.625` probability=`0.00036565363`
- id=`116500` token=`æĢ»éĺŁ` score=`5.5625` probability=`0.0003434998`
- id=`117661` token=`å¸ĥå°Ķ` score=`5.53125` probability=`0.00033293142`
- id=`60990` token=`Ġporta` score=`5.4375` probability=`0.00030313751`
- id=`115505` token=`åİ»ä¹°` score=`5.4375` probability=`0.00030313751`
- Gold token `5302`: score=`-1.8828125`, probability=`2.0066349e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`90470` token=`ogui` score=`9.5625` probability=`0.011659004`
- id=`68500` token=`ĠGrinder` score=`9.5` probability=`0.010952621`
- id=`6820` token=`criptor` score=`9.125` probability=`0.0075276189`
- id=`101789` token=`ä¾£` score=`9.0625` probability=`0.0070715435`
- id=`146148` token=`Å¤` score=`9` probability=`0.0066431003`
- id=`45309` token=`_exports` score=`8.953125` probability=`0.0063388906`
- id=`40636` token=`.newInstance` score=`8.890625` probability=`0.0059548367`
- id=`22448` token=`ValuePair` score=`8.75` probability=`0.0051736518`
- id=`79751` token=`BOUND` score=`8.75` probability=`0.0051736518`
- id=`90023` token=`_GRP` score=`8.65625` probability=`0.0047106635`
- Gold token `5302`: score=`-2.1953125`, probability=`9.1265864e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`37` probability=`1` [selected:cad]
- id=`27817` token=`neath` score=`17.4375` probability=`3.1923772e-09`
- id=`16068` token=`_the` score=`14.8125` probability=`2.3125503e-10`
- id=`264` token=`Ġa` score=`14.1875` probability=`1.237819e-10`
- id=`1782` token=`the` score=`13.625` probability=`7.0528798e-11`
- id=`1493` token=`Ġthese` score=`12.9375` probability=`3.5464107e-11`
- id=`419` token=`Ġthis` score=`12.875` probability=`3.3315445e-11`
- id=`79906` token=`Ġteh` score=`12.0625` probability=`1.4783639e-11`
- id=`862` token=`Ġtheir` score=`11.9375` probability=`1.3046516e-11`
- id=`1181` token=`Ġits` score=`11.8125` probability=`1.151351e-11`
- Gold token `5302`: score=`-0.234375`, probability=`6.7501962e-17` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`38` probability=`0.99999999` [selected:micd]
- id=`3070` token=`Ġ**` score=`19.125` probability=`6.3488001e-09`
- id=`353` token=`Ġ*` score=`15.625` probability=`1.9171715e-10`
- id=`566` token=`Ġhe` score=`14.9375` probability=`9.6401437e-11`
- id=`1782` token=`the` score=`14.8125` probability=`8.507397e-11`
- id=`16068` token=`_the` score=`14.6875` probability=`7.5077515e-11`
- id=`32088` token=`ĉthe` score=`14.25` probability=`4.8473687e-11`
- id=`73277` token=`theValue` score=`13.9375` probability=`3.5464107e-11`
- id=`4102` token=`Âł` score=`13` probability=`1.3887944e-11`
- id=`28361` token=`ĠArticles` score=`12.8125` probability=`1.151351e-11`
- Gold token `5302`: score=`1.3359375`, probability=`1.193988e-16` (**not in top-k**)

### Decoding step 2

Selected: closed_book=`28361` `ĠArticles`; open_book=`28361` `ĠArticles`; cad=`28361` `ĠArticles`; micd=`28361` `ĠArticles`
Gold token: null
#### z0 top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`42.5` probability=`0.99137754` [selected:closed_book]
- id=`3070` token=`Ġ**` score=`37.75` probability=`0.0085770963`
- id=`46135` token=`Articles` score=`32.5` probability=`4.5008471e-05`
- id=`3639` token=`ĠUnited` score=`27.25` probability=`2.3618278e-07`
- id=`9709` token=`Ġarticles` score=`25.5` probability=`4.1042413e-08`
- id=`13355` token=`ĠArticle` score=`25` probability=`2.4893482e-08`
- id=`547` token=`ĠU` score=`24.75` probability=`1.9387063e-08`
- id=`353` token=`Ġ*` score=`24.25` probability=`1.1758848e-08`
- id=`17579` token=`ĠConstitution` score=`24.125` probability=`1.0377147e-08`
- id=`4024` token=`Ġoriginal` score=`23.125` probability=`3.8175391e-09`

#### zp top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`50.25` probability=`0.99999355` [selected:open_book]
- id=`46135` token=`Articles` score=`38.25` probability=`6.1441727e-06`
- id=`3070` token=`Ġ**` score=`35.25` probability=`3.0590035e-07`
- id=`9709` token=`Ġarticles` score=`27.5` probability=`1.3176429e-10`
- id=`71283` token=`_articles` score=`26.75` probability=`6.2241045e-11`
- id=`13355` token=`ĠArticle` score=`25.375` probability=`1.5737001e-11`
- id=`3639` token=`ĠUnited` score=`25.125` probability=`1.2255988e-11`
- id=`17579` token=`ĠConstitution` score=`23.25` probability=`1.8795167e-12`
- id=`353` token=`Ġ*` score=`22.625` probability=`1.0060328e-12`
- id=`4102` token=`Âł` score=`21.25` probability=`2.5436492e-13`

#### zm top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`41.5` probability=`0.99995807`
- id=`3070` token=`Ġ**` score=`31.125` probability=`3.1201577e-05`
- id=`46135` token=`Articles` score=`30` probability=`1.0129669e-05`
- id=`3639` token=`ĠUnited` score=`26.375` probability=`2.6994653e-07`
- id=`9709` token=`Ġarticles` score=`25.875` probability=`1.6373085e-07`
- id=`17579` token=`ĠConstitution` score=`25` probability=`6.8253172e-08`
- id=`547` token=`ĠU` score=`24.75` probability=`5.3155624e-08`
- id=`13355` token=`ĠArticle` score=`23.875` probability=`2.2158561e-08`
- id=`5944` token=`Ġstructure` score=`22.375` probability=`4.9442432e-09`
- id=`4024` token=`Ġoriginal` score=`22.125` probability=`3.8505805e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`7.75` probability=`0.0084063431`
- id=`50254` token=`ĠAgents` score=`6.921875` probability=`0.0036724593`
- id=`37229` token=`ĠArchives` score=`6.75` probability=`0.0030925208`
- id=`86723` token=`ĠAlbums` score=`6.6875` probability=`0.0029051544`
- id=`48818` token=`ĠActs` score=`6.5625` probability=`0.0025637898`
- id=`96089` token=`ĠAssociations` score=`6.1953125` probability=`0.0017758853`
- id=`18068` token=`ĠNotes` score=`5.9570312` probability=`0.0013993639`
- id=`33020` token=`ĠApps` score=`5.9453125` probability=`0.0013830608`
- id=`24124` token=`ĠAuthors` score=`5.9375` probability=`0.0013722978`
- id=`26766` token=`ĠCards` score=`5.859375` probability=`0.001269168`

#### zp_minus_zm top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`8.75` probability=`0.038113836`
- id=`46135` token=`Articles` score=`8.25` probability=`0.02311721`
- id=`50064` token=`.Art` score=`7.6875` probability=`0.013171789`
- id=`71283` token=`_articles` score=`7.5` probability=`0.010919797`
- id=`82484` token=`(Art` score=`7.0625` probability=`0.0070503508`
- id=`59688` token=`ĠAppleWebKit` score=`7.03125` probability=`0.0068334343`
- id=`86723` token=`ĠAlbums` score=`6.875` probability=`0.0058449461`
- id=`71286` token=`ABCDEFGHI` score=`6.4765625` probability=`0.0039241112`
- id=`37229` token=`ĠArchives` score=`6.3125` probability=`0.0033303499`
- id=`67067` token=`ĠCoupons` score=`6.28125` probability=`0.0032278858`

#### CAD top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`58` probability=`0.99999917` [selected:cad]
- id=`46135` token=`Articles` score=`44` probability=`8.3152803e-07`
- id=`3070` token=`Ġ**` score=`32.75` probability=`1.0815933e-11`
- id=`71283` token=`_articles` score=`32.125` probability=`5.7893515e-12`
- id=`9709` token=`Ġarticles` score=`29.5` probability=`4.1937922e-13`
- id=`13355` token=`ĠArticle` score=`25.75` probability=`9.8628538e-15`
- id=`37229` token=`ĠArchives` score=`24.625` probability=`3.2019998e-15`
- id=`48818` token=`ĠActs` score=`23.3125` probability=`8.6180656e-16`
- id=`3639` token=`ĠUnited` score=`23` probability=`6.3051115e-16`
- id=`17579` token=`ĠConstitution` score=`22.375` probability=`3.374883e-16`

#### MICD top-10 (score, probability)

- id=`28361` token=`ĠArticles` score=`51.25` probability=`0.99988766` [selected:micd]
- id=`3070` token=`Ġ**` score=`41.875` probability=`8.4808707e-05`
- id=`46135` token=`Articles` score=`40.75` probability=`2.7533356e-05`
- id=`71283` token=`_articles` score=`28.875` probability=`1.9169561e-10`
- id=`353` token=`Ġ*` score=`27.375` probability=`4.2773073e-11`
- id=`9709` token=`Ġarticles` score=`27.125` probability=`3.3311703e-11`
- id=`13355` token=`ĠArticle` score=`26.5` probability=`1.783047e-11`
- id=`3639` token=`ĠUnited` score=`26` probability=`1.0814726e-11`
- id=`4102` token=`Âł` score=`25.875` probability=`9.5439626e-12`
- id=`334` token=`**` score=`25.25` probability=`5.1085151e-12`

### Decoding step 3

Selected: closed_book=`315` `Ġof`; open_book=`315` `Ġof`; cad=`315` `Ġof`; micd=`315` `Ġof`
Gold token: null
#### z0 top-10 (score, probability)

- id=`315` token=`Ġof` score=`53.25` probability=`1` [selected:closed_book]
- id=`59735` token=`Ġcá»§a` score=`25.375` probability=`7.8350418e-13`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`24.375` probability=`2.8823508e-13`
- id=`3575` token=`_of` score=`22.125` probability=`3.0379754e-14`
- id=`4940` token=`ĠOf` score=`21.5` probability=`1.626111e-14`
- id=`1055` token=`of` score=`20.25` probability=`4.6588861e-15`
- id=`43223` token=`ĉof` score=`19.625` probability=`2.4937221e-15`
- id=`10229` token=`.of` score=`18.375` probability=`7.1446333e-16`
- id=`476` token=`Ġor` score=`17.25` probability=`2.3195228e-16`
- id=`297` token=`Ġo` score=`16.125` probability=`7.5303881e-17`

#### zp top-10 (score, probability)

- id=`315` token=`Ġof` score=`50.25` probability=`1` [selected:open_book]
- id=`59735` token=`Ġcá»§a` score=`24.25` probability=`5.109089e-12`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`23.25` probability=`1.8795288e-12`
- id=`3575` token=`_of` score=`20.5` probability=`1.2015426e-13`
- id=`1055` token=`of` score=`18.625` probability=`1.8426252e-14`
- id=`4940` token=`ĠOf` score=`18.5` probability=`1.626111e-14`
- id=`10229` token=`.of` score=`17.625` probability=`6.7786393e-15`
- id=`43223` token=`ĉof` score=`16.875` probability=`3.2020025e-15`
- id=`476` token=`Ġor` score=`15.625` probability=`9.1738908e-16`
- id=`11` token=`,` score=`15.3125` probability=`6.7117619e-16`

#### zm top-10 (score, probability)

- id=`315` token=`Ġof` score=`50.5` probability=`1`
- id=`59735` token=`Ġcá»§a` score=`23.625` probability=`2.1297852e-12`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`22.625` probability=`7.8350418e-13`
- id=`3575` token=`_of` score=`20.75` probability=`1.2015426e-13`
- id=`4940` token=`ĠOf` score=`20.375` probability=`8.2580733e-14`
- id=`1055` token=`of` score=`18.375` probability=`1.1176087e-14`
- id=`11` token=`,` score=`18.125` probability=`8.7039452e-15`
- id=`476` token=`Ġor` score=`18` probability=`7.6812047e-15`
- id=`43223` token=`ĉof` score=`17.625` probability=`5.2792096e-15`
- id=`10229` token=`.of` score=`17.375` probability=`4.1114526e-15`

#### zp_minus_z0 top-10 (score, probability)

- id=`32383` token=`Ġconfigurations` score=`6.75` probability=`0.00052561857`
- id=`19856` token=`Ġformats` score=`6.6875` probability=`0.00049377295`
- id=`22835` token=`Ġdefence` score=`6.25` probability=`0.00031880378`
- id=`6546` token=`Ġconfiguration` score=`6.1884766` probability=`0.00029978105`
- id=`47791` token=`Ġreplication` score=`6.1875` probability=`0.00029948843`
- id=`83723` token=`Ġsetups` score=`6.0625` probability=`0.00026429762`
- id=`9055` token=`Ġdefense` score=`6.0429688` probability=`0.00025918564`
- id=`22949` token=`Ġcleared` score=`6` probability=`0.00024828463`
- id=`59457` token=`Ġinterpolate` score=`6` probability=`0.00024828463`
- id=`34306` token=`Ġabsorb` score=`5.96875` probability=`0.00024064572`

#### zp_minus_zm top-10 (score, probability)

- id=`42586` token=`idy` score=`5.375` probability=`0.00081969161`
- id=`7278` token=`plates` score=`5.1875` probability=`0.00067954821`
- id=`63939` token=`-offs` score=`5.0625` probability=`0.00059969919`
- id=`56893` token=`Combo` score=`4.9375` probability=`0.00052923268`
- id=`103750` token=`åŁł` score=`4.75` probability=`0.0004387493`
- id=`99645` token=`æī§` score=`4.65625` probability=`0.00039948579`
- id=`48138` token=`Tra` score=`4.625` probability=`0.0003871949`
- id=`47605` token=`PTR` score=`4.5625` probability=`0.00036373595`
- id=`39409` token=`entric` score=`4.53125` probability=`0.00035254497`
- id=`42623` token=`elic` score=`4.5` probability=`0.0003416983`

#### CAD top-10 (score, probability)

- id=`315` token=`Ġof` score=`47.25` probability=`1` [selected:cad]
- id=`59735` token=`Ġcá»§a` score=`23.125` probability=`3.3315445e-11`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`22.125` probability=`1.2256067e-11`
- id=`3575` token=`_of` score=`18.875` probability=`4.7521931e-13`
- id=`1055` token=`of` score=`17` probability=`7.2877241e-14`
- id=`10229` token=`.of` score=`16.875` probability=`6.4313939e-14`
- id=`124756` token=`Ġ×©×ľ` score=`15.5625` probability=`1.7309862e-14`
- id=`4940` token=`ĠOf` score=`15.5` probability=`1.626111e-14`
- id=`11` token=`,` score=`14.625` probability=`6.7786393e-15`
- id=`38044` token=`ĠConfeder` score=`14.5625` probability=`6.3679423e-15`

#### MICD top-10 (score, probability)

- id=`315` token=`Ġof` score=`53` probability=`1` [selected:micd]
- id=`59735` token=`Ġcá»§a` score=`26` probability=`1.8795288e-12`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`25` probability=`6.9144001e-13`
- id=`3575` token=`_of` score=`21.875` probability=`3.0379754e-14`
- id=`1055` token=`of` score=`20.5` probability=`7.6812047e-15`
- id=`4940` token=`ĠOf` score=`19.625` probability=`3.2020025e-15`
- id=`43223` token=`ĉof` score=`18.875` probability=`1.5125189e-15`
- id=`10229` token=`.of` score=`18.625` probability=`1.1779509e-15`
- id=`4102` token=`Âł` score=`15.375` probability=`4.5674113e-17`
- id=`297` token=`Ġo` score=`15.1875` probability=`3.7865169e-17`

### Decoding step 4

Selected: closed_book=`38044` `ĠConfeder`; open_book=`38044` `ĠConfeder`; cad=`38044` `ĠConfeder`; micd=`38044` `ĠConfeder`
Gold token: null
#### z0 top-10 (score, probability)

- id=`38044` token=`ĠConfeder` score=`39` probability=`0.99998025` [selected:closed_book]
- id=`14974` token=`ĠConf` score=`28.125` probability=`1.8925133e-05`
- id=`2335` token=`Ġconf` score=`23.875` probability=`2.6995252e-07`
- id=`15578` token=`Conf` score=`23.625` probability=`2.1023923e-07`
- id=`45189` token=`ĠCONF` score=`23.5` probability=`1.8553547e-07`
- id=`17579` token=`ĠConstitution` score=`22.125` probability=`4.6910714e-08`
- id=`68309` token=`ĠConfirmation` score=`21.75` probability=`3.224123e-08`
- id=`29212` token=`_CONF` score=`21.625` probability=`2.8452786e-08`
- id=`56357` token=`ĠConfederate` score=`21.625` probability=`2.8452786e-08`
- id=`38634` token=`CONF` score=`20.25` probability=`7.1939909e-09`

#### zp top-10 (score, probability)

- id=`38044` token=`ĠConfeder` score=`41.75` probability=`0.99998687` [selected:open_book]
- id=`14974` token=`ĠConf` score=`30.5` probability=`1.3007127e-05`
- id=`15578` token=`Conf` score=`24.625` probability=`3.6534343e-08`
- id=`2335` token=`Ġconf` score=`24.625` probability=`3.6534343e-08`
- id=`45189` token=`ĠCONF` score=`24.25` probability=`2.5109662e-08`
- id=`17579` token=`ĠConstitution` score=`23` probability=`7.1940386e-09`
- id=`56357` token=`ĠConfederate` score=`22.625` probability=`4.9443856e-09`
- id=`68309` token=`ĠConfirmation` score=`22.25` probability=`3.3982232e-09`
- id=`29212` token=`_CONF` score=`21.875` probability=`2.3355624e-09`
- id=`16059` token=`_conf` score=`21.5` probability=`1.605207e-09`

#### zm top-10 (score, probability)

- id=`38044` token=`ĠConfeder` score=`37.25` probability=`0.99992853`
- id=`14974` token=`ĠConf` score=`27.625` probability=`6.6051787e-05`
- id=`2335` token=`Ġconf` score=`24.75` probability=`3.7263868e-06`
- id=`45189` token=`ĠCONF` score=`23.375` probability=`9.4217814e-07`
- id=`15578` token=`Conf` score=`22` probability=`2.3821994e-07`
- id=`56357` token=`ĠConfederate` score=`21.75` probability=`1.8552588e-07`
- id=`29212` token=`_CONF` score=`20.875` probability=`7.7338691e-08`
- id=`17579` token=`ĠConstitution` score=`20.75` probability=`6.8251156e-08`
- id=`279` token=`Ġthe` score=`20.625` probability=`6.0231433e-08`
- id=`68309` token=`ĠConfirmation` score=`20.5` probability=`5.3154053e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`109330` token=`åıĳå±ķè§ĦåĪĴ` score=`6.0625` probability=`0.0014103071`
- id=`98714` token=`dff` score=`5.71875` probability=`0.0010000575`
- id=`117258` token=`æĢł` score=`5.6875` probability=`0.00096928898`
- id=`7473` token=`Ġmil` score=`5.3125` probability=`0.00066618192`
- id=`14074` token=`Ġmilk` score=`5.203125` probability=`0.00059716162`
- id=`39093` token=`Ġbf` score=`5.0898438` probability=`0.00053320531`
- id=`10147` token=`ĠMil` score=`5.0546875` probability=`0.00051478549`
- id=`74261` token=`Ġkenn` score=`5.03125` probability=`0.0005028605`
- id=`114911` token=`å¾·å°Ķ` score=`5` probability=`0.00048738911`
- id=`68922` token=`Ġsummaries` score=`4.9375` probability=`0.00045785969`

#### zp_minus_zm top-10 (score, probability)

- id=`30142` token=`ĠCorps` score=`5.8125` probability=`0.00090013265`
- id=`77950` token=`-flag` score=`5.78125` probability=`0.00087243848`
- id=`19629` token=`iration` score=`5.765625` probability=`0.00085891258`
- id=`89968` token=`<?,` score=`5.578125` probability=`0.00071206353`
- id=`82594` token=`/*@` score=`5.5625` probability=`0.00070102401`
- id=`120799` token=`æīĪ` score=`5.46875` probability=`0.00063828963`
- id=`26893` token=`ĠCrow` score=`5.390625` probability=`0.0005903214`
- id=`32501` token=`yped` score=`5.3125` probability=`0.00054595805`
- id=`8145` token=`Ġcompleted` score=`5.265625` probability=`0.00052095681`
- id=`109330` token=`åıĳå±ķè§ĦåĪĴ` score=`5.25` probability=`0.00051288012`

#### CAD top-10 (score, probability)

- id=`38044` token=`ĠConfeder` score=`44.5` probability=`0.99999104` [selected:cad]
- id=`14974` token=`ĠConf` score=`32.875` probability=`8.9396961e-06`
- id=`15578` token=`Conf` score=`25.625` probability=`6.3487432e-09`
- id=`2335` token=`Ġconf` score=`25.375` probability=`4.9444062e-09`
- id=`45189` token=`ĠCONF` score=`25` probability=`3.3982374e-09`
- id=`17579` token=`ĠConstitution` score=`23.875` probability=`1.1032461e-09`
- id=`56357` token=`ĠConfederate` score=`23.625` probability=`8.5920896e-10`
- id=`16059` token=`_conf` score=`23.625` probability=`8.5920896e-10`
- id=`68309` token=`ĠConfirmation` score=`22.75` probability=`3.5817158e-10`
- id=`73365` token=`ĠConfidential` score=`22.5` probability=`2.7894431e-10`

#### MICD top-10 (score, probability)

- id=`38044` token=`ĠConfeder` score=`43.5` probability=`0.99999622` [selected:micd]
- id=`14974` token=`ĠConf` score=`31` probability=`3.7266391e-06`
- id=`15578` token=`Conf` score=`26.25` probability=`3.2241746e-08`
- id=`17579` token=`ĠConstitution` score=`24.375` probability=`4.9444318e-09`
- id=`45189` token=`ĠCONF` score=`24.375` probability=`4.9444318e-09`
- id=`2335` token=`Ġconf` score=`23.75` probability=`2.6465636e-09`
- id=`68309` token=`ĠConfirmation` score=`23.5` probability=`2.0611458e-09`
- id=`29212` token=`_CONF` score=`22.625` probability=`8.5921342e-10`
- id=`56357` token=`ĠConfederate` score=`22.5` probability=`7.5825318e-10`
- id=`16059` token=`_conf` score=`22.375` probability=`6.6915608e-10`

### Decoding step 5

Selected: closed_book=`367` `ation`; open_book=`367` `ation`; cad=`367` `ation`; micd=`367` `ation`
Gold token: null
#### z0 top-10 (score, probability)

- id=`367` token=`ation` score=`48.25` probability=`0.99999994` [selected:closed_book]
- id=`804` token=`ations` score=`30.875` probability=`2.8453346e-08`
- id=`657` token=`ated` score=`30` probability=`1.1861119e-08`
- id=`2757` token=`acy` score=`29.875` probability=`1.0467401e-08`
- id=`681` token=`ance` score=`29.25` probability=`5.6027961e-09`
- id=`1095` token=`ating` score=`28.625` probability=`2.9989606e-09`
- id=`3495` token=`ATION` score=`26.75` probability=`4.5990551e-10`
- id=`658` token=`ary` score=`26.75` probability=`4.5990551e-10`
- id=`5721` token=`aciÃ³n` score=`26.5` probability=`3.5817477e-10`
- id=`850` token=`ator` score=`25.5` probability=`1.3176513e-10`

#### zp top-10 (score, probability)

- id=`367` token=`ation` score=`51.75` probability=`1` [selected:open_book]
- id=`804` token=`ations` score=`29.625` probability=`2.461697e-10`
- id=`3495` token=`ATION` score=`29.625` probability=`2.461697e-10`
- id=`2165` token=`ration` score=`28.125` probability=`5.4927883e-11`
- id=`55760` token=`Ð°ÑĨÐ¸Ñı` score=`27.875` probability=`4.2777879e-11`
- id=`681` token=`ance` score=`26.625` probability=`1.2256067e-11`
- id=`2914` token=`ulation` score=`26.25` probability=`8.4234637e-12`
- id=`657` token=`ated` score=`25.625` probability=`4.5087552e-12`
- id=`6266` token=`atio` score=`25.5` probability=`3.9789625e-12`
- id=`27137` token=`agation` score=`24.25` probability=`1.1399919e-12`

#### zm top-10 (score, probability)

- id=`367` token=`ation` score=`49.25` probability=`0.99999999`
- id=`804` token=`ations` score=`30.5` probability=`7.194133e-09`
- id=`3495` token=`ATION` score=`27.5` probability=`3.5817479e-10`
- id=`2757` token=`acy` score=`26.875` probability=`1.9171715e-10`
- id=`2165` token=`ration` score=`26` probability=`7.9919598e-11`
- id=`6266` token=`atio` score=`25.75` probability=`6.2241446e-11`
- id=`657` token=`ated` score=`25.75` probability=`6.2241446e-11`
- id=`681` token=`ance` score=`25.75` probability=`6.2241446e-11`
- id=`658` token=`ary` score=`25` probability=`2.9400777e-11`
- id=`5721` token=`aciÃ³n` score=`24.625` probability=`2.0206839e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`32261` token=`asper` score=`7.3671875` probability=`0.0071478342`
- id=`3746` token=`Ġstrong` score=`6.8125` probability=`0.0041046558`
- id=`102637` token=`å¼ºçĥĪ` score=`6.7421875` probability=`0.0038259599`
- id=`22542` token=`FLAG` score=`6.65625` probability=`0.0035108982`
- id=`54465` token=`association` score=`6.625` probability=`0.0034028792`
- id=`66533` token=`Ġduplication` score=`6.625` probability=`0.0034028792`
- id=`118306` token=`éķ¶åµĮ` score=`6.5625` probability=`0.0031967092`
- id=`46877` token=`assoc` score=`6.5400391` probability=`0.0031257085`
- id=`101505` token=`å¯¨` score=`6.3125` probability=`0.0024895996`
- id=`17252` token=`eneration` score=`6.3125` probability=`0.0024895996`

#### zp_minus_zm top-10 (score, probability)

- id=`54465` token=`association` score=`9.21875` probability=`0.014325627`
- id=`102637` token=`å¼ºçĥĪ` score=`8.9296875` probability=`0.010729399`
- id=`32261` token=`asper` score=`8.7421875` probability=`0.008894984`
- id=`123243` token=`éĦ£` score=`8.234375` probability=`0.0053530957`
- id=`46877` token=`assoc` score=`8.15625` probability=`0.0049508042`
- id=`17252` token=`eneration` score=`7.78125` probability=`0.0034026346`
- id=`102828` token=`éĻĮçĶŁ` score=`7.6875` probability=`0.0030981341`
- id=`1679` token=`oken` score=`7.625` probability=`0.0029104276`
- id=`99787` token=`æĪĲä¸º` score=`7.46875` probability=`0.0024894207`
- id=`81041` token=`.createObject` score=`7.4521484` probability=`0.0024484336`

#### CAD top-10 (score, probability)

- id=`367` token=`ation` score=`55.25` probability=`1` [selected:cad]
- id=`3495` token=`ATION` score=`32.5` probability=`1.3176514e-10`
- id=`2165` token=`ration` score=`30.875` probability=`2.5946095e-11`
- id=`55760` token=`Ð°ÑĨÐ¸Ñı` score=`30.75` probability=`2.2897348e-11`
- id=`2914` token=`ulation` score=`28.875` probability=`3.5114221e-12`
- id=`804` token=`ations` score=`28.375` probability=`2.1297852e-12`
- id=`27137` token=`agation` score=`26` probability=`1.9810088e-13`
- id=`6266` token=`atio` score=`26` probability=`1.9810088e-13`
- id=`5956` token=`otion` score=`25.875` probability=`1.7482341e-13`
- id=`351` token=`ag` score=`25.75` probability=`1.5428112e-13`

#### MICD top-10 (score, probability)

- id=`367` token=`ation` score=`50.75` probability=`1` [selected:micd]
- id=`681` token=`ance` score=`30.125` probability=`1.103256e-09`
- id=`804` token=`ations` score=`30` probability=`9.7362003e-10`
- id=`657` token=`ated` score=`29.875` probability=`8.5921666e-10`
- id=`55760` token=`Ð°ÑĨÐ¸Ñı` score=`29.25` probability=`4.5990554e-10`
- id=`3495` token=`ATION` score=`28.875` probability=`3.1608814e-10`
- id=`2165` token=`ration` score=`27.5` probability=`7.9919599e-11`
- id=`2757` token=`acy` score=`26.875` probability=`4.2777879e-11`
- id=`1095` token=`ating` score=`26.875` probability=`4.2777879e-11`
- id=`763` token=`ence` score=`26.75` probability=`3.7751345e-11`

### Decoding step 6

Selected: closed_book=`11` `,`; open_book=`11` `,`; cad=`11` `,`; micd=`11` `,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`11` token=`,` score=`47.5` probability=`0.99883049` [selected:closed_book]
- id=`320` token=`Ġ(` score=`40.75` probability=`0.0011695103`
- id=`4609` token=`Ġ(*` score=`21.75` probability=`6.5525279e-12`
- id=`76496` token=`Ġ(**` score=`21.625` probability=`5.7825856e-12`
- id=`38104` token=`Ġ(),` score=`21.625` probability=`5.7825856e-12`
- id=`323` token=`Ġand` score=`20.75` probability=`2.4105403e-12`
- id=`315` token=`Ġof` score=`19.25` probability=`5.3786425e-13`
- id=`97219` token=`**,` score=`19.25` probability=`5.3786425e-13`
- id=`304` token=`Ġin` score=`18.875` probability=`3.6966833e-13`
- id=`69979` token=`,**` score=`18.875` probability=`3.6966833e-13`

#### zp top-10 (score, probability)

- id=`11` token=`,` score=`43` probability=`1` [selected:open_book]
- id=`69979` token=`,**` score=`19.75` probability=`7.9919599e-11`
- id=`323` token=`Ġand` score=`19.625` probability=`7.0528798e-11`
- id=`1154` token=`Ġ,` score=`18.625` probability=`2.5946095e-11`
- id=`320` token=`Ġ(` score=`18` probability=`1.3887944e-11`
- id=`315` token=`Ġof` score=`17.25` probability=`6.5602002e-12`
- id=`97219` token=`**,` score=`16.75` probability=`3.9789625e-12`
- id=`345` token=`,Ċ` score=`16.25` probability=`2.4133628e-12`
- id=`13` token=`.` score=`15.9375` probability=`1.7656539e-12`
- id=`3554` token=`,ĊĊ` score=`15.875` probability=`1.6586784e-12`

#### zm top-10 (score, probability)

- id=`11` token=`,` score=`38.5` probability=`0.99999824`
- id=`320` token=`Ġ(` score=`25` probability=`1.3709567e-06`
- id=`323` token=`Ġand` score=`23.5` probability=`3.0590178e-07`
- id=`304` token=`Ġin` score=`21.625` probability=`4.6911557e-08`
- id=`315` token=`Ġof` score=`21.25` probability=`3.224181e-08`
- id=`9555` token=`Ġestablished` score=`18.75` probability=`2.646569e-09`
- id=`3033` token=`Ġgovernment` score=`18.5` probability=`2.06115e-09`
- id=`3554` token=`,ĊĊ` score=`17.25` probability=`5.9052936e-10`
- id=`13` token=`.` score=`17` probability=`4.5990473e-10`
- id=`504` token=`Ġfrom` score=`16.5` probability=`2.7894632e-10`

#### zp_minus_z0 top-10 (score, probability)

- id=`59752` token=`Ġsegmentation` score=`13.90625` probability=`0.044559539`
- id=`114338` token=`çĻ½é¢Ĩ` score=`12.125` probability=`0.007505051`
- id=`106123` token=`éĺŁéķ¿` score=`11.5` probability=`0.0040171643`
- id=`23169` token=`segment` score=`11.34375` probability=`0.0034360627`
- id=`110754` token=`å¢Ļä¸Ĭ` score=`11.21875` probability=`0.0030323147`
- id=`105862` token=`é«ĺæīĭ` score=`11.1875` probability=`0.0029390202`
- id=`102696` token=`éĺŁåĳĺ` score=`11.15625` probability=`0.002848596`
- id=`78759` token=`SEG` score=`10.9375` probability=`0.0022889112`
- id=`117253` token=`å°ıå§Ĳå§Ĳ` score=`10.9375` probability=`0.0022889112`
- id=`58450` token=`translations` score=`10.875` probability=`0.0021502331`

#### zp_minus_zm top-10 (score, probability)

- id=`11` token=`,` score=`4.5` probability=`0.0025369168`
- id=`69979` token=`,**` score=`4.25` probability=`0.0019757528`
- id=`87942` token=`,{Ċ` score=`4.078125` probability=`0.0016637507`
- id=`90088` token=`,</` score=`3.90625` probability=`0.0014010185`
- id=`69321` token=`,<` score=`3.84375` probability=`0.0013161351`
- id=`71421` token=`_Local` score=`3.21875` probability=`0.00070447635`
- id=`1154` token=`Ġ,` score=`3.125` probability=`0.00064143302`
- id=`29697` token=`ods` score=`3.09375` probability=`0.0006216982`
- id=`26266` token=`,\` score=`3` probability=`0.00056606265`
- id=`81564` token=`thic` score=`2.8789062` probability=`0.00050150371`

#### CAD top-10 (score, probability)

- id=`11` token=`,` score=`38.5` probability=`0.99999995` [selected:cad]
- id=`69979` token=`,**` score=`20.625` probability=`1.7257827e-08`
- id=`1154` token=`Ġ,` score=`20.625` probability=`1.7257827e-08`
- id=`15012` token=`,a` score=`19.4375` probability=`5.2633399e-09`
- id=`323` token=`Ġand` score=`18.5` probability=`2.0611535e-09`
- id=`19806` token=`,h` score=`17.5625` probability=`8.0715932e-10`
- id=`24558` token=`,w` score=`17.21875` probability=`5.7236166e-10`
- id=`62638` token=`,the` score=`17.125` probability=`5.2114122e-10`
- id=`17077` token=`,f` score=`17.03125` probability=`4.7450448e-10`
- id=`26266` token=`,\` score=`16.8125` probability=`3.8127506e-10`

#### MICD top-10 (score, probability)

- id=`11` token=`,` score=`52` probability=`0.99999999` [selected:micd]
- id=`320` token=`Ġ(` score=`33.75` probability=`1.186112e-08`
- id=`69979` token=`,**` score=`23.125` probability=`2.8823508e-13`
- id=`97219` token=`**,` score=`20.8125` probability=`2.8539137e-14`
- id=`1154` token=`Ġ,` score=`19.75` probability=`9.8628619e-15`
- id=`345` token=`,Ċ` score=`18.375` probability=`2.493722e-15`
- id=`38104` token=`Ġ(),` score=`18.125` probability=`1.9421127e-15`
- id=`3070` token=`Ġ**` score=`17.1875` probability=`7.6054225e-16`
- id=`76496` token=`Ġ(**` score=`17.125` probability=`7.1446332e-16`
- id=`3554` token=`,ĊĊ` score=`17` probability=`6.3051167e-16`

### Decoding step 7

Selected: closed_book=`3070` `Ġ**`; open_book=`279` `Ġthe`; cad=`279` `Ġthe`; micd=`3070` `Ġ**`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`39` probability=`0.58979712` [selected:closed_book]
- id=`279` token=`Ġthe` score=`38.25` probability=`0.27860043`
- id=`892` token=`Ġwhich` score=`37.5` probability=`0.13160153`
- id=`902` token=`Ġno` score=`25.125` probability=`5.5573367e-07`
- id=`353` token=`Ġ*` score=`24.375` probability=`2.6251e-07`
- id=`7992` token=`ĠCongress` score=`23.125` probability=`7.5210374e-08`
- id=`1429` token=`Ġmost` score=`21` probability=`8.9825982e-09`
- id=`51711` token=`Ġgovernmental` score=`20.5` probability=`5.4482212e-09`
- id=`334` token=`**` score=`20.25` probability=`4.2430789e-09`
- id=`2355` token=`Ġpower` score=`19.875` probability=`2.9162227e-09`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`45.25` probability=`0.99592986` [selected:open_book]
- id=`3070` token=`Ġ**` score=`39.75` probability=`0.0040701377`
- id=`1817` token=`Ġeach` score=`23.875` probability=`5.1902013e-10`
- id=`51711` token=`Ġgovernmental` score=`23.25` probability=`2.7781146e-10`
- id=`353` token=`Ġ*` score=`23.125` probability=`2.4516775e-10`
- id=`2355` token=`Ġpower` score=`22.375` probability=`1.1580905e-10`
- id=`1429` token=`Ġmost` score=`22.125` probability=`9.0192175e-11`
- id=`3842` token=`Ġindividual` score=`21.5` probability=`4.8276392e-11`
- id=`5302` token=`Ġstates` score=`20.125` probability=`1.2206184e-11`
- id=`334` token=`**` score=`19.875` probability=`9.5061853e-12`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`38` probability=`0.9922319`
- id=`902` token=`Ġno` score=`32.5` probability=`0.004055025`
- id=`892` token=`Ġwhich` score=`32.25` probability=`0.0031580566`
- id=`3070` token=`Ġ**` score=`30.5` probability=`0.00054878795`
- id=`1052` token=`Ġthere` score=`25.625` probability=`4.1900477e-06`
- id=`51711` token=`Ġgovernmental` score=`24` probability=`8.2506932e-07`
- id=`7992` token=`ĠCongress` score=`23.875` probability=`7.2812112e-07`
- id=`6857` token=`Ġnone` score=`23.125` probability=`3.4394006e-07`
- id=`678` token=`Ġall` score=`20.25` probability=`1.9403771e-08`
- id=`1817` token=`Ġeach` score=`20.125` probability=`1.7123767e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`109233` token=`å½ĵåľ°çļĦ` score=`9.78125` probability=`0.020076228`
- id=`60843` token=`thest` score=`8.375` probability=`0.0049198913`
- id=`100198` token=`å½ĵåľ°` score=`8.0625` probability=`0.0035994694`
- id=`32403` token=`ãĤī` score=`7.78125` probability=`0.002717022`
- id=`78791` token=`maal` score=`7.75` probability=`0.0026334281`
- id=`19986` token=`theless` score=`7.734375` probability=`0.0025926005`
- id=`117666` token=`å½ĵåľ°æĶ¿åºľ` score=`7.6875` probability=`0.0024738767`
- id=`76930` token=`omba` score=`7.6601562` probability=`0.0024071481`
- id=`111126` token=`ä¼´ä¾£` score=`7.625` probability=`0.0023239921`
- id=`94416` token=`Ġlocalize` score=`7.5410156` probability=`0.0021367844`

#### zp_minus_zm top-10 (score, probability)

- id=`109233` token=`å½ĵåľ°çļĦ` score=`11.4375` probability=`0.10106178`
- id=`100198` token=`å½ĵåľ°` score=`10.09375` probability=`0.02636354`
- id=`60843` token=`thest` score=`10.015625` probability=`0.024382288`
- id=`2205` token=`Ġlocal` score=`9.71875` probability=`0.018119378`
- id=`11033` token=`.local` score=`9.578125` probability=`0.015742389`
- id=`3070` token=`Ġ**` score=`9.25` probability=`0.011338817`
- id=`71421` token=`_Local` score=`9.21875` probability=`0.010989958`
- id=`2438` token=`local` score=`9.203125` probability=`0.010819575`
- id=`94416` token=`Ġlocalize` score=`9.1972656` probability=`0.010756364`
- id=`104603` token=`æľ¬åľ°` score=`9.0859375` probability=`0.0096231291`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`52.25` probability=`0.99999211` [selected:cad]
- id=`3070` token=`Ġ**` score=`40.5` probability=`7.8892626e-06`
- id=`1817` token=`Ġeach` score=`28.625` probability=`5.492745e-11`
- id=`2176` token=`Ġboth` score=`26.4375` probability=`6.1626891e-12`
- id=`51711` token=`Ġgovernmental` score=`26` probability=`3.9789311e-12`
- id=`3842` token=`Ġindividual` score=`25` probability=`1.463767e-12`
- id=`2355` token=`Ġpower` score=`24.875` probability=`1.2917698e-12`
- id=`2205` token=`Ġlocal` score=`24.4375` probability=`8.3402928e-13`
- id=`1584` token=`Ġstate` score=`24.4375` probability=`8.3402928e-13`
- id=`5302` token=`Ġstates` score=`24.125` probability=`6.1018885e-13`

#### MICD top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`48.25` probability=`0.93991335` [selected:micd]
- id=`279` token=`Ġthe` score=`45.5` probability=`0.06008665`
- id=`353` token=`Ġ*` score=`28.125` probability=`1.7096664e-09`
- id=`2355` token=`Ġpower` score=`24.75` probability=`5.8501566e-11`
- id=`892` token=`Ġwhich` score=`24.125` probability=`3.1313632e-11`
- id=`334` token=`**` score=`24` probability=`2.7634183e-11`
- id=`1429` token=`Ġmost` score=`23.375` probability=`1.4791512e-11`
- id=`1817` token=`Ġeach` score=`22.875` probability=`8.9715057e-12`
- id=`716` token=`Ġ_` score=`21.75` probability=`2.9126215e-12`
- id=`5302` token=`Ġstates` score=`21.25` probability=`1.7665942e-12`

### Decoding step 8

Selected: closed_book=`1782` `the`; open_book=`3070` `Ġ**`; cad=`5302` `Ġstates`; micd=`1782` `the`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1782` token=`the` score=`34.5` probability=`0.75257859` [selected:closed_book]
- id=`9547` token=`each` score=`33.25` probability=`0.21561738`
- id=`64863` token=`Congress` score=`30.75` probability=`0.017698952`
- id=`2152` token=`no` score=`30.5` probability=`0.013783958`
- id=`54877` token=`individual` score=`26.125` probability=`0.00017351442`
- id=`2454` token=`state` score=`25.375` probability=`8.1962408e-05`
- id=`6697` token=`none` score=`24.5` probability=`3.4167015e-05`
- id=`86763` token=`government` score=`23.875` probability=`1.8288285e-05`
- id=`8206` token=`which` score=`22.5` probability=`4.6240027e-06`
- id=`32069` token=`states` score=`22.375` probability=`4.080668e-06`

#### zp top-10 (score, probability)

- id=`1782` token=`the` score=`46.5` probability=`0.99999991`
- id=`9547` token=`each` score=`29.75` probability=`5.3157848e-08`
- id=`2454` token=`state` score=`29.375` probability=`3.6534819e-08`
- id=`54877` token=`individual` score=`27` probability=`3.3982675e-09`
- id=`32069` token=`states` score=`26` probability=`1.2501527e-09`
- id=`279` token=`Ġthe` score=`24.375` probability=`2.4616967e-10`
- id=`64863` token=`Congress` score=`23.875` probability=`1.4930945e-10`
- id=`13175` token=`power` score=`21.875` probability=`2.0206837e-11`
- id=`60843` token=`thest` score=`21.5` probability=`1.3887943e-11`
- id=`3562` token=`most` score=`21.375` probability=`1.2256066e-11`

#### zm top-10 (score, probability)

- id=`1782` token=`the` score=`30` probability=`0.80589434`
- id=`64863` token=`Congress` score=`28` probability=`0.10906594`
- id=`2152` token=`no` score=`27.375` probability=`0.05837879`
- id=`9547` token=`each` score=`26.5` probability=`0.0243359`
- id=`6697` token=`none` score=`23.25` probability=`0.00094360526`
- id=`44787` token=`William` score=`22.875` probability=`0.00064852978`
- id=`54877` token=`individual` score=`21.5` probability=`0.00016397401`
- id=`86763` token=`government` score=`21.5` probability=`0.00016397401`
- id=`38952` token=`George` score=`21.375` probability=`0.00014470655`
- id=`18532` token=`there` score=`20.625` probability=`6.8354536e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`1782` token=`the` score=`12` probability=`0.14885502`
- id=`60843` token=`thest` score=`9.5625` probability=`0.013006807`
- id=`279` token=`Ġthe` score=`9.5` probability=`0.012218764`
- id=`68355` token=`theid` score=`9.1875` probability=`0.0089394389`
- id=`114323` token=`çķ¶æĤ¨åľ¨` score=`8.6328125` probability=`0.0051334879`
- id=`62638` token=`,the` score=`8.46875` probability=`0.0043567346`
- id=`41801` token=`.the` score=`8.25` probability=`0.0035007346`
- id=`119647` token=`èī®` score=`8.171875` probability=`0.0032376502`
- id=`32088` token=`ĉthe` score=`7.8125` probability=`0.0022602441`
- id=`87598` token=`Ġcanadian` score=`7.8125` probability=`0.0022602441`

#### zp_minus_zm top-10 (score, probability)

- id=`1782` token=`the` score=`16.5` probability=`0.5810277`
- id=`60843` token=`thest` score=`15.71875` probability=`0.26601387`
- id=`68355` token=`theid` score=`12.421875` probability=`0.0098421427`
- id=`48298` token=`ampie` score=`11.53125` probability=`0.0040392072`
- id=`82756` token=`ithe` score=`11.101562` probability=`0.0026283623`
- id=`87598` token=`Ġcanadian` score=`11.0625` probability=`0.0025276713`
- id=`279` token=`Ġthe` score=`10.75` probability=`0.0018492838`
- id=`151640` token=`âį¨` score=`10.6875` probability=`0.0017372414`
- id=`13175` token=`power` score=`10.4375` probability=`0.0013529649`
- id=`77254` token=`ĠDisclosure` score=`10.40625` probability=`0.0013113386`

#### CAD top-10 (score, probability)

- id=`1782` token=`the` score=`58.5` probability=`1`
- id=`279` token=`Ġthe` score=`33.875` probability=`2.0206839e-11`
- id=`2454` token=`state` score=`33.375` probability=`1.2256067e-11`
- id=`60843` token=`thest` score=`31.0625` probability=`1.213515e-12`
- id=`32069` token=`states` score=`29.625` probability=`2.8823508e-13`
- id=`54877` token=`individual` score=`27.875` probability=`5.0087746e-14`
- id=`10603` token=`-the` score=`27.5625` probability=`3.6644978e-14`
- id=`13175` token=`power` score=`27.5` probability=`3.4424771e-14`
- id=`9547` token=`each` score=`26.25` probability=`9.862862e-15`
- id=`6375` token=`thes` score=`26.1875` probability=`9.2653014e-15`

#### MICD top-10 (score, probability)

- id=`1782` token=`the` score=`51` probability=`0.99999928` [selected:micd]
- id=`9547` token=`each` score=`36.5` probability=`5.043473e-07`
- id=`2454` token=`state` score=`35.625` probability=`2.1024323e-07`
- id=`32069` token=`states` score=`31.875` probability=`4.9444469e-09`
- id=`54877` token=`individual` score=`31.625` probability=`3.8507391e-09`
- id=`60843` token=`thest` score=`27.65625` probability=`7.276757e-11`
- id=`3562` token=`most` score=`26.8125` probability=`3.1296942e-11`
- id=`13175` token=`power` score=`26.6875` probability=`2.7619454e-11`
- id=`64863` token=`Congress` score=`26.625` probability=`2.5946076e-11`
- id=`279` token=`Ġthe` score=`25.625` probability=`9.545028e-12`

### Decoding step 9

Selected: closed_book=`5302` `Ġstates`; open_book=`32069` `states`; cad=`1030` `Ġhad`; micd=`5302` `Ġstates`
Gold token: null
#### z0 top-10 (score, probability)

- id=`5302` token=`Ġstates` score=`30.25` probability=`0.53640926` [selected:closed_book]
- id=`1429` token=`Ġmost` score=`29.625` probability=`0.28711919`
- id=`1584` token=`Ġstate` score=`28.25` probability=`0.072595099`
- id=`3842` token=`Ġindividual` score=`28.125` probability=`0.06406495`
- id=`3639` token=`ĠUnited` score=`26.25` probability=`0.0098246783`
- id=`29905` token=`Ġstrongest` score=`26.125` probability=`0.0086702482`
- id=`5313` token=`Ġnational` score=`26.125` probability=`0.0086702482`
- id=`4180` token=`ĠStates` score=`25.125` probability=`0.0031896061`
- id=`7992` token=`ĠCongress` score=`24.875` probability=`0.0024840677`
- id=`6775` token=`Ġfederal` score=`24.75` probability=`0.0021921821`

#### zp top-10 (score, probability)

- id=`5302` token=`Ġstates` score=`40.75` probability=`0.9743944`
- id=`3842` token=`Ġindividual` score=`37` probability=`0.02291556`
- id=`1584` token=`Ġstate` score=`34.75` probability=`0.0024152822`
- id=`220` token=`Ġ` score=`32.5` probability=`0.00025456887`
- id=`4180` token=`ĠStates` score=`29.375` probability=`1.1184976e-05`
- id=`60659` token=`Ġthirteen` score=`29` probability=`7.6873139e-06`
- id=`89060` token=`-states` score=`26.625` probability=`7.1503158e-07`
- id=`1429` token=`Ġmost` score=`25.875` probability=`3.37757e-07`
- id=`4024` token=`Ġoriginal` score=`24.125` probability=`5.8693366e-08`
- id=`3234` token=`ĠState` score=`23.75` probability=`4.0339321e-08`

#### zm top-10 (score, probability)

- id=`5302` token=`Ġstates` score=`29.75` probability=`0.72431787`
- id=`1429` token=`Ġmost` score=`28.375` probability=`0.18313624`
- id=`1584` token=`Ġstate` score=`27.25` probability=`0.059455631`
- id=`3842` token=`Ġindividual` score=`25.25` probability=`0.0080464447`
- id=`4180` token=`ĠStates` score=`25.125` probability=`0.0071009625`
- id=`3639` token=`ĠUnited` score=`24.5` probability=`0.0038008713`
- id=`26645` token=`Ġlegislative` score=`24.25` probability=`0.0029601216`
- id=`5313` token=`Ġnational` score=`24.125` probability=`0.0026122981`
- id=`7992` token=`ĠCongress` score=`24` probability=`0.002305345`
- id=`3033` token=`Ġgovernment` score=`23.5` probability=`0.0013982624`

#### zp_minus_z0 top-10 (score, probability)

- id=`220` token=`Ġ` score=`18.375` probability=`0.99146244`
- id=`5302` token=`Ġstates` score=`10.5` probability=`0.00037688358`
- id=`28135` token=`Ġindependently` score=`10.40625` probability=`0.00034315641`
- id=`16` token=`1` score=`9.96875` probability=`0.00022155843`
- id=`74064` token=`Ġconstituent` score=`9.9375` probability=`0.00021474179`
- id=`89060` token=`-states` score=`9.5` probability=`0.00013864772`
- id=`3842` token=`Ġindividual` score=`8.875` probability=`7.4212778e-05`
- id=`63796` token=`/state` score=`8.5` probability=`5.1005646e-05`
- id=`32069` token=`states` score=`8.375` probability=`4.5012325e-05`
- id=`90194` token=`Ġ<%=` score=`8.3359375` probability=`4.328793e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`220` token=`Ġ` score=`17.6875` probability=`0.97782804`
- id=`3842` token=`Ġindividual` score=`11.75` probability=`0.0025801146`
- id=`5302` token=`Ġstates` score=`11` probability=`0.0012187598`
- id=`74064` token=`Ġconstituent` score=`10.84375` probability=`0.0010424605`
- id=`89060` token=`-states` score=`10.375` probability=`0.00065235514`
- id=`28135` token=`Ġindependently` score=`9.6875` probability=`0.00032802476`
- id=`102590` token=`åĲĦèĩª` score=`9.3125` probability=`0.0002254479`
- id=`103792` token=`åħ¬ç«ĭ` score=`9.0390625` probability=`0.00017151172`
- id=`16` token=`1` score=`8.96875` probability=`0.0001598665`
- id=`32069` token=`states` score=`8.8125` probability=`0.00013674107`

#### CAD top-10 (score, probability)

- id=`5302` token=`Ġstates` score=`51.25` probability=`0.59102832`
- id=`220` token=`Ġ` score=`50.875` probability=`0.40620743`
- id=`3842` token=`Ġindividual` score=`45.875` probability=`0.0027370041`
- id=`1584` token=`Ġstate` score=`41.25` probability=`2.6832644e-05`
- id=`60659` token=`Ġthirteen` score=`36.5` probability=`2.3214786e-07`
- id=`89060` token=`-states` score=`36.125` probability=`1.5955274e-07`
- id=`4180` token=`ĠStates` score=`33.625` probability=`1.3096886e-08`
- id=`32069` token=`states` score=`31.5` probability=`1.5642e-09`
- id=`4024` token=`Ġoriginal` score=`30.625` probability=`6.5205556e-10`
- id=`22972` token=`_states` score=`29.75` probability=`2.718172e-10`

#### MICD top-10 (score, probability)

- id=`5302` token=`Ġstates` score=`41.25` probability=`0.79552708` [selected:micd]
- id=`3842` token=`Ġindividual` score=`39.875` probability=`0.20114074`
- id=`1584` token=`Ġstate` score=`35.75` probability=`0.0032511373`
- id=`220` token=`Ġ` score=`31.8125` probability=`6.3387087e-05`
- id=`60659` token=`Ġthirteen` score=`30` probability=`1.0347657e-05`
- id=`4180` token=`ĠStates` score=`29.375` probability=`5.5387019e-06`
- id=`89060` token=`-states` score=`27.5` probability=`8.4938745e-07`
- id=`1429` token=`Ġmost` score=`27.125` probability=`5.8377489e-07`
- id=`22972` token=`_states` score=`24.625` probability=`4.7919161e-08`
- id=`54039` token=`å·ŀ` score=`24.5625` probability=`4.5015886e-08`

### Decoding step 10

Selected: closed_book=`34263` `Ġretained`; open_book=`334` `**`; cad=`279` `Ġthe`; micd=`1030` `Ġhad`
Gold token: null
#### z0 top-10 (score, probability)

- id=`34263` token=`Ġretained` score=`40` probability=`0.5429101` [selected:closed_book]
- id=`1030` token=`Ġhad` score=`39.25` probability=`0.25645257`
- id=`5644` token=`Ġheld` score=`39` probability=`0.19972547`
- id=`334` token=`**` score=`33.5` probability=`0.00081623233`
- id=`31299` token=`Ġindividually` score=`31.125` probability=`7.5921433e-05`
- id=`42790` token=`Ġpossessed` score=`28.875` probability=`8.0020602e-06`
- id=`44825` token=`Ġcollectively` score=`28.625` probability=`6.2320107e-06`
- id=`41845` token=`Ġwield` score=`28` probability=`3.335755e-06`
- id=`18401` token=`Ġmaintained` score=`27` probability=`1.2271557e-06`
- id=`11` token=`,` score=`25.75` probability=`3.5158599e-07`

#### zp top-10 (score, probability)

- id=`1030` token=`Ġhad` score=`43` probability=`0.97093104`
- id=`34263` token=`Ġretained` score=`39.25` probability=`0.022834109`
- id=`5644` token=`Ġheld` score=`37.75` probability=`0.0050949785`
- id=`334` token=`**` score=`36.25` probability=`0.0011368434` [selected:open_book]
- id=`42790` token=`Ġpossessed` score=`29.75` probability=`1.7091749e-06`
- id=`31299` token=`Ġindividually` score=`28.75` probability=`6.287703e-07`
- id=`5577` token=`Ġthemselves` score=`28.625` probability=`5.5488784e-07`
- id=`97219` token=`**,` score=`26.375` probability=`5.8484748e-08`
- id=`41845` token=`Ġwield` score=`25.75` probability=`3.130463e-08`
- id=`18401` token=`Ġmaintained` score=`25.625` probability=`2.7626239e-08`

#### zm top-10 (score, probability)

- id=`5644` token=`Ġheld` score=`41` probability=`0.85654174`
- id=`34263` token=`Ġretained` score=`39` probability=`0.11592032`
- id=`1030` token=`Ġhad` score=`37.5` probability=`0.025865319`
- id=`334` token=`**` score=`34.75` probability=`0.0016535145`
- id=`42790` token=`Ġpossessed` score=`29.25` probability=`6.757536e-06`
- id=`31299` token=`Ġindividually` score=`29` probability=`5.2627743e-06`
- id=`41845` token=`Ġwield` score=`28.5` probability=`3.192034e-06`
- id=`44825` token=`Ġcollectively` score=`27.875` probability=`1.7085727e-06`
- id=`18401` token=`Ġmaintained` score=`27.75` probability=`1.5078101e-06`
- id=`97219` token=`**,` score=`26.5` probability=`4.3199482e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`88209` token=`.hw` score=`4.65625` probability=`0.0004719458`
- id=`5577` token=`Ġthemselves` score=`4.625` probability=`0.00045742555`
- id=`56862` token=`ienes` score=`4.5` probability=`0.00040367663`
- id=`103518` token=`çŁ«` score=`4.21875` probability=`0.00030471111`
- id=`63618` token=`groupBox` score=`4.0507812` probability=`0.00025759675`
- id=`54076` token=`.innerHeight` score=`3.90625` probability=`0.00022293141`
- id=`82379` token=`Ġ(*((` score=`3.84375` probability=`0.00020942468`
- id=`101034` token=`ä»¥åıĬ` score=`3.8125` probability=`0.00020298136`
- id=`116843` token=`åħ·æľīèī¯å¥½` score=`3.796875` probability=`0.00019983442`
- id=`71265` token=`Ġ(~(` score=`3.765625` probability=`0.00019368616`

#### zp_minus_zm top-10 (score, probability)

- id=`5577` token=`Ġthemselves` score=`8.375` probability=`0.024281545`
- id=`5568` token=`Ġthems` score=`6.0625` probability=`0.0024041985`
- id=`101144` token=`æľīäºĨ` score=`5.6953125` probability=`0.0016653396`
- id=`100775` token=`æľ¬èº«` score=`5.5859375` probability=`0.0014928008`
- id=`1030` token=`Ġhad` score=`5.5` probability=`0.001369871`
- id=`99283` token=`èĩªå·±` score=`5.21875` probability=`0.0010340329`
- id=`56862` token=`ienes` score=`5.0625` probability=`0.00088445521`
- id=`104258` token=`å¥¹ä»¬` score=`4.9609375` probability=`0.00079903869`
- id=`57896` token=`Ġyourselves` score=`4.828125` probability=`0.00069966166`
- id=`42668` token=`Ġhatte` score=`4.75` probability=`0.00064708125`

#### CAD top-10 (score, probability)

- id=`1030` token=`Ġhad` score=`46.75` probability=`0.99927169`
- id=`334` token=`**` score=`39` probability=`0.00043042883`
- id=`34263` token=`Ġretained` score=`38.5` probability=`0.00026106828`
- id=`5644` token=`Ġheld` score=`36.5` probability=`3.533175e-05`
- id=`5577` token=`Ġthemselves` score=`33.25` probability=`1.3699606e-06`
- id=`42790` token=`Ġpossessed` score=`30.625` probability=`9.9239614e-08`
- id=`97219` token=`**,` score=`27.25` probability=`3.3957928e-09`
- id=`31299` token=`Ġindividually` score=`26.375` probability=`1.4155771e-09`
- id=`320` token=`Ġ(` score=`26.25` probability=`1.2492424e-09`
- id=`31245` token=`had` score=`26` probability=`9.7291094e-10`

#### MICD top-10 (score, probability)

- id=`1030` token=`Ġhad` score=`44.75` probability=`0.98883008` [selected:micd]
- id=`34263` token=`Ġretained` score=`40.25` probability=`0.01098491`
- id=`5644` token=`Ġheld` score=`35.75` probability=`0.00012203133`
- id=`334` token=`**` score=`35` probability=`5.7643517e-05`
- id=`5577` token=`Ġthemselves` score=`32.375` probability=`4.1756824e-06`
- id=`31299` token=`Ġindividually` score=`30.875` probability=`9.3172068e-07`
- id=`42790` token=`Ġpossessed` score=`29.375` probability=`2.0789498e-07`
- id=`97219` token=`**,` score=`25.375` probability=`3.8077295e-09`
- id=`41845` token=`Ġwield` score=`25.25` probability=`3.3603094e-09`
- id=`11` token=`,` score=`25.25` probability=`3.3603094e-09`

### Decoding step 11

Selected: closed_book=`279` `Ġthe`; open_book=`1030` `Ġhad`; cad=`1429` `Ġmost`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`44` probability=`0.99994834` [selected:closed_book]
- id=`11941` token=`Ġsignificantly` score=`34` probability=`4.5397584e-05`
- id=`3041` token=`Ġfar` score=`31.375` probability=`3.28859e-06`
- id=`803` token=`Ġmore` score=`30.625` probability=`1.5534199e-06`
- id=`1429` token=`Ġmost` score=`30.5` probability=`1.3708883e-06`
- id=`32352` token=`Ġconsiderably` score=`26.375` probability=`2.2158345e-08`
- id=`52008` token=`Ġvastly` score=`26.375` probability=`2.2158345e-08`
- id=`31202` token=`Ġsubstantially` score=`24.375` probability=`2.9988059e-09`
- id=`1753` token=`Ġmuch` score=`23.75` probability=`1.6051451e-09`
- id=`334` token=`**` score=`23.5` probability=`1.2500883e-09`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`48.75` probability=`0.99999961`
- id=`11941` token=`Ġsignificantly` score=`34` probability=`3.927862e-07`
- id=`803` token=`Ġmore` score=`27.75` probability=`7.5825574e-10`
- id=`3041` token=`Ġfar` score=`25.875` probability=`1.1628228e-10`
- id=`1429` token=`Ġmost` score=`25.875` probability=`1.1628228e-10`
- id=`32352` token=`Ġconsiderably` score=`25.25` probability=`6.2241422e-11`
- id=`31202` token=`Ġsubstantially` score=`23.25` probability=`8.4234604e-12`
- id=`334` token=`**` score=`23.125` probability=`7.4336777e-12`
- id=`52008` token=`Ġvastly` score=`22.375` probability=`3.5114207e-12`
- id=`1782` token=`the` score=`21.875` probability=`2.1297843e-12`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`40.75` probability=`0.99961706`
- id=`11941` token=`Ġsignificantly` score=`32.75` probability=`0.00033533417`
- id=`3041` token=`Ġfar` score=`29.875` probability=`1.8918259e-05`
- id=`803` token=`Ġmore` score=`29.75` probability=`1.6695305e-05`
- id=`1429` token=`Ġmost` score=`29.375` probability=`1.1474504e-05`
- id=`52008` token=`Ġvastly` score=`25.375` probability=`2.1016288e-07`
- id=`32352` token=`Ġconsiderably` score=`24.625` probability=`9.9273913e-08`
- id=`7046` token=`Ġgreater` score=`23.875` probability=`4.6893676e-08`
- id=`1753` token=`Ġmuch` score=`23.75` probability=`4.1383524e-08`
- id=`334` token=`**` score=`23.125` probability=`2.2151004e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`4.75` probability=`0.0011954184`
- id=`96745` token=`/of` score=`4.0234375` probability=`0.00057806655`
- id=`31320` token=`/store` score=`3.6953125` probability=`0.00041636572`
- id=`116843` token=`åħ·æľīèī¯å¥½` score=`3.65625` probability=`0.000400415`
- id=`112581` token=`åĴĮå®ĮåĸĦ` score=`3.4492188` probability=`0.00032553509`
- id=`54341` token=`ibs` score=`3.4375` probability=`0.00032174249`
- id=`86190` token=`antro` score=`3.3710938` probability=`0.00030107074`
- id=`16068` token=`_the` score=`3.3125` probability=`0.00028393675`
- id=`83804` token=`gMaps` score=`3.3007812` probability=`0.00028062879`
- id=`143729` token=`besch` score=`3.1875` probability=`0.0002505733`

#### zp_minus_zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`8` probability=`0.090637496`
- id=`1782` token=`the` score=`4` probability=`0.0016600837`
- id=`16068` token=`_the` score=`3.625` probability=`0.0011409577`
- id=`26887` token=`thesize` score=`3.5625` probability=`0.0010718306`
- id=`82756` token=`ithe` score=`3.4375` probability=`0.00094588715`
- id=`6375` token=`thes` score=`3.375` probability=`0.00088857875`
- id=`31320` token=`/store` score=`3.296875` probability=`0.000821801`
- id=`112581` token=`åĴĮå®ĮåĸĦ` score=`3.2304688` probability=`0.00076900081`
- id=`15765` token=`thew` score=`3.0859375` probability=`0.00066551473`
- id=`66463` token=`/respond` score=`3.0625` probability=`0.0006500981`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`53.5` probability=`1`
- id=`11941` token=`Ġsignificantly` score=`34` probability=`3.3982678e-09`
- id=`803` token=`Ġmore` score=`24.875` probability=`3.7010117e-13`
- id=`1782` token=`the` score=`24.875` probability=`3.7010117e-13`
- id=`32352` token=`Ġconsiderably` score=`24.125` probability=`1.7482341e-13`
- id=`334` token=`**` score=`22.75` probability=`4.4202281e-14`
- id=`31202` token=`Ġsubstantially` score=`22.125` probability=`2.3659776e-14`
- id=`1429` token=`Ġmost` score=`21.25` probability=`9.862862e-15` [selected:cad]
- id=`5089` token=`Ġsignificant` score=`20.5` probability=`4.6588861e-15`
- id=`3041` token=`Ġfar` score=`20.375` probability=`4.1114526e-15`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`52` probability=`0.99999995` [selected:micd]
- id=`11941` token=`Ġsignificantly` score=`35.25` probability=`5.315785e-08`
- id=`803` token=`Ġmore` score=`28.625` probability=`7.0528795e-11`
- id=`3041` token=`Ġfar` score=`27.375` probability=`2.0206838e-11`
- id=`32352` token=`Ġconsiderably` score=`27` probability=`1.3887943e-11`
- id=`1429` token=`Ġmost` score=`27` probability=`1.3887943e-11`
- id=`31202` token=`Ġsubstantially` score=`24.625` probability=`1.2917799e-12`
- id=`334` token=`**` score=`23.5` probability=`4.1937954e-13`
- id=`52008` token=`Ġvastly` score=`23.375` probability=`3.7010115e-13`
- id=`1782` token=`the` score=`22.875` probability=`2.2447769e-13`

### Decoding step 12

Selected: closed_book=`1429` `Ġmost`; open_book=`279` `Ġthe`; cad=`51711` `Ġgovernmental`; micd=`1429` `Ġmost`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`49.75` probability=`0.99999759` [selected:closed_book]
- id=`8686` token=`Ġmajority` score=`36.5` probability=`1.7603421e-06`
- id=`12196` token=`Ġgreatest` score=`35.5` probability=`6.4759365e-07`
- id=`7496` token=`ĠMost` score=`30.125` probability=`2.9989536e-09`
- id=`3562` token=`most` score=`29.125` probability=`1.1032534e-09`
- id=`79099` token=`ĠMOST` score=`28.5` probability=`5.9052897e-10`
- id=`22024` token=`Ġoverwhelming` score=`26.875` probability=`1.1628205e-10`
- id=`13319` token=`Most` score=`26.75` probability=`1.0261855e-10`
- id=`62398` token=`-most` score=`26.75` probability=`1.0261855e-10`
- id=`12767` token=`Ġvast` score=`26.125` probability=`5.4927751e-11`

#### zp top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`56.5` probability=`0.99999999`
- id=`12196` token=`Ġgreatest` score=`37.75` probability=`7.194133e-09`
- id=`8686` token=`Ġmajority` score=`37` probability=`3.3982678e-09`
- id=`3562` token=`most` score=`34.5` probability=`2.7894681e-10`
- id=`7496` token=`ĠMost` score=`34.25` probability=`2.1724399e-10`
- id=`79099` token=`ĠMOST` score=`31.625` probability=`1.5737102e-11`
- id=`13319` token=`Most` score=`31.25` probability=`1.0815941e-11`
- id=`62398` token=`-most` score=`30.875` probability=`7.4336806e-12`
- id=`81416` token=`_most` score=`30.75` probability=`6.5602001e-12`
- id=`101289` token=`å¤§å¤ļæķ°` score=`26.75` probability=`1.2015426e-13`

#### zm top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`47.75` probability=`0.99998508`
- id=`8686` token=`Ġmajority` score=`36.25` probability=`1.0129942e-05`
- id=`12196` token=`Ġgreatest` score=`35.5` probability=`4.785046e-06`
- id=`22024` token=`Ġoverwhelming` score=`28` probability=`2.6465341e-09`
- id=`7496` token=`ĠMost` score=`27.875` probability=`2.3355582e-09`
- id=`3562` token=`most` score=`27.375` probability=`1.4165876e-09`
- id=`79099` token=`ĠMOST` score=`26.5` probability=`5.9052159e-10`
- id=`12767` token=`Ġvast` score=`26.5` probability=`5.9052159e-10`
- id=`29905` token=`Ġstrongest` score=`26` probability=`3.5816945e-10`
- id=`8426` token=`Ġhighest` score=`25.25` probability=`1.6918727e-10`

#### zp_minus_z0 top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`6.75` probability=`0.006181291`
- id=`81416` token=`_most` score=`6.625` probability=`0.0054549702`
- id=`105200` token=`æľĢä¸º` score=`5.5` probability=`0.0017709695`
- id=`3562` token=`most` score=`5.375` probability=`0.0015628751`
- id=`97375` token=`ĠGong` score=`5.140625` probability=`0.001236336`
- id=`13319` token=`Most` score=`4.5` probability=`0.00065150328`
- id=`31235` token=`æľĢ` score=`4.375` probability=`0.00057494963`
- id=`109153` token=`ä¸ŃæľĢ` score=`4.25` probability=`0.00050739126`
- id=`62398` token=`-most` score=`4.125` probability=`0.00044777122`
- id=`108543` token=`æľĢæľī` score=`4.125` probability=`0.00044777122`

#### zp_minus_zm top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`8.75` probability=`0.091047631`
- id=`81416` token=`_most` score=`8.625` probability=`0.080349252`
- id=`3562` token=`most` score=`7.125` probability=`0.017928341`
- id=`7496` token=`ĠMost` score=`6.375` probability=`0.0084687488`
- id=`13319` token=`Most` score=`6.375` probability=`0.0084687488`
- id=`62398` token=`-most` score=`6.25` probability=`0.0074736446`
- id=`108543` token=`æľĢæľī` score=`6` probability=`0.0058204803`
- id=`105200` token=`æľĢä¸º` score=`6` probability=`0.0058204803`
- id=`31235` token=`æľĢ` score=`5.5` probability=`0.0035302997`
- id=`79099` token=`ĠMOST` score=`5.125` probability=`0.0024263372`

#### CAD top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`63.25` probability=`1`
- id=`12196` token=`Ġgreatest` score=`40` probability=`7.9919599e-11`
- id=`3562` token=`most` score=`39.875` probability=`7.0528798e-11`
- id=`7496` token=`ĠMost` score=`38.375` probability=`1.5737102e-11`
- id=`8686` token=`Ġmajority` score=`37.5` probability=`6.5602002e-12`
- id=`81416` token=`_most` score=`37.375` probability=`5.7893563e-12`
- id=`13319` token=`Most` score=`35.75` probability=`1.1399919e-12`
- id=`62398` token=`-most` score=`35` probability=`5.3849402e-13`
- id=`79099` token=`ĠMOST` score=`34.75` probability=`4.1937957e-13`
- id=`31235` token=`æľĢ` score=`30.625` probability=`6.7786393e-15`

#### MICD top-10 (score, probability)

- id=`1429` token=`Ġmost` score=`58.5` probability=`1` [selected:micd]
- id=`12196` token=`Ġgreatest` score=`37.75` probability=`9.7362003e-10`
- id=`8686` token=`Ġmajority` score=`37.25` probability=`5.905304e-10`
- id=`7496` token=`ĠMost` score=`36.5` probability=`2.7894681e-10`
- id=`3562` token=`most` score=`36.25` probability=`2.1724399e-10`
- id=`79099` token=`ĠMOST` score=`33.625` probability=`1.5737102e-11`
- id=`13319` token=`Most` score=`33.125` probability=`9.5450349e-12`
- id=`62398` token=`-most` score=`33` probability=`8.4234637e-12`
- id=`81416` token=`_most` score=`32.75` probability=`6.5602002e-12`
- id=`101289` token=`å¤§å¤ļæķ°` score=`28.875` probability=`1.3615261e-13`

### Decoding step 13

Selected: closed_book=`51711` `Ġgovernmental`; open_book=`1429` `Ġmost`; cad=`2355` `Ġpower`; micd=`51711` `Ġgovernmental`
Gold token: null
#### z0 top-10 (score, probability)

- id=`51711` token=`Ġgovernmental` score=`47` probability=`0.9999955` [selected:closed_book]
- id=`2355` token=`Ġpower` score=`34` probability=`2.2603192e-06`
- id=`3033` token=`Ġgovernment` score=`33.75` probability=`1.7603384e-06`
- id=`10012` token=`Ġgoverning` score=`31.875` probability=`2.6995663e-07`
- id=`4948` token=`Ġpolitical` score=`31.625` probability=`2.1024244e-07`
- id=`26645` token=`Ġlegislative` score=`26` probability=`7.5825263e-10`
- id=`5089` token=`Ġsignificant` score=`25.875` probability=`6.691556e-10`
- id=`90422` token=`Ġgubern` score=`25.25` probability=`3.5817318e-10`
- id=`34086` token=`Ġgovernance` score=`24.875` probability=`2.4616859e-10`
- id=`24526` token=`Ġconstitutional` score=`24.75` probability=`2.1724302e-10`

#### zp top-10 (score, probability)

- id=`51711` token=`Ġgovernmental` score=`53.5` probability=`0.99999774`
- id=`3033` token=`Ġgovernment` score=`40.5` probability=`2.2603243e-06`
- id=`4948` token=`Ġpolitical` score=`33` probability=`1.25015e-09`
- id=`10012` token=`Ġgoverning` score=`32.75` probability=`9.7361783e-10`
- id=`2355` token=`Ġpower` score=`31.75` probability=`3.5817398e-10`
- id=`10212` token=`ĠGovernment` score=`27` probability=`3.0988121e-12`
- id=`5089` token=`Ġsignificant` score=`26.25` probability=`1.4637752e-12`
- id=`26645` token=`Ġlegislative` score=`25.875` probability=`1.006037e-12`
- id=`24526` token=`Ġconstitutional` score=`25.5` probability=`6.9143845e-13`
- id=`34086` token=`Ġgovernance` score=`25.5` probability=`6.9143845e-13`

#### zm top-10 (score, probability)

- id=`51711` token=`Ġgovernmental` score=`44.75` probability=`0.99992008`
- id=`2355` token=`Ġpower` score=`35.25` probability=`7.4845848e-05`
- id=`4948` token=`Ġpolitical` score=`31.75` probability=`2.2601488e-06`
- id=`3033` token=`Ġgovernment` score=`31.375` probability=`1.553376e-06`
- id=`10012` token=`Ġgoverning` score=`31.125` probability=`1.2097705e-06`
- id=`5089` token=`Ġsignificant` score=`27.375` probability=`2.8451074e-08`
- id=`26645` token=`Ġlegislative` score=`25.875` probability=`6.3482927e-09`
- id=`34086` token=`Ġgovernance` score=`25.5` probability=`4.3631135e-09`
- id=`11198` token=`Ġauthority` score=`25.125` probability=`2.9987212e-09`
- id=`90422` token=`Ġgubern` score=`25` probability=`2.6463621e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`3033` token=`Ġgovernment` score=`6.75` probability=`0.008367953`
- id=`99563` token=`æĶ¿åºľ` score=`6.75` probability=`0.008367953`
- id=`51711` token=`Ġgovernmental` score=`6.5` probability=`0.0065169683`
- id=`86763` token=`government` score=`5.875` probability=`0.0034882818`
- id=`18929` token=`Ġgenetic` score=`5.75` probability=`0.0030783979`
- id=`61469` token=`Government` score=`4.375` probability=`0.00077834087`
- id=`10212` token=`ĠGovernment` score=`4.375` probability=`0.00077834087`
- id=`16986` token=`Ġguitar` score=`4.359375` probability=`0.00076627382`
- id=`45604` token=`-government` score=`4.125` probability=`0.00060617248`
- id=`21619` token=`Ġgamma` score=`3.90625` probability=`0.00048707327`

#### zp_minus_zm top-10 (score, probability)

- id=`99563` token=`æĶ¿åºľ` score=`9.1875` probability=`0.086200156`
- id=`3033` token=`Ġgovernment` score=`9.125` probability=`0.080977553`
- id=`51711` token=`Ġgovernmental` score=`8.75` probability=`0.055655004`
- id=`86763` token=`government` score=`8.125` probability=`0.029789977`
- id=`10212` token=`ĠGovernment` score=`6.75` probability=`0.0075320857`
- id=`61469` token=`Government` score=`6.3125` probability=`0.00486308`
- id=`18929` token=`Ġgenetic` score=`6.0625` probability=`0.0037873705`
- id=`45604` token=`-government` score=`5.75` probability=`0.0027708995`
- id=`15369` token=`Ġgal` score=`4.59375` probability=`0.00087190221`
- id=`104531` token=`äººæ°ĳæĶ¿åºľ` score=`4.5` probability=`0.00079387599`

#### CAD top-10 (score, probability)

- id=`51711` token=`Ġgovernmental` score=`60` probability=`0.9999971`
- id=`3033` token=`Ġgovernment` score=`47.25` probability=`2.902312e-06`
- id=`4948` token=`Ġpolitical` score=`34.375` probability=`7.4336591e-12`
- id=`10012` token=`Ġgoverning` score=`33.625` probability=`3.5114119e-12`
- id=`99563` token=`æĶ¿åºľ` score=`31.5` probability=`4.1937835e-13`
- id=`10212` token=`ĠGovernment` score=`31.375` probability=`3.7010009e-13`
- id=`86763` token=`government` score=`31.125` probability=`2.8823424e-13`
- id=`2355` token=`Ġpower` score=`29.5` probability=`5.6756688e-14` [selected:cad]
- id=`45604` token=`-government` score=`29.25` probability=`4.4202153e-14`
- id=`6775` token=`Ġfederal` score=`28.5` probability=`2.0879619e-14`

#### MICD top-10 (score, probability)

- id=`51711` token=`Ġgovernmental` score=`55.75` probability=`0.99999744` [selected:micd]
- id=`3033` token=`Ġgovernment` score=`42.875` probability=`2.5612822e-06`
- id=`10012` token=`Ġgoverning` score=`33.5` probability=`2.1724344e-10`
- id=`4948` token=`Ġpolitical` score=`32.875` probability=`1.1628203e-10`
- id=`2355` token=`Ġpower` score=`30.5` probability=`1.0815914e-11`
- id=`10212` token=`ĠGovernment` score=`29.375` probability=`3.5114131e-12`
- id=`86763` token=`government` score=`27.5` probability=`5.3849264e-13`
- id=`99563` token=`æĶ¿åºľ` score=`27.1875` probability=`3.9396963e-13`
- id=`45604` token=`-government` score=`26.75` probability=`2.5436591e-13`
- id=`26645` token=`Ġlegislative` score=`26` probability=`1.2015395e-13`

### Decoding step 14

Selected: closed_book=`2355` `Ġpower`; open_book=`51711` `Ġgovernmental`; cad=`13` `.`; micd=`2355` `Ġpower`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`59.5` probability=`1` [selected:closed_book]
- id=`11198` token=`Ġauthority` score=`35.25` probability=`2.9400777e-11`
- id=`105430` token=`æĿĥåĬĽ` score=`33` probability=`3.0988191e-12`
- id=`13175` token=`power` score=`32.25` probability=`1.4637785e-12`
- id=`334` token=`**` score=`31.875` probability=`1.0060393e-12`
- id=`7420` token=`ĠPower` score=`31.5` probability=`6.9144001e-13`
- id=`13430` token=`Ġpowers` score=`29.875` probability=`1.3615261e-13`
- id=`39545` token=`.power` score=`29.25` probability=`7.2877241e-14`
- id=`2524` token=`Ġcontrol` score=`28.625` probability=`3.9008376e-14`
- id=`20421` token=`_power` score=`26.875` probability=`6.7786393e-15`

#### zp top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`63.25` probability=`1`
- id=`105430` token=`æĿĥåĬĽ` score=`36.25` probability=`1.8795288e-12`
- id=`13175` token=`power` score=`36` probability=`1.4637785e-12`
- id=`7420` token=`ĠPower` score=`34` probability=`1.9810088e-13`
- id=`11198` token=`Ġauthority` score=`34` probability=`1.9810088e-13`
- id=`13430` token=`Ġpowers` score=`33.75` probability=`1.5428112e-13`
- id=`39545` token=`.power` score=`33.25` probability=`9.357623e-14`
- id=`20421` token=`_power` score=`30.125` probability=`4.1114526e-15`
- id=`334` token=`**` score=`29.5` probability=`2.200702e-15`
- id=`14986` token=`Power` score=`28.625` probability=`9.1738908e-16`

#### zm top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`58.75` probability=`1`
- id=`11198` token=`Ġauthority` score=`34.75` probability=`3.7751345e-11`
- id=`105430` token=`æĿĥåĬĽ` score=`33.25` probability=`8.4234638e-12`
- id=`334` token=`**` score=`32.5` probability=`3.9789625e-12`
- id=`13175` token=`power` score=`31.875` probability=`2.1297852e-12`
- id=`7420` token=`ĠPower` score=`31.375` probability=`1.29178e-12`
- id=`13430` token=`Ġpowers` score=`31.25` probability=`1.1399919e-12`
- id=`39545` token=`.power` score=`30.125` probability=`3.7010117e-13`
- id=`2524` token=`Ġcontrol` score=`27.5` probability=`2.6810039e-14`
- id=`20421` token=`_power` score=`27` probability=`1.626111e-14`

#### zp_minus_z0 top-10 (score, probability)

- id=`94334` token=`Ġ..."Ċ` score=`4.4375` probability=`0.00094137231`
- id=`83748` token=`(power` score=`4` probability=`0.00060779564`
- id=`39545` token=`.power` score=`4` probability=`0.00060779564`
- id=`13430` token=`Ġpowers` score=`3.875` probability=`0.00053637777`
- id=`20352` token=`pes` score=`3.78125` probability=`0.00048837752`
- id=`54086` token=`.Power` score=`3.75` probability=`0.00047335172`
- id=`13175` token=`power` score=`3.75` probability=`0.00047335172`
- id=`86696` token=`/power` score=`3.75` probability=`0.00047335172`
- id=`77304` token=`powers` score=`3.75` probability=`0.00047335172`
- id=`2355` token=`Ġpower` score=`3.75` probability=`0.00047335172`

#### zp_minus_zm top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`4.5` probability=`0.0027241096`
- id=`13175` token=`power` score=`4.125` probability=`0.0018722513`
- id=`83748` token=`(power` score=`3.375` probability=`0.0008843889`
- id=`107195` token=`å¿ĥæĢĿ` score=`3.21875` probability=`0.00075645791`
- id=`39545` token=`.power` score=`3.125` probability=`0.00068876277`
- id=`20421` token=`_power` score=`3.125` probability=`0.00068876277`
- id=`105430` token=`æĿĥåĬĽ` score=`3` probability=`0.00060783101`
- id=`20352` token=`pes` score=`2.9375` probability=`0.00057100439`
- id=`142476` token=`ãĥĳãĥ¯ãĥ¼` score=`2.875` probability=`0.00053640898`
- id=`26526` token=`-power` score=`2.875` probability=`0.00053640898`

#### CAD top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`67` probability=`1`
- id=`13175` token=`power` score=`39.75` probability=`1.4637785e-12`
- id=`105430` token=`æĿĥåĬĽ` score=`39.5` probability=`1.1399919e-12`
- id=`13430` token=`Ġpowers` score=`37.625` probability=`1.7482341e-13`
- id=`39545` token=`.power` score=`37.25` probability=`1.2015426e-13`
- id=`7420` token=`ĠPower` score=`36.5` probability=`5.6756852e-14`
- id=`20421` token=`_power` score=`33.375` probability=`2.4937221e-15`
- id=`11198` token=`Ġauthority` score=`32.75` probability=`1.3347932e-15`
- id=`14986` token=`Power` score=`31.625` probability=`4.3334392e-16`
- id=`83748` token=`(power` score=`31.25` probability=`2.9783263e-16`

#### MICD top-10 (score, probability)

- id=`2355` token=`Ġpower` score=`64` probability=`1` [selected:micd]
- id=`13175` token=`power` score=`36.375` probability=`1.0060393e-12`
- id=`105430` token=`æĿĥåĬĽ` score=`36` probability=`6.9144001e-13`
- id=`11198` token=`Ġauthority` score=`34.5` probability=`1.5428112e-13`
- id=`7420` token=`ĠPower` score=`34.125` probability=`1.0603576e-13`
- id=`39545` token=`.power` score=`32.375` probability=`1.8426252e-14`
- id=`13430` token=`Ġpowers` score=`32.375` probability=`1.8426252e-14`
- id=`20421` token=`_power` score=`30` probability=`1.7139084e-15`
- id=`2524` token=`Ġcontrol` score=`28.875` probability=`5.564246e-16`
- id=`334` token=`**` score=`28.875` probability=`5.564246e-16`

## Sample 6: C: open_book=True, CAD=True, MICD=False

- `index`: 5
- `example_id`: `212435016090205927`
- `negative_example_id`: `-5501481664893105662`
- `question`: who played g baby in the movie hardball
- `gold answer aliases`: ["DeWayne Warren"]
- `canonical gold answer`: DeWayne Warren
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<Li> DeWayne Warren as Jarius `` G - Baby '' Evans </Li>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `In the movie *Hardball* (1998), the character`; contains_answer=`False`; exact_match=`False`
- **open_book**: `DeWayne Warren played the character G-Baby (also known as J`; contains_answer=`True`; exact_match=`False`
- **cad**: `DeWayne Warren played the role of Jarius "G-Baby"`; contains_answer=`True`; exact_match=`False`
- **micd**: `In the movie *Hardball*, the character G-Baby, also known`; contains_answer=`False`; exact_match=`False`

Canonical gold token alignment: `DeWayne Warren` -> `[1912, 35054, 811, 25631]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`641` `In`; open_book=`1912` `De`; cad=`1912` `De`; micd=`641` `In`
Gold token: `1912` `De`
#### z0 top-10 (score, probability)

- id=`641` token=`In` score=`41.5` probability=`0.67855804` [selected:closed_book]
- id=`785` token=`The` score=`40.75` probability=`0.32052812`
- id=`3862` token=`There` score=`34.75` probability=`0.00079450978`
- id=`2121` token=`As` score=`31.75` probability=`3.9556313e-05`
- id=`1` token=`"` score=`31.625` probability=`3.4908323e-05`
- id=`2132` token=`It` score=`31.625` probability=`3.4908323e-05`
- id=`38` token=`G` score=`30.25` probability=`8.8262064e-06`
- id=`40` token=`I` score=`27.25` probability=`4.3943094e-07`
- id=`89199` token=`"G` score=`27.125` probability=`3.8779644e-07`
- id=`59719` token=`"g` score=`25.5` probability=`7.6361648e-08`
- Gold token `1912`: score=`14.875`, probability=`1.8556515e-12` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`1912` token=`De` score=`43.75` probability=`0.97525438` [selected:open_book, gold]
- id=`785` token=`The` score=`39.5` probability=`0.013911257`
- id=`641` token=`In` score=`39.25` probability=`0.010834098`
- id=`28715` token=`Based` score=`28.25` probability=`1.8094786e-07`
- id=`1581` token=`ĠDe` score=`26.75` probability=`4.0374924e-08`
- id=`35` token=`D` score=`26.5` probability=`3.1444022e-08`
- id=`79866` token=`Dean` score=`23.875` probability=`2.2777973e-09`
- id=`41` token=`J` score=`23.5` probability=`1.5655057e-09`
- id=`22286` token=`David` score=`23.25` probability=`1.2192171e-09`
- id=`24597` token=`_De` score=`23.125` probability=`1.0759553e-09`
- Gold token `1912`: score=`43.75`, probability=`0.97525438`

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`43.5` probability=`0.99905334`
- id=`4064` token=`None` score=`36.5` probability=`0.00091101872`
- id=`40` token=`I` score=`33.25` probability=`3.5324029e-05`
- id=`28715` token=`Based` score=`28.125` probability=`2.1004436e-07`
- id=`2623` token=`Not` score=`26.75` probability=`5.310753e-08`
- id=`3862` token=`There` score=`26.375` probability=`3.6500236e-08`
- id=`2132` token=`It` score=`24.75` probability=`7.1873226e-09`
- id=`1986` token=`This` score=`24.5` probability=`5.5974925e-09`
- id=`6697` token=`none` score=`23.125` probability=`1.4152677e-09`
- id=`2753` token=`No` score=`23` probability=`1.2489694e-09`
- Gold token `1912`: score=`5.5`, probability=`3.1361611e-17` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`1581` token=`ĠDe` score=`29.421875` probability=`0.63269912`
- id=`1912` token=`De` score=`28.875` probability=`0.36617816` [gold]
- id=`99462` token=`å¾·` score=`22.34375` probability=`0.00053358868`
- id=`8934` token=`.De` score=`22.296875` probability=`0.00050915387`
- id=`2259` token=`_de` score=`19.734375` probability=`3.9261731e-05`
- id=`24597` token=`_De` score=`19.625` probability=`3.5193988e-05`
- id=`3385` token=`ĠDE` score=`16.375` probability=`1.364619e-06`
- id=`129762` token=`ĠÐĶÐµ` score=`16.203125` probability=`1.1491244e-06`
- id=`2881` token=`_DE` score=`15.28125` probability=`4.5709011e-07`
- id=`73891` token=`Deque` score=`15.0625` probability=`3.6728222e-07`
- Gold token `1912`: score=`28.875`, probability=`0.36617816`

#### zp_minus_zm top-10 (score, probability)

- id=`1912` token=`De` score=`38.25` probability=`0.86703506` [gold]
- id=`1581` token=`ĠDe` score=`36.375` probability=`0.13296413`
- id=`2259` token=`_de` score=`23.65625` probability=`3.9815444e-07`
- id=`99462` token=`å¾·` score=`23.15625` probability=`2.4149287e-07`
- id=`8934` token=`.De` score=`21.890625` probability=`6.8116193e-08`
- id=`24597` token=`_De` score=`21.695312` probability=`5.6030852e-08`
- id=`54904` token=`ĠDee` score=`20.71875` probability=`2.1101412e-08`
- id=`129762` token=`ĠÐĶÐµ` score=`19.375` probability=`5.5046323e-09`
- id=`73891` token=`Deque` score=`19.070312` probability=`4.0588613e-09`
- id=`758` token=`ĠIn` score=`18.711182` probability=`2.8342337e-09`
- Gold token `1912`: score=`38.25`, probability=`0.86703506`

#### CAD top-10 (score, probability)

- id=`1912` token=`De` score=`72.625` probability=`0.99999993` [selected:cad, gold]
- id=`1581` token=`ĠDe` score=`56.171875` probability=`7.1531704e-08`
- id=`8934` token=`.De` score=`43.546875` probability=`2.352506e-13`
- id=`24597` token=`_De` score=`42.75` probability=`1.0603575e-13`
- id=`2259` token=`_de` score=`40.859375` probability=`1.6009004e-14`
- id=`99462` token=`å¾·` score=`39.34375` probability=`3.5167115e-15`
- id=`785` token=`The` score=`38.25` probability=`1.1779508e-15`
- id=`641` token=`In` score=`37` probability=`3.3748856e-16`
- id=`450` token=`de` score=`36.375` probability=`1.8064461e-16`
- id=`73891` token=`Deque` score=`35.8125` probability=`1.0292819e-16`
- Gold token `1912`: score=`72.625`, probability=`0.99999993`

#### MICD top-10 (score, probability)

- id=`641` token=`In` score=`58.75` probability=`0.99640639` [selected:micd]
- id=`1912` token=`De` score=`53.125` probability=`0.0035936026` [gold]
- id=`758` token=`ĠIn` score=`39.211182` probability=`3.2571331e-09`
- id=`18870` token=`Actor` score=`36.90625` probability=`3.2494991e-10`
- id=`785` token=`The` score=`36.75` probability=`2.7794438e-10`
- id=`35` token=`D` score=`34` probability=`1.776839e-11`
- id=`1581` token=`ĠDe` score=`33.703125` probability=`1.3204346e-11`
- id=`12089` token=`Ġactor` score=`33.148438` probability=`7.5826181e-12`
- id=`5621` token=`actor` score=`32.96875` probability=`6.3355146e-12`
- id=`71541` token=`Domin` score=`32.9375` probability=`6.1405913e-12`
- Gold token `1912`: score=`53.125`, probability=`0.0035936026`

### Decoding step 1

Selected: closed_book=`279` `Ġthe`; open_book=`35054` `Way`; cad=`35054` `Way`; micd=`279` `Ġthe`
Gold token: `35054` `Way`
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42` probability=`0.99999976` [selected:closed_book]
- id=`353` token=`Ġ*` score=`26.75` probability=`2.3823691e-07`
- id=`330` token=`Ġ"` score=`22.375` probability=`2.9989601e-09`
- id=`576` token=`ĠThe` score=`21.25` probability=`9.7361979e-10`
- id=`8729` token=`Ġreality` score=`20` probability=`2.7894674e-10`
- id=`5700` token=`Ġmovie` score=`19.625` probability=`1.917171e-10`
- id=`264` token=`Ġa` score=`19.5` probability=`1.6918975e-10`
- id=`220` token=`Ġ` score=`19` probability=`1.0261877e-10`
- id=`9508` token=`Ġmovies` score=`19` probability=`1.0261877e-10`
- id=`16390` token=`ĠDisney` score=`18.625` probability=`7.0528781e-11`
- Gold token `35054`: score=`4.1875`, probability=`3.786516e-17` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42.75` probability=`0.99999879`
- id=`353` token=`Ġ*` score=`29.125` probability=`1.2098657e-06`
- id=`330` token=`Ġ"` score=`21.125` probability=`4.0586472e-10`
- id=`3070` token=`Ġ**` score=`21.125` probability=`4.0586472e-10`
- id=`576` token=`ĠThe` score=`20.5` probability=`2.1724373e-10`
- id=`91204` token=`Ġ*"` score=`19.25` probability=`6.2241371e-11`
- id=`264` token=`Ġa` score=`18.125` probability=`2.0206815e-11`
- id=`419` token=`Ġthis` score=`18` probability=`1.7832451e-11`
- id=`2033` token=`Ġresponse` score=`17.5` probability=`1.0815928e-11`
- id=`10844` token=`cred` score=`17.5` probability=`1.0815928e-11`
- Gold token `35054`: score=`0.921875`, probability=`6.8277184e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`39.25` probability=`0.99994512`
- id=`353` token=`Ġ*` score=`28.75` probability=`2.7534938e-05`
- id=`330` token=`Ġ"` score=`28.25` probability=`1.6700784e-05`
- id=`419` token=`Ġthis` score=`27.125` probability=`5.4219508e-06`
- id=`2033` token=`Ġresponse` score=`26.375` probability=`2.5611482e-06`
- id=`264` token=`Ġa` score=`26` probability=`1.7602497e-06`
- id=`35921` token=`accur` score=`24.375` probability=`3.4661372e-07`
- id=`1973` token=`Ġorder` score=`23.75` probability=`1.8552895e-07`
- id=`458` token=`Ġan` score=`22.25` probability=`4.1397105e-08`
- id=`220` token=`Ġ` score=`22.125` probability=`3.6532817e-08`
- Gold token `35054`: score=`4.03125`, probability=`5.0660256e-16` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`2266` token=`Ġcontext` score=`6.5625` probability=`0.0046417696`
- id=`37597` token=`Ġcontexts` score=`6.4335938` probability=`0.0040803771`
- id=`34528` token=`<context` score=`6.046875` probability=`0.0027717272`
- id=`76743` token=`Ġcontexto` score=`5.96875` probability=`0.0025634286`
- id=`9328` token=`.Context` score=`5.703125` probability=`0.0019654489`
- id=`32399` token=`<_` score=`5.6445312` probability=`0.0018535949`
- id=`5635` token=`Ġctx` score=`5.484375` probability=`0.0015792826`
- id=`1972` token=`Context` score=`5.375` probability=`0.0014156597`
- id=`70694` token=`=context` score=`5.359375` probability=`0.001393712`
- id=`48617` token=`Ġ{_` score=`5.3203125` probability=`0.0013403197`
- Gold token `35054`: score=`-3.265625`, probability=`2.5025521e-07` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`103105` token=`ç¾¡` score=`10.589844` probability=`0.014559567`
- id=`114635` token=`éĶ¥` score=`10.167969` probability=`0.0095483969`
- id=`115346` token=`åĽĽèĤ¢` score=`10.140625` probability=`0.0092908452`
- id=`109318` token=`çļĦåĬ¨ä½ľ` score=`10.125` probability=`0.009146804`
- id=`117065` token=`éĢĢè´§` score=`9.9765625` probability=`0.0078850379`
- id=`45331` token=`ÂŃing` score=`9.75` probability=`0.0062865003`
- id=`114666` token=`æº¢ä»·` score=`9.6737061` probability=`0.005824718`
- id=`112853` token=`çļĦä¼ĺçĤ¹` score=`9.6171875` probability=`0.0055046436`
- id=`111771` token=`å¤´é¡¶` score=`9.4765625` probability=`0.0047825172`
- id=`79945` token=`Ġsoften` score=`9.4277344` probability=`0.0045546054`
- Gold token `35054`: score=`-3.109375`, probability=`1.6355105e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`43.5` probability=`0.99999385`
- id=`353` token=`Ġ*` score=`31.5` probability=`6.1441746e-06`
- id=`3070` token=`Ġ**` score=`24.375` probability=`4.9444201e-09`
- id=`716` token=`Ġ_` score=`20.8125` probability=`1.402624e-10`
- id=`91204` token=`Ġ*"` score=`20.25` probability=`7.9919107e-11`
- id=`2266` token=`Ġcontext` score=`19.9375` probability=`5.8470068e-11`
- id=`330` token=`Ġ"` score=`19.875` probability=`5.4927546e-11`
- id=`576` token=`ĠThe` score=`19.75` probability=`4.8473389e-11`
- id=`2033` token=`Ġresponse` score=`18.625` probability=`1.5737005e-11`
- id=`419` token=`Ġthis` score=`17.75` probability=`6.5601598e-12`
- Gold token `35054`: score=`-2.34375`, probability=`1.2311463e-20` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`45.5` probability=`0.99999999` [selected:micd]
- id=`353` token=`Ġ*` score=`27.125` probability=`1.0467402e-08`
- id=`576` token=`ĠThe` score=`21.75` probability=`4.8473687e-11`
- id=`68572` token=`Ġrehears` score=`18.875` probability=`2.7346983e-12`
- id=`3070` token=`Ġ**` score=`18.75` probability=`2.4133627e-12`
- id=`91204` token=`Ġ*"` score=`18.75` probability=`2.4133627e-12`
- id=`21340` token=`Ġconfusion` score=`18.65625` probability=`2.1973918e-12`
- id=`19510` token=`depend` score=`18.15625` probability=`1.3327855e-12`
- id=`108379` token=`ä¸Ĭæĺł` score=`17.84375` probability=`9.7508669e-13`
- id=`566` token=`Ġhe` score=`17.6875` probability=`8.3403585e-13`
- Gold token `35054`: score=`1.078125`, probability=`5.1029911e-20` (**not in top-k**)

### Decoding step 2

Selected: closed_book=`5700` `Ġmovie`; open_book=`811` `ne`; cad=`811` `ne`; micd=`5700` `Ġmovie`
Gold token: `811` `ne`
#### z0 top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`43.5` probability=`0.99956862` [selected:closed_book]
- id=`220` token=`Ġ` score=`35.75` probability=`0.00043055673`
- id=`4531` token=`Ġfilm` score=`29.375` probability=`7.3350496e-07`
- id=`5883` token=`ĠTV` score=`26.375` probability=`3.6519062e-08`
- id=`100378` token=`çĶµå½±` score=`26` probability=`2.509916e-08`
- id=`22358` token=`Ġcomedy` score=`25.375` probability=`1.3434612e-08`
- id=`9508` token=`Ġmovies` score=`24.75` probability=`7.1910296e-09`
- id=`12425` token=`Ġtelevision` score=`24.25` probability=`4.3615799e-09`
- id=`353` token=`Ġ*` score=`23.25` probability=`1.6045356e-09`
- id=`20032` token=`movie` score=`22.375` probability=`6.6886995e-10`
- Gold token `811`: score=`-3.890625`, probability=`2.6201471e-21` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`51.75` probability=`1`
- id=`220` token=`Ġ` score=`31.25` probability=`1.2501529e-09`
- id=`4531` token=`Ġfilm` score=`30.875` probability=`8.5921666e-10`
- id=`100378` token=`çĶµå½±` score=`30` probability=`3.5817479e-10`
- id=`9508` token=`Ġmovies` score=`29.375` probability=`1.9171715e-10`
- id=`2266` token=`Ġcontext` score=`28.25` probability=`6.2241446e-11`
- id=`20032` token=`movie` score=`26.5` probability=`1.0815942e-11`
- id=`353` token=`Ġ*` score=`26.25` probability=`8.4234637e-12`
- id=`3070` token=`Ġ**` score=`24.625` probability=`1.6586784e-12`
- id=`5883` token=`ĠTV` score=`24.375` probability=`1.29178e-12`
- Gold token `811`: score=`-6.53125`, probability=`4.8839895e-26` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`40.25` probability=`0.60223292`
- id=`2266` token=`Ġcontext` score=`39.75` probability=`0.36527273`
- id=`3897` token=`Ġprovided` score=`37.25` probability=`0.029983412`
- id=`2661` token=`Ġgiven` score=`34.75` probability=`0.0024611883`
- id=`1467` token=`Ġtext` score=`30.625` probability=`3.9781404e-05`
- id=`21085` token=`Ġpassage` score=`28.625` probability=`5.3838276e-06`
- id=`4531` token=`Ġfilm` score=`27.875` probability=`2.5431401e-06`
- id=`11652` token=`Ġsentence` score=`27.375` probability=`1.5424924e-06`
- id=`2805` token=`Ġshort` score=`24.625` probability=`9.8608242e-08`
- id=`353` token=`Ġ*` score=`24.125` probability=`5.9808922e-08`
- Gold token `811`: score=`-2.40625`, probability=`1.7963481e-19` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`2266` token=`Ġcontext` score=`13.9375` probability=`0.67564554`
- id=`37597` token=`Ġcontexts` score=`10.882812` probability=`0.031848207`
- id=`9608` token=`ĠContext` score=`9.78125` probability=`0.010584796`
- id=`2147` token=`context` score=`9.4375` probability=`0.007505744`
- id=`76743` token=`Ġcontexto` score=`9.3203125` probability=`0.0066757469`
- id=`87336` token=`ĠCONTEXT` score=`8.9375` probability=`0.0045524639`
- id=`1972` token=`Context` score=`8.9375` probability=`0.0045524639`
- id=`65151` token=`Ġcontextual` score=`8.8352051` probability=`0.0041097971`
- id=`28413` token=`ĉcontext` score=`8.53125` probability=`0.0030325947`
- id=`70694` token=`=context` score=`8.3125` probability=`0.0024367583`
- Gold token `811`: score=`-2.640625`, probability=`4.2651146e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`11.5` probability=`0.084119286`
- id=`100378` token=`çĶµå½±` score=`10.875` probability=`0.045025809`
- id=`110411` token=`çļĦæ¯įäº²` score=`10.625` probability=`0.035066135`
- id=`116170` token=`ç»°` score=`10.34375` probability=`0.026469308`
- id=`90696` token=`ĠparamName` score=`10.0625` probability=`0.019980082`
- id=`43346` token=`.movie` score=`10` probability=`0.01876955`
- id=`27194` token=`&nbsp` score=`9.90625` probability=`0.017089869`
- id=`98539` token=`romo` score=`9.2421875` probability=`0.0087971109`
- id=`22441` token=`ãĢĢ` score=`9.1940002` probability=`0.0083832537`
- id=`21307` token=`Ġsynd` score=`9.0878906` probability=`0.0075392785`
- Gold token `811`: score=`-4.125`, probability=`1.3773499e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`60` probability=`0.99999998`
- id=`2266` token=`Ġcontext` score=`42.1875` probability=`1.8370862e-08`
- id=`100378` token=`çĶµå½±` score=`34` probability=`5.1090889e-12`
- id=`9508` token=`Ġmovies` score=`34` probability=`5.1090889e-12`
- id=`4531` token=`Ġfilm` score=`32.375` probability=`1.0060393e-12`
- id=`20032` token=`movie` score=`30.625` probability=`1.7482341e-13`
- id=`3070` token=`Ġ**` score=`29.875` probability=`8.2580731e-14`
- id=`43346` token=`.movie` score=`29.875` probability=`8.2580731e-14`
- id=`353` token=`Ġ*` score=`29.25` probability=`4.420228e-14`
- id=`42604` token=`(movie` score=`28.125` probability=`1.4350379e-14`
- Gold token `811`: score=`-9.171875`, probability=`9.0998949e-31` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`5700` token=`Ġmovie` score=`55` probability=`0.99998525` [selected:micd]
- id=`220` token=`Ġ` score=`43.875` probability=`1.4738982e-05`
- id=`100378` token=`çĶµå½±` score=`36.875` probability=`1.3440212e-08`
- id=`4531` token=`Ġfilm` score=`32.375` probability=`1.4930726e-10`
- id=`9508` token=`Ġmovies` score=`32` probability=`1.0261728e-10`
- id=`20032` token=`movie` score=`30.125` probability=`1.573687e-11`
- id=`16390` token=`ĠDisney` score=`28.875` probability=`4.5086887e-12`
- id=`3271` token=`Ġmove` score=`28.8125` probability=`4.2355211e-12`
- id=`5883` token=`ĠTV` score=`28.75` probability=`3.9789038e-12`
- id=`105720` token=`çĶµè§Ĩåī§` score=`28.6875` probability=`3.7378342e-12`
- Gold token `811`: score=`-8.015625`, probability=`4.2919572e-28` (**not in top-k**)

### Decoding step 3

Selected: closed_book=`353` `Ġ*`; open_book=`25631` `ĠWarren`; cad=`25631` `ĠWarren`; micd=`353` `Ġ*`
Gold token: `25631` `ĠWarren`
#### z0 top-10 (score, probability)

- id=`353` token=`Ġ*` score=`42.75` probability=`0.99889691` [selected:closed_book]
- id=`3070` token=`Ġ**` score=`35.75` probability=`0.00091087608`
- id=`91204` token=`Ġ*"` score=`33.5` probability=`9.6005632e-05`
- id=`330` token=`Ġ"` score=`33.5` probability=`9.6005632e-05`
- id=`716` token=`Ġ_` score=`26.5` probability=`8.7545805e-08`
- id=`17160` token=`Ġ***` score=`26.25` probability=`6.8180741e-08`
- id=`97932` token=`Ġ*[` score=`25` probability=`1.9534109e-08`
- id=`15630` token=`Ġ"*` score=`24.875` probability=`1.7238791e-08`
- id=`67961` token=`Ġ"**` score=`24` probability=`7.1861972e-09`
- id=`11232` token=`ĠHard` score=`22.25` probability=`1.2487738e-09`
- Gold token `25631`: score=`3.4375`, probability=`8.4395414e-18` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`353` token=`Ġ*` score=`46.75` probability=`0.99954565`
- id=`3070` token=`Ġ**` score=`39` probability=`0.00043054683`
- id=`91204` token=`Ġ*"` score=`36` probability=`2.1435665e-05`
- id=`330` token=`Ġ"` score=`33.75` probability=`2.2593024e-06`
- id=`716` token=`Ġ_` score=`30.625` probability=`9.9266821e-08`
- id=`17160` token=`Ġ***` score=`27.875` probability=`6.3459155e-09`
- id=`97932` token=`Ġ*[` score=`25.875` probability=`8.5882628e-10`
- id=`15630` token=`Ġ"*` score=`25.625` probability=`6.6885458e-10`
- id=`11232` token=`ĠHard` score=`24` probability=`1.3170528e-10`
- id=`67961` token=`Ġ"**` score=`24` probability=`1.3170528e-10`
- Gold token `25631`: score=`3.296875`, probability=`1.3438482e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`353` token=`Ġ*` score=`32.75` probability=`0.87959005`
- id=`330` token=`Ġ"` score=`30.75` probability=`0.11903957`
- id=`91204` token=`Ġ*"` score=`26` probability=`0.0010298941`
- id=`3070` token=`Ġ**` score=`24.5` probability=`0.00022980043`
- id=`11232` token=`ĠHard` score=`23` probability=`5.1275406e-05`
- id=`15630` token=`Ġ"*` score=`22.625` probability=`3.5241037e-05`
- id=`716` token=`Ġ_` score=`21.75` probability=`1.469065e-05`
- id=`2588` token=`Ġhard` score=`20.25` probability=`3.277927e-06`
- id=`67961` token=`Ġ"**` score=`19.125` probability=`1.0641871e-06`
- id=`1591` token=`Ġ""` score=`18.5` probability=`5.6961831e-07`
- Gold token `25631`: score=`6.625`, probability=`3.9658562e-12` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`716` token=`Ġ_` score=`4.125` probability=`0.00078418723`
- id=`353` token=`Ġ*` score=`4` probability=`0.0006920428`
- id=`19332` token=`Ġ*_` score=`3.375` probability=`0.00037042382`
- id=`3070` token=`Ġ**` score=`3.25` probability=`0.00032689787`
- id=`77712` token=`_hard` score=`3.25` probability=`0.00032689787`
- id=`32186` token=`Ġ_$` score=`3.0625` probability=`0.00027100785`
- id=`32399` token=`<_` score=`3.03125` probability=`0.00026266982`
- id=`77745` token=`Ġ*&` score=`2.875` probability=`0.0002246734`
- id=`98372` token=`Ġ*}ĊĊ` score=`2.8125` probability=`0.00021106113`
- id=`2588` token=`Ġhard` score=`2.75` probability=`0.00019827358`
- Gold token `25631`: score=`-0.140625`, probability=`1.101241e-05` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`14.5` probability=`0.5979053`
- id=`353` token=`Ġ*` score=`14` probability=`0.3626479`
- id=`17160` token=`Ġ***` score=`11.125` probability=`0.020459194`
- id=`91204` token=`Ġ*"` score=`10` probability=`0.0066421279`
- id=`716` token=`Ġ_` score=`8.875` probability=`0.0021563832`
- id=`53564` token=`ĠâĢİ` score=`8.21875` probability=`0.0011187169`
- id=`19332` token=`Ġ*_` score=`8` probability=`0.00089891426`
- id=`97932` token=`Ġ*[` score=`7.875` probability=`0.00079328905`
- id=`11777` token=`Ġ*,` score=`7.5625` probability=`0.00058038267`
- id=`37062` token=`Ġ*__` score=`7.4375` probability=`0.00051218591`
- Gold token `25631`: score=`-3.328125`, probability=`1.0813744e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`50.75` probability=`0.99979162`
- id=`3070` token=`Ġ**` score=`42.25` probability=`0.00020342597`
- id=`91204` token=`Ġ*"` score=`38.5` probability=`4.7841203e-06`
- id=`716` token=`Ġ_` score=`34.75` probability=`1.1251173e-07`
- id=`330` token=`Ġ"` score=`34` probability=`5.3146776e-08`
- id=`17160` token=`Ġ***` score=`29.5` probability=`5.9040735e-10`
- id=`97932` token=`Ġ*[` score=`26.75` probability=`3.7743479e-11`
- id=`15630` token=`Ġ"*` score=`26.375` probability=`2.5940688e-11`
- id=`11777` token=`Ġ*,` score=`25.875` probability=`1.5733823e-11`
- id=`11232` token=`ĠHard` score=`25.75` probability=`1.388505e-11`
- Gold token `25631`: score=`3.15625`, probability=`2.1389789e-21` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`353` token=`Ġ*` score=`56.75` probability=`0.99849706` [selected:micd]
- id=`3070` token=`Ġ**` score=`50.25` probability=`0.0015011796`
- id=`91204` token=`Ġ*"` score=`43.5` probability=`1.7577006e-06`
- id=`17160` token=`Ġ***` score=`37.375` probability=`3.8449545e-09`
- id=`330` token=`Ġ"` score=`36.5` probability=`1.6028155e-09`
- id=`716` token=`Ġ_` score=`35.375` probability=`5.20358e-10`
- id=`97932` token=`Ġ*[` score=`32.875` probability=`4.2713586e-11`
- id=`67961` token=`Ġ"**` score=`28.875` probability=`7.8232662e-13`
- id=`11777` token=`Ġ*,` score=`28.4375` probability=`5.0510803e-13`
- id=`74022` token=`Ġ"***` score=`28.375` probability=`4.7450508e-13`
- Gold token `25631`: score=`0.109375`, probability=`2.5155671e-25` (**not in top-k**)

### Decoding step 4

Selected: closed_book=`26907` `Hard`; open_book=`6342` `Ġplayed`; cad=`6342` `Ġplayed`; micd=`26907` `Hard`
Gold token: null
#### z0 top-10 (score, probability)

- id=`26907` token=`Hard` score=`49` probability=`0.99999999` [selected:closed_book]
- id=`11232` token=`ĠHard` score=`30.625` probability=`1.0467402e-08`
- id=`77712` token=`_hard` score=`27.25` probability=`3.5817479e-10`
- id=`785` token=`The` score=`27.25` probability=`3.5817479e-10`
- id=`39` token=`H` score=`27.125` probability=`3.1608814e-10`
- id=`18703` token=`hard` score=`26.5` probability=`1.6918979e-10`
- id=`26490` token=`Har` score=`25.125` probability=`4.2777878e-11`
- id=`99927` token=`ç¡¬` score=`25` probability=`3.7751345e-11`
- id=`38` token=`G` score=`23` probability=`5.109089e-12`
- id=`36730` token=`Easy` score=`22.125` probability=`2.1297851e-12`

#### zp top-10 (score, probability)

- id=`26907` token=`Hard` score=`50.5` probability=`0.99999999`
- id=`11232` token=`ĠHard` score=`31.625` probability=`6.3488001e-09`
- id=`77712` token=`_hard` score=`29.625` probability=`8.5921666e-10`
- id=`18703` token=`hard` score=`28.25` probability=`2.1724399e-10`
- id=`785` token=`The` score=`28` probability=`1.6918979e-10`
- id=`39` token=`H` score=`27` probability=`6.2241446e-11`
- id=`99927` token=`ç¡¬` score=`26` probability=`2.2897348e-11`
- id=`26490` token=`Har` score=`24.875` probability=`7.4336806e-12`
- id=`38` token=`G` score=`22.625` probability=`7.8350417e-13`
- id=`11976` token=`High` score=`21.375` probability=`2.244777e-13`

#### zm top-10 (score, probability)

- id=`26907` token=`Hard` score=`43.75` probability=`0.99999982`
- id=`11232` token=`ĠHard` score=`28` probability=`1.44498e-07`
- id=`785` token=`The` score=`25.625` probability=`1.3440408e-08`
- id=`18703` token=`hard` score=`25.125` probability=`8.1520192e-09`
- id=`39` token=`H` score=`25` probability=`7.1941317e-09`
- id=`77712` token=`_hard` score=`24.875` probability=`6.348799e-09`
- id=`26490` token=`Har` score=`22.625` probability=`6.6915849e-10`
- id=`99927` token=`ç¡¬` score=`21.75` probability=`2.7894676e-10`
- id=`38` token=`G` score=`21.125` probability=`1.4930944e-10`
- id=`33` token=`B` score=`20.25` probability=`6.2241435e-11`

#### zp_minus_z0 top-10 (score, probability)

- id=`45421` token=`Li` score=`3.03125` probability=`0.00013297508`
- id=`14030` token=`atos` score=`2.8632812` probability=`0.00011241451`
- id=`49477` token=`odus` score=`2.7451172` probability=`9.9885939e-05`
- id=`85036` token=`lien` score=`2.703125` probability=`9.5778357e-05`
- id=`33265` token=`Ġcps` score=`2.625` probability=`8.8580499e-05`
- id=`108094` token=`è¡Ĺå¤´` score=`2.625` probability=`8.8580499e-05`
- id=`100956` token=`ä»ĩ` score=`2.625` probability=`8.8580499e-05`
- id=`19963` token=`heat` score=`2.6210938` probability=`8.8235157e-05`
- id=`19696` token=`oses` score=`2.59375` probability=`8.5855164e-05`
- id=`12817` token=`owed` score=`2.5820312` probability=`8.4854921e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`26907` token=`Hard` score=`6.75` probability=`0.014255724`
- id=`77712` token=`_hard` score=`4.75` probability=`0.0019293024`
- id=`97293` token=`Detroit` score=`4.625` probability=`0.0017026034`
- id=`99927` token=`ç¡¬` score=`4.25` probability=`0.0011701811`
- id=`74488` token=`Girls` score=`3.875` probability=`0.0008042529`
- id=`38015` token=`Hope` score=`3.875` probability=`0.0008042529`
- id=`45421` token=`Li` score=`3.84375` probability=`0.00077950864`
- id=`34830` token=`Dest` score=`3.8125` probability=`0.00075552568`
- id=`61306` token=`Heat` score=`3.6875` probability=`0.00066674907`
- id=`1912` token=`De` score=`3.6875` probability=`0.00066674907`

#### CAD top-10 (score, probability)

- id=`26907` token=`Hard` score=`52` probability=`0.99999999`
- id=`11232` token=`ĠHard` score=`32.625` probability=`3.8507419e-09`
- id=`77712` token=`_hard` score=`32` probability=`2.0611536e-09`
- id=`18703` token=`hard` score=`30` probability=`2.7894681e-10`
- id=`785` token=`The` score=`28.75` probability=`7.9919598e-11`
- id=`99927` token=`ç¡¬` score=`27` probability=`1.3887944e-11`
- id=`39` token=`H` score=`26.875` probability=`1.2256067e-11`
- id=`26490` token=`Har` score=`24.625` probability=`1.29178e-12`
- id=`70745` token=`-hard` score=`22.375` probability=`1.3615261e-13`
- id=`38015` token=`Hope` score=`22.25` probability=`1.2015426e-13`

#### MICD top-10 (score, probability)

- id=`26907` token=`Hard` score=`55.75` probability=`1` [selected:micd]
- id=`11232` token=`ĠHard` score=`34.25` probability=`4.5990554e-10`
- id=`77712` token=`_hard` score=`32` probability=`4.8473687e-11`
- id=`18703` token=`hard` score=`29.625` probability=`4.5087552e-12`
- id=`785` token=`The` score=`29.625` probability=`4.5087552e-12`
- id=`99927` token=`ç¡¬` score=`29.25` probability=`3.0988191e-12`
- id=`39` token=`H` score=`29.125` probability=`2.7346983e-12`
- id=`26490` token=`Har` score=`27.375` probability=`4.7521931e-13`
- id=`36730` token=`Easy` score=`24.625` probability=`3.0379754e-14`
- id=`38` token=`G` score=`24.5` probability=`2.6810039e-14`

### Decoding step 5

Selected: closed_book=`3959` `ball`; open_book=`279` `Ġthe`; cad=`279` `Ġthe`; micd=`3959` `ball`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.99988484` [selected:closed_book]
- id=`35907` token=`Ball` score=`26.5` probability=`7.484321e-05`
- id=`12836` token=`ĠBall` score=`25.875` probability=`4.0060683e-05`
- id=`77959` token=`çĲĥ` score=`20.25` probability=`1.4448138e-07`
- id=`2153` token=`core` score=`18.375` probability=`2.2156938e-08`
- id=`65` token=`b` score=`18.25` probability=`1.9553429e-08`
- id=`67202` token=`-ball` score=`18` probability=`1.5228226e-08`
- id=`55808` token=`_ball` score=`17.625` probability=`1.0466196e-08`
- id=`45518` token=`balls` score=`17.625` probability=`1.0466196e-08`
- id=`19420` token=`ĠBal` score=`17` probability=`5.6021512e-09`

#### zp top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.9998161`
- id=`12836` token=`ĠBall` score=`26.875` probability=`0.00010888874`
- id=`35907` token=`Ball` score=`26.5` probability=`7.4838065e-05`
- id=`67202` token=`-ball` score=`19.125` probability=`4.6903013e-08`
- id=`77959` token=`çĲĥ` score=`18.625` probability=`2.8448116e-08`
- id=`55808` token=`_ball` score=`18.5` probability=`2.5105374e-08`
- id=`65` token=`b` score=`18.375` probability=`2.2155415e-08`
- id=`19420` token=`ĠBal` score=`17.75` probability=`1.1858939e-08`
- id=`2153` token=`core` score=`17.125` probability=`6.3476326e-09`
- id=`45518` token=`balls` score=`17.125` probability=`6.3476326e-09`

#### zm top-10 (score, probability)

- id=`3959` token=`ball` score=`35` probability=`0.99970111`
- id=`35907` token=`Ball` score=`26.25` probability=`0.00015841396`
- id=`12836` token=`ĠBall` score=`26.125` probability=`0.00013979983`
- id=`77959` token=`çĲĥ` score=`19.625` probability=`2.1018055e-07`
- id=`67202` token=`-ball` score=`19` probability=`1.1250154e-07`
- id=`2153` token=`core` score=`19` probability=`1.1250154e-07`
- id=`55808` token=`_ball` score=`17.875` probability=`3.6523902e-08`
- id=`65` token=`b` score=`17.875` probability=`3.6523902e-08`
- id=`19420` token=`ĠBal` score=`17.875` probability=`3.6523902e-08`
- id=`45518` token=`balls` score=`17.5` probability=`2.5102486e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`102954` token=`åĿ¤` score=`4.5234375` probability=`0.00034011033`
- id=`87550` token=`krit` score=`4` probability=`0.0002015087`
- id=`96215` token=`ĠDuis` score=`3.96875` probability=`0.00019530893`
- id=`118756` token=`æİĴåĲįç¬¬ä¸Ģ` score=`3.90625` probability=`0.00018347576`
- id=`27773` token=`æŀľ` score=`3.90625` probability=`0.00018347576`
- id=`119931` token=`åĴİ` score=`3.8125` probability=`0.00016705658`
- id=`68395` token=`ĠVoor` score=`3.8007812` probability=`0.00016511031`
- id=`9167` token=`ĠMass` score=`3.71875` probability=`0.00015210675`
- id=`40125` token=`.FC` score=`3.7109375` probability=`0.00015092304`
- id=`33120` token=`-brand` score=`3.59375` probability=`0.00013423373`

#### zp_minus_zm top-10 (score, probability)

- id=`64998` token=`ĠMonter` score=`5.375` probability=`0.00094316246`
- id=`3090` token=`IV` score=`4.7773438` probability=`0.00051883312`
- id=`100750` token=`èĴĻ` score=`4.578125` probability=`0.00042511663`
- id=`16824` token=`ĠIV` score=`4.359375` probability=`0.00034159081`
- id=`53438` token=`.MM` score=`4.265625` probability=`0.00031102197`
- id=`38254` token=`ĠMF` score=`4.2265625` probability=`0.0002991069`
- id=`99305` token=`åĽ¢` score=`4.203125` probability=`0.0002921781`
- id=`91340` token=`IVA` score=`4.15625` probability=`0.00027879829`
- id=`102954` token=`åĿ¤` score=`4.0859375` probability=`0.00025986858`
- id=`50457` token=`KK` score=`4.078125` probability=`0.00025784627`

#### CAD top-10 (score, probability)

- id=`3959` token=`ball` score=`36` probability=`0.99962894`
- id=`12836` token=`ĠBall` score=`27.875` probability=`0.00029593488`
- id=`35907` token=`Ball` score=`26.5` probability=`7.4824055e-05`
- id=`67202` token=`-ball` score=`20.25` probability=`1.4444441e-07`
- id=`55808` token=`_ball` score=`19.375` probability=`6.0213387e-08`
- id=`19420` token=`ĠBal` score=`18.5` probability=`2.5100674e-08`
- id=`65` token=`b` score=`18.5` probability=`2.5100674e-08`
- id=`1419` token=`back` score=`17.125` probability=`6.3464443e-09`
- id=`77959` token=`çĲĥ` score=`17` probability=`5.6007175e-09`
- id=`42063` token=`ĠSell` score=`16.875` probability=`4.9426158e-09`

#### MICD top-10 (score, probability)

- id=`3959` token=`ball` score=`37` probability=`0.99993338` [selected:micd]
- id=`35907` token=`Ball` score=`26.75` probability=`3.5355145e-05`
- id=`12836` token=`ĠBall` score=`26.625` probability=`3.1200806e-05`
- id=`77959` token=`çĲĥ` score=`19.25` probability=`1.9554378e-08`
- id=`65` token=`b` score=`18.75` probability=`1.186033e-08`
- id=`55808` token=`_ball` score=`18.25` probability=`7.1936538e-09`
- id=`67202` token=`-ball` score=`18.125` probability=`6.3483772e-09`
- id=`1419` token=`back` score=`17.375` probability=`2.998761e-09`
- id=`45518` token=`balls` score=`17.25` probability=`2.6463973e-09`
- id=`19420` token=`ĠBal` score=`16.875` probability=`1.8188405e-09`

### Decoding step 6

Selected: closed_book=`9` `*`; open_book=`3668` `Ġcharacter`; cad=`3476` `Ġrole`; micd=`12314` `*,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`9` token=`*` score=`44.5` probability=`0.98201315` [selected:closed_book]
- id=`12314` token=`*,` score=`40.5` probability=`0.017986198`
- id=`25` token=`:` score=`30.25` probability=`6.3594702e-07`
- id=`80103` token=`*:` score=`25.625` probability=`6.2346052e-09`
- id=`6599` token=`*(` score=`25.375` probability=`4.8555154e-09`
- id=`28007` token=`,*` score=`25.125` probability=`3.7814792e-09`
- id=`353` token=`Ġ*` score=`22.75` probability=`3.5173236e-10`
- id=`19922` token=`*.` score=`22.75` probability=`3.5173236e-10`
- id=`334` token=`**` score=`21` probability=`6.1121919e-11`
- id=`320` token=`Ġ(` score=`20.75` probability=`4.7601798e-11`

#### zp top-10 (score, probability)

- id=`12314` token=`*,` score=`44.5` probability=`0.99979654`
- id=`9` token=`*` score=`36` probability=`0.00020342697`
- id=`28007` token=`,*` score=`27.125` probability=`2.8447559e-08`
- id=`97219` token=`**,` score=`25.5` probability=`5.6016565e-09`
- id=`25` token=`:` score=`23.25` probability=`5.9041025e-10`
- id=`80103` token=`*:` score=`22.75` probability=`3.5810192e-10`
- id=`11777` token=`Ġ*,` score=`22.5` probability=`2.7889005e-10`
- id=`19922` token=`*.` score=`22` probability=`1.6915537e-10`
- id=`6599` token=`*(` score=`21.5` probability=`1.0259792e-10`
- id=`52816` token=`.*,` score=`20.125` probability=`2.5940816e-11`

#### zm top-10 (score, probability)

- id=`12314` token=`*,` score=`36.75` probability=`0.93990672`
- id=`9` token=`*` score=`34` probability=`0.060086227`
- id=`28007` token=`,*` score=`24.375` probability=`3.9690863e-06`
- id=`25` token=`:` score=`23.875` probability=`2.4073725e-06`
- id=`80103` token=`*:` score=`21.875` probability=`3.2580244e-07`
- id=`19922` token=`*.` score=`21.125` probability=`1.5389818e-07`
- id=`97219` token=`**,` score=`20.5` probability=`8.2375758e-08`
- id=`6599` token=`*(` score=`19.75` probability=`3.8911553e-08`
- id=`11` token=`,` score=`18.5` probability=`1.1148347e-08`
- id=`11777` token=`Ġ*,` score=`18.375` probability=`9.8383813e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`93954` token=`--,` score=`7.9394531` probability=`0.002306691`
- id=`54497` token=`~,` score=`7.875` probability=`0.0021627074`
- id=`22432` token=`++,` score=`7.25` probability=`0.0011576139`
- id=`69979` token=`,**` score=`7.203125` probability=`0.0011046029`
- id=`26000` token=`,sizeof` score=`7.171875` probability=`0.0010706178`
- id=`82978` token=`Ġ",",` score=`7.046875` probability=`0.00094481691`
- id=`85971` token=`,',` score=`7.046875` probability=`0.00094481691`
- id=`58867` token=`evil` score=`7.046875` probability=`0.00094481691`
- id=`99695` token=`æģ¶` score=`7` probability=`0.00090155059`
- id=`91114` token=`,buf` score=`6.9882812` probability=`0.00089104721`

#### zp_minus_zm top-10 (score, probability)

- id=`12314` token=`*,` score=`7.75` probability=`0.03761913`
- id=`78238` token=`âĢİ` score=`5.25` probability=`0.0030879663`
- id=`97219` token=`**,` score=`5` probability=`0.0024049105`
- id=`5760` token=`ÂŃ` score=`4.859375` probability=`0.0020894225`
- id=`27194` token=`&nbsp` score=`4.5625` probability=`0.0015527269`
- id=`11777` token=`Ġ*,` score=`4.125` probability=`0.0010025159`
- id=`49855` token=`ĠÂŃ` score=`3.703125` probability=`0.00065746595`
- id=`53564` token=`ĠâĢİ` score=`3.671875` probability=`0.00063723785`
- id=`378` token=`âĢ` score=`3.625` probability=`0.00060805661`
- id=`15692` token=`âĢĭ` score=`3.5` probability=`0.00053660807`

#### CAD top-10 (score, probability)

- id=`12314` token=`*,` score=`48.5` probability=`0.99999993`
- id=`97219` token=`**,` score=`31.875` probability=`6.0235734e-08`
- id=`28007` token=`,*` score=`29.125` probability=`3.8507417e-09`
- id=`9` token=`*` score=`27.5` probability=`7.5825599e-10`
- id=`11777` token=`Ġ*,` score=`26.875` probability=`4.0586519e-10`
- id=`6878` token=`_,` score=`24.3125` probability=`3.1296963e-11`
- id=`52816` token=`.*,` score=`24.3125` probability=`3.1296963e-11`
- id=`60778` token=`#,` score=`22.75` probability=`6.5601997e-12`
- id=`1335` token=`,"` score=`22.375` probability=`4.5087549e-12`
- id=`54876` token=`$,` score=`22.125` probability=`3.5114219e-12`

#### MICD top-10 (score, probability)

- id=`12314` token=`*,` score=`48.25` probability=`0.85195279` [selected:micd]
- id=`9` token=`*` score=`46.5` probability=`0.1480472`
- id=`25` token=`:` score=`29.625` probability=`6.9451368e-09`
- id=`28007` token=`,*` score=`27.875` probability=`1.2068838e-09`
- id=`6599` token=`*(` score=`27.125` probability=`5.7009155e-10`
- id=`80103` token=`*:` score=`26.5` probability=`3.0514802e-10`
- id=`97219` token=`**,` score=`24.125` probability=`2.8383187e-11`
- id=`19922` token=`*.` score=`23.625` probability=`1.7215273e-11`
- id=`4806` token=`)*` score=`22.875` probability=`8.1319192e-12`
- id=`11777` token=`Ġ*,` score=`22.25` probability=`4.3527027e-12`

### Decoding step 7

Selected: closed_book=`320` `Ġ(`; open_book=`479` `ĠG`; cad=`315` `Ġof`; micd=`279` `Ġthe`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`37` probability=`0.99938205`
- id=`892` token=`Ġwhich` score=`28.875` probability=`0.00029586179`
- id=`479` token=`ĠG` score=`28.75` probability=`0.00026109711`
- id=`330` token=`Ġ"` score=`27.125` probability=`5.141307e-05`
- id=`3070` token=`Ġ**` score=`24.625` probability=`4.2202418e-06`
- id=`5880` token=`Ġreleased` score=`24.5` probability=`3.7243503e-06`
- id=`1083` token=`Ġalso` score=`22.875` probability=`7.3336805e-07`
- id=`1052` token=`Ġthere` score=`22.5` probability=`5.04036e-07`
- id=`264` token=`Ġa` score=`21` probability=`1.1246563e-07`
- id=`6342` token=`Ġplayed` score=`20.125` probability=`4.6882651e-08`

#### zp top-10 (score, probability)

- id=`279` token=`Ġthe` score=`42.75` probability=`0.99978343`
- id=`479` token=`ĠG` score=`34.25` probability=`0.0002034243` [selected:open_book]
- id=`3070` token=`Ġ**` score=`31.5` probability=`1.3004481e-05`
- id=`619` token=`ĠJ` score=`26.25` probability=`6.8241252e-08`
- id=`330` token=`Ġ"` score=`26.25` probability=`6.8241252e-08`
- id=`1581` token=`ĠDe` score=`23` probability=`2.6460005e-09`
- id=`892` token=`Ġwhich` score=`19.75` probability=`1.0259657e-10`
- id=`353` token=`Ġ*` score=`19.125` probability=`5.4915988e-11`
- id=`38` token=`G` score=`18.875` probability=`4.2768614e-11`
- id=`3668` token=`Ġcharacter` score=`18.625` probability=`3.330823e-11`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`33` probability=`0.99898431`
- id=`479` token=`ĠG` score=`25.875` probability=`0.00080391565`
- id=`330` token=`Ġ"` score=`23.875` probability=`0.00010879815`
- id=`892` token=`Ġwhich` score=`23.25` probability=`5.8235454e-05`
- id=`1052` token=`Ġthere` score=`22.625` probability=`3.1171192e-05`
- id=`3070` token=`Ġ**` score=`20` probability=`2.2580336e-06`
- id=`6342` token=`Ġplayed` score=`19.625` probability=`1.5519223e-06`
- id=`264` token=`Ġa` score=`19.5` probability=`1.3695666e-06`
- id=`1083` token=`Ġalso` score=`19.5` probability=`1.3695666e-06`
- id=`432` token=`Ġit` score=`19.375` probability=`1.2086383e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`8934` token=`.De` score=`11.875` probability=`0.1704749`
- id=`1912` token=`De` score=`11.734375` probability=`0.14811116`
- id=`1581` token=`ĠDe` score=`11.6875` probability=`0.14132865`
- id=`619` token=`ĠJ` score=`11.1875` probability=`0.085720161`
- id=`24597` token=`_De` score=`10.609375` probability=`0.048084653`
- id=`2259` token=`_de` score=`10.547363` probability=`0.045193413`
- id=`85374` token=`<J` score=`9.40625` probability=`0.014437631`
- id=`41` token=`J` score=`9.1875` probability=`0.011600962`
- id=`2881` token=`_DE` score=`9` probability=`0.0096175356`
- id=`22549` token=`/de` score=`8.734375` probability=`0.0073740203`

#### zp_minus_zm top-10 (score, probability)

- id=`1581` token=`ĠDe` score=`11.875` probability=`0.27983549`
- id=`3070` token=`Ġ**` score=`11.5` probability=`0.19232793`
- id=`1912` token=`De` score=`11.359375` probability=`0.1670974`
- id=`619` token=`ĠJ` score=`10.5625` probability=`0.075316699`
- id=`8934` token=`.De` score=`10.21875` probability=`0.053407537`
- id=`2259` token=`_de` score=`10.070312` probability=`0.046040175`
- id=`279` token=`Ġthe` score=`9.75` probability=`0.033421583`
- id=`2303` token=`ĠĠĊ` score=`8.6875` probability=`0.01155019`
- id=`479` token=`ĠG` score=`8.375` probability=`0.0084502994`
- id=`24597` token=`_De` score=`8.1796875` probability=`0.0069510267`

#### CAD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`48.5` probability=`0.99978483`
- id=`479` token=`ĠG` score=`39.75` probability=`0.00015842723`
- id=`3070` token=`Ġ**` score=`38.375` probability=`4.0056676e-05`
- id=`619` token=`ĠJ` score=`37.4375` probability=`1.568642e-05`
- id=`1581` token=`ĠDe` score=`34.6875` probability=`1.0027993e-06`
- id=`330` token=`Ġ"` score=`25.375` probability=`9.0541284e-11`
- id=`1912` token=`De` score=`25.109375` probability=`6.942041e-11`
- id=`2303` token=`ĠĠĊ` score=`23.9375` probability=`2.150544e-11`
- id=`38` token=`G` score=`23.4375` probability=`1.3043709e-11`
- id=`2646` token=`_G` score=`21.5` probability=`1.8791244e-12`

#### MICD top-10 (score, probability)

- id=`279` token=`Ġthe` score=`46.75` probability=`0.99990962` [selected:micd]
- id=`479` token=`ĠG` score=`37.125` probability=`6.6050538e-05`
- id=`3070` token=`Ġ**` score=`36.125` probability=`2.4298635e-05`
- id=`330` token=`Ġ"` score=`29.5` probability=`3.2238953e-08`
- id=`619` token=`ĠJ` score=`25.625` probability=`6.6909813e-10`
- id=`892` token=`Ġwhich` score=`25.375` probability=`5.2109415e-10`
- id=`1581` token=`ĠDe` score=`23.1875` probability=`5.8465143e-11`
- id=`353` token=`Ġ*` score=`21.625` probability=`1.225496e-11`
- id=`38` token=`G` score=`21` probability=`6.5596072e-12`
- id=`334` token=`**` score=`20.8125` probability=`5.4381054e-12`

### Decoding step 8

Selected: closed_book=`16` `1`; open_book=`7671` `-B`; cad=`619` `ĠJ`; micd=`3668` `Ġcharacter`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`45.75` probability=`0.99992495`
- id=`3476` token=`Ġrole` score=`36.25` probability=`7.4846212e-05`
- id=`12089` token=`Ġactor` score=`30.125` probability=`1.6372542e-07`
- id=`29399` token=`Ġnickname` score=`28.5` probability=`3.2239448e-08`
- id=`100780` token=`è§Ĵèī²` score=`26.75` probability=`5.6023759e-09`
- id=`19190` token=`character` score=`26` probability=`2.646375e-09`
- id=`330` token=`Ġ"` score=`24.5` probability=`5.9048608e-10`
- id=`43582` token=`Ġfictional` score=`24.125` probability=`4.0583475e-10`
- id=`5766` token=`Ġcharacters` score=`23.75` probability=`2.7892587e-10`
- id=`2781` token=`Ġplayer` score=`23.625` probability=`2.4615122e-10`

#### zp top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`49.5` probability=`0.99997214`
- id=`3476` token=`Ġrole` score=`39` probability=`2.7535682e-05`
- id=`100780` token=`è§Ĵèī²` score=`34.5` probability=`3.058938e-07`
- id=`12089` token=`Ġactor` score=`31.25` probability=`1.186079e-08`
- id=`19190` token=`character` score=`31.125` probability=`1.046711e-08`
- id=`15633` token=`ĠCharacter` score=`27.125` probability=`1.9171181e-10`
- id=`5766` token=`Ġcharacters` score=`26.375` probability=`9.0558246e-11`
- id=`107201` token=`çļĦè§Ĵèī²` score=`24.625` probability=`1.5736664e-11`
- id=`29399` token=`Ġnickname` score=`24.5` probability=`1.3887557e-11`
- id=`12404` token=`Character` score=`23.625` probability=`5.789195e-12`

#### zm top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`44.25` probability=`0.99801325`
- id=`3476` token=`Ġrole` score=`38` probability=`0.0019266188`
- id=`12089` token=`Ġactor` score=`34.5` probability=`5.8178847e-05`
- id=`2781` token=`Ġplayer` score=`31` probability=`1.7568489e-06`
- id=`29399` token=`Ġnickname` score=`27.375` probability=`4.6818438e-08`
- id=`330` token=`Ġ"` score=`27.375` probability=`4.6818438e-08`
- id=`23654` token=`Ġactress` score=`27` probability=`3.2177811e-08`
- id=`1697` token=`Ġperson` score=`26.625` probability=`2.2115464e-08`
- id=`33780` token=`Ġathlete` score=`26.25` probability=`1.5199722e-08`
- id=`100780` token=`è§Ĵèī²` score=`25.625` probability=`8.1358247e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`100780` token=`è§Ĵèī²` score=`7.75` probability=`0.022635817`
- id=`104013` token=`äººçī©` score=`6.3125` probability=`0.0053764777`
- id=`48391` token=`åŃĹç¬¦` score=`6.0625` probability=`0.0041872051`
- id=`47179` token=`.character` score=`5.875` probability=`0.0034713149`
- id=`94119` token=`.setCharacter` score=`5.625` probability=`0.0027034628`
- id=`12404` token=`Character` score=`5.5` probability=`0.0023857975`
- id=`54821` token=`-role` score=`5.34375` probability=`0.0020406808`
- id=`101839` token=`èĶ½` score=`5.2890625` probability=`0.0019320777`
- id=`40988` token=`_character` score=`5.1875` probability=`0.0017454868`
- id=`19190` token=`character` score=`5.125` probability=`0.0016397331`

#### zp_minus_zm top-10 (score, probability)

- id=`100780` token=`è§Ĵèī²` score=`8.875` probability=`0.083006886`
- id=`12404` token=`Character` score=`7.5` probability=`0.020987427`
- id=`108886` token=`çĺ¾` score=`6.8359375` probability=`0.010803402`
- id=`84529` token=`_Character` score=`6.625` probability=`0.0087488614`
- id=`15633` token=`ĠCharacter` score=`6.625` probability=`0.0087488614`
- id=`19190` token=`character` score=`6.625` probability=`0.0087488614`
- id=`68877` token=`_CHARACTER` score=`6.4375` probability=`0.0072530608`
- id=`65917` token=`_LT` score=`6.0703125` probability=`0.0050240484`
- id=`107201` token=`çļĦè§Ĵèī²` score=`5.875` probability=`0.0041326695`
- id=`47179` token=`.character` score=`5.625` probability=`0.0032185262`

#### CAD top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`53.25` probability=`0.99997313`
- id=`100780` token=`è§Ĵèī²` score=`42.25` probability=`1.6701252e-05`
- id=`3476` token=`Ġrole` score=`41.75` probability=`1.0129821e-05`
- id=`19190` token=`character` score=`36.25` probability=`4.1398265e-08`
- id=`12089` token=`Ġactor` score=`32.375` probability=`8.5919357e-10`
- id=`15633` token=`ĠCharacter` score=`31.875` probability=`5.2112724e-10`
- id=`107201` token=`çļĦè§Ĵèī²` score=`29.5` probability=`4.8472384e-11`
- id=`12404` token=`Character` score=`29.125` probability=`3.331455e-11`
- id=`5766` token=`Ġcharacters` score=`29` probability=`2.9399987e-11`
- id=`47179` token=`.character` score=`27.75` probability=`8.4232374e-12`

#### MICD top-10 (score, probability)

- id=`3668` token=`Ġcharacter` score=`51` probability=`0.99999871` [selected:micd]
- id=`3476` token=`Ġrole` score=`37.25` probability=`1.0677026e-06`
- id=`100780` token=`è§Ĵèī²` score=`35.625` probability=`2.1024311e-07`
- id=`19190` token=`character` score=`32.625` probability=`1.0467388e-08`
- id=`15633` token=`ĠCharacter` score=`29` probability=`2.7894645e-10`
- id=`12089` token=`Ġactor` score=`26.875` probability=`3.3315402e-11`
- id=`12404` token=`Character` score=`25.625` probability=`9.5450226e-12`
- id=`29399` token=`Ġnickname` score=`25.625` probability=`9.5450226e-12`
- id=`107201` token=`çļĦè§Ĵèī²` score=`25.625` probability=`9.5450226e-12`
- id=`5766` token=`Ġcharacters` score=`25.5` probability=`8.4234529e-12`

### Decoding step 9

Selected: closed_book=`24` `9`; open_book=`6115` `aby`; cad=`40221` `arius`; micd=`479` `ĠG`
Gold token: null
#### z0 top-10 (score, probability)

- id=`330` token=`Ġ"` score=`35` probability=`0.81608025`
- id=`479` token=`ĠG` score=`33.5` probability=`0.18209212`
- id=`3070` token=`Ġ**` score=`28.875` probability=`0.0017851683`
- id=`6941` token=`Ġnamed` score=`24.375` probability=`1.9831429e-05`
- id=`13862` token=`Ġreferred` score=`23.375` probability=`7.2955748e-06`
- id=`3881` token=`Ġknown` score=`23.25` probability=`6.4383222e-06`
- id=`315` token=`Ġof` score=`22.5` probability=`3.0412481e-06`
- id=`89134` token=`Ġnicknamed` score=`21.375` probability=`9.8734869e-07`
- id=`16046` token=`ĠGreg` score=`21.375` probability=`9.8734869e-07`
- id=`1036` token=`ĠâĢľ` score=`21` probability=`6.7859417e-07`

#### zp top-10 (score, probability)

- id=`479` token=`ĠG` score=`43.25` probability=`0.85084742`
- id=`330` token=`Ġ"` score=`41.5` probability=`0.14785511`
- id=`3070` token=`Ġ**` score=`36.75` probability=`0.0012791974`
- id=`619` token=`ĠJ` score=`32.5` probability=`1.824677e-05`
- id=`9902` token=`Ġ``` score=`24.375` probability=`5.4018602e-09`
- id=`1036` token=`ĠâĢľ` score=`24.375` probability=`5.4018602e-09`
- id=`3881` token=`Ġknown` score=`24.25` probability=`4.7671249e-09`
- id=`6941` token=`Ġnamed` score=`24` probability=`3.7126406e-09`
- id=`67961` token=`Ġ"**` score=`23.625` probability=`2.5516581e-09`
- id=`89134` token=`Ġnicknamed` score=`23.375` probability=`1.9872333e-09`

#### zm top-10 (score, probability)

- id=`330` token=`Ġ"` score=`35.5` probability=`0.8174073`
- id=`479` token=`ĠG` score=`34` probability=`0.18238822`
- id=`6941` token=`Ġnamed` score=`26.125` probability=`6.9331045e-05`
- id=`315` token=`Ġof` score=`25.875` probability=`5.3995072e-05`
- id=`13862` token=`Ġreferred` score=`25.125` probability=`2.5505466e-05`
- id=`3070` token=`Ġ**` score=`25.125` probability=`2.5505466e-05`
- id=`3881` token=`Ġknown` score=`24.875` probability=`1.9863677e-05`
- id=`20617` token=`ĠBaby` score=`22.875` probability=`2.6882564e-06`
- id=`16626` token=`Ġcommonly` score=`22.125` probability=`1.2698424e-06`
- id=`89134` token=`Ġnicknamed` score=`22` probability=`1.120632e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`619` token=`ĠJ` score=`14.875` probability=`0.93308064`
- id=`104780` token=`è´¾` score=`10.148438` probability=`0.0082641686`
- id=`41` token=`J` score=`10.109375` probability=`0.0079475733`
- id=`9902` token=`Ġ``` score=`9.875` probability=`0.0062870479`
- id=`479` token=`ĠG` score=`9.75` probability=`0.0055483003`
- id=`3503` token=`.J` score=`9.046875` probability=`0.0027466078`
- id=`10598` token=`_J` score=`8.78125` probability=`0.0021058973`
- id=`85374` token=`<J` score=`8.625` probability=`0.0018012694`
- id=`144028` token=`ï¼ª` score=`8.234375` probability=`0.0012187998`
- id=`17100` token=`ĉJ` score=`8.171875` probability=`0.0011449565`

#### zp_minus_zm top-10 (score, probability)

- id=`619` token=`ĠJ` score=`16` probability=`0.95408995`
- id=`3070` token=`Ġ**` score=`11.625` probability=`0.01201022`
- id=`41` token=`J` score=`11` probability=`0.0064286075`
- id=`104780` token=`è´¾` score=`10.996094` probability=`0.0064035447`
- id=`65369` token=`ĠJObject` score=`9.546875` probability=`0.0015032553`
- id=`144028` token=`ï¼ª` score=`9.484375` probability=`0.0014121777`
- id=`10598` token=`_J` score=`9.421875` probability=`0.0013266181`
- id=`479` token=`ĠG` score=`9.25` probability=`0.0011171245`
- id=`40159` token=`ĠJama` score=`8.875` probability=`0.00076778767`
- id=`149869` token=`ðĿĲ½` score=`8.8671875` probability=`0.0007618127`

#### CAD top-10 (score, probability)

- id=`479` token=`ĠG` score=`53` probability=`0.98953558`
- id=`330` token=`Ġ"` score=`48` probability=`0.0066674383`
- id=`619` token=`ĠJ` score=`47.375` probability=`0.0035688226`
- id=`3070` token=`Ġ**` score=`44.625` probability=`0.00022814719`
- id=`9902` token=`Ġ``` score=`34.25` probability=`7.1188506e-09`
- id=`67961` token=`Ġ"**` score=`28.625` probability=`2.5674584e-11`
- id=`1036` token=`ĠâĢľ` score=`27.75` probability=`1.0702759e-11`
- id=`38` token=`G` score=`26.5625` probability=`3.2641571e-12`
- id=`1591` token=`Ġ""` score=`25.625` probability=`1.2782623e-12`
- id=`89134` token=`Ġnicknamed` score=`25.375` probability=`9.9551167e-13`

#### MICD top-10 (score, probability)

- id=`479` token=`ĠG` score=`42.75` probability=`0.78168834` [selected:micd]
- id=`330` token=`Ġ"` score=`41` probability=`0.13583707`
- id=`3070` token=`Ġ**` score=`40.5` probability=`0.082389345`
- id=`619` token=`ĠJ` score=`33.625` probability=`8.5132715e-05`
- id=`67961` token=`Ġ"**` score=`26.875` probability=`9.9680162e-08`
- id=`1036` token=`ĠâĢľ` score=`24.375` probability=`8.1822459e-09`
- id=`9902` token=`Ġ``` score=`23.25` probability=`2.6563863e-09`
- id=`89134` token=`Ġnicknamed` score=`22.75` probability=`1.6111798e-09`
- id=`3881` token=`Ġknown` score=`22.625` probability=`1.4218611e-09`
- id=`6941` token=`Ġnamed` score=`22.25` probability=`9.7722992e-10`

### Decoding step 10

Selected: closed_book=`24` `9`; open_book=`320` `Ġ(`; cad=`330` `Ġ"`; micd=`7671` `-B`
Gold token: null
#### z0 top-10 (score, probability)

- id=`13` token=`.` score=`35.5` probability=`0.65797123`
- id=`7671` token=`-B` score=`34.75` probability=`0.3108036`
- id=`20617` token=`ĠBaby` score=`31.875` probability=`0.017534339`
- id=`1785` token=`.B` score=`31.625` probability=`0.013655757`
- id=`12` token=`-` score=`25.5` probability=`2.9871848e-05`
- id=`330` token=`Ġ"` score=`22.375` probability=`1.3124774e-06`
- id=`425` token=`ĠB` score=`21.75` probability=`7.0251852e-07`
- id=`1668` token=`_B` score=`21.75` probability=`7.0251852e-07`
- id=`8770` token=`Ġbaby` score=`21.375` probability=`4.8283345e-07`
- id=`59760` token=`Baby` score=`21.25` probability=`4.2609902e-07`

#### zp top-10 (score, probability)

- id=`7671` token=`-B` score=`45` probability=`0.999959`
- id=`20617` token=`ĠBaby` score=`34.5` probability=`2.753532e-05`
- id=`481` token=`Ġ-` score=`33.75` probability=`1.3006764e-05`
- id=`13` token=`.` score=`29.875` probability=`2.6994678e-07`
- id=`1455` token=`-b` score=`28.625` probability=`7.7341048e-08`
- id=`12` token=`-` score=`28.375` probability=`6.0233268e-08`
- id=`1785` token=`.B` score=`27.5` probability=`2.5108962e-08`
- id=`59760` token=`Baby` score=`27` probability=`1.5229355e-08`
- id=`4142` token=`âĢĵ` score=`25.875` probability=`4.9442478e-09`
- id=`55964` token=`âĢĳ` score=`24.875` probability=`1.8188871e-09`

#### zm top-10 (score, probability)

- id=`13` token=`.` score=`34.75` probability=`0.61503567`
- id=`7671` token=`-B` score=`34.25` probability=`0.37303799`
- id=`1785` token=`.B` score=`30.625` probability=`0.0099411257`
- id=`20617` token=`ĠBaby` score=`29` probability=`0.0019575237`
- id=`12` token=`-` score=`24.375` probability=`1.9190887e-05`
- id=`8770` token=`Ġbaby` score=`22.125` probability=`2.0227046e-06`
- id=`330` token=`Ġ"` score=`22.125` probability=`2.0227046e-06`
- id=`30151` token=`-Man` score=`21.75` probability=`1.3901832e-06`
- id=`1668` token=`_B` score=`20.75` probability=`5.1141982e-07`
- id=`1455` token=`-b` score=`20.75` probability=`5.1141982e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`481` token=`Ġ-` score=`16.5` probability=`0.91785358`
- id=`82358` token=`Ġ-$` score=`12.265625` probability=`0.013298655`
- id=`27651` token=`-"` score=`11.8125` probability=`0.0084531392`
- id=`52173` token=`Ġ-:` score=`11.65625` probability=`0.0072303531`
- id=`85922` token=`Ġ-,` score=`11.5625` probability=`0.0065833114`
- id=`1365` token=`ĠâĢĵ` score=`10.5625` probability=`0.0024218649`
- id=`21974` token=`Ġ-ĊĊ` score=`10.421875` probability=`0.0021041527`
- id=`7671` token=`-B` score=`10.25` probability=`0.0017718742`
- id=`22512` token=`-'` score=`10.03125` probability=`0.0014237409`
- id=`8195` token=`Ġ-*` score=`9.828125` probability=`0.0011620235`

#### zp_minus_zm top-10 (score, probability)

- id=`481` token=`Ġ-` score=`16` probability=`0.81461979`
- id=`82358` token=`Ġ-$` score=`12.65625` probability=`0.028759596`
- id=`1365` token=`ĠâĢĵ` score=`12.25` probability=`0.019158021`
- id=`27651` token=`-"` score=`11.875` probability=`0.013167103`
- id=`4142` token=`âĢĵ` score=`11.75` probability=`0.011619927`
- id=`85922` token=`Ġ-,` score=`11.46875` probability=`0.0087711813`
- id=`7671` token=`-B` score=`10.75` probability=`0.0042747323`
- id=`22512` token=`-'` score=`10.40625` probability=`0.0030312391`
- id=`146287` token=`âģ»` score=`9.984375` probability=`0.0019879352`
- id=`83100` token=`_-_` score=`9.9804688` probability=`0.0019801849`

#### CAD top-10 (score, probability)

- id=`7671` token=`-B` score=`55.25` probability=`0.99330712`
- id=`481` token=`Ġ-` score=`50.25` probability=`0.0066928507`
- id=`20617` token=`ĠBaby` score=`37.125` probability=`1.3350455e-08`
- id=`1455` token=`-b` score=`36.875` probability=`1.0397345e-08`
- id=`4142` token=`âĢĵ` score=`35.125` probability=`1.8067876e-09`
- id=`27651` token=`-"` score=`35.0625` probability=`1.6973199e-09`
- id=`1365` token=`ĠâĢĵ` score=`34.8125` probability=`1.321874e-09`
- id=`59760` token=`Baby` score=`32.75` probability=`1.6805743e-10`
- id=`55964` token=`âĢĳ` score=`31.375` probability=`4.2491571e-11`
- id=`12` token=`-` score=`31.25` probability=`3.749868e-11`

#### MICD top-10 (score, probability)

- id=`7671` token=`-B` score=`45.5` probability=`0.99969841` [selected:micd]
- id=`20617` token=`ĠBaby` score=`37.375` probability=`0.00029595544`
- id=`481` token=`Ġ-` score=`33.25` probability=`4.7836742e-06`
- id=`13` token=`.` score=`30.625` probability=`3.465282e-07`
- id=`59760` token=`Baby` score=`30.375` probability=`2.6987643e-07`
- id=`12` token=`-` score=`29.5` probability=`1.1250123e-07`
- id=`1785` token=`.B` score=`28.5` probability=`4.1386891e-08`
- id=`4142` token=`âĢĵ` score=`28.375` probability=`3.6523803e-08`
- id=`1455` token=`-b` score=`28.25` probability=`3.2232143e-08`
- id=`55964` token=`âĢĳ` score=`26.875` probability=`8.1495621e-09`

### Decoding step 11

Selected: closed_book=`23` `8`; open_book=`18654` `also`; cad=`38` `G`; micd=`6115` `aby`
Gold token: null
#### z0 top-10 (score, probability)

- id=`6115` token=`aby` score=`37.25` probability=`0.99999626`
- id=`97041` token=`abies` score=`24.5` probability=`2.9023095e-06`
- id=`8229` token=`abe` score=`22.375` probability=`3.4663144e-07`
- id=`370` token=`ab` score=`21.625` probability=`1.637371e-07`
- id=`541` token=`all` score=`21.5` probability=`1.4449748e-07`
- id=`674` token=`ob` score=`20.875` probability=`7.7343929e-08`
- id=`2855` token=`omb` score=`19.75` probability=`2.5109898e-08`
- id=`1867` token=`AB` score=`19.25` probability=`1.5229923e-08`
- id=`437` token=`and` score=`19.125` probability=`1.344036e-08`
- id=`14385` token=`illy` score=`18.625` probability=`8.1519902e-09`

#### zp top-10 (score, probability)

- id=`6115` token=`aby` score=`40.75` probability=`0.99999977`
- id=`370` token=`ab` score=`24.625` probability=`9.9311921e-08`
- id=`97041` token=`abies` score=`24.125` probability=`6.0235725e-08`
- id=`8229` token=`abe` score=`23.875` probability=`4.691163e-08`
- id=`1867` token=`AB` score=`22` probability=`7.1941314e-09`
- id=`674` token=`ob` score=`21.375` probability=`3.8507411e-09`
- id=`352` token=`ay` score=`21.25` probability=`3.3982671e-09`
- id=`2855` token=`omb` score=`20.375` probability=`1.4166085e-09`
- id=`541` token=`all` score=`19.875` probability=`8.5921647e-10`
- id=`1108` token=`reak` score=`19.125` probability=`4.0586512e-10`

#### zm top-10 (score, probability)

- id=`6115` token=`aby` score=`35.25` probability=`0.99998726`
- id=`97041` token=`abies` score=`23.125` probability=`5.4221793e-06`
- id=`8229` token=`abe` score=`22.25` probability=`2.2603006e-06`
- id=`541` token=`all` score=`22.25` probability=`2.2603006e-06`
- id=`370` token=`ab` score=`21.875` probability=`1.5534804e-06`
- id=`674` token=`ob` score=`20.5` probability=`3.9278135e-07`
- id=`1867` token=`AB` score=`20.25` probability=`3.0589842e-07`
- id=`2855` token=`omb` score=`19.75` probability=`1.8553677e-07`
- id=`14385` token=`illy` score=`18.375` probability=`4.6911042e-08`
- id=`437` token=`and` score=`18.375` probability=`4.6911042e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`110984` token=`çĽ¸åħ³ä¿¡æģ¯` score=`5.46875` probability=`0.00087628476`
- id=`117116` token=`åİŁåĽłä¹ĭä¸Ģ` score=`5.3984375` probability=`0.00081678721`
- id=`6753` token=`Ġpet` score=`5.1445312` probability=`0.00063363454`
- id=`125415` token=`ï·` score=`5.125` probability=`0.00062137894`
- id=`53839` token=`Ìģ` score=`5.1171875` probability=`0.00061654333`
- id=`115204` token=`åĽŀå¤´çľĭ` score=`5` probability=`0.00054836499`
- id=`106131` token=`è¶³ä»¥` score=`4.984375` probability=`0.00053986338`
- id=`120259` token=`é¸©` score=`4.96875` probability=`0.00053149357`
- id=`107147` token=`çļĦæ¯Ķä¾ĭ` score=`4.9492188` probability=`0.00052121356`
- id=`13551` token=`Ġgarden` score=`4.9375` probability=`0.00051514124`

#### zp_minus_zm top-10 (score, probability)

- id=`103161` token=`åĲĦæł·` score=`6.0927734` probability=`0.0014561683`
- id=`110984` token=`çĽ¸åħ³ä¿¡æģ¯` score=`5.90625` probability=`0.0012083854`
- id=`106131` token=`è¶³ä»¥` score=`5.859375` probability=`0.0011530494`
- id=`125415` token=`ï·` score=`5.59375` probability=`0.00088407364`
- id=`103683` token=`å¤§çĲĨ` score=`5.5273438` probability=`0.00082727247`
- id=`6115` token=`aby` score=`5.5` probability=`0.00080495821`
- id=`111549` token=`å°ĳè®¸` score=`5.390625` probability=`0.00072155987`
- id=`115302` token=`ç¼ĿéļĻ` score=`5.3757324` probability=`0.00071089361`
- id=`107604` token=`è¯ĹæŃĮ` score=`5.375` probability=`0.00071037312`
- id=`117116` token=`åİŁåĽłä¹ĭä¸Ģ` score=`5.3359375` probability=`0.00068315916`

#### CAD top-10 (score, probability)

- id=`6115` token=`aby` score=`44.25` probability=`0.99999992`
- id=`370` token=`ab` score=`27.625` probability=`6.0235734e-08`
- id=`8229` token=`abe` score=`25.375` probability=`6.3487996e-09`
- id=`1867` token=`AB` score=`24.75` probability=`3.3982676e-09`
- id=`352` token=`ay` score=`24.75` probability=`3.3982676e-09`
- id=`97041` token=`abies` score=`23.75` probability=`1.2501528e-09`
- id=`78636` token=`abby` score=`22.5625` probability=`3.8127505e-10`
- id=`674` token=`ob` score=`21.875` probability=`1.9171714e-10`
- id=`64` token=`a` score=`21.125` probability=`9.0560763e-11`
- id=`2855` token=`omb` score=`21` probability=`7.9919593e-11`

#### MICD top-10 (score, probability)

- id=`6115` token=`aby` score=`42.75` probability=`0.99999995` [selected:micd]
- id=`97041` token=`abies` score=`25.5` probability=`3.2241866e-08`
- id=`370` token=`ab` score=`24.375` probability=`1.0467401e-08`
- id=`8229` token=`abe` score=`24` probability=`7.1941327e-09`
- id=`352` token=`ay` score=`21.875` probability=`8.5921662e-10`
- id=`674` token=`ob` score=`21.75` probability=`7.58256e-10`
- id=`1867` token=`AB` score=`21` probability=`3.5817477e-10`
- id=`2855` token=`omb` score=`20.375` probability=`1.9171714e-10`
- id=`1108` token=`reak` score=`19.25` probability=`6.2241443e-11`
- id=`541` token=`all` score=`19.125` probability=`5.4927881e-11`

### Decoding step 12

Selected: closed_book=`701` `),`; open_book=`3881` `Ġknown`; cad=`7671` `-B`; micd=`11` `,`
Gold token: null
#### z0 top-10 (score, probability)

- id=`374` token=`Ġis` score=`33.5` probability=`0.85323556`
- id=`572` token=`Ġwas` score=`31.625` probability=`0.13084791`
- id=`320` token=`Ġ(` score=`29.375` probability=`0.013791268`
- id=`11` token=`,` score=`27.5` probability=`0.0021149595`
- id=`3489` token=`Ġ("` score=`21.875` probability=`7.627735e-06`
- id=`608` token=`Ġ/` score=`19.25` probability=`5.5255127e-07`
- id=`1558` token=`Ġdoes` score=`19` probability=`4.3032736e-07`
- id=`1959` token=`ĠâĢĶ` score=`18.75` probability=`3.3513929e-07`
- id=`1365` token=`ĠâĢĵ` score=`18.125` probability=`1.7938713e-07`
- id=`508` token=`Ġ[` score=`18` probability=`1.5830859e-07`

#### zp top-10 (score, probability)

- id=`11` token=`,` score=`42` probability=`0.55437143`
- id=`320` token=`Ġ(` score=`41.5` probability=`0.33624327`
- id=`572` token=`Ġwas` score=`40.25` probability=`0.096335309`
- id=`374` token=`Ġis` score=`38.25` probability=`0.013037566`
- id=`29463` token=`ĠEvans` score=`31.125` probability=`1.049176e-05`
- id=`3489` token=`Ġ("` score=`29.25` probability=`1.6089635e-06`
- id=`608` token=`Ġ/` score=`26.75` probability=`1.3207177e-07`
- id=`25646` token=`/E` score=`26.375` probability=`9.077151e-08`
- id=`1083` token=`Ġalso` score=`26.375` probability=`9.077151e-08`
- id=`37141` token=`Ġaka` score=`23.5` probability=`5.1209782e-09`

#### zm top-10 (score, probability)

- id=`374` token=`Ġis` score=`30.625` probability=`0.63380638`
- id=`572` token=`Ġwas` score=`30` probability=`0.33925211`
- id=`320` token=`Ġ(` score=`27.375` probability=`0.02457534`
- id=`11` token=`,` score=`25` probability=`0.0022858627`
- id=`1558` token=`Ġdoes` score=`20.875` probability=`3.694753e-05`
- id=`3489` token=`Ġ("` score=`20.125` probability=`1.7452777e-05`
- id=`6342` token=`Ġplayed` score=`19` probability=`5.6660872e-06`
- id=`1521` token=`Ġdid` score=`18.875` probability=`5.0003044e-06`
- id=`702` token=`Ġhas` score=`18.375` probability=`3.0328379e-06`
- id=`5710` token=`Ġwasn` score=`18.125` probability=`2.3619765e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`26.8125` probability=`0.99827834`
- id=`34112` token=`Ev` score=`19.867188` probability=`0.00096148111`
- id=`32647` token=`(ev` score=`18.140625` probability=`0.00017104256`
- id=`43943` token=`ĠEvan` score=`18.015625` probability=`0.00015094453`
- id=`3637` token=`Ġev` score=`17.882812` probability=`0.00013217145`
- id=`43713` token=`_ev` score=`17.53125` probability=`9.2994227e-05`
- id=`10424` token=`ĠEv` score=`16.75` probability=`4.257586e-05`
- id=`46010` token=`EV` score=`16.609375` probability=`3.6990548e-05`
- id=`81592` token=`,ev` score=`16.40625` probability=`3.0190805e-05`
- id=`74837` token=`ĉev` score=`16.1875` probability=`2.4258994e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`27.140625` probability=`0.99943718`
- id=`34112` token=`Ev` score=`18.78125` probability=`0.00023405885`
- id=`43943` token=`ĠEvan` score=`18.1875` probability=`0.00012925957`
- id=`32647` token=`(ev` score=`17.15625` probability=`4.608892e-05`
- id=`11` token=`,` score=`17` probability=`3.9421943e-05`
- id=`3637` token=`Ġev` score=`16.734375` probability=`3.0225852e-05`
- id=`10424` token=`ĠEv` score=`16.4375` probability=`2.2461946e-05`
- id=`43713` token=`_ev` score=`16.390625` probability=`2.1433338e-05`
- id=`90245` token=`-ev` score=`15.2854` probability=`7.0973606e-06`
- id=`81592` token=`,ev` score=`15.140625` probability=`6.1407543e-06`

#### CAD top-10 (score, probability)

- id=`29463` token=`ĠEvans` score=`57.9375` probability=`0.79933677`
- id=`11` token=`,` score=`56.5` probability=`0.18985912`
- id=`320` token=`Ġ(` score=`53.625` probability=`0.010711119`
- id=`572` token=`Ġwas` score=`48.875` probability=`9.2669336e-05`
- id=`374` token=`Ġis` score=`43` probability=`2.6028909e-07`
- id=`34112` token=`Ev` score=`40.742188` probability=`2.7220773e-08`
- id=`1083` token=`Ġalso` score=`40.1875` probability=`1.5631575e-08`
- id=`25646` token=`/E` score=`39.1875` probability=`5.7505351e-09`
- id=`43943` token=`ĠEvan` score=`39.015625` probability=`4.842436e-09`
- id=`10424` token=`ĠEv` score=`37.75` probability=`1.3658718e-09`

#### MICD top-10 (score, probability)

- id=`11` token=`,` score=`44.5` probability=`0.67817709` [selected:micd]
- id=`320` token=`Ġ(` score=`43.5` probability=`0.24948741`
- id=`572` token=`Ġwas` score=`41.875` probability=`0.049126984`
- id=`374` token=`Ġis` score=`41.125` probability=`0.023205944`
- id=`29463` token=`ĠEvans` score=`31.453125` probability=`1.4627069e-06`
- id=`3489` token=`Ġ("` score=`31` probability=`9.2975305e-07`
- id=`608` token=`Ġ/` score=`29.25` probability=`1.6156685e-07`
- id=`25646` token=`/E` score=`26.5` probability=`1.0328623e-08`
- id=`1083` token=`Ġalso` score=`25.3125` probability=`3.1500522e-09`
- id=`1959` token=`ĠâĢĶ` score=`24.5625` probability=`1.4879793e-09`

### Decoding step 13

Selected: closed_book=`279` `Ġthe`; open_book=`438` `Ġas`; cad=`6115` `aby`; micd=`1083` `Ġalso`
Gold token: null
#### z0 top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`35.5` probability=`0.94308489`
- id=`264` token=`Ġa` score=`32.5` probability=`0.046953432`
- id=`879` token=`Ġwho` score=`30.75` probability=`0.008159283`
- id=`6693` token=`Ġwhose` score=`28.5` probability=`0.0008599821`
- id=`2805` token=`Ġshort` score=`28` probability=`0.00052160551`
- id=`458` token=`Ġan` score=`26.875` probability=`0.00016934052`
- id=`476` token=`Ġor` score=`26.625` probability=`0.00013188253`
- id=`279` token=`Ġthe` score=`25.375` probability=`3.7784977e-05` [selected:closed_book]
- id=`892` token=`Ġwhich` score=`25.125` probability=`2.9426969e-05`
- id=`3881` token=`Ġknown` score=`24.625` probability=`1.7848359e-05`

#### zp top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`39.5` probability=`0.9046051`
- id=`6693` token=`Ġwhose` score=`37.25` probability=`0.095344676`
- id=`2480` token=`Ġfull` score=`29.625` probability=`4.6537283e-05`
- id=`2805` token=`Ġshort` score=`25.875` probability=`1.094452e-06`
- id=`476` token=`Ġor` score=`25.625` probability=`8.5236007e-07`
- id=`6941` token=`Ġnamed` score=`25.375` probability=`6.6381869e-07`
- id=`37141` token=`Ġaka` score=`24.625` probability=`3.1356575e-07`
- id=`13862` token=`Ġreferred` score=`24.5` probability=`2.767208e-07`
- id=`13214` token=`Ġoriginally` score=`24.125` probability=`1.9018724e-07`
- id=`89134` token=`Ġnicknamed` score=`23.25` probability=`7.9281837e-08`

#### zm top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`36` probability=`0.97177545`
- id=`264` token=`Ġa` score=`32.25` probability=`0.022853968`
- id=`879` token=`Ġwho` score=`30.125` probability=`0.0027295172`
- id=`476` token=`Ġor` score=`29.375` probability=`0.0012893326`
- id=`6693` token=`Ġwhose` score=`28.25` probability=`0.00041858502`
- id=`3881` token=`Ġknown` score=`27.875` probability=`0.000287689`
- id=`2805` token=`Ġshort` score=`27.875` probability=`0.000287689`
- id=`458` token=`Ġan` score=`26.875` probability=`0.00010583487`
- id=`3545` token=`Ġoften` score=`26.875` probability=`0.00010583487`
- id=`892` token=`Ġwhich` score=`26.625` probability=`8.2424278e-05`

#### zp_minus_z0 top-10 (score, probability)

- id=`35987` token=`åħ¨` score=`13.21875` probability=`0.8059873`
- id=`101599` token=`åĲįä¸º` score=`9.4296875` probability=`0.01822885`
- id=`21534` token=`.full` score=`9.40625` probability=`0.017806579`
- id=`16372` token=`_full` score=`9.375` probability=`0.017258728`
- id=`62975` token=`/full` score=`9.09375` probability=`0.013027571`
- id=`48008` token=`ĠfullName` score=`9` probability=`0.011861739`
- id=`6693` token=`Ġwhose` score=`8.75` probability=`0.0092379313`
- id=`2480` token=`Ġfull` score=`8.5` probability=`0.0071945082`
- id=`61036` token=`Ġfullname` score=`8.46875` probability=`0.0069731564`
- id=`94042` token=`ĉfull` score=`8.46875` probability=`0.0069731564`

#### zp_minus_zm top-10 (score, probability)

- id=`35987` token=`åħ¨` score=`13.34375` probability=`0.85773335`
- id=`62975` token=`/full` score=`9.75` probability=`0.023583405`
- id=`16372` token=`_full` score=`9.3125` probability=`0.015226591`
- id=`6693` token=`Ġwhose` score=`9` probability=`0.011140012`
- id=`48008` token=`ĠfullName` score=`8.90625` probability=`0.010143096`
- id=`101599` token=`åĲįä¸º` score=`8.7890625` probability=`0.0090214563`
- id=`21534` token=`.full` score=`8.65625` probability=`0.0078994511`
- id=`2480` token=`Ġfull` score=`8.625` probability=`0.0076564105`
- id=`94042` token=`ĉfull` score=`8.21875` probability=`0.005100269`
- id=`8878` token=`full` score=`8.1875` probability=`0.0049433502`

#### CAD top-10 (score, probability)

- id=`6693` token=`Ġwhose` score=`46` probability=`0.92380816`
- id=`1083` token=`Ġalso` score=`43.5` probability=`0.075830792`
- id=`2480` token=`Ġfull` score=`38.125` probability=`0.00035116623`
- id=`35987` token=`åħ¨` score=`34.34375` probability=`8.0045467e-06`
- id=`6941` token=`Ġnamed` score=`32.875` probability=`1.8427513e-06`
- id=`37141` token=`Ġaka` score=`27.25` probability=`6.6459988e-09`
- id=`18562` token=`Ġofficially` score=`27.25` probability=`6.6459988e-09`
- id=`13862` token=`Ġreferred` score=`27.25` probability=`6.6459988e-09`
- id=`89134` token=`Ġnicknamed` score=`26.375` probability=`2.7704645e-09`
- id=`85143` token=`whose` score=`25.9375` probability=`1.7887463e-09`

#### MICD top-10 (score, probability)

- id=`1083` token=`Ġalso` score=`39` probability=`0.8175073` [selected:micd]
- id=`6693` token=`Ġwhose` score=`37.5` probability=`0.18241054`
- id=`2480` token=`Ġfull` score=`29.75` probability=`7.8571978e-05`
- id=`2805` token=`Ġshort` score=`26` probability=`1.8478358e-06`
- id=`37141` token=`Ġaka` score=`25.375` probability=`9.8907523e-07`
- id=`6941` token=`Ġnamed` score=`23.875` probability=`2.2069251e-07`
- id=`13214` token=`Ġoriginally` score=`23.5` probability=`1.516796e-07`
- id=`476` token=`Ġor` score=`22.875` probability=`8.1188239e-08`
- id=`18562` token=`Ġofficially` score=`22.75` probability=`7.1648369e-08`
- id=`18654` token=`also` score=`22.5` probability=`5.5799806e-08`

### Decoding step 14

Selected: closed_book=`3668` `Ġcharacter`; open_book=`619` `ĠJ`; cad=`1` `"`; micd=`3881` `Ġknown`
Gold token: null
#### z0 top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`43.5` probability=`0.99997682`
- id=`13862` token=`Ġreferred` score=`32.75` probability=`2.1444911e-05`
- id=`67818` token=`Ġspelled` score=`29.75` probability=`1.0676793e-06`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`5.7148752e-07`
- id=`6941` token=`Ġnamed` score=`26.875` probability=`6.0234342e-08`
- id=`89134` token=`Ġnicknamed` score=`26` probability=`2.5109409e-08`
- id=`7025` token=`Ġsometimes` score=`24.125` probability=`3.8506527e-09`
- id=`5326` token=`Ġwritten` score=`23.5` probability=`2.0611058e-09`
- id=`1414` token=`Ġknow` score=`22.875` probability=`1.1032305e-09`
- id=`44777` token=`Ġportrayed` score=`22.875` probability=`1.1032305e-09`

#### zp top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`44.75` probability=`0.9999207`
- id=`13862` token=`Ġreferred` score=`35` probability=`5.8290041e-05`
- id=`67818` token=`Ġspelled` score=`33.25` probability=`1.012929e-05`
- id=`6941` token=`Ġnamed` score=`33.25` probability=`1.012929e-05`
- id=`89134` token=`Ġnicknamed` score=`30.375` probability=`5.7145546e-07`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`1.6372473e-07`
- id=`5326` token=`Ġwritten` score=`25.125` probability=`2.998723e-09`
- id=`10007` token=`Ġlisted` score=`25` probability=`2.6463638e-09`
- id=`5278` token=`known` score=`25` probability=`2.6463638e-09`
- id=`48286` token=`ĠKnown` score=`24.625` probability=`1.8188175e-09`

#### zm top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`40.75` probability=`0.99983636`
- id=`13862` token=`Ġreferred` score=`32` probability=`0.00015843539`
- id=`2598` token=`Ġcalled` score=`28.25` probability=`3.7260433e-06`
- id=`67818` token=`Ġspelled` score=`26.875` probability=`9.4209129e-07`
- id=`6941` token=`Ġnamed` score=`26` probability=`3.9272208e-07`
- id=`89134` token=`Ġnicknamed` score=`24.25` probability=`6.8244864e-08`
- id=`7025` token=`Ġsometimes` score=`23.25` probability=`2.5105882e-08`
- id=`5326` token=`Ġwritten` score=`22.125` probability=`8.1506867e-09`
- id=`48204` token=`Ġstyl` score=`21.875` probability=`6.3477612e-09`
- id=`6342` token=`Ġplayed` score=`21.75` probability=`5.6018796e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`65111` token=`.named` score=`8.5625` probability=`0.088290064`
- id=`47875` token=`.names` score=`7.203125` probability=`0.022674764`
- id=`30245` token=`named` score=`6.53125` probability=`0.011581136`
- id=`6941` token=`Ġnamed` score=`6.375` probability=`0.0099058707`
- id=`101419` token=`åĲįåŃĹ` score=`6.3022461` probability=`0.0092107721`
- id=`101599` token=`åĲįä¸º` score=`6.28125` probability=`0.0090193979`
- id=`71834` token=`_named` score=`6.21875` probability=`0.0084729402`
- id=`9187` token=`_names` score=`5.9746094` probability=`0.0066375104`
- id=`31240` token=`listed` score=`5.9375` probability=`0.0063957108`
- id=`98932` token=`.Names` score=`5.8320312` probability=`0.0057555168`

#### zp_minus_zm top-10 (score, probability)

- id=`65111` token=`.named` score=`7.8125` probability=`0.11239598`
- id=`6941` token=`Ġnamed` score=`7.25` probability=`0.064041302`
- id=`100278` token=`æĭ¼` score=`6.59375` probability=`0.03322419`
- id=`67818` token=`Ġspelled` score=`6.375` probability=`0.026696386`
- id=`10007` token=`Ġlisted` score=`6.25` probability=`0.023559478`
- id=`89134` token=`Ġnicknamed` score=`6.125` probability=`0.020791167`
- id=`101599` token=`åĲįä¸º` score=`5.96875` probability=`0.017783627`
- id=`30245` token=`named` score=`5.9375` probability=`0.017236483`
- id=`71834` token=`_named` score=`5.6875` probability=`0.013423786`
- id=`109641` token=`åĲįåı«` score=`5.5625` probability=`0.01184645`

#### CAD top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`46` probability=`0.99803241`
- id=`6941` token=`Ġnamed` score=`39.625` probability=`0.0017002678`
- id=`13862` token=`Ġreferred` score=`37.25` probability=`0.00015814954`
- id=`67818` token=`Ġspelled` score=`36.75` probability=`9.5922543e-05`
- id=`89134` token=`Ġnicknamed` score=`34.75` probability=`1.2981705e-05`
- id=`10007` token=`Ġlisted` score=`29.875` probability=`9.9116538e-08`
- id=`48206` token=`Known` score=`29.75` probability=`8.7470037e-08`
- id=`2598` token=`Ġcalled` score=`29.125` probability=`4.6819337e-08`
- id=`48286` token=`ĠKnown` score=`28` probability=`1.5200013e-08`
- id=`5278` token=`known` score=`27.75` probability=`1.1837782e-08`

#### MICD top-10 (score, probability)

- id=`3881` token=`Ġknown` score=`47.5` probability=`0.99997884` [selected:micd]
- id=`67818` token=`Ġspelled` score=`36.125` probability=`1.1478657e-05`
- id=`13862` token=`Ġreferred` score=`35.75` probability=`7.8891579e-06`
- id=`6941` token=`Ġnamed` score=`34.125` probability=`1.5534673e-06`
- id=`89134` token=`Ġnicknamed` score=`32.125` probability=`2.1023894e-07`
- id=`2598` token=`Ġcalled` score=`30` probability=`2.510946e-08`
- id=`5326` token=`Ġwritten` score=`26.5` probability=`7.5824e-10`
- id=`10007` token=`Ġlisted` score=`26.375` probability=`6.6914445e-10`
- id=`5278` token=`known` score=`25.75` probability=`3.5816721e-10`
- id=`48286` token=`ĠKnown` score=`25.25` probability=`2.172394e-10`

## Sample 7: D: closed_book=False, open_book=True, CAD=True, MICD=True

- `index`: 8
- `example_id`: `-531947143811037748`
- `negative_example_id`: `-5501481664893105662`
- `question`: when was the first epistle of john written
- `gold answer aliases`: ["AD 95–110", "probably written in Ephesus", "probably written in Ephesus in AD 95–110"]
- `canonical gold answer`: AD 95–110
- `negative question`: who proposed that electrons behave like waves and particles
### gold_ctx / c+

```text
<P> The First Epistle of John , often referred to as First John and written 1 John , is the first of the Johannine epistles of the New Testament , and the fourth of the catholic epistles . It is attributed to John the Evangelist , traditionally thought to be the author of the Gospel of John and the other two Johannine epistles . This epistle was probably written in Ephesus in AD 95 -- 110 . The work was written to counter docetism , which is the belief that Jesus did not come `` in the flesh '' , but only as a spirit . It also defined how Christians are to discern true teachers : by their ethics , their proclamation of Jesus in the flesh , and by their love . </P>
```

### negative_context / c-

```text
<P> Through the work of Max Planck , Albert Einstein , Louis de Broglie , Arthur Compton , Niels Bohr and many others , current scientific theory holds that all particles also have a wave nature ( and vice versa ) . This phenomenon has been verified not only for elementary particles , but also for compound particles like atoms and even molecules . For macroscopic particles , because of their extremely short wavelengths , wave properties usually can not be detected . </P>
```

### Final answers

- **closed_book**: `The **First Epistle of John** is traditionally dated to the late **`; contains_answer=`False`; exact_match=`False`
- **open_book**: `The First Epistle of John was probably written in Ephesus between AD`; contains_answer=`True`; exact_match=`False`
- **cad**: `<P> The First Epistle of John was probably written in Ephesus between`; contains_answer=`True`; exact_match=`False`
- **micd**: `The First Epistle of John was probably written in Ephesus between AD`; contains_answer=`True`; exact_match=`False`

Canonical gold token alignment: `AD 95–110` -> `[1808, 220, 24, 20, 4142, 16, 16, 15]`; step *i* is compared with `gold_token_ids[i]`, and later steps are `null` by definition.

### Decoding step 0

Selected: closed_book=`785` `The`; open_book=`785` `The`; cad=`21604` `<P`; micd=`785` `The`
Gold token: `1808` `AD`
#### z0 top-10 (score, probability)

- id=`785` token=`The` score=`42.5` probability=`0.99999854` [selected:closed_book]
- id=`13782` token=`Est` score=`28.125` probability=`5.7149994e-07`
- id=`30124` token=`Sch` score=`27.875` probability=`4.450846e-07`
- id=`334` token=`**` score=`27.125` probability=`2.1024308e-07`
- id=`13319` token=`Most` score=`26` probability=`6.8255934e-08`
- id=`10022` token=`"The` score=`25.75` probability=`5.3157775e-08`
- id=`48983` token=`Histor` score=`25.125` probability=`2.8453307e-08`
- id=`21062` token=`sch` score=`25.125` probability=`2.8453307e-08`
- id=`3862` token=`There` score=`24.5` probability=`1.5229958e-08`
- id=`9` token=`*` score=`24` probability=`9.2374362e-09`
- Gold token `1808`: score=`10.125`, probability=`8.7039325e-15` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`785` token=`The` score=`39` probability=`0.99997869` [selected:open_book]
- id=`28715` token=`Based` score=`28.125` probability=`1.8925103e-05`
- id=`11190` token=`According` score=`25.75` probability=`1.7603088e-06`
- id=`29939` token=`based` score=`24.375` probability=`4.4507577e-07`
- id=`10022` token=`"The` score=`22.875` probability=`9.9309827e-08`
- id=`73846` token=`according` score=`21.5` probability=`2.5109456e-08`
- id=`1782` token=`the` score=`21` probability=`1.5229655e-08`
- id=`21604` token=`<P` score=`20.75` probability=`1.1860867e-08`
- id=`5338` token=`First` score=`20.25` probability=`7.1939797e-09`
- id=`11568` token=`.The` score=`20.125` probability=`6.3486648e-09`
- Gold token `1808`: score=`10.1875`, probability=`3.0681811e-13` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`785` token=`The` score=`45.25` probability=`0.99999996`
- id=`1986` token=`This` score=`27.625` probability=`2.2159489e-08`
- id=`28715` token=`Based` score=`26.875` probability=`1.0467401e-08`
- id=`4064` token=`None` score=`26.75` probability=`9.2374493e-09`
- id=`3862` token=`There` score=`23.875` probability=`5.2114123e-10`
- id=`11568` token=`.The` score=`21.75` probability=`6.2241444e-11`
- id=`576` token=`ĠThe` score=`21.75` probability=`6.2241444e-11`
- id=`334` token=`**` score=`21` probability=`2.9400776e-11`
- id=`2623` token=`Not` score=`21` probability=`2.9400776e-11`
- id=`13079` token=`John` score=`20.875` probability=`2.5946094e-11`
- Gold token `1808`: score=`4.875`, probability=`2.9198482e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`21604` token=`<P` score=`18.3125` probability=`0.65006003`
- id=`42845` token=`&P` score=`14.875` probability=`0.020896145`
- id=`55484` token=`ĠPX` score=`13.767578` probability=`0.0069042891`
- id=`60675` token=`ĠPvt` score=`13.75` probability=`0.0067839851`
- id=`68814` token=`ĠPSP` score=`13.53125` probability=`0.0054510852`
- id=`73812` token=`PX` score=`13.28125` probability=`0.0042453094`
- id=`58293` token=`ĠPW` score=`13.1875` probability=`0.0038653982`
- id=`29939` token=`based` score=`13.125` probability=`0.0036312056`
- id=`142346` token=`Ø£ÙģÙĦ` score=`13.09375` probability=`0.0035194851`
- id=`66679` token=`_based` score=`12.96875` probability=`0.0031059347`
- Gold token `1808`: score=`0.0625`, probability=`7.7104401e-09` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`73846` token=`according` score=`16.3125` probability=`0.16175053`
- id=`21604` token=`<P` score=`15.65625` probability=`0.083915068`
- id=`19899` token=`prob` score=`15.46875` probability=`0.069568035`
- id=`54440` token=`probably` score=`15.382812` probability=`0.063839217`
- id=`14282` token=`likely` score=`14.496094` probability=`0.026302104`
- id=`3896` token=`first` score=`14.371094` probability=`0.023211526`
- id=`44229` token=`estimated` score=`14.21875` probability=`0.019931576`
- id=`87440` token=`probability` score=`14.125` probability=`0.018147906`
- id=`10031` token=`possible` score=`13.84375` probability=`0.013698758`
- id=`66546` token=`plural` score=`13.8125` probability=`0.013277292`
- Gold token `1808`: score=`5.3125`, probability=`2.7015089e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`21604` token=`<P` score=`39.0625` probability=`0.67739995` [selected:cad]
- id=`28715` token=`Based` score=`37.625` probability=`0.16089659`
- id=`29939` token=`based` score=`37.5` probability=`0.14199074`
- id=`785` token=`The` score=`35.5` probability=`0.019216358`
- id=`3118` token=`Ġbased` score=`31.125` probability=`0.00024189824`
- id=`73846` token=`according` score=`30.8125` probability=`0.00017697653`
- id=`11190` token=`According` score=`29.625` probability=`5.3974793e-05`
- id=`66679` token=`_based` score=`27.71875` probability=`8.0226368e-06`
- id=`104210` token=`åŁºäºİ` score=`27.203125` probability=`4.7905353e-06`
- id=`100345` token=`æł¹æį®` score=`26.84375` probability=`3.3443326e-06`
- Gold token `1808`: score=`10.25`, probability=`2.07843e-13` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`785` token=`The` score=`36.25` probability=`0.47747696` [selected:micd]
- id=`13782` token=`Est` score=`36.25` probability=`0.47747696`
- id=`21062` token=`sch` score=`33.507812` probability=`0.030763484`
- id=`10022` token=`"The` score=`31.375` probability=`0.0036455816`
- id=`102569` token=`åŃ¦èĢħ` score=`31.03125` probability=`0.0025851044`
- id=`11190` token=`According` score=`31` probability=`0.0025055691`
- id=`13319` token=`Most` score=`31` probability=`0.0025055691`
- id=`477` token=`est` score=`30.023438` probability=`0.00094360598`
- id=`30124` token=`Sch` score=`29.5625` probability=`0.00059512483`
- id=`44229` token=`estimated` score=`29.03125` probability=`0.00034985584`
- Gold token `1808`: score=`15.4375`, probability=`4.3671541e-10` (**not in top-k**)

### Decoding step 1

Selected: closed_book=`3070` `Ġ**`; open_book=`5512` `ĠFirst`; cad=`29` `>`; micd=`5512` `ĠFirst`
Gold token: `220` `Ġ`
#### z0 top-10 (score, probability)

- id=`3070` token=`Ġ**` score=`38.25` probability=`0.77139308` [selected:closed_book]
- id=`5512` token=`ĠFirst` score=`37` probability=`0.22100782`
- id=`1156` token=`Ġfirst` score=`33.25` probability=`0.0051976057`
- id=`353` token=`Ġ*` score=`32.25` probability=`0.0019120923`
- id=`4734` token=`Ġexact` score=`30.875` probability=`0.00048345264`
- id=`2400` token=`Ġdate` score=`25.75` probability=`2.8747145e-06`
- id=`3150` token=`Ġauthor` score=`24.5` probability=`8.2361948e-07`
- id=`11020` token=`ĠEp` score=`24` probability=`4.9955047e-07`
- id=`5338` token=`First` score=`24` probability=`4.9955047e-07`
- id=`334` token=`**` score=`23.625` probability=`3.4333568e-07`
- Gold token `220`: score=`19.75`, probability=`7.1257047e-09` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`5512` token=`ĠFirst` score=`47.75` probability=`0.99999682` [selected:open_book]
- id=`3070` token=`Ġ**` score=`34.5` probability=`1.7603407e-06`
- id=`1156` token=`Ġfirst` score=`34.25` probability=`1.3709547e-06`
- id=`353` token=`Ġ*` score=`30.75` probability=`4.1399245e-08`
- id=`5338` token=`First` score=`29.25` probability=`9.2374203e-09`
- id=`12978` token=`_first` score=`26.375` probability=`5.2113959e-10`
- id=`3150` token=`Ġauthor` score=`25.25` probability=`1.6918925e-10`
- id=`15926` token=`.First` score=`24.5` probability=`7.9919345e-11`
- id=`79790` token=`_First` score=`24.125` probability=`5.4927709e-11`
- id=`34813` token=`ĠFIRST` score=`23.375` probability=`2.5946012e-11`
- Gold token `220`: score=`21.5`, probability=`3.9789499e-12` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`21085` token=`Ġpassage` score=`39.75` probability=`0.44842301`
- id=`3897` token=`Ġprovided` score=`39.5` probability=`0.34923219`
- id=`1156` token=`Ġfirst` score=`38.25` probability=`0.1000567`
- id=`1995` token=`Ġinformation` score=`38` probability=`0.077924235`
- id=`1467` token=`Ġtext` score=`36.25` probability=`0.013541202`
- id=`3405` token=`Ġquestion` score=`36` probability=`0.010545898`
- id=`2661` token=`Ġgiven` score=`31.25` probability=`9.1239899e-05`
- id=`14311` token=`Ġparagraph` score=`31` probability=`7.1057705e-05`
- id=`2266` token=`Ġcontext` score=`31` probability=`7.1057705e-05`
- id=`2213` token=`Ġcontent` score=`30.25` probability=`3.3565283e-05`
- Gold token `220`: score=`14.5`, probability=`4.8501171e-12` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`5512` token=`ĠFirst` score=`10.75` probability=`0.013181642`
- id=`30982` token=`ĠReady` score=`9.90625` probability=`0.0056693535`
- id=`11732` token=`ĠForce` score=`9.734375` probability=`0.0047740743`
- id=`3970` token=`asure` score=`9.6171875` probability=`0.0042461496`
- id=`73573` token=`Ġstalls` score=`9.5235596` probability=`0.0038666352`
- id=`88270` token=`ĠPeaks` score=`9.46875` probability=`0.0036604098`
- id=`7303` token=`ĠPromise` score=`9.4375` probability=`0.0035477908`
- id=`110782` token=`çĶ¨æĪ·æıĲä¾Ľ` score=`9.421875` probability=`0.0034927874`
- id=`24627` token=`ĠWidth` score=`9.28125` probability=`0.0030345863`
- id=`87518` token=`Ġkc` score=`9.15625` probability=`0.002678013`
- Gold token `220`: score=`1.75`, probability=`1.6267438e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`5512` token=`ĠFirst` score=`24.125` probability=`0.99461904`
- id=`353` token=`Ġ*` score=`17.125` probability=`0.00090697516`
- id=`44297` token=`ĠLetters` score=`17` probability=`0.00080040277`
- id=`81419` token=`ĠFist` score=`16.78125` probability=`0.0006431417`
- id=`41154` token=`Ġdisputes` score=`16.21875` probability=`0.00036645109`
- id=`97932` token=`Ġ*[` score=`15.546875` probability=`0.0001871649`
- id=`14902` token=`ĠFront` score=`15.03125` probability=`0.00011176127`
- id=`3070` token=`Ġ**` score=`15` probability=`0.00010832274`
- id=`15926` token=`.First` score=`15` probability=`0.00010832274`
- id=`34523` token=`titles` score=`14.84375` probability=`9.2653346e-05`
- Gold token `220`: score=`7`, probability=`3.633823e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`5512` token=`ĠFirst` score=`58.5` probability=`1`
- id=`1156` token=`Ġfirst` score=`35.25` probability=`7.9919599e-11`
- id=`5338` token=`First` score=`34.5` probability=`3.7751345e-11`
- id=`12978` token=`_first` score=`31.125` probability=`1.29178e-12`
- id=`15926` token=`.First` score=`30.875` probability=`1.0060393e-12`
- id=`3070` token=`Ġ**` score=`30.75` probability=`8.8782655e-13`
- id=`79790` token=`_First` score=`29.25` probability=`1.9810088e-13`
- id=`353` token=`Ġ*` score=`29.25` probability=`1.9810088e-13`
- id=`1467` token=`Ġtext` score=`27.4375` probability=`3.233908e-14`
- id=`36272` token=`_FIRST` score=`26.375` probability=`1.1176087e-14`
- Gold token `220`: score=`23.25`, probability=`4.9104299e-16` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`5512` token=`ĠFirst` score=`61.125` probability=`0.99961213` [selected:micd]
- id=`3070` token=`Ġ**` score=`53.25` probability=`0.00037998152`
- id=`353` token=`Ġ*` score=`49.375` probability=`7.8862648e-06`
- id=`3150` token=`Ġauthor` score=`37.5625` probability=`5.8447749e-11`
- id=`11020` token=`ĠEp` score=`37.5` probability=`5.4906579e-11`
- id=`4734` token=`Ġexact` score=`37.375` probability=`4.8454886e-11`
- id=`5338` token=`First` score=`35.25` probability=`5.7871108e-12`
- id=`79790` token=`_First` score=`33.25` probability=`7.8320028e-13`
- id=`15926` token=`.First` score=`33.125` probability=`6.9117182e-13`
- id=`9` token=`*` score=`32.875` probability=`5.3828516e-13`
- Gold token `220`: score=`26.75`, probability=`1.177494e-15` (**not in top-k**)

### Decoding step 2

Selected: closed_book=`5338` `First`; open_book=`11020` `ĠEp`; cad=`576` `ĠThe`; micd=`11020` `ĠEp`
Gold token: `24` `9`
#### z0 top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`43.25` probability=`0.99999939`
- id=`26659` token=`ĠLetter` score=`28.375` probability=`3.4663253e-07`
- id=`4155` token=`Ġep` score=`27.5` probability=`1.4449794e-07`
- id=`22373` token=`Ep` score=`27` probability=`8.7642429e-08`
- id=`68372` token=`ĠEph` score=`26` probability=`3.2241848e-08`
- id=`95954` token=`ĠEpiscopal` score=`20.875` probability=`1.9171703e-10`
- id=`12476` token=`_ep` score=`19.375` probability=`4.2777853e-11`
- id=`4102` token=`Âł` score=`19.25` probability=`3.7751322e-11`
- id=`43368` token=`ĠGospel` score=`19.25` probability=`3.7751322e-11`
- id=`6524` token=`Ġletter` score=`19` probability=`2.9400759e-11`
- Gold token `24`: score=`3.71875`, probability=`6.7888466e-18` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`51.5` probability=`0.99999999` [selected:open_book]
- id=`22373` token=`Ep` score=`32.75` probability=`7.194133e-09`
- id=`4155` token=`Ġep` score=`28.875` probability=`1.4930947e-10`
- id=`68372` token=`ĠEph` score=`28.5` probability=`1.026188e-10`
- id=`26659` token=`ĠLetter` score=`26.25` probability=`1.0815941e-11`
- id=`12476` token=`_ep` score=`23.75` probability=`8.8782654e-13`
- id=`468` token=`ĠE` score=`22.25` probability=`1.9810088e-13`
- id=`95954` token=`ĠEpiscopal` score=`21.625` probability=`1.0603576e-13`
- id=`43368` token=`ĠGospel` score=`19.5` probability=`1.2664165e-14`
- id=`19832` token=`ĠEpisode` score=`19.25` probability=`9.862862e-15`
- Gold token `24`: score=`3.515625`, probability=`1.4476071e-21` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`44` probability=`0.9999987`
- id=`4155` token=`Ġep` score=`30` probability=`8.3152764e-07`
- id=`26659` token=`ĠLetter` score=`29.25` probability=`3.9278584e-07`
- id=`68372` token=`ĠEph` score=`27` probability=`4.1399323e-08`
- id=`22373` token=`Ep` score=`26.75` probability=`3.2241826e-08`
- id=`95954` token=`ĠEpiscopal` score=`20.375` probability=`5.4927812e-11`
- id=`6524` token=`Ġletter` score=`20.25` probability=`4.8473624e-11`
- id=`12476` token=`_ep` score=`19.875` probability=`3.3315402e-11`
- id=`468` token=`ĠE` score=`19.625` probability=`2.5946061e-11`
- id=`43368` token=`ĠGospel` score=`18.875` probability=`1.2256052e-11`
- Gold token `24`: score=`4.6875`, probability=`8.4488503e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`8.25` probability=`0.013165439`
- id=`12838` token=`ĠEss` score=`7.6875` probability=`0.0075014409`
- id=`37806` token=`ĠEcho` score=`7.2890625` probability=`0.0050362292`
- id=`25957` token=`ĠEssay` score=`6.96875` probability=`0.0036559103`
- id=`118533` token=`éĺ¶æ¢¯` score=`6.875` probability=`0.0033287442`
- id=`19832` token=`ĠEpisode` score=`6.5625` probability=`0.0024353613`
- id=`22458` token=`Ġpk` score=`6.546875` probability=`0.0023976045`
- id=`53122` token=`ĠPant` score=`6.5390625` probability=`0.0023789462`
- id=`38075` token=`ĠEg` score=`6.3125` probability=`0.0018966613`
- id=`29354` token=`ĠCommissioner` score=`6.21875` probability=`0.0017269298`
- Gold token `24`: score=`-0.203125`, probability=`2.8073063e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`7.5` probability=`0.0084547366`
- id=`88234` token=`ĠExhaust` score=`6.6445312` probability=`0.0035939723`
- id=`25957` token=`ĠEssay` score=`6.625` probability=`0.0035244586`
- id=`37806` token=`ĠEcho` score=`6.53125` probability=`0.0032090561`
- id=`12838` token=`ĠEss` score=`6.5` probability=`0.0031103238`
- id=`47450` token=`ĠFul` score=`6.40625` probability=`0.002831982`
- id=`110954` token=`åºļ` score=`6.3125` probability=`0.002578549`
- id=`21388` token=`ĠAssistant` score=`6.265625` probability=`0.0024604686`
- id=`19832` token=`ĠEpisode` score=`6.25` probability=`0.0024223226`
- id=`68180` token=`ĠEpid` score=`6.1875` probability=`0.0022755615`
- Gold token `24`: score=`-1.171875`, probability=`1.4486138e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`59.75` probability=`1`
- id=`22373` token=`Ep` score=`38.5` probability=`5.905304e-10`
- id=`68372` token=`ĠEph` score=`31` probability=`3.2661313e-13`
- id=`4155` token=`Ġep` score=`30.25` probability=`1.5428112e-13`
- id=`12476` token=`_ep` score=`28.125` probability=`1.8426252e-14`
- id=`468` token=`ĠE` score=`26.625` probability=`4.1114526e-15`
- id=`19832` token=`ĠEpisode` score=`25.8125` probability=`1.824446e-15`
- id=`26659` token=`ĠLetter` score=`24.125` probability=`3.3748858e-16`
- id=`5512` token=`ĠFirst` score=`24.0625` probability=`3.1704118e-16`
- id=`68180` token=`ĠEpid` score=`22.5` probability=`6.6455442e-17`
- Gold token `24`: score=`3.3125`, probability=`3.0867764e-25` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`11020` token=`ĠEp` score=`50.75` probability=`0.99999998` [selected:micd]
- id=`22373` token=`Ep` score=`33` probability=`1.9555681e-08`
- id=`68372` token=`ĠEph` score=`27.5` probability=`7.9919597e-11`
- id=`4155` token=`Ġep` score=`26.375` probability=`2.5946094e-11`
- id=`26659` token=`ĠLetter` score=`25.375` probability=`9.5450347e-12`
- id=`12476` token=`_ep` score=`23.25` probability=`1.1399918e-12`
- id=`95954` token=`ĠEpiscopal` score=`22.125` probability=`3.7010116e-13`
- id=`468` token=`ĠE` score=`20.5` probability=`7.287724e-14`
- id=`43368` token=`ĠGospel` score=`19.875` probability=`3.9008375e-14`
- id=`4102` token=`Âł` score=`19.5625` probability=`2.8539137e-14`
- Gold token `24`: score=`2.546875`, probability=`1.163185e-21` (**not in top-k**)

### Decoding step 3

Selected: closed_book=`11020` `ĠEp`; open_book=`28300` `istle`; cad=`5512` `ĠFirst`; micd=`28300` `istle`
Gold token: `20` `5`
#### z0 top-10 (score, probability)

- id=`28300` token=`istle` score=`41` probability=`0.99999998`
- id=`65943` token=`istles` score=`23` probability=`1.5229979e-08`
- id=`380` token=`ist` score=`21.125` probability=`2.335593e-09`
- id=`91768` token=`istol` score=`20.625` probability=`1.4166088e-09`
- id=`66421` token=`istem` score=`19.875` probability=`6.691586e-10`
- id=`90492` token=`ilogue` score=`17.5` probability=`6.2241445e-11`
- id=`6524` token=`Ġletter` score=`16.875` probability=`3.3315445e-11`
- id=`9451` token=`letter` score=`16.5` probability=`2.2897348e-11`
- id=`2377` token=`ittle` score=`15.6875` probability=`1.0160637e-11`
- id=`26659` token=`ĠLetter` score=`14.125` probability=`2.1297851e-12`
- Gold token `20`: score=`4.03125`, probability=`8.8039155e-17` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`28300` token=`istle` score=`49.5` probability=`1` [selected:open_book]
- id=`65943` token=`istles` score=`26.625` probability=`1.1628233e-10`
- id=`380` token=`ist` score=`26.125` probability=`7.0528798e-11`
- id=`90492` token=`ilogue` score=`25.75` probability=`4.8473687e-11`
- id=`91768` token=`istol` score=`24.5` probability=`1.3887944e-11`
- id=`66421` token=`istem` score=`22.125` probability=`1.29178e-12`
- id=`2377` token=`ittle` score=`21.5` probability=`6.9144001e-13`
- id=`25339` token=`isto` score=`19.5` probability=`9.357623e-14`
- id=`275` token=`it` score=`19.375` probability=`8.2580733e-14`
- id=`40105` token=`isle` score=`18.875` probability=`5.0087746e-14`
- Gold token `20`: score=`2.0625`, probability=`2.5012409e-21` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`28300` token=`istle` score=`43.25` probability=`0.99999996`
- id=`65943` token=`istles` score=`26` probability=`3.2241866e-08`
- id=`380` token=`ist` score=`24.5` probability=`7.1941327e-09`
- id=`91768` token=`istol` score=`23.25` probability=`2.0611535e-09`
- id=`66421` token=`istem` score=`22` probability=`5.9053037e-10`
- id=`90492` token=`ilogue` score=`20.875` probability=`1.9171714e-10`
- id=`2377` token=`ittle` score=`18.25` probability=`1.3887943e-11`
- id=`25339` token=`isto` score=`17.5` probability=`6.5601999e-12`
- id=`275` token=`it` score=`17.125` probability=`4.5087551e-12`
- id=`3427` token=`isc` score=`16.75` probability=`3.098819e-12`
- Gold token `20`: score=`2.59375`, probability=`2.2040171e-18` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`81485` token=`isable` score=`13.444336` probability=`0.13211189`
- id=`43518` token=`isme` score=`12.3125` probability=`0.042598254`
- id=`95543` token=`isque` score=`11.318359` probability=`0.015763114`
- id=`43137` token=`izzle` score=`11.052734` probability=`0.012085998`
- id=`10559` token=`ische` score=`11.039062` probability=`0.011921885`
- id=`137123` token=`isÃ©e` score=`11` probability=`0.011465164`
- id=`42572` token=`ivable` score=`10.972656` probability=`0.011155911`
- id=`40105` token=`isle` score=`10.90625` probability=`0.010439151`
- id=`22457` token=`isl` score=`10.875` probability=`0.010117972`
- id=`40058` token=`ilogy` score=`10.515625` probability=`0.0070634829`
- Gold token `20`: score=`-1.96875`, probability=`2.673768e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`15790` token=`semble` score=`10.6875` probability=`0.030540714`
- id=`69391` token=`usz` score=`9.59375` probability=`0.010229858`
- id=`68057` token=`ispiel` score=`9.4674072` probability=`0.0090157036`
- id=`53385` token=`asto` score=`9.3125` probability=`0.0077219017`
- id=`81485` token=`isable` score=`9.0693359` probability=`0.0060550741`
- id=`75717` token=`expiry` score=`9.0672913` probability=`0.006042706`
- id=`28932` token=`utsche` score=`8.828125` probability=`0.0047573256`
- id=`35840` token=`ascal` score=`8.8125` probability=`0.0046835701`
- id=`94991` token=`aston` score=`8.703125` probability=`0.0041983251`
- id=`81053` token=`iese` score=`8.65625` probability=`0.0040060698`
- Gold token `20`: score=`-0.53125`, probability=`4.0986229e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`28300` token=`istle` score=`58` probability=`1`
- id=`90492` token=`ilogue` score=`34` probability=`3.7751345e-11`
- id=`380` token=`ist` score=`31.125` probability=`2.1297852e-12`
- id=`65943` token=`istles` score=`30.25` probability=`8.8782655e-13`
- id=`40105` token=`isle` score=`29.78125` probability=`5.5558766e-13`
- id=`91768` token=`istol` score=`28.375` probability=`1.3615261e-13`
- id=`2377` token=`ittle` score=`27.3125` probability=`4.7053083e-14`
- id=`275` token=`it` score=`27.1875` probability=`4.15242e-14`
- id=`25339` token=`isto` score=`26.125` probability=`1.435038e-14`
- id=`22457` token=`isl` score=`25.375` probability=`6.7786393e-15`
- Gold token `20`: score=`0.09375`, probability=`7.1061629e-26` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`28300` token=`istle` score=`47.25` probability=`1` [selected:micd]
- id=`65943` token=`istles` score=`23.625` probability=`5.4927884e-11`
- id=`380` token=`ist` score=`22.75` probability=`2.2897348e-11`
- id=`90492` token=`ilogue` score=`22.375` probability=`1.5737102e-11`
- id=`91768` token=`istol` score=`21.875` probability=`9.5450349e-12`
- id=`66421` token=`istem` score=`20` probability=`1.4637785e-12`
- id=`2377` token=`ittle` score=`18.9375` probability=`5.0586832e-13`
- id=`58819` token=`iston` score=`17.75` probability=`1.5428112e-13`
- id=`67078` token=`logue` score=`17.5625` probability=`1.2790354e-13`
- id=`1571` token=`ister` score=`16.875` probability=`6.4313939e-14`
- Gold token `20`: score=`3.5`, probability=`9.9911716e-20` (**not in top-k**)

### Decoding step 4

Selected: closed_book=`28300` `istle`; open_book=`315` `Ġof`; cad=`11020` `ĠEp`; micd=`315` `Ġof`
Gold token: `4142` `âĢĵ`
#### z0 top-10 (score, probability)

- id=`315` token=`Ġof` score=`47.5` probability=`1`
- id=`59735` token=`Ġcá»§a` score=`22.875` probability=`2.0206839e-11`
- id=`320` token=`Ġ(` score=`22.125` probability=`9.5450349e-12`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`21.75` probability=`6.5602002e-12`
- id=`1055` token=`of` score=`21.375` probability=`4.5087552e-12`
- id=`4940` token=`ĠOf` score=`19.75` probability=`8.8782655e-13`
- id=`3575` token=`_of` score=`19.375` probability=`6.1019367e-13`
- id=`42046` token=`Ġoft` score=`19.25` probability=`5.3849402e-13`
- id=`311` token=`Ġto` score=`18.25` probability=`1.9810088e-13`
- id=`476` token=`Ġor` score=`17.75` probability=`1.2015426e-13`
- Gold token `4142`: score=`6.28125`, probability=`1.2558111e-18` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`315` token=`Ġof` score=`51` probability=`1` [selected:open_book]
- id=`59735` token=`Ġcá»§a` score=`26.625` probability=`2.5946095e-11`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`24.125` probability=`2.1297852e-12`
- id=`1055` token=`of` score=`23.75` probability=`1.4637785e-12`
- id=`3575` token=`_of` score=`20.625` probability=`6.4313939e-14`
- id=`4940` token=`ĠOf` score=`19.25` probability=`1.626111e-14`
- id=`311` token=`Ġto` score=`19.125` probability=`1.435038e-14`
- id=`297` token=`Ġo` score=`18.375` probability=`6.7786393e-15`
- id=`3757` token=`ĠJohn` score=`17.875` probability=`4.1114526e-15`
- id=`10229` token=`.of` score=`17` probability=`1.7139084e-15`
- Gold token `4142`: score=`2.5625`, probability=`9.2015509e-22` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`315` token=`Ġof` score=`49` probability=`1`
- id=`59735` token=`Ġcá»§a` score=`23.5` probability=`8.4234638e-12`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`22` probability=`1.8795288e-12`
- id=`1055` token=`of` score=`21.5` probability=`1.1399919e-12`
- id=`311` token=`Ġto` score=`21.375` probability=`1.0060393e-12`
- id=`320` token=`Ġ(` score=`20.75` probability=`5.3849402e-13`
- id=`3575` token=`_of` score=`19.375` probability=`1.3615261e-13`
- id=`4940` token=`ĠOf` score=`18.5` probability=`5.6756852e-14`
- id=`476` token=`Ġor` score=`17.5` probability=`2.0879679e-14`
- id=`42046` token=`Ġoft` score=`16.875` probability=`1.1176087e-14`
- Gold token `4142`: score=`3.0625`, probability=`1.1209784e-20` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`116241` token=`çļĦåľ°` score=`8.25` probability=`0.0055891035`
- id=`55884` token=`Ġlivre` score=`7` probability=`0.001601305`
- id=`22026` token=`Ġfue` score=`6.9765625` probability=`0.0015642108`
- id=`66237` token=`ibia` score=`6.8125` probability=`0.0013275284`
- id=`98606` token=`Ġjane` score=`6.71875` probability=`0.0012087284`
- id=`1917` token=`Ġaction` score=`6.5625` probability=`0.0010338802`
- id=`109039` token=`ä¸¾åĬ¨` score=`6.5` probability=`0.00097124055`
- id=`409` token=`Ġde` score=`6.4375` probability=`0.00091239606`
- id=`21679` token=`Ġfoi` score=`6.4199219` probability=`0.00089649799`
- id=`9682` token=`Ġjour` score=`6.375` probability=`0.00085711678`
- Gold token `4142`: score=`-3.71875`, probability=`3.5430728e-08` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`116361` token=`å¼±åĬ¿` score=`7.3125` probability=`0.0017235901`
- id=`66237` token=`ibia` score=`7.1875` probability=`0.0015210629`
- id=`10220` token=`enance` score=`7.0625` probability=`0.0013423333`
- id=`36754` token=`idable` score=`6.875` probability=`0.0011128334`
- id=`72419` token=`emm` score=`6.5` probability=`0.00076483847`
- id=`61386` token=`Ġrespectable` score=`6.5` probability=`0.00076483847`
- id=`34429` token=`ĵį` score=`6.5` probability=`0.00076483847`
- id=`90972` token=`Ġleds` score=`6.375` probability=`0.00067496758`
- id=`117824` token=`è·¯æ¡¥` score=`6.25` probability=`0.0005956568`
- id=`24775` token=`Ġdao` score=`6.1875` probability=`0.00055956778`
- Gold token `4142`: score=`-0.5`, probability=`6.9744241e-07` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`315` token=`Ġof` score=`54.5` probability=`1`
- id=`59735` token=`Ġcá»§a` score=`30.375` probability=`3.3315445e-11`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`26.5` probability=`6.9144001e-13`
- id=`1055` token=`of` score=`26.125` probability=`4.7521931e-13`
- id=`3575` token=`_of` score=`21.875` probability=`6.7786393e-15`
- id=`297` token=`Ġo` score=`21.5625` probability=`4.9593585e-15`
- id=`3757` token=`ĠJohn` score=`20.75` probability=`2.200702e-15`
- id=`124756` token=`Ġ×©×ľ` score=`20.4375` probability=`1.610068e-15`
- id=`311` token=`Ġto` score=`20` probability=`1.039538e-15`
- id=`4940` token=`ĠOf` score=`18.75` probability=`2.9783263e-16`
- Gold token `4142`: score=`-1.15625`, probability=`6.7421396e-25` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`315` token=`Ġof` score=`49.5` probability=`1` [selected:micd]
- id=`59735` token=`Ġcá»§a` score=`26` probability=`6.2241446e-11`
- id=`124375` token=`à¸Ĥà¸Ńà¸ĩ` score=`23.875` probability=`7.4336807e-12`
- id=`1055` token=`of` score=`23.625` probability=`5.7893563e-12`
- id=`3575` token=`_of` score=`20.625` probability=`2.8823508e-13`
- id=`4940` token=`ĠOf` score=`20.5` probability=`2.5436656e-13`
- id=`297` token=`Ġo` score=`18.125` probability=`2.3659776e-14`
- id=`10229` token=`.of` score=`18.0625` probability=`2.2226303e-14`
- id=`3757` token=`ĠJohn` score=`17.8125` probability=`1.7309862e-14`
- id=`4102` token=`Âł` score=`17` probability=`7.6812047e-15`
- Gold token `4142`: score=`5.78125`, probability=`1.0308325e-19` (**not in top-k**)

### Decoding step 5

Selected: closed_book=`315` `Ġof`; open_book=`3757` `ĠJohn`; cad=`28300` `istle`; micd=`3757` `ĠJohn`
Gold token: `16` `1`
#### z0 top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`38.75` probability=`0.99999583`
- id=`794` token=`ĠSt` score=`25` probability=`1.0676996e-06`
- id=`11044` token=`ĠPeter` score=`24.75` probability=`8.3152525e-07`
- id=`14205` token=`ĠSaint` score=`24.625` probability=`7.3381846e-07`
- id=`13079` token=`John` score=`24.625` probability=`7.3381846e-07`
- id=`111028` token=`çº¦ç¿°` score=`24` probability=`3.9278472e-07`
- id=`39642` token=`Ġjohn` score=`23` probability=`1.4449742e-07`
- id=`7801` token=`ĠJames` score=`22.625` probability=`9.9311529e-08`
- id=`61634` token=`ĠJude` score=`22.25` probability=`6.8255749e-08`
- id=`75175` token=`ĠJOHN` score=`21.75` probability=`4.1399205e-08`
- Gold token `16`: score=`9`, probability=`1.2015376e-13` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`49.25` probability=`0.99999996` [selected:open_book]
- id=`13079` token=`John` score=`32` probability=`3.2241866e-08`
- id=`111028` token=`çº¦ç¿°` score=`29.25` probability=`2.0611535e-09`
- id=`7801` token=`ĠJames` score=`28.875` probability=`1.4166087e-09`
- id=`39642` token=`Ġjohn` score=`27.375` probability=`3.1608813e-10`
- id=`75175` token=`ĠJOHN` score=`26.375` probability=`1.1628233e-10`
- id=`61634` token=`ĠJude` score=`25.5` probability=`4.8473685e-11`
- id=`11044` token=`ĠPeter` score=`24.5` probability=`1.7832472e-11`
- id=`52140` token=`ĠJohns` score=`24.375` probability=`1.5737102e-11`
- id=`87864` token=`ĠJohann` score=`23.375` probability=`5.7893561e-12`
- Gold token `16`: score=`8.25`, probability=`1.5628821e-18` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`39` probability=`0.99999779`
- id=`7801` token=`ĠJames` score=`25.25` probability=`1.0677017e-06`
- id=`13079` token=`John` score=`24` probability=`3.0590164e-07`
- id=`794` token=`ĠSt` score=`24` probability=`3.0590164e-07`
- id=`61634` token=`ĠJude` score=`23.75` probability=`2.3823644e-07`
- id=`14205` token=`ĠSaint` score=`23.25` probability=`1.4449771e-07`
- id=`111028` token=`çº¦ç¿°` score=`22.125` probability=`4.6911537e-08`
- id=`39642` token=`Ġjohn` score=`21.75` probability=`3.2241796e-08`
- id=`6898` token=`ĠPaul` score=`21.25` probability=`1.9555638e-08`
- id=`11044` token=`ĠPeter` score=`21` probability=`1.5229946e-08`
- Gold token `16`: score=`8.5625`, probability=`6.0417221e-14` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`10.5` probability=`0.10952247`
- id=`8403` token=`ĠJer` score=`8.6875` probability=`0.017879051`
- id=`12285` token=`ĠJon` score=`8.5` probability=`0.014822254`
- id=`38347` token=`ĠJoel` score=`7.5625` probability=`0.0058044781`
- id=`13079` token=`John` score=`7.375` probability=`0.0048120814`
- id=`21475` token=`ĠJane` score=`7.3125` probability=`0.0045205321`
- id=`24366` token=`ĠJet` score=`7.265625` probability=`0.0043135219`
- id=`28235` token=`ĠIan` score=`7.09375` probability=`0.0036323496`
- id=`39548` token=`ĠJong` score=`7.03125` probability=`0.0034122767`
- id=`18939` token=`ĠMatthew` score=`7.03125` probability=`0.0034122767`
- Gold token `16`: score=`-0.75`, probability=`1.4245913e-06` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`10.25` probability=`0.11511098`
- id=`13079` token=`John` score=`8` probability=`0.012132608`
- id=`24366` token=`ĠJet` score=`7.7890625` probability=`0.0098252858`
- id=`111028` token=`çº¦ç¿°` score=`7.125` probability=`0.0050576237`
- id=`8308` token=`ĠJson` score=`6.9882812` probability=`0.0044113378`
- id=`16471` token=`ĠJoin` score=`6.765625` probability=`0.0035307904`
- id=`12285` token=`ĠJon` score=`6.625` probability=`0.0030676038`
- id=`38347` token=`ĠJoel` score=`6.625` probability=`0.0030676038`
- id=`137783` token=`ãĤ¸ãĥ§ãĥ³` score=`6.25` probability=`0.0021083312`
- id=`21475` token=`ĠJane` score=`6.25` probability=`0.0021083312`
- Gold token `16`: score=`-0.3125`, probability=`2.9777025e-06` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`59.75` probability=`1`
- id=`13079` token=`John` score=`39.375` probability=`1.4166088e-09`
- id=`7801` token=`ĠJames` score=`35.125` probability=`2.0206839e-11`
- id=`111028` token=`çº¦ç¿°` score=`34.5` probability=`1.0815942e-11`
- id=`39642` token=`Ġjohn` score=`31.75` probability=`6.9144001e-13`
- id=`12285` token=`ĠJon` score=`31.625` probability=`6.1019367e-13`
- id=`75175` token=`ĠJOHN` score=`31` probability=`3.2661313e-13`
- id=`52140` token=`ĠJohns` score=`30.75` probability=`2.5436656e-13`
- id=`61634` token=`ĠJude` score=`28.75` probability=`3.4424771e-14`
- id=`87864` token=`ĠJohann` score=`27.75` probability=`1.2664166e-14`
- Gold token `16`: score=`7.5`, probability=`2.0328874e-23` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`3757` token=`ĠJohn` score=`49` probability=`0.9999999` [selected:micd]
- id=`13079` token=`John` score=`32.625` probability=`7.7344212e-08`
- id=`111028` token=`çº¦ç¿°` score=`31.125` probability=`1.7257826e-08`
- id=`39642` token=`Ġjohn` score=`28.625` probability=`1.4166086e-09`
- id=`11044` token=`ĠPeter` score=`28.25` probability=`9.7361994e-10`
- id=`75175` token=`ĠJOHN` score=`27.125` probability=`3.1608811e-10`
- id=`7801` token=`ĠJames` score=`26.25` probability=`1.3176513e-10`
- id=`61634` token=`ĠJude` score=`24` probability=`1.3887943e-11`
- id=`52140` token=`ĠJohns` score=`23.625` probability=`9.545034e-12`
- id=`87864` token=`ĠJohann` score=`22.625` probability=`3.5114218e-12`
- Gold token `16`: score=`8.6875`, probability=`3.1081621e-18` (**not in top-k**)

### Decoding step 6

Selected: closed_book=`3757` `ĠJohn`; open_book=`572` `Ġwas`; cad=`315` `Ġof`; micd=`572` `Ġwas`
Gold token: `16` `1`
#### z0 top-10 (score, probability)

- id=`374` token=`Ġis` score=`43` probability=`0.99560564`
- id=`572` token=`Ġwas` score=`37.5` probability=`0.0040688127`
- id=`11` token=`,` score=`34.5` probability=`0.00020257426`
- id=`320` token=`Ġ(` score=`34` probability=`0.0001228675`
- id=`702` token=`Ġhas` score=`26.75` probability=`8.725735e-08`
- id=`2293` token=`âĢĶ` score=`24.75` probability=`1.1808998e-08`
- id=`48904` token=`âĢĶwhich` score=`22.25` probability=`9.693416e-10`
- id=`4102` token=`Âł` score=`22.125` probability=`8.5544096e-10`
- id=`525` token=`Ġare` score=`21.875` probability=`6.6621809e-10`
- id=`12713` token=`Ġdates` score=`21.75` probability=`5.879354e-10`
- Gold token `16`: score=`15.1875`, probability=`8.303708e-13` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`572` token=`Ġwas` score=`51` probability=`1` [selected:open_book]
- id=`16123` token=`was` score=`27.375` probability=`5.4927884e-11`
- id=`1033` token=`Ġwere` score=`27.25` probability=`4.8473687e-11`
- id=`374` token=`Ġis` score=`25.75` probability=`1.0815942e-11`
- id=`11` token=`,` score=`25.125` probability=`5.7893563e-12`
- id=`128656` token=`ĠÐ±ÑĭÐ»Ð¾` score=`24.875` probability=`4.5087552e-12`
- id=`128897` token=`ĠÐ±ÑĭÐ»` score=`24.375` probability=`2.7346983e-12`
- id=`14804` token=`ĠWas` score=`24.375` probability=`2.7346983e-12`
- id=`320` token=`Ġ(` score=`23.625` probability=`1.29178e-12`
- id=`26034` token=`Was` score=`21.125` probability=`1.0603576e-13`
- Gold token `16`: score=`11.6875`, probability=`8.4488613e-18` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`374` token=`Ġis` score=`41.75` probability=`0.98199279`
- id=`572` token=`Ġwas` score=`37.75` probability=`0.017985825`
- id=`11` token=`,` score=`30.75` probability=`1.640095e-05`
- id=`320` token=`Ġ(` score=`29.375` probability=`4.1468095e-06`
- id=`1558` token=`Ġdoes` score=`27.625` probability=`7.2060744e-07`
- id=`702` token=`Ġhas` score=`25.5` probability=`8.6064286e-08`
- id=`12713` token=`Ġdates` score=`23.25` probability=`9.071109e-09`
- id=`17180` token=`Ġbelongs` score=`22.75` probability=`5.5019057e-09`
- id=`7952` token=`Ġappears` score=`22.375` probability=`3.7814008e-09`
- id=`646` token=`Ġcan` score=`21.875` probability=`2.2935355e-09`
- Gold token `16`: score=`16.125`, probability=`7.2998208e-12` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`572` token=`Ġwas` score=`13.5` probability=`0.22551933`
- id=`37776` token=`ĠWAS` score=`12.53125` probability=`0.085597485`
- id=`91612` token=`_was` score=`11.90625` probability=`0.045817032`
- id=`104304` token=`æĪĺäºī` score=`11.613281` probability=`0.034181588`
- id=`128656` token=`ĠÐ±ÑĭÐ»Ð¾` score=`11.5625` probability=`0.032489141`
- id=`128897` token=`ĠÐ±ÑĭÐ»` score=`11.4375` probability=`0.028671566`
- id=`62507` token=`Ġwsp` score=`11.40625` probability=`0.027789435`
- id=`7060` token=`Ġwer` score=`11.375` probability=`0.026934444`
- id=`10450` token=`Ġwa` score=`11.328125` probability=`0.025701026`
- id=`40321` token=`Ġwast` score=`11.328125` probability=`0.025701026`
- Gold token `16`: score=`-3.5`, probability=`9.33636e-09` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`572` token=`Ġwas` score=`13.25` probability=`0.48854944`
- id=`128656` token=`ĠÐ±ÑĭÐ»Ð¾` score=`12.75` probability=`0.29632021`
- id=`91612` token=`_was` score=`10.625` probability=`0.035390402`
- id=`34877` token=`Ġprobable` score=`10.195312` probability=`0.023028974`
- id=`25627` token=`ĠProb` score=`9.96875` probability=`0.018360299`
- id=`129760` token=`ĠÐ±ÑĭÐ»Ð°` score=`9.625` probability=`0.013019401`
- id=`16123` token=`was` score=`9.5` probability=`0.011489581`
- id=`111655` token=`å¾Īæľīåı¯èĥ½` score=`9.359375` probability=`0.0099823214`
- id=`37154` token=`ĠProbably` score=`8.8554688` probability=`0.0060309794`
- id=`14804` token=`ĠWas` score=`8.5625` probability=`0.0044993848`
- Gold token `16`: score=`-4.4375`, probability=`1.0170092e-08` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`572` token=`Ġwas` score=`64.5` probability=`1`
- id=`128656` token=`ĠÐ±ÑĭÐ»Ð¾` score=`36.4375` probability=`6.4954778e-13`
- id=`16123` token=`was` score=`36` probability=`4.1937957e-13`
- id=`128897` token=`ĠÐ±ÑĭÐ»` score=`35.8125` probability=`3.4767787e-13`
- id=`14804` token=`ĠWas` score=`34.75` probability=`1.2015426e-13`
- id=`1033` token=`Ġwere` score=`34` probability=`5.6756852e-14`
- id=`129760` token=`ĠÐ±ÑĭÐ»Ð°` score=`31.75` probability=`5.9821282e-15`
- id=`91612` token=`_was` score=`31.28125` probability=`3.7435202e-15`
- id=`26034` token=`Was` score=`30.25` probability=`1.3347932e-15`
- id=`37776` token=`ĠWAS` score=`29.90625` probability=`9.4651013e-16`
- Gold token `16`: score=`8.1875`, probability=`3.497776e-25` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`572` token=`Ġwas` score=`50.75` probability=`1` [selected:micd]
- id=`11` token=`,` score=`28.875` probability=`3.1608815e-10`
- id=`320` token=`Ġ(` score=`28.25` probability=`1.6918979e-10`
- id=`16123` token=`was` score=`28.25` probability=`1.6918979e-10`
- id=`1033` token=`Ġwere` score=`27.375` probability=`7.0528798e-11`
- id=`374` token=`Ġis` score=`27` probability=`4.8473687e-11`
- id=`128656` token=`ĠÐ±ÑĭÐ»Ð¾` score=`26.0625` probability=`1.8982569e-11`
- id=`220` token=`Ġ` score=`23.875` probability=`2.1297852e-12`
- id=`4102` token=`Âł` score=`23.375` probability=`1.29178e-12`
- id=`14804` token=`ĠWas` score=`22.5625` probability=`5.732239e-13`
- Gold token `16`: score=`10.75`, probability=`4.2483543e-18` (**not in top-k**)

### Decoding step 7

Selected: closed_book=`334` `**`; open_book=`4658` `Ġprobably`; cad=`3757` `ĠJohn`; micd=`4658` `Ġprobably`
Gold token: `15` `0`
#### z0 top-10 (score, probability)

- id=`4363` token=`Ġlikely` score=`36.25` probability=`0.56307176`
- id=`5326` token=`Ġwritten` score=`35.75` probability=`0.34152028`
- id=`1429` token=`Ġmost` score=`34` probability=`0.059347326`
- id=`35242` token=`Ġtraditionally` score=`33.5` probability=`0.035995973`
- id=`4658` token=`Ġprobably` score=`26.625` probability=`3.7194554e-05`
- id=`11585` token=`Ġbelieved` score=`25` probability=`7.3240419e-06`
- id=`13570` token=`Ġwidely` score=`25` probability=`7.3240419e-06`
- id=`66113` token=`Ġauthored` score=`24.5` probability=`4.442256e-06`
- id=`8789` token=`Ġgenerally` score=`23.75` probability=`2.0983731e-06`
- id=`3070` token=`Ġ**` score=`23.75` probability=`2.0983731e-06`
- Gold token `15`: score=`4.875`, probability=`1.3322152e-14` (**not in top-k**)

#### zp top-10 (score, probability)

- id=`4658` token=`Ġprobably` score=`47.75` probability=`0.99567069` [selected:open_book]
- id=`4363` token=`Ġlikely` score=`42.25` probability=`0.0040690785`
- id=`5326` token=`Ġwritten` score=`39.5` probability=`0.00026012749`
- id=`35448` token=`Ġpresumably` score=`30.875` probability=`4.6708545e-08`
- id=`54440` token=`probably` score=`30.625` probability=`3.6376652e-08`
- id=`34877` token=`Ġprobable` score=`29.375` probability=`1.0422085e-08`
- id=`1429` token=`Ġmost` score=`29` probability=`7.1629874e-09`
- id=`37154` token=`ĠProbably` score=`27.375` probability=`1.4104758e-09`
- id=`10767` token=`Ġpossibly` score=`26.5` probability=`5.8797381e-10`
- id=`3070` token=`Ġ**` score=`26.375` probability=`5.1888507e-10`
- Gold token `15`: score=`5.75`, probability=`5.7246308e-19` (**not in top-k**)

#### zm top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`41.25` probability=`0.81755504`
- id=`537` token=`Ġnot` score=`39.75` probability=`0.18242119`
- id=`264` token=`Ġa` score=`30.625` probability=`1.9867267e-05`
- id=`4363` token=`Ġlikely` score=`28.5` probability=`2.3728067e-06`
- id=`66113` token=`Ġauthored` score=`27.5` probability=`8.7290679e-07`
- id=`825` token=`Ġone` score=`26.75` probability=`4.1233197e-07`
- id=`3070` token=`Ġ**` score=`24.875` probability=`6.3233156e-08`
- id=`13214` token=`Ġoriginally` score=`24.375` probability=`3.8352848e-08`
- id=`4183` token=`ĠNOT` score=`24.125` probability=`2.9869228e-08`
- id=`13866` token=`Ġneither` score=`23.875` probability=`2.3262178e-08`
- Gold token `15`: score=`7.65625`, probability=`2.1034721e-15` (**not in top-k**)

#### zp_minus_z0 top-10 (score, probability)

- id=`4658` token=`Ġprobably` score=`21.125` probability=`0.98351542`
- id=`37154` token=`ĠProbably` score=`15.4375` probability=`0.0033322019`
- id=`34877` token=`Ġprobable` score=`15.25` probability=`0.0027624924`
- id=`54440` token=`probably` score=`15.0625` probability=`0.0022901866`
- id=`3566` token=`Ġprob` score=`14.875` probability=`0.0018986314`
- id=`10767` token=`Ġpossibly` score=`14.375` probability=`0.0011515782`
- id=`18927` token=`Ġprobability` score=`14.058594` probability=`0.00083922794`
- id=`25627` token=`ĠProb` score=`13.84375` probability=`0.00067697788`
- id=`92738` token=`.prob` score=`13.8125` probability=`0.00065614946`
- id=`20794` token=`_prob` score=`13.664062` probability=`0.00056563619`
- Gold token `15`: score=`0.875`, probability=`1.5787665e-09` (**not in top-k**)

#### zp_minus_zm top-10 (score, probability)

- id=`4658` token=`Ġprobably` score=`29.125` probability=`0.99209131`
- id=`54440` token=`probably` score=`23.625` probability=`0.0040544504`
- id=`37154` token=`ĠProbably` score=`23.25` probability=`0.0027865803`
- id=`34877` token=`Ġprobable` score=`22.25` probability=`0.0010251256`
- id=`10767` token=`Ġpossibly` score=`18.1875` probability=`1.763826e-05`
- id=`69453` token=`Probably` score=`17.65625` probability=`1.0368998e-05`
- id=`3566` token=`Ġprob` score=`17.09375` probability=`5.9080772e-06`
- id=`25627` token=`ĠProb` score=`16.265625` probability=`2.5810478e-06`
- id=`20794` token=`_prob` score=`15.710938` probability=`1.482171e-06`
- id=`74494` token=`(prob` score=`15.335938` probability=`1.0186803e-06`
- Gold token `15`: score=`-1.90625`, probability=`3.3101754e-14` (**not in top-k**)

#### CAD top-10 (score, probability)

- id=`4658` token=`Ġprobably` score=`68.875` probability=`1`
- id=`4363` token=`Ġlikely` score=`48.25` probability=`1.103256e-09`
- id=`54440` token=`probably` score=`45.6875` probability=`8.507397e-11`
- id=`34877` token=`Ġprobable` score=`44.625` probability=`2.9400777e-11`
- id=`5326` token=`Ġwritten` score=`43.25` probability=`7.4336807e-12`
- id=`37154` token=`ĠProbably` score=`42.8125` probability=`4.799545e-12`
- id=`10767` token=`Ġpossibly` score=`40.875` probability=`6.9144001e-13`
- id=`35448` token=`Ġpresumably` score=`40` probability=`2.8823508e-13`
- id=`3566` token=`Ġprob` score=`37.875` probability=`3.4424771e-14`
- id=`92738` token=`.prob` score=`37.0625` probability=`1.52759e-14`
- Gold token `15`: score=`6.625`, probability=`9.2292944e-28` (**not in top-k**)

#### MICD top-10 (score, probability)

- id=`4658` token=`Ġprobably` score=`55.75` probability=`0.99682681` [selected:micd]
- id=`4363` token=`Ġlikely` score=`50` probability=`0.0031726812`
- id=`1429` token=`Ġmost` score=`41.125` probability=`4.4367291e-07`
- id=`54440` token=`probably` score=`39.1875` probability=`6.3917143e-08`
- id=`34877` token=`Ġprobable` score=`36.375` probability=`3.8385228e-09`
- id=`37154` token=`ĠProbably` score=`35.1875` probability=`1.1706833e-09`
- id=`5326` token=`Ġwritten` score=`34` probability=`3.5703823e-10`
- id=`35448` token=`Ġpresumably` score=`33.625` probability=`2.4538855e-10`
- id=`11585` token=`Ġbelieved` score=`30.875` probability=`1.5687165e-11`
- id=`10767` token=`Ġpossibly` score=`30.3125` probability=`8.9382773e-12`
- Gold token `15`: score=`2.96875`, probability=`1.1912806e-23` (**not in top-k**)

### Decoding step 8

Selected: closed_book=`374` `Ġis`; open_book=`5326` `Ġwritten`; cad=`572` `Ġwas`; micd=`5326` `Ġwritten`
Gold token: null
#### z0 top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`44` probability=`0.99999941`
- id=`3070` token=`Ġ**` score=`29.375` probability=`4.4508499e-07`
- id=`23415` token=`Ġcomposed` score=`28.125` probability=`1.2751898e-07`
- id=`25569` token=`written` score=`24.5` probability=`3.3982658e-09`
- id=`66113` token=`Ġauthored` score=`24.375` probability=`2.9989591e-09`
- id=`4102` token=`Âł` score=`23.75` probability=`1.6052271e-09`
- id=`61443` token=`åĨĻ` score=`23.5` probability=`1.2501521e-09`
- id=`6139` token=`Ġwrote` score=`23.25` probability=`9.7361946e-10`
- id=`353` token=`Ġ*` score=`23.125` probability=`8.5921616e-10`
- id=`77697` token=`Ġpenned` score=`22.375` probability=`4.0586497e-10`

#### zp top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`57.5` probability=`1` [selected:open_book]
- id=`25569` token=`written` score=`31.5` probability=`5.109089e-12`
- id=`6139` token=`Ġwrote` score=`31.5` probability=`5.109089e-12`
- id=`3070` token=`Ġ**` score=`30` probability=`1.1399919e-12`
- id=`4378` token=`Ġwriting` score=`29.75` probability=`8.8782655e-13`
- id=`61443` token=`åĨĻ` score=`29.375` probability=`6.1019367e-13`
- id=`66283` token=`-written` score=`28.75` probability=`3.2661313e-13`
- id=`33891` token=`ĠWritten` score=`28.125` probability=`1.7482341e-13`
- id=`2107` token=`Ġwrit` score=`26.625` probability=`3.9008376e-14`
- id=`35624` token=`Written` score=`26.5` probability=`3.4424771e-14`

#### zm top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`32.75` probability=`0.99896316`
- id=`23415` token=`Ġcomposed` score=`25.75` probability=`0.00091093649`
- id=`537` token=`Ġnot` score=`23.375` probability=`8.4730292e-05`
- id=`66113` token=`Ġauthored` score=`21` probability=`7.8811449e-06`
- id=`77697` token=`Ġpenned` score=`20.75` probability=`6.1378418e-06`
- id=`6139` token=`Ġwrote` score=`20.5` probability=`4.780156e-06`
- id=`4652` token=`Ġpublished` score=`19.75` probability=`2.2579858e-06`
- id=`279` token=`Ġthe` score=`19.75` probability=`2.2579858e-06`
- id=`13214` token=`Ġoriginally` score=`19.5` probability=`1.7585211e-06`
- id=`3070` token=`Ġ**` score=`19.375` probability=`1.5518894e-06`

#### zp_minus_z0 top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`13.5` probability=`0.85202441`
- id=`151643` token=`<|endoftext|>` score=`8.375` probability=`0.0050663224`
- id=`6139` token=`Ġwrote` score=`8.25` probability=`0.0044710138`
- id=`4378` token=`Ġwriting` score=`8.25` probability=`0.0044710138`
- id=`128839` token=`Ġviáº¿t` score=`8` probability=`0.003482029`
- id=`66283` token=`-written` score=`7.625` probability=`0.0023931612`
- id=`10987` token=`Ġwinning` score=`7.3027344` probability=`0.001733859`
- id=`2374` token=`Ġwidth` score=`7.0625` probability=`0.0013635822`
- id=`10288` token=`Ġweapon` score=`7.015625` probability=`0.0013011392`
- id=`25569` token=`written` score=`7` probability=`0.0012809669`

#### zp_minus_zm top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`24.75` probability=`0.999949`
- id=`61443` token=`åĨĻ` score=`13.6875` probability=`1.5688996e-05`
- id=`66283` token=`-written` score=`13.6875` probability=`1.5688996e-05`
- id=`25569` token=`written` score=`13` probability=`7.8889225e-06`
- id=`4378` token=`Ġwriting` score=`12.5` probability=`4.7848733e-06`
- id=`107548` token=`åĨĻçļĦ` score=`11.1875` probability=`1.2878312e-06`
- id=`6139` token=`Ġwrote` score=`11` probability=`1.0676496e-06`
- id=`3070` token=`Ġ**` score=`10.625` probability=`7.3378409e-07`
- id=`128839` token=`Ġviáº¿t` score=`10.625` probability=`7.3378409e-07`
- id=`33891` token=`ĠWritten` score=`10.5` probability=`6.4756219e-07`

#### CAD top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`71` probability=`1`
- id=`6139` token=`Ġwrote` score=`39.75` probability=`2.6810039e-14`
- id=`25569` token=`written` score=`38.5` probability=`7.6812047e-15`
- id=`4378` token=`Ġwriting` score=`38` probability=`4.6588861e-15`
- id=`66283` token=`-written` score=`36.375` probability=`9.1738908e-16`
- id=`61443` token=`åĨĻ` score=`35.25` probability=`2.9783263e-16`
- id=`33891` token=`ĠWritten` score=`34.75` probability=`1.8064462e-16`
- id=`128839` token=`Ġviáº¿t` score=`32.25` probability=`1.4828213e-17`
- id=`35624` token=`Written` score=`31.875` probability=`1.0191272e-17`
- id=`2107` token=`Ġwrit` score=`31.75` probability=`8.993766e-18`

#### MICD top-10 (score, probability)

- id=`5326` token=`Ġwritten` score=`68.75` probability=`1` [selected:micd]
- id=`3070` token=`Ġ**` score=`40` probability=`3.2661313e-13`
- id=`25569` token=`written` score=`37.5` probability=`2.6810039e-14`
- id=`61443` token=`åĨĻ` score=`37.1875` probability=`1.9614643e-14`
- id=`66283` token=`-written` score=`34.8125` probability=`1.824446e-15`
- id=`6139` token=`Ġwrote` score=`34.25` probability=`1.039538e-15`
- id=`4378` token=`Ġwriting` score=`34` probability=`8.0959302e-16`
- id=`33891` token=`ĠWritten` score=`32` probability=`1.095665e-16`
- id=`4102` token=`Âł` score=`31.3125` probability=`5.5093496e-17`
- id=`35624` token=`Written` score=`31.125` probability=`4.5674113e-17`

### Decoding step 9

Selected: closed_book=`35242` `Ġtraditionally`; open_book=`304` `Ġin`; cad=`4658` `Ġprobably`; micd=`304` `Ġin`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2163` token=`Ġaround` score=`36.5` probability=`0.64241575`
- id=`304` token=`Ġin` score=`35.75` probability=`0.30345571`
- id=`1948` token=`Ġbetween` score=`33.75` probability=`0.041068265`
- id=`3070` token=`Ġ**` score=`32` probability=`0.0071365944`
- id=`35013` token=`Ġsometime` score=`30.75` probability=`0.0020446685`
- id=`3143` token=`Ġnear` score=`30.75` probability=`0.0020446685`
- id=`2337` token=`Ġduring` score=`30` probability=`0.00096583302`
- id=`8841` token=`Ġtoward` score=`29.75` probability=`0.00075219151`
- id=`4124` token=`Ġearly` score=`26.75` probability=`3.744941e-05`
- id=`19620` token=`Ġshortly` score=`26.5` probability=`2.916563e-05`

#### zp top-10 (score, probability)

- id=`304` token=`Ġin` score=`53.25` probability=`0.99999146` [selected:open_book]
- id=`2163` token=`Ġaround` score=`41.5` probability=`7.8892575e-06`
- id=`1948` token=`Ġbetween` score=`39` probability=`6.4758969e-07`
- id=`3070` token=`Ġ**` score=`33` probability=`1.6052143e-09`
- id=`2337` token=`Ġduring` score=`28.75` probability=`2.2897153e-11`
- id=`35013` token=`Ġsometime` score=`24` probability=`1.9809919e-13`
- id=`220` token=`Ġ` score=`23.875` probability=`1.7482192e-13`
- id=`53507` token=`Ġcirca` score=`23.5` probability=`1.2015323e-13`
- id=`5805` token=`ĠÐ²` score=`22.875` probability=`6.431339e-14`
- id=`911` token=`Ġabout` score=`22.625` probability=`5.0087319e-14`

#### zm top-10 (score, probability)

- id=`304` token=`Ġin` score=`31.375` probability=`0.76870647`
- id=`2163` token=`Ġaround` score=`29.875` probability=`0.1715216`
- id=`1948` token=`Ġbetween` score=`28.25` probability=`0.033774605`
- id=`2337` token=`Ġduring` score=`26.625` probability=`0.0066506141`
- id=`35013` token=`Ġsometime` score=`26.5` probability=`0.0058691464`
- id=`3143` token=`Ġnear` score=`26.25` probability=`0.0045708958`
- id=`553` token=`Ġby` score=`25.625` probability=`0.0024466242`
- id=`8841` token=`Ġtoward` score=`24.875` probability=`0.0011557034`
- id=`911` token=`Ġabout` score=`24.75` probability=`0.0010199047`
- id=`518` token=`Ġat` score=`24.5` probability=`0.00079430259`

#### zp_minus_z0 top-10 (score, probability)

- id=`304` token=`Ġin` score=`17.5` probability=`0.99046921`
- id=`77273` token=`ĠÙģÙĬ` score=`11.375` probability=`0.0021666426`
- id=`17430` token=`ĉin` score=`10.78125` probability=`0.0011965337`
- id=`124202` token=`à¹ĥà¸Ļ` score=`10.6875` probability=`0.0010894563`
- id=`5805` token=`ĠÐ²` score=`10.6875` probability=`0.0010894563`
- id=`18493` token=`åľ¨` score=`10.5` probability=`0.00090319101`
- id=`1858` token=`.in` score=`9.46875` probability=`0.00032204267`
- id=`18531` token=`ĠÃ®n` score=`8.5625` probability=`0.000130117`
- id=`108255` token=`åľ¨æ¸¸æĪıä¸Ń` score=`8.1484375` probability=`8.6002087e-05`
- id=`113100` token=`åľ¨å¹¿å·ŀ` score=`8.0703125` probability=`7.9538928e-05`

#### zp_minus_zm top-10 (score, probability)

- id=`304` token=`Ġin` score=`21.875` probability=`0.99987376`
- id=`2163` token=`Ġaround` score=`11.625` probability=`3.5353037e-05`
- id=`3070` token=`Ġ**` score=`11.375` probability=`2.7532973e-05`
- id=`18493` token=`åľ¨` score=`11.25` probability=`2.4297764e-05`
- id=`1948` token=`Ġbetween` score=`10.75` probability=`1.4737339e-05`
- id=`77273` token=`ĠÙģÙĬ` score=`10.5625` probability=`1.2217683e-05`
- id=`5805` token=`ĠÐ²` score=`9.5625` probability=`4.4946343e-06`
- id=`17430` token=`ĉin` score=`9.375` probability=`3.7261827e-06`
- id=`124202` token=`à¹ĥà¸Ļ` score=`8.6875` probability=`1.8736423e-06`
- id=`18531` token=`ĠÃ®n` score=`7.0625` probability=`3.6894205e-07`

#### CAD top-10 (score, probability)

- id=`304` token=`Ġin` score=`70.75` probability=`1`
- id=`2163` token=`Ġaround` score=`46.5` probability=`2.9400777e-11`
- id=`1948` token=`Ġbetween` score=`44.25` probability=`3.0988191e-12`
- id=`3070` token=`Ġ**` score=`34` probability=`1.095665e-16`
- id=`5805` token=`ĠÐ²` score=`33.5625` probability=`7.0741449e-17`
- id=`77273` token=`ĠÙģÙĬ` score=`32.875` probability=`3.5571035e-17`
- id=`18493` token=`åľ¨` score=`30` probability=`2.0067805e-18`
- id=`124202` token=`à¹ĥà¸Ļ` score=`28.8125` probability=`6.1203346e-19`
- id=`17430` token=`ĉin` score=`27.90625` probability=`2.4728387e-19`
- id=`2337` token=`Ġduring` score=`27.5` probability=`1.6472657e-19`

#### MICD top-10 (score, probability)

- id=`304` token=`Ġin` score=`57.625` probability=`0.99992251` [selected:micd]
- id=`2163` token=`Ġaround` score=`48.125` probability=`7.484603e-05`
- id=`1948` token=`Ġbetween` score=`44.5` probability=`1.9945791e-06`
- id=`3070` token=`Ġ**` score=`43.375` probability=`6.4754504e-07`
- id=`2337` token=`Ġduring` score=`32.125` probability=`8.422811e-12`
- id=`35013` token=`Ġsometime` score=`28.25` probability=`1.7480987e-13`
- id=`4102` token=`Âł` score=`25.8125` probability=`1.5274716e-14`
- id=`334` token=`**` score=`24.75` probability=`5.2788006e-15`
- id=`19454` token=`around` score=`24.75` probability=`5.2788006e-15`
- id=`353` token=`Ġ*` score=`24.5` probability=`4.111134e-15`

### Decoding step 10

Selected: closed_book=`29005` `Ġdated`; open_book=`68372` `ĠEph`; cad=`5326` `Ġwritten`; micd=`68372` `ĠEph`
Gold token: null
#### z0 top-10 (score, probability)

- id=`279` token=`Ġthe` score=`38.25` probability=`0.99976863`
- id=`3070` token=`Ġ**` score=`29.875` probability=`0.00023050652`
- id=`476` token=`Ġor` score=`23.625` probability=`4.4498227e-07`
- id=`911` token=`Ġabout` score=`22.75` probability=`1.8549621e-07`
- id=`353` token=`Ġ*` score=`21.875` probability=`7.7326324e-08`
- id=`2163` token=`Ġaround` score=`21.625` probability=`6.0221801e-08`
- id=`13187` token=`Ġapproximately` score=`20.875` probability=`2.8446765e-08`
- id=`264` token=`Ġa` score=`20.75` probability=`2.5104182e-08`
- id=`362` token=`ĠA` score=`19.875` probability=`1.046498e-08`
- id=`220` token=`Ġ` score=`19.625` probability=`8.1501346e-09`

#### zp top-10 (score, probability)

- id=`68372` token=`ĠEph` score=`47.5` probability=`0.999919` [selected:open_book]
- id=`3070` token=`Ġ**` score=`38` probability=`7.4845767e-05`
- id=`9630` token=`ĠAD` score=`35.5` probability=`6.1437147e-06`
- id=`279` token=`Ġthe` score=`29.25` probability=`1.1860159e-08`
- id=`43990` token=`ĠEF` score=`26` probability=`4.5986828e-10`
- id=`353` token=`Ġ*` score=`25.875` probability=`4.0583234e-10`
- id=`11020` token=`ĠEp` score=`23.75` probability=`4.8469761e-11`
- id=`220` token=`Ġ` score=`23.125` probability=`2.5943993e-11`
- id=`1808` token=`AD` score=`20.75` probability=`2.4131673e-12`
- id=`94089` token=`ĠEf` score=`20.75` probability=`2.4131673e-12`

#### zm top-10 (score, probability)

- id=`279` token=`Ġthe` score=`37.75` probability=`0.99995471`
- id=`911` token=`Ġabout` score=`27` probability=`2.1444437e-05`
- id=`476` token=`Ġor` score=`25.875` probability=`6.9619894e-06`
- id=`362` token=`ĠA` score=`25.5` probability=`4.7849007e-06`
- id=`3070` token=`Ġ**` score=`25.25` probability=`3.7264844e-06`
- id=`9630` token=`ĠAD` score=`24.625` probability=`1.9946434e-06`
- id=`264` token=`Ġa` score=`24.625` probability=`1.9946434e-06`
- id=`2163` token=`Ġaround` score=`24.5` probability=`1.7602666e-06`
- id=`13187` token=`Ġapproximately` score=`24` probability=`1.0676557e-06`
- id=`220` token=`Ġ` score=`23.875` probability=`9.4220281e-07`

#### zp_minus_z0 top-10 (score, probability)

- id=`68372` token=`ĠEph` score=`28.625` probability=`0.99488695`
- id=`43990` token=`ĠEF` score=`23.265625` probability=`0.0046797941`
- id=`94089` token=`ĠEf` score=`20.738953` probability=`0.00037403038`
- id=`79410` token=`_ef` score=`17.53125` probability=`1.5129317e-05`
- id=`19072` token=`ĠEP` score=`17.230469` probability=`1.1199321e-05`
- id=`97308` token=`ĠAph` score=`17.125` probability=`1.0078298e-05`
- id=`9630` token=`ĠAD` score=`16.75` probability=`6.9267061e-06`
- id=`68180` token=`ĠEpid` score=`15.390625` probability=`1.7789253e-06`
- id=`11020` token=`ĠEp` score=`15.3125` probability=`1.6452369e-06`
- id=`96880` token=`ĠEis` score=`15.09375` probability=`1.321985e-06`

#### zp_minus_zm top-10 (score, probability)

- id=`68372` token=`ĠEph` score=`25.75` probability=`0.99953324`
- id=`43990` token=`ĠEF` score=`17.8125` probability=`0.00035693143`
- id=`94089` token=`ĠEf` score=`15.96875` probability=`5.6474753e-05`
- id=`79410` token=`_ef` score=`14.78125` probability=`1.7223826e-05`
- id=`97308` token=`ĠAph` score=`13.71875` probability=`5.9523952e-06`
- id=`12476` token=`_ep` score=`13.546875` probability=`5.0124193e-06`
- id=`68180` token=`ĠEpid` score=`13.09375` probability=`3.1860875e-06`
- id=`19072` token=`ĠEP` score=`12.96875` probability=`2.8117124e-06`
- id=`3070` token=`Ġ**` score=`12.75` probability=`2.2592744e-06`
- id=`52194` token=`_EP` score=`12.533203` probability=`1.8189271e-06`

#### CAD top-10 (score, probability)

- id=`68372` token=`ĠEph` score=`76.125` probability=`1`
- id=`9630` token=`ĠAD` score=`52.25` probability=`4.2777879e-11`
- id=`43990` token=`ĠEF` score=`49.265625` probability=`2.1633244e-12`
- id=`3070` token=`Ġ**` score=`46.125` probability=`9.357623e-14`
- id=`94089` token=`ĠEf` score=`41.488953` probability=`9.0731012e-16`
- id=`11020` token=`ĠEp` score=`39.0625` probability=`8.0160564e-17`
- id=`97308` token=`ĠAph` score=`36.25` probability=`4.8140161e-18`
- id=`19072` token=`ĠEP` score=`35.355469` probability=`1.9679658e-18`
- id=`39367` token=`ĠEpic` score=`34.90625` probability=`1.2558111e-18`
- id=`68180` token=`ĠEpid` score=`34.515625` probability=`8.4972431e-19`

#### MICD top-10 (score, probability)

- id=`68372` token=`ĠEph` score=`44.625` probability=`0.880796` [selected:micd]
- id=`3070` token=`Ġ**` score=`42.625` probability=`0.11920278`
- id=`353` token=`Ġ*` score=`30.5` probability=`6.4634706e-07`
- id=`279` token=`Ġthe` score=`29.75` probability=`3.0531273e-07`
- id=`9630` token=`ĠAD` score=`29.625` probability=`2.6943754e-07`
- id=`4102` token=`Âł` score=`21` probability=`4.838026e-11`
- id=`43990` token=`ĠEF` score=`20.546875` probability=`3.0752364e-11`
- id=`11020` token=`ĠEp` score=`20.375` probability=`2.5896087e-11`
- id=`334` token=`**` score=`19.75` probability=`1.3861177e-11`
- id=`91204` token=`Ġ*"` score=`19.0625` probability=`6.9698373e-12`

### Decoding step 11

Selected: closed_book=`311` `Ġto`; open_book=`42393` `esus`; cad=`304` `Ġin`; micd=`42393` `esus`
Gold token: null
#### z0 top-10 (score, probability)

- id=`42393` token=`esus` score=`34.5` probability=`0.99987276`
- id=`29221` token=`esian` score=`25` probability=`7.4842306e-05`
- id=`288` token=`es` score=`24.625` probability=`5.1438314e-05`
- id=`956` token=`ra` score=`20.25` probability=`6.4751282e-07`
- id=`13774` token=`esis` score=`18.125` probability=`7.7334378e-08`
- id=`4458` token=`Ã¨` score=`18` probability=`6.8247349e-08`
- id=`4495` token=`edia` score=`17.25` probability=`3.2237765e-08`
- id=`5298` token=`etic` score=`17.125` probability=`2.8449728e-08`
- id=`28830` token=`eso` score=`17` probability=`2.5106797e-08`
- id=`291` token=`ed` score=`16.375` probability=`1.34387e-08`

#### zp top-10 (score, probability)

- id=`42393` token=`esus` score=`42.75` probability=`0.99999953` [selected:open_book]
- id=`288` token=`es` score=`28` probability=`3.9278617e-07`
- id=`13774` token=`esis` score=`26.25` probability=`6.8256001e-08`
- id=`433` token=`ess` score=`24` probability=`7.1941296e-09`
- id=`5397` token=`Ã©s` score=`22.5` probability=`1.6052273e-09`
- id=`33083` token=`esi` score=`22.125` probability=`1.1032555e-09`
- id=`29221` token=`esian` score=`21.875` probability=`8.5921625e-10`
- id=`22371` token=`esa` score=`21.375` probability=`5.21141e-10`
- id=`32240` token=`esar` score=`21.125` probability=`4.0586502e-10`
- id=`28830` token=`eso` score=`21` probability=`3.5817462e-10`

#### zm top-10 (score, probability)

- id=`42393` token=`esus` score=`34.5` probability=`0.99981694`
- id=`288` token=`es` score=`25.5` probability=`0.00012338721`
- id=`29221` token=`esian` score=`24.75` probability=`5.8283992e-05`
- id=`956` token=`ra` score=`20.625` probability=`9.42073e-07`
- id=`13774` token=`esis` score=`19.5` probability=`3.0584632e-07`
- id=`28830` token=`eso` score=`17.625` probability=`4.6903053e-08`
- id=`4458` token=`Ã¨` score=`16.625` probability=`1.7254669e-08`
- id=`5397` token=`Ã©s` score=`16.375` probability=`1.343795e-08`
- id=`291` token=`ed` score=`16.125` probability=`1.0465486e-08`
- id=`433` token=`ess` score=`15.75` probability=`7.1928161e-09`

#### zp_minus_z0 top-10 (score, probability)

- id=`33301` token=`uess` score=`14.625` probability=`0.11150345`
- id=`81300` token=`pees` score=`13.6875` probability=`0.043665378`
- id=`114148` token=`ä¿®ä¸º` score=`13.375` probability=`0.031946273`
- id=`67762` token=`Ã©rÃ©` score=`13.34375` probability=`0.03096339`
- id=`43962` token=`efs` score=`13` probability=`0.021956331`
- id=`54009` token=`kses` score=`12.953125` probability=`0.020950878`
- id=`41089` token=`__$` score=`12.75` probability=`0.017099608`
- id=`64870` token=`esses` score=`12.71875` probability=`0.016573508`
- id=`50103` token=`ĠCrus` score=`12.453125` probability=`0.01270735`
- id=`81748` token=`processors` score=`12.34375` probability=`0.011390795`

#### zp_minus_zm top-10 (score, probability)

- id=`33301` token=`uess` score=`15.5` probability=`0.11863477`
- id=`12491` token=`ç»` score=`14.625` probability=`0.049454332`
- id=`43962` token=`efs` score=`14.46875` probability=`0.042300531`
- id=`67762` token=`Ã©rÃ©` score=`14.34375` probability=`0.037330088`
- id=`114148` token=`ä¿®ä¸º` score=`14.3125` probability=`0.036181562`
- id=`118646` token=`æ°¨éħ¸` score=`13.632812` probability=`0.018335923`
- id=`147926` token=`ðŁĵĲ` score=`13.3125` probability=`0.013310453`
- id=`81300` token=`pees` score=`13.3125` probability=`0.013310453`
- id=`101681` token=`åŃ¦ä½į` score=`13.25` probability=`0.012504013`
- id=`41089` token=`__$` score=`13.1875` probability=`0.011746433`

#### CAD top-10 (score, probability)

- id=`42393` token=`esus` score=`51` probability=`0.99999991`
- id=`13774` token=`esis` score=`34.375` probability=`6.0235733e-08`
- id=`64870` token=`esses` score=`32.59375` probability=`1.0145353e-08`
- id=`433` token=`ess` score=`32.5` probability=`9.2374488e-09`
- id=`32240` token=`esar` score=`31.5625` probability=`3.6174369e-09`
- id=`288` token=`es` score=`31.375` probability=`2.9989605e-09`
- id=`22371` token=`esa` score=`31.125` probability=`2.3355928e-09`
- id=`83736` token=`eses` score=`31.0625` probability=`2.1940864e-09`
- id=`5397` token=`Ã©s` score=`30` probability=`7.5825597e-10`
- id=`33083` token=`esi` score=`29.375` probability=`4.0586518e-10`

#### MICD top-10 (score, probability)

- id=`42393` token=`esus` score=`42.75` probability=`0.99999981` [selected:micd]
- id=`288` token=`es` score=`27.125` probability=`1.6373768e-07`
- id=`13774` token=`esis` score=`24.875` probability=`1.7257825e-08`
- id=`433` token=`ess` score=`23.75` probability=`5.6027954e-09`
- id=`29221` token=`esian` score=`22.125` probability=`1.1032558e-09`
- id=`33083` token=`esi` score=`21.9375` probability=`9.146312e-10`
- id=`5397` token=`Ã©s` score=`21.125` probability=`4.0586514e-10`
- id=`3070` token=`Ġ**` score=`20.90625` probability=`3.261218e-10`
- id=`40830` token=`esium` score=`20.5` probability=`2.1724395e-10`
- id=`63376` token=`etus` score=`20.40625` probability=`1.9780287e-10`

### Decoding step 12

Selected: closed_book=`279` `Ġthe`; open_book=`1948` `Ġbetween`; cad=`68372` `ĠEph`; micd=`1948` `Ġbetween`
Gold token: null
#### z0 top-10 (score, probability)

- id=`2163` token=`Ġaround` score=`29.25` probability=`0.39949068`
- id=`11` token=`,` score=`28.875` probability=`0.27456566`
- id=`2337` token=`Ġduring` score=`28.625` probability=`0.21383195`
- id=`304` token=`Ġin` score=`27.875` probability=`0.10100706`
- id=`35013` token=`Ġsometime` score=`24.5` probability=`0.0034562716`
- id=`1948` token=`Ġbetween` score=`24.25` probability=`0.002691747`
- id=`8841` token=`Ġtoward` score=`24` probability=`0.0020963347`
- id=`3070` token=`Ġ**` score=`22.5` probability=`0.00046775549`
- id=`323` token=`Ġand` score=`22.25` probability=`0.00036428834`
- id=`553` token=`Ġby` score=`22.125` probability=`0.00032148333`

#### zp top-10 (score, probability)

- id=`1948` token=`Ġbetween` score=`43.75` probability=`0.79360941` [selected:open_book]
- id=`304` token=`Ġin` score=`42.25` probability=`0.17707819`
- id=`2163` token=`Ġaround` score=`40.25` probability=`0.023964928`
- id=`2337` token=`Ġduring` score=`38.75` probability=`0.0053472981`
- id=`3070` token=`Ġ**` score=`27.75` probability=`8.9308974e-08`
- id=`504` token=`Ġfrom` score=`27` probability=`4.2186572e-08`
- id=`35013` token=`Ġsometime` score=`26.25` probability=`1.9927526e-08`
- id=`9630` token=`ĠAD` score=`25` probability=`5.7093317e-09`
- id=`11` token=`,` score=`24.5` probability=`3.4628847e-09`
- id=`220` token=`Ġ` score=`24.5` probability=`3.4628847e-09`

#### zm top-10 (score, probability)

- id=`11` token=`,` score=`28.75` probability=`0.34608766`
- id=`304` token=`Ġin` score=`28.375` probability=`0.23786234`
- id=`2163` token=`Ġaround` score=`28.25` probability=`0.20991278`
- id=`2337` token=`Ġduring` score=`27.875` probability=`0.1442708`
- id=`553` token=`Ġby` score=`25.625` probability=`0.015206031`
- id=`1948` token=`Ġbetween` score=`25.5` probability=`0.013419275`
- id=`35013` token=`Ġsometime` score=`24.875` probability=`0.0071828203`
- id=`911` token=`Ġabout` score=`24.5` probability=`0.0049366754`
- id=`320` token=`Ġ(` score=`24.5` probability=`0.0049366754`
- id=`323` token=`Ġand` score=`23.875` probability=`0.0026424119`

#### zp_minus_z0 top-10 (score, probability)

- id=`1948` token=`Ġbetween` score=`19.5` probability=`0.99016896`
- id=`304` token=`Ġin` score=`14.375` probability=`0.0058877599`
- id=`101920` token=`ä¹ĭéĹ´` score=`12.53125` probability=`0.00093157889`
- id=`41867` token=`between` score=`12.375` probability=`0.00079682165`
- id=`27133` token=`ĠBetween` score=`12.15625` probability=`0.00064026418`
- id=`25477` token=`Between` score=`11.53125` probability=`0.00034270872`
- id=`104186` token=`ä¹ĭéĹ´çļĦ` score=`11.3125` probability=`0.00027537419`
- id=`2163` token=`Ġaround` score=`11` probability=`0.00020146806`
- id=`96383` token=`.between` score=`10.5` probability=`0.00012219656`
- id=`130724` token=`ĠÐ¼ÐµÐ¶Ð´Ñĥ` score=`10.3125` probability=`0.0001013045`

#### zp_minus_zm top-10 (score, probability)

- id=`1948` token=`Ġbetween` score=`18.25` probability=`0.98379651`
- id=`304` token=`Ġin` score=`13.875` probability=`0.01238417`
- id=`2163` token=`Ġaround` score=`12` probability=`0.001899174`
- id=`2337` token=`Ġduring` score=`10.875` probability=`0.00061657154`
- id=`101920` token=`ä¹ĭéĹ´` score=`10.75` probability=`0.00054412247`
- id=`41867` token=`between` score=`9.5625` probability=`0.00016594798`
- id=`3070` token=`Ġ**` score=`9.375` probability=`0.00013757571`
- id=`104186` token=`ä¹ĭéĹ´çļĦ` score=`9.21875` probability=`0.00011767474`
- id=`27133` token=`ĠBetween` score=`8.875` probability=`8.3443884e-05`
- id=`25477` token=`Between` score=`8.6875` probability=`6.9177409e-05`

#### CAD top-10 (score, probability)

- id=`1948` token=`Ġbetween` score=`63.25` probability=`0.99866828`
- id=`304` token=`Ġin` score=`56.625` probability=`0.0013250135`
- id=`2163` token=`Ġaround` score=`51.25` probability=`6.13603e-06`
- id=`2337` token=`Ġduring` score=`48.875` probability=`5.7073969e-07`
- id=`41867` token=`between` score=`36` probability=`1.4618292e-12`
- id=`504` token=`Ġfrom` score=`36` probability=`1.4618292e-12`
- id=`9630` token=`ĠAD` score=`33.75` probability=`1.5407566e-13`
- id=`3070` token=`Ġ**` score=`33` probability=`7.2780189e-14`
- id=`220` token=`Ġ` score=`32.375` probability=`3.8956428e-14`
- id=`27133` token=`ĠBetween` score=`32.28125` probability=`3.5470231e-14`

#### MICD top-10 (score, probability)

- id=`1948` token=`Ġbetween` score=`42.5` probability=`0.55288854` [selected:micd]
- id=`304` token=`Ġin` score=`41.75` probability=`0.26116605`
- id=`2163` token=`Ġaround` score=`41.25` probability=`0.15840522`
- id=`2337` token=`Ġduring` score=`39.5` probability=`0.027526699`
- id=`3070` token=`Ġ**` score=`31.875` probability=`1.3435651e-05`
- id=`35013` token=`Ġsometime` score=`25.875` probability=`3.3303649e-08`
- id=`504` token=`Ġfrom` score=`24.625` probability=`9.5416553e-09`
- id=`11` token=`,` score=`24.625` probability=`9.5416553e-09`
- id=`220` token=`Ġ` score=`21.875` probability=`6.0997762e-10`
- id=`518` token=`Ġat` score=`21.375` probability=`3.6997013e-10`

### Decoding step 13

Selected: closed_book=`3309` `Ġlate`; open_book=`9630` `ĠAD`; cad=`42393` `esus`; micd=`9630` `ĠAD`
Gold token: null
#### z0 top-10 (score, probability)

- id=`362` token=`ĠA` score=`31.25` probability=`0.3832678`
- id=`3070` token=`Ġ**` score=`31.25` probability=`0.3832678`
- id=`220` token=`Ġ` score=`30.375` probability=`0.15976979`
- id=`9630` token=`ĠAD` score=`29` probability=`0.040396129`
- id=`279` token=`Ġthe` score=`28.75` probability=`0.031460537`
- id=`353` token=`Ġ*` score=`25.5` probability=`0.0012198574`
- id=`264` token=`Ġa` score=`24.25` probability=`0.000349495`
- id=`13187` token=`Ġapproximately` score=`23.625` probability=`0.00018707119`
- id=`716` token=`Ġ_` score=`21.5` probability=`2.2342468e-05`
- id=`4102` token=`Âł` score=`21.25` probability=`1.7400331e-05`

#### zp top-10 (score, probability)

- id=`9630` token=`ĠAD` score=`52.5` probability=`0.99996399` [selected:open_book]
- id=`3070` token=`Ġ**` score=`42.25` probability=`3.5356228e-05`
- id=`279` token=`Ġthe` score=`38.25` probability=`6.475719e-07`
- id=`220` token=`Ġ` score=`33` probability=`3.3981455e-09`
- id=`362` token=`ĠA` score=`31.75` probability=`9.7358497e-10`
- id=`1808` token=`AD` score=`31.625` probability=`8.5918572e-10`
- id=`13187` token=`Ġapproximately` score=`30.375` probability=`2.4616083e-10`
- id=`22510` token=`_AD` score=`28` probability=`2.2896524e-11`
- id=`103449` token=`åħ¬åħĥ` score=`27.875` probability=`2.0206111e-11`
- id=`91872` token=`.AD` score=`27.375` probability=`1.2255626e-11`

#### zm top-10 (score, probability)

- id=`220` token=`Ġ` score=`30.25` probability=`0.37936136`
- id=`9630` token=`ĠAD` score=`30.125` probability=`0.33478522`
- id=`362` token=`ĠA` score=`29.75` probability=`0.23009429`
- id=`279` token=`Ġthe` score=`28.25` probability=`0.051340977`
- id=`264` token=`Ġa` score=`25.25` probability=`0.0025561167`
- id=`13187` token=`Ġapproximately` score=`23.875` probability=`0.00064628752`
- id=`911` token=`Ġabout` score=`23.25` probability=`0.00034593278`
- id=`26711` token=`ĠCE` score=`23` probability=`0.00026941272`
- id=`3070` token=`Ġ**` score=`22.875` probability=`0.00023775589`
- id=`993` token=`Ġad` score=`22.5` probability=`0.00016340707`

#### zp_minus_z0 top-10 (score, probability)

- id=`9630` token=`ĠAD` score=`23.5` probability=`0.99820544`
- id=`91872` token=`.AD` score=`16.75` probability=`0.0011687784`
- id=`22510` token=`_AD` score=`15.875` probability=`0.00048721933`
- id=`1808` token=`AD` score=`14.5` probability=`0.00012318834`
- id=`3070` token=`Ġ**` score=`11` probability=`3.7199655e-06`
- id=`151643` token=`<|endoftext|>` score=`9.6875` probability=`1.0012151e-06`
- id=`26234` token=`ĠAdams` score=`9.6875` probability=`1.0012151e-06`
- id=`10027` token=`_ad` score=`9.5625` probability=`8.8356924e-07`
- id=`98780` token=`ĉad` score=`9.5625` probability=`8.8356924e-07`
- id=`279` token=`Ġthe` score=`9.5` probability=`8.3003649e-07`

#### zp_minus_zm top-10 (score, probability)

- id=`9630` token=`ĠAD` score=`22.375` probability=`0.95165009`
- id=`3070` token=`Ġ**` score=`19.375` probability=`0.047379868`
- id=`91872` token=`.AD` score=`15.125` probability=`0.00067583752`
- id=`22510` token=`_AD` score=`14.0625` probability=`0.0002335632`
- id=`1808` token=`AD` score=`12.5` probability=`4.8957506e-05`
- id=`279` token=`Ġthe` score=`10` probability=`4.0186768e-06`
- id=`353` token=`Ġ*` score=`9.25` probability=`1.8982885e-06`
- id=`334` token=`**` score=`8.1875` probability=`6.5603095e-07`
- id=`36914` token=`Ġ**Ċ` score=`7.84375` probability=`4.651956e-07`
- id=`78325` token=`ĠADA` score=`7.6875` probability=`3.9790289e-07`

#### CAD top-10 (score, probability)

- id=`9630` token=`ĠAD` score=`76` probability=`1`
- id=`3070` token=`Ġ**` score=`53.25` probability=`1.3176514e-10`
- id=`279` token=`Ġthe` score=`47.75` probability=`5.3849402e-13`
- id=`1808` token=`AD` score=`46.125` probability=`1.0603576e-13`
- id=`91872` token=`.AD` score=`44.125` probability=`1.435038e-14`
- id=`22510` token=`_AD` score=`43.875` probability=`1.1176087e-14`
- id=`13187` token=`Ġapproximately` score=`37.125` probability=`1.3085852e-17`
- id=`220` token=`Ġ` score=`35.625` probability=`2.9198483e-18`
- id=`103449` token=`åħ¬åħĥ` score=`35.375` probability=`2.2739802e-18`
- id=`993` token=`Ġad` score=`33.75` probability=`4.4777324e-19`

#### MICD top-10 (score, probability)

- id=`9630` token=`ĠAD` score=`51.375` probability=`0.67917714` [selected:micd]
- id=`3070` token=`Ġ**` score=`50.625` probability=`0.32082057`
- id=`279` token=`Ġthe` score=`38.75` probability=`2.2336505e-06`
- id=`353` token=`Ġ*` score=`34.75` probability=`4.0910737e-08`
- id=`362` token=`ĠA` score=`33.25` probability=`9.1284192e-09`
- id=`220` token=`Ġ` score=`33.125` probability=`8.0558017e-09`
- id=`13187` token=`Ġapproximately` score=`30.125` probability=`4.0107475e-10`
- id=`1808` token=`AD` score=`29.625` probability=`2.4326413e-10`
- id=`103449` token=`åħ¬åħĥ` score=`27.875` probability=`4.2272968e-11`
- id=`22510` token=`_AD` score=`26.1875` probability=`7.8197127e-12`

### Decoding step 14

Selected: closed_book=`3070` `Ġ**`; open_book=`220` `Ġ`; cad=`1948` `Ġbetween`; micd=`220` `Ġ`
Gold token: null
#### z0 top-10 (score, probability)

- id=`220` token=`Ġ` score=`41` probability=`0.99995086`
- id=`3070` token=`Ġ**` score=`31` probability=`4.5397699e-05` [selected:closed_book]
- id=`4102` token=`Âł` score=`28.5` probability=`3.7264701e-06`
- id=`353` token=`Ġ*` score=`22.125` probability=`6.3484882e-09`
- id=`13` token=`.` score=`21.625` probability=`3.8505527e-09`
- id=`716` token=`Ġ_` score=`19.375` probability=`4.0584527e-10`
- id=`22` token=`7` score=`18.625` probability=`1.9170773e-10`
- id=`21` token=`6` score=`18.125` probability=`1.1627662e-10`
- id=`23` token=`8` score=`18.125` probability=`1.1627662e-10`
- id=`17091` token=`ĠÂł` score=`18` probability=`1.0261375e-10`

#### zp top-10 (score, probability)

- id=`220` token=`Ġ` score=`48.5` probability=`0.99999999` [selected:open_book]
- id=`3070` token=`Ġ**` score=`30.375` probability=`1.344041e-08`
- id=`4102` token=`Âł` score=`22.5` probability=`5.109089e-12`
- id=`378` token=`âĢ` score=`19.75` probability=`3.2661313e-13`
- id=`400` token=`Ġ$` score=`19.25` probability=`1.9810088e-13`
- id=`353` token=`Ġ*` score=`19.25` probability=`1.9810088e-13`
- id=`24` token=`9` score=`17.375` probability=`3.0379753e-14`
- id=`13` token=`.` score=`16.625` probability=`1.4350379e-14`
- id=`27194` token=`&nbsp` score=`16.5` probability=`1.2664165e-14`
- id=`1304` token=`Ġ__` score=`15.6875` probability=`5.6196893e-15`

#### zm top-10 (score, probability)

- id=`220` token=`Ġ` score=`35.5` probability=`0.99999712`
- id=`4102` token=`Âł` score=`22.125` probability=`1.5534957e-06`
- id=`13` token=`.` score=`21.375` probability=`7.338194e-07`
- id=`21` token=`6` score=`20.125` probability=`2.1024278e-07`
- id=`22` token=`7` score=`19.625` probability=`1.2751869e-07`
- id=`3070` token=`Ġ**` score=`19` probability=`6.8255837e-08`
- id=`23` token=`8` score=`18.875` probability=`6.0235565e-08`
- id=`24` token=`9` score=`18.375` probability=`3.6534717e-08`
- id=`20` token=`5` score=`17.5` probability=`1.5229936e-08`
- id=`378` token=`âĢ` score=`17.375` probability=`1.3440371e-08`

#### zp_minus_z0 top-10 (score, probability)

- id=`42541` token=`Ġninth` score=`9.171875` probability=`0.10726657`
- id=`85758` token=`ĠNinth` score=`7.78125` probability=`0.02670076`
- id=`220` token=`Ġ` score=`7.5` probability=`0.020154791`
- id=`6122` token=`ĠSeptember` score=`7.46875` probability=`0.019534693`
- id=`108751` token=`ç¬¬ä¹Ŀ` score=`7.2265625` probability=`0.015332956`
- id=`151643` token=`<|endoftext|>` score=`6.96875` probability=`0.01184839`
- id=`85536` token=`Ġdung` score=`6.078125` probability=`0.0048625696`
- id=`33887` token=`udit` score=`5.96875` probability=`0.0043587792`
- id=`121997` token=`çĻŀ` score=`5.6875` probability=`0.0032901792`
- id=`76793` token=`emplates` score=`5.5625` probability=`0.0029035729`

#### zp_minus_zm top-10 (score, probability)

- id=`220` token=`Ġ` score=`13` probability=`0.82877055`
- id=`3070` token=`Ġ**` score=`11.375` probability=`0.1631946`
- id=`151643` token=`<|endoftext|>` score=`5.46875` probability=`0.00044427717`
- id=`6122` token=`ĠSeptember` score=`5.03125` probability=`0.0002868469`
- id=`353` token=`Ġ*` score=`4.4375` probability=`0.0001584119`
- id=`400` token=`Ġ$` score=`4.375` probability=`0.00014881421`
- id=`51146` token=`Ġ/*#__` score=`3.8125` probability=`8.4791781e-05`
- id=`42541` token=`Ġninth` score=`3.8125` probability=`8.4791781e-05`
- id=`9846` token=`uplic` score=`3.140625` probability=`4.3307404e-05`
- id=`108751` token=`ç¬¬ä¹Ŀ` score=`3.0234375` probability=`3.8518403e-05`

#### CAD top-10 (score, probability)

- id=`220` token=`Ġ` score=`56` probability=`1`
- id=`3070` token=`Ġ**` score=`29.75` probability=`3.9789625e-12`
- id=`400` token=`Ġ$` score=`23.8125` probability=`1.0498962e-14`
- id=`378` token=`âĢ` score=`21.625` probability=`1.1779509e-15`
- id=`151643` token=`<|endoftext|>` score=`18.65625` probability=`6.0508368e-17`
- id=`6122` token=`ĠSeptember` score=`18.03125` probability=`3.2387796e-17`
- id=`24` token=`9` score=`17.75` probability=`2.4447591e-17`
- id=`256` token=`ĠĠ` score=`17.1875` probability=`1.3929817e-17`
- id=`77876` token=`Ġninety` score=`16.875` probability=`1.0191272e-17`
- id=`4102` token=`Âł` score=`16.5` probability=`7.004352e-18`

#### MICD top-10 (score, probability)

- id=`220` token=`Ġ` score=`54` probability=`0.99999106` [selected:micd]
- id=`3070` token=`Ġ**` score=`42.375` probability=`8.9396963e-06`
- id=`4102` token=`Âł` score=`28.875` probability=`1.2255958e-11`
- id=`353` token=`Ġ*` score=`26.5625` probability=`1.2135042e-12`
- id=`378` token=`âĢ` score=`20.25` probability=`2.2006823e-15`
- id=`716` token=`Ġ_` score=`19.1875` probability=`7.6053546e-16`
- id=`400` token=`Ġ$` score=`19.0625` probability=`6.7117019e-16`
- id=`334` token=`**` score=`18.875` probability=`5.5641963e-16`
- id=`1304` token=`Ġ__` score=`18.75` probability=`4.910386e-16`
- id=`17160` token=`Ġ***` score=`18.4375` probability=`3.5925151e-16`

## Fact-only aggregate counts

| Comparison | Count |
|---|---:|
| `micd` final answer string differs from Open-book | 252 |
| `micd` corrects an Open-book contains_answer=False sample | 19 |
| `micd` makes an Open-book contains_answer=True sample false | 29 |
| `cad` final answer string differs from Open-book | 259 |
| `cad` corrects an Open-book contains_answer=False sample | 34 |
| `cad` makes an Open-book contains_answer=True sample false | 29 |

Representative availability: A: open_book contains_answer=True, MICD=False=29; B: open_book=False, MICD=True=19; C: open_book=True, CAD=True, MICD=False=17; D: closed_book=False, open_book=True, CAD=True, MICD=True=31.