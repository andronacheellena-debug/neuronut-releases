# 00 · Fenomenul: demonstrația ipotezei lui Riemann făcută cu Claude

Data redactării: 1 decembrie 2026. Statut: **Pasul 1, ciornă verificată parțial** (vezi „Cât de solidă e verificarea" mai jos).

Convenție de lectură: fiecare afirmație e etichetată **[FAPT]**, **[ANALOGIE]** sau **[JUDECATĂ]**. La fapte, nivelul de verificare:
- **[P]** = pagină primară citită direct în această sesiune;
- **[S]** = raportat de mai multe surse secundare, citit prin rezumate de căutare, nu direct;
- **[N]** = neverificat sau contradictoriu între surse.

---

## 1. Cât de solidă e verificarea (citiți întâi)

Rețeaua sesiunii a blocat Wikipedia, pagina Waterloo, Quanta, IEEE Spectrum, Scientific American, Nature, Science. Am putut citi direct doar pagina Anthropic din august. Restul vine din rezumate de căutare, deci **cifrele exacte și citatele de mai jos trebuie reverificate pe sursele primare înainte de publicare**.

Corecții la datele din brief (cele marcate cu ⚠ nu corespund exact surselor găsite):

| Din brief | Ce arată sursele | Eticheta |
|---|---|---|
| „circa 42%" → 67,2% (august) | Pagina Anthropic spune **41,6%** → **67,2%** | [P] |
| Schița de 45 de pagini de Luke Sernau, 27.11 ⚠ | Rezumatele de căutare atribuie ghidul de 45 de pagini lui **Michael Rubinstein** (Waterloo); Sernau a făcut varianta condensată | [S], contradicție cu brief-ul |
| Varianta Sernau „circa 300.000 de linii" | Două ediții: **~300.000 de linii** („lizibilă") și **~76.000** („compactă"); depozit `lsernau/grh-lean` | [S] |
| „Washington Post 20.11.2026" | Nu am găsit URL-ul; nu pot confirma articolul | [N] |
| „Anthropic a scris că nu se aștepta ca acele tehnici să ducă la demonstrare" | Confirmat verbatim: „We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis." (10.08.2026, actualizat 13.08) | [P] |
| OpenAI, 6.10.2026, ipoteza cvasi-Riemann | Confirmat ca existență în mai multe surse (Quanta 19.10.2026); data exactă de 6.10 neconfirmată; **nu am găsit nicio retragere de articole** (un rezumat anterior pomenea „3 articole retrase": neconfirmat, nu îl folosesc) | [S] / [N] |

---

## 2. Cronologie

| Data | Eveniment | Etichetă |
|---|---|---|
| 10.08.2026 | Anthropic publică o notă: o versiune de cercetare nelansată a lui Claude ridică limita inferioară a proporției zerourilor funcției zeta aflate pe linia critică de la 41,6% la 67,2%. Două sesiuni Claude Code, ~31 milioane de tokeni de ieșire; prima încercare: 650 de idei, toate eșuate; a doua: ~1,5 zile, ~60 de subagenți, ~2.400 de comenzi shell. Formalizare Lean de Eric Easley. Verificat de Alpöge și Furman (Anthropic); examinat de Brian Conrey și Dan Goldston. | FAPT [P] |
| 13.08.2026 | Actualizare cu o lucrare Claude revizuită. | FAPT [P] |
| 06.10.2026 | OpenAI anunță o demonstrație a ipotezei cvasi-Riemann; critici privind publicarea prin bloguri și rețele sociale în loc de lucrări academice; modelul nu e deschis testării externe. Experții consideră în general corectă varianta scurtă, neverificată formal. | FAPT [S] |
| 17.11.2026 | Anthropic: „Claude solves two open problems in the physics of black holes" (titlu văzut, articol necitit). | FAPT [P] (doar titlul) |
| **20.11.2026** | Levent Alpöge (Anthropic) anunță demonstrația RH și GRH pentru funcții L Dirichlet, găsită cu Claude în ~6 săptămâni, publicată în Lean: **175.187 de fișiere, ~17 milioane de linii** (o sursă dă 17,4 milioane). Nota inițială: 4 pagini. | FAPT [S] |
| **21.11.2026** | Lean FRO și Mathlib Initiative certifică formularea și demonstrația clasicei RH; fișier „challenge" care importă doar Mathlib confirmă că enunțul corespunde definiției Mathlib; demonstrația trece de nucleul Lean și de verificatori independenți. | FAPT [S] |
| ~21-23.11 | Andrew Sutherland (MIT): toate cele 175.187 de module compilate fără erori (Lean/Mathlib 4.33.1), verificări și pentru GRH. O rulare completă end-to-end era încă „în curs" la 23.11 într-o sursă. Reconstrucție sandbox cu același hash SHA-256. | FAPT [S] |
| 25.11.2026 | Luke Sernau (Anthropic) publică varianta scurtă: ~300.000 de linii (lizibilă) / ~76.000 (compactă). | FAPT [S] |
| ~27.11.2026 | Ghid/schiță de 45 de pagini (atribuit lui Michael Rubinstein, Waterloo). | FAPT [S], autor disputat față de brief |
| 30.11.2026 | Brief-ul: nicio explicație completă citibilă de oameni; acceptare oficială nestabilită. Coroborat de Science (estimare „ani" până la lizibilitate) și Futurism. | FAPT [S] |

---

## 3. Ce e confirmat și ce e disputat

**Confirmat (consens în sursele găsite):**
1. Demonstrația formală există și trece de nucleul Lean și de verificatori multipli. [S]
2. Enunțul formalizat corespunde definiției standard din Mathlib (verificare făcută de comunități independente de Anthropic). [S]
3. Nu există încă o explicație la scara unui om; mai multe surse spun asta explicit. [S]
4. Titluri de presă: „The AI Riemann hypothesis proof is true, independent mathematicians confirm" (Scientific American), „Mathematicians astounded by AI and human-written proofs" (Nature). Notă: titlul „Scientific American" spune „almost certainly true" în URL, „is true" în titlu: nuanță de reverificat. [S]

**Disputat sau nestabilit:**
1. **Acceptarea comunității matematice.** Fără revizuire de către colegi sau publicare în revistă. [S]
2. **Înțelegerea.** Granville și Radziwiłł critică lipsa de claritate; Maynard se așteaptă ca rezultatul să fie corect; Sarnak: victorie a colaborării om-AI, dar ar numi-o „teoremă" abia după verificare umană, și își exprimă îngrijorarea față de monopolizarea teoremelor de companiile de AI; Buzzard: nimeni nu înțelege încă ce arată demonstrația, respinge ideea că matematicienii devin redundanți; Tao: prima impresie că strategia folosește „toată puterea" programului Langlands și geometriei aritmetice, fără verificare proprie. **Toate citatele sunt din rezumate secundare, de reverificat.** [S]
3. **Rolul exact al lui Claude și al lui Alpöge.** Cadrările variază („om și Claude", „a descoperit Claude"). Nepreluat într-o formulare unică în surse. [N]
4. **Declarația Anthropic.** Un rezumat de căutare nota absența unei declarații Anthropic la 22.11; nu pot ști ce s-a schimbat de atunci. [N]
5. **Detalii tehnice divergente** între surse (17 vs 17,4 milioane de linii; „250.000 de pagini" e o glumă a lui Alpöge). [S]

**Zgomot de eliminat:** postarea virală „45.000 de pagini" privește P = NP, nu acest rezultat; site-uri tip `riemannhypothesisclaude.org` și bloguri agregatoare nu sunt surse primare.

---

## 4. Reacții pe categorii (stare la 1.12.2026)

| Categorie | Ce am găsit | Lacună |
|---|---|---|
| Matematicieni | Vezi 3.2. Spectru: entuziasm prudent (Maynard, Sarnak), critică de lizibilitate (Granville, Radziwiłł), amânarea judecății (Tao, Buzzard). | Citate primare lipsă; niciun sondaj al comunității |
| Presă | Acoperire largă: Nature, Science, Scientific American, Al Jazeera (21.11), Futurism, bloguri tehnice. Cadrări divergente: „demonstrat" vs „revendicat" vs „nimeni nu o poate citi". | Nu am măsurat volumul de acoperire |
| Public | Nicio dată de sondaj găsită. | **Lacună majoră** (Google Trends, sondaje) |
| Instituții | Lean FRO și Mathlib Initiative: certificare tehnică. Clay Institute: o singură sursă (36kr) spune că problema rămâne listată activ. | Reglementare: nimic găsit; premiul Clay: regulile cer publicare și 2 ani de acceptare [de verificat] |
| Piețe | O căutare directă nu a găsit nicio legătură între RH și mișcări de piață sau reglementare. Impactul pe criptografie se discută de ani și e considerat practic neglijabil pentru RH în sine. | Absența dovezilor, nu dovada absenței |

---

## 5. Ce face fenomenul fără precedent (ipoteză de lucru, testată)

**H-P1. Adevăr certificat de mașină înainte să fie înțeles de oameni.**
- [FAPT] În acest caz, certificarea formală precede înțelegerea umană, iar sursele o spun explicit.
- [ANALOGIE] Teorema celor patru culori (1976) a avut o structură similară, dar acolo oamenii înțelegeau strategia și doar cazurile erau verificate de calculator; aici nici strategia nu e transparentă. Analogia se rupe la scară (17 milioane de linii) și la identitatea problemei.
- [JUDECATĂ] „Fără precedent" e justificat pentru **această combinație** (problemă iconică + certificare formală + înțelegere absentă), nu pentru fiecare element luat separat. Dovezi formale lungi au existat (Kepler/Flyspeck, Feit-Thompson).
- Nuanță: certificarea Lean garantează corectitudinea logică față de enunț; nu garantează că enunțul formalizat captează intenția. Acest risc a fost tratat prin fișierul „challenge" confirmat de Mathlib. [S]

**H-P2. Meritul și paternitatea.**
- [FAPT] Alpöge se prezintă ca autor împreună cu Claude; Anthropic e angajatorul; Sarnak își exprimă îngrijorarea privind monopolizarea. [S]
- [JUDECATĂ] Premiile și instituțiile actuale (Clay, medalii) nu au un cadru pentru un co-autor non-uman. Aceasta e probabil cea mai concretă nouă tensiune instituțională din următoarele 24 de luni.

**H-P3. Viteza.**
- [FAPT] August 2026: „nu ne așteptăm" ca tehnicile să ducă la RH [P]. Noiembrie: s-a întâmplat. Octombrie: OpenAI pe cvasi-Riemann [S].
- [JUDECATĂ, cu avertisment] Cadrarea „nici creatorii n-au anticipat" e puternică narativ. Dar „tehnicile din august nu duc la RH" nu înseamnă „nu ne așteptăm la nicio demonstrație": Anthropic a vorbit despre acele tehnici, nu despre rezultatul final. **Nu folosim cadrarea „au fost luați prin surprindere" în prognoze fără sursă.**

---

## 6. Ce am găsit surprinzător

1. Pagina Anthropic din august documentează că **o persoană non-matematician a declanșat** încercarea („take a real stab"), iar din 650 de idei inițiale niciuna nu a mers: procesul real a semănat cu muncă iterativă, nu cu un moment de geniu.
2. Brief-ul și sursele diferă la 3 detalii (autorul schiței, 41,6% vs 42%, retragerile OpenAI): verificarea a schimbat deja textul.
3. **Zero date publice de opinie** despre reacția populației generale: tocmai ce contează pentru Pasul 2 e cel mai puțin documentat.

## 7. Unde datele sunt slabe

- Citate exacte ale matematicienilor (doar prin rezumate).
- Absența oricărui sondaj/Trends post-20.11.
- Statutul formal la Clay și în reviste.
- Lista rolurilor (cine a făcut ce, om vs Claude).
- Reacțiile din Europa de Est (zero acoperire găsită).

## 8. Avertisment de poziție (regula 6)

Sunt un model Claude și prognozez reacții la un rezultat obținut cu Claude. Riscuri de înclinare pe care le urmăresc activ în pașii următori:
1. să subestimez disputa, deoarece verificarea formală sună „definitiv";
2. să exagerez adopția benefică și adaptarea sănătoasă;
3. să tratez surse apropiate Anthropic (blog, pagina de cercetare) ca neutre;
4. să subpondere scenariul de respingere. Îl construiesc explicit în Pasul 8, cu probabilitate nu sub un prag minim justificat.
