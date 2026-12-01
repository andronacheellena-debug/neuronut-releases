# 00 · Context și verificarea faptelor de pornire

Verificat la 1 decembrie 2026 prin căutare web. Etichete: **[VERIFICAT]** = confirmat de mai multe surse sau de o sursă primară; **[PARȚIAL]** = confirmat, dar cu nuanțe sau doar din surse secundare; **[DIVERGENT]** = sursele nu se potrivesc; **[NEVERIFICAT]** = nu am găsit confirmare.

Atenție la limită: mare parte din ce am găsit sunt surse secundare (bloguri, agregatoare de știri). Paginile primare le-am văzut doar ca rezultate de căutare, nu le-am citit integral.

## Fapte din setul de pornire

| # | Afirmația din setul de pornire | Stare | Ce am găsit |
|---|---|---|---|
| 1 | 20 nov. 2026: Alpöge (Anthropic) anunță demonstrația RH și GRH, găsită cu Claude, publicată în Lean, 175.187 de fișiere, circa 17 milioane de linii | **[VERIFICAT]** | Pagina Univ. Waterloo și mai multe surse confirmă data, cifrele și faptul că nu a fost publicat un articol, ci doar codul Lean. O scanare a fișierelor nu găsește `sorry`, `admit`, `axiom` sau `native_decide`. |
| 2 | 21 nov.: Lean FRO și Mathlib Initiative au verificat și au „încredere deplină” | **[PARȚIAL]** | Declarația comună din 21 nov. certifică enunțul și demonstrația pentru ipoteza clasică. Verificări independente (Andrew Sutherland, MIT) acoperă și GRH, dar rularea „Comparator” completă pe exportul original apare ca „în curs”. Formularea „încredere deplină” n-am putut-o confirma literal. |
| 3 | 25 nov.: Sernau publică o variantă mult mai scurtă (circa 300.000 de linii) | **[CORECTAT]** | Sunt două ediții: una „compactă” de circa 76.000 de linii și una „lizibilă” de circa 300.000. Cifra de 300.000 e deci doar jumătate din imagine. **Atenție, cifre contradictorii:** agentul de cercetare pentru ipoteza 1 a găsit, din alte rezumate, 112.827 și 477.124 de linii. Nu am putut citi depozitul primar, deci cifrele exacte rămân **neverificate**; sigur e doar că există variante de câteva sute de mii de linii sau mai puțin. Depozitul declară că a trecut doar verificări automate și că nu există încă revizuire matematică umană completă. |
| 4 | 27 nov.: schiță de 45 de pagini | **[PARȚIAL]** | Există un „outline” de 45 de pagini, datat 27 nov., găzduit la Waterloo. Unele părți sunt demonstrate integral, altele doar schițate, iar două estimări pentru caractere Dirichlet sunt luate din literatură. |
| 5 | „Încă nu există o explicație completă pe care s-o poată citi un om” | **[NUANȚAT]** | Există și un text separat care explică argumentul special pentru funcția zeta (`zeta-paper`, cu versiunea v2). Deci formularea trebuie schimbată: există explicații parțiale și o schiță, dar nu o demonstrație validată de comunitate. |
| 6 | Acceptarea oficială nu e stabilită | **[VERIFICAT]** | Nu am găsit referate de la reviste sau o poziție colectivă a comunității. De urmărit: răspunsurile teoreticienilor numerelor. |
| 7 | Aug. 2026: de la circa 42% la 67,2% zerouri dovedite pe linia critică | **[PARȚIAL]** | Surse secundare dau 41,6% → 67,25% (sau „peste două treimi”). Un preprint atribuie rezultatul lui Alpöge și Furman, împreună cu Claude. Sursele nu se potrivesc dacă rezultatul vorbește despre zerouri „simple și pe linie” sau doar „pe linie”. |
| 8 | Anthropic a scris că nu se aștepta ca acele tehnici să ducă la demonstrarea RH | **[NEVERIFICAT]** | N-am citit pagina `anthropic.com/research/riemann-zeta`. Nu repet afirmația ca fapt până n-o văd în sursa primară. |
| 9 | 6 oct. 2026: OpenAI anunță ipoteza cvasi-Riemann (zerouri cu partea reală între 1/12 și 11/12) | **[DIVERGENT]** | Data (6 oct.) se confirmă. Dar o sursă dă rezultatul principal ca „niciun zerou cu partea reală peste 7/8”, iar banda 1/12–11/12 apare ca argument separat, mai scurt. Quanta (19 oct.) și Science confirmă că e o variantă mai slabă decât RH. Un preprint de critică notează că cel puțin 3 din cele 722 de manuscrise ale lotului au fost deja retrase pentru erori de calcul. |
| 10 | Quanta Magazine, 19.10.2026 | **[VERIFICAT]** | Articolul „AI Proved the Quasi-Riemann Hypothesis. What Happens Now?” există, datat 19 oct. Citat: Lichtman (Stanford) îl numește „cea mai semnificativă realizare AI-pentru-matematică de până acum, la mare distanță”. |

## Ce trebuie reținut pentru restul studiului

1. **Lecția de metodă:** chiar în materialul de pornire se vede problema studiului. Eu însumi, ca AI, am găsit cifre care diferă între surse (300.000 vs 76.000 de linii; 7/8 vs 1/12–11/12) și nu am putut citi sursele primare. Un om aflat în aceeași situație ar fi nevoit să *aibă încredere* într-o sursă.
2. **Un risc de interpretare:** o verificare Lean confirmă că demonstrația respectă enunțul formalizat, nu că enunțul formalizat înseamnă exact ce credem. (Sursa: nota unui rezultat de căutare; ideea e standard în verificarea formală. Se reia la ipoteza 1.)
3. **Dependențe între AI-uri:** rezultatul „nelansat” (OpenAI, un model intern; Anthropic, un Claude nelansat) înseamnă că oamenii judecă o capacitate pe care n-o pot testa singuri.

## Surse folosite în această verificare

- Alpöge/Claude proof of the GRH (Waterloo): https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (primar/găzduire)
- Outline de 45 de pagini: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf (primar)
- Explicația pentru zeta: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf (primar)
- Depozitul Sernau: https://github.com/lsernau/grh-lean (primar)
- Scientific American, mesaj privind pretenția: https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/ (secundar)
- Quanta, 19.10.2026: https://www.quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019/ (secundar, de calitate)
- Science: https://www.science.org/content/article/ai-edges-closer-solving-riemann-hypothesis-one-math-s-hardest-problems (secundar)
- Preprint 2611.31915 (zerouri pe linia critică): https://arxiv.org/html/2611.31915 (primar)
- Preprint 2608.13637: https://arxiv.org/pdf/2608.13637 (primar)
- Notă critică 2610.20058: https://arxiv.org/pdf/2610.20058 (primar)
- Agregatoare folosite doar ca indicii: kingy.ai, officechai.com, DataCamp, riemannhypothesissolved.com (secundar, de verificat)
