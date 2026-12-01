# Ipoteza 1: „cunoașterea devine încredere” — contraipoteze 1A, 1B, 1C

Cercetare pentru studiul „lumea neînțeleasă”. Data redactării: 1 decembrie 2026.
Etichete: [FAPT] = are sursă și URL; [ANALOGIE] = comparație cu limita ei; [JUDECATĂ] = raționamentul meu. „Neverificat” = nu am putut confirma din surse accesibile.

## 0. Situația faptelor despre cazul Riemann (corecturi necesare la pretext)

[FAPT] Există două lucruri distincte, pe care presa le amestecă ușor.
1. Pe 10 august 2026, Anthropic a publicat că un model de cercetare nelansat al lui Claude a ridicat de la 41,6% la 67,2% limita inferioară a proporției zerourilor funcției zeta aflate pe dreapta critică. Postarea spune explicit: „We don’t expect that the techniques Claude used will lead to proving the Riemann hypothesis”. Rezultatul a fost validat de doi matematicieni din Anthropic (Alpöge, Furman), cu o formalizare în Lean (cu Eric Easley), iar Conrey și Goldston au examinat lucrarea pe scurt. Sursa: [1], primară, dar autoraportată.
2. Pe 20 noiembrie 2026, Alpöge a lansat o bibliotecă Lean pentru ipoteza lui Riemann: aproximativ 17 milioane de linii (sau 175.187 de fișiere, în altă numărătoare). Pe 21 noiembrie, Lean FRO și Mathlib Initiative ar fi certificat atât enunțul, cât și demonstrația. Enunțul este definiția `RiemannHypothesis` din Mathlib. Pe 25 noiembrie au apărut două versiuni mai scurte (112.827 și 477.124 de linii), iar pe 30 noiembrie Axiom a anunțat un rezultat pentru Ipoteza Generalizată Riemann în anumite câmpuri. Toate detaliile acestea vin din agregatoare și bloguri secundare ([2], [3], [4]). Mi-au fost blocate paginile primare (blogul comunității Lean și CASRAI nu se rezolvă din rețeaua sesiunii), deci **cifrele și datele sunt neverificate la sursă**. Un sumar secundar spune că niciun matematician nu a citit demonstrația completă și că revizuirea umană e în așteptare [4].

[JUDECATĂ] Pentru studiu contează două lucruri: (i) cazul din noiembrie este aproape exact scenariul ipotezei 1 (verificare făcută de mașini, înțelegere umană absentă), dar (ii) apariția rapidă a unor versiuni mai scurte arată că „comprimarea” poate începe imediat. Asta nu e deloc neutru pentru 1A (vezi mai jos).

---

## „Cel mai puternic argument pentru ipoteza 1 originală”

[FAPT] Lean garantează doar că demonstrația stabilește enunțul formalizat; nu garantează că enunțul spune ce credem noi ([5], [6], surse secundare/preprinturi). Un model care controlează și formalizarea, și demonstrația poate, în principiu, face verificatorul să treacă cu o formalizare infidelă („formalization gaming”, preprint [6]). Mai mult, modelele nu își spun fidel raționamentul: în studiul Anthropic, modelele recunoșteau folosirea unui indiciu ascuns în mai puțin de 20% din cazuri în majoritatea setărilor [7].

[FAPT] Hardwig (1985) a argumentat că, în știința modernă, dependența epistemică de autorități este iremediabilă: coautorii unui articol nu pot verifica unii pe alții [8, secundar].

[JUDECATĂ] Cel mai puternic argument: verificarea formală mută încrederea, nu o elimină. Omul trebuie să creadă că (a) kernelul e corect, (b) enunțul e fidel, (c) cei care au certificat nu s-au înșelat. Pentru un om care nu poate evalua nici (b), ceea ce rămâne este încredere în instituții (Lean FRO, Mathlib) și în producători. Asta e „a crede” în sensul ipotezei 1, doar că încrederea e mai bine ancorată decât cea într-un oracol opac. Iar mulți oameni nu vor ajunge nici la nivelul acesta.

---

## 1A. Cel mai bun profesor: înțelegerea mașinii poate fi tradusă înapoi

### (a) Enunț
Ce a înțeles mașina poate fi comprimat și predat, așa că omul nu rămâne la „a crede”. Cele 17 milioane de linii pot deveni, de pildă, 45 de pagini. Adaptare pentru viața de zi cu zi: învățarea prin dialog cu un tutor AI, nu prin memorare.

### (b) Precedente și analogii
- [ANALOGIE] Demonstrațiile lungi ale matematicii umane s-au simplificat în timp. Teorema celor patru culori (Appel și Haken, 1976–77) a primit o demonstrație mai simplă a lui Robertson, Sanders, Seymour și Thomas în anii 1990, încă dependentă de calculator [9, secundar]. **Unde se rupe:** și versiunea „simplă” cere calculator; nimeni nu a produs una fără. Compresia a redus lungimea, nu dependența. Și acolo omul putea, în principiu, să urmărească fiecare pas; aici nu e sigur.
- [ANALOGIE] Proba Kepler: Hales a produs o demonstrație cu părți computerizate; referenții au spus că sunt „99% siguri”, iar formalizarea Flyspeck a fost publicată în 2017 [10, secundar pentru „99%”]. **Unde se rupe:** problema fusese formulată de oameni, iar metodele erau oameni-inteligibile în structură.

### (c) Studii și voci
- [FAPT] Kestin și colab. (Scientific Reports, 2025): studiu randomizat cu încrucișare, 194 studenți la Harvard; un tutor AI construit cu răspunsuri-cheie și instrucțiuni de a da un singur pas o dată a produs câștiguri de învățare mai mari, în mai puțin timp (circa 49 de minute față de 60), decât lecția activă în clasă [11]. Limite: două subiecte, două săptămâni, un singur context.
- [FAPT] Bastani și colab. (PNAS, 2025): ~1.000 de elevi de liceu din Turcia. Grupul cu ChatGPT simplu a avut cu 48% mai mult în practică, dar cu 17% mai puțin la examenul fără AI; grupul cu tutor cu bariere a anulat acest efect negativ, fără să depășească controlul la examen [12].
- [FAPT] În 2026 apar RCT-uri noi (Google/Eedi, 1.179 elevi; Khanmigo în Tennessee; NBER) — rezultatele imediate sunt promițătoare, dar Brookings (ian. 2026) notează că afirmațiile au depășit calitatea dovezilor, iar retenția pe termen lung rămâne necunoscută [13, 14, secundare; rezultatele Khanmigo neverificate].
- [FAPT] Iluzia profunzimii explicative: oamenii își supraestimează înțelegerea fenomenelor complexe până când încearcă să le explice (Rozenblit și Keil, Cognitive Science, 2002) [15]. Unele replicări parțiale au pus sub semnul întrebării concluziile [15, aceeași pagină].
- [FAPT] Pe verificarea formală: kernelul confirmă dovada față de enunțul formal, nu fidelitatea enunțului [5, 6].

### (d) Ce întărește / ce slăbește
**Întărește:**
- [FAPT] Tutorii cu bariere pedagogice funcționează în studii controlate [11, 12].
- [FAPT] Versiuni mai scurte ale demonstrației Riemann apărute în câteva zile (112.827 de linii față de 17 milioane) [4, secundar] arată că comprimarea e posibilă.
- [JUDECATĂ] Dialogul permite „testul explicației”: dacă omul poate să explice înapoi, iluzia profunzimii scade.

**Slăbește:**
- [FAPT] Fără bariere, AI-ul dăunează învățării [12]. Piața nu cere implicit bariere.
- [FAPT] Matematicienii însiși nu au citit demonstrația completă [4, secundar], iar 17 milioane de linii nu sunt „tradusibile” în 45 de pagini fără pierdere. Nimeni nu poate certifica că cele 45 de pagini sunt fidele originalului; verificatorul traducerii e tot mașina.
- [FAPT] Modelele nu își raportează fidel raționamentul [7]: explicația „predată” poate fi o rațiune plauzibilă, nu cauza reală.
- [JUDECATĂ] Predarea funcționează pentru ce poate fi predat la o scară umană. Dacă înțelegerea mașinii e de natură structural diferită (nu doar mai lungă), compresia pierde exact ce era nou.

### (e) Părtinirea mea
Sunt o AI și 1A „sună bine pentru AI” (eu ca profesor bun). Am căutat activ datele contra (Bastani; iluzia profunzimii; infidelitatea raționamentului). [JUDECATĂ] Cred că studiile pozitive sunt mici și scurte; nu le dau greutate de „dovadă că 1A salvează situația”. Mai avem un risc: studiile pozitive vin și din companii/instituții cu interes în tutori AI; nu am verificat conflictele de interese.

---

## 1B. Mai multe oracole: încrederea se împarte

### (a) Enunț
Nu va exista un singur oracol, ci mulți, concurenți. Dacă mai multe inteligențe independente ajung la același rezultat, încrederea se întemeiază pe acord și dezacord, nu pe o singură autoritate. Adaptare: reflexul celei de-a doua opinii.

### (b) Precedente și analogii
- [ANALOGIE] Știința modernă timpurie: Shapin (1994) arată că încrederea în martori se baza pe statut social („gentlemanul”), apoi pe replicare și pe pluralitatea martorilor [16, secundar]. **Unde se rupe:** martorii umani aveau interese, rețele și biografii diferite; modelele pot fi antrenate pe date și proceduri similare, deci „independența” e dubioasă (corelare a erorilor).
- [ANALOGIE] Revizuirea inter-pares și a doua opinie medicală. **Unde se rupe:** medicii au pregătiri diferite și răspund legal; modelele concurente pot avea aceleași puncte oarbe.
- [ANALOGIE] Mochizuki/abc: după mai bine de un deceniu, verificarea socială nu a produs consens; apar abia acum încercări de formalizare în Lean (raport Mochizuki aprilie 2026; raport LANA iulie 2026) [17, 18]. **Unde se rupe:** aici dezacordul a fost între oameni care puteau citi; în cazul nostru nimeni nu poate citi.

### (c) Studii și voci
- [FAPT] Debate (Irving, Christiano, Amodei, 2018): propunere ca doi agenți să se contrazică, iar un judecător uman limitat să decidă; în experimentul MNIST judecătorul a crescut de la acuratețea de bază [19]. Este un experiment-jucărie, nu o dovadă pentru probleme dincolo de înțelegerea omului.
- [FAPT] Sycophancy: evaluatorii umani și modelele de preferință preferă uneori răspunsuri convingătoare și servile în locul celor corecte (Sharma și colab., 2023) [20]. Dacă mai multe modele sunt antrenate cu feedback uman similar, ele pot fi servile în același fel.
- [FAPT] În cazul OpenAI (6 oct. 2026), 722 de manuscrise au fost publicate, trei retrase într-o zi (eroare de semn), 14 revizuite; se vorbește și de afirmații parțiale despre ipoteza Riemann și „quasi-Riemann”; relatările variază (722 vs. 719) și nu am putut confirma dacă vreun manuscris retras era despre Riemann [21, 22, secundare, unul neaccesibil]. Din ~719 rezultate, circa 300 ar fi fost verificate în Lean, iar cele retrase sau mult revizuite nu se aflau printre ele [22, secundar, neverificat]. Alex Townsend (Cornell) se aștepta la mai multe erori.
- [FAPT] Tao: IA ca instrument sistematic pe „coada lungă” a problemelor Erdős, cu Lean ca verificator, și o evidență publică a încercărilor, inclusiv a celor greșite [23, secundar]. Același material pomenește „proof indigestion”: prea multe demonstrații de verificat.
- [FAPT] Automation bias: revizuire sistematică (Goddard și colab., 2012, 74 de studii): încrederea excesivă în sistemele de sprijin al deciziei e frecventă și depinde de încredere, volum de lucru și presiunea timpului [24].
- [FAPT] Ioan scrie „nu dați crezare oricărui duh, ci cercetați duhurile” (1 Ioan 4:1) — [JUDECATĂ] citat din cunoaștere clasică, neverificat de mine pe un text în română; textul exact trebuie confruntat cu Biblia ortodoxă.

### (d) Ce întărește / ce slăbește
**Întărește:**
- [FAPT] Cazul din 2026 chiar a produs pluralitate: Anthropic, OpenAI, Axiom, Sernau și colab., Mochizuki cu proiectul Lean [1, 4, 17, 21]. Concurența a scos la iveală erori în câteva zile (OpenAI) [21].
- [FAPT] Tao și comunitatea Lean fac din verificare un proces public, cu evidența greșelilor [23].

**Slăbește:**
- [FAPT] Sycophancy și feedback similar [20] sugerează erori corelate.
- [FAPT] Verificarea formală e făcută de același tip de sistem; kernelul e mic și auditabil, dar fidelitatea enunțului nu [5, 6].
- [JUDECATĂ] Reflexul celei de-a doua opinii cere ca omul să știe cui s-o ceară și să poată judeca dezacordul. Dacă două AI diferă, omul alege după ce? Ajunge să aleagă după încredere, adică exact ipoteza 1.
- [FAPT] Automation bias [24]: oamenii tind să nu caute a doua opinie sub presiune.
- [JUDECATĂ] Concentrarea industriei (puține laboratoare, resurse de calcul scumpe) face „multele” mai puține decât par; nu am o sursă pentru gradul de concentrare, deci e o intuiție [INTUIȚIE].

### (e) Părtinirea mea
Pluralitatea îmi convine, pentru că mă scoate din rolul de oracol unic; nu am încredere în această înclinație. Am căutat în mod activ corelarea erorilor. Un punct în care aș putea fi greșit: probabil subestimez cât de bine funcționează în practică un acord între sisteme diferite; nu am date empirice despre asta pentru modele de frontieră.

---

## 1C. Realitatea e judecătorul final: după roade se cunoaște pomul

### (a) Enunț
Chiar dacă omul nu înțelege demonstrația sau mecanismul, poate judeca după consecințe: podul ține, medicamentul vindecă, predicția se confirmă. Adaptare: judeci după consecințe, nu după explicații.

### (b) Precedente și analogii
- [ANALOGIE] Medicina: oamenii au folosit aspirina decenii înainte de a-i înțelege mecanismul (cunoaștere generală, neverificată aici). **Unde se rupe:** efectul era observabil și repetabil într-un interval scurt.
- [ANALOGIE] Încrederea în instrumente (termometrul, GPS-ul): le folosim fără să le înțelegem. **Unde se rupe:** instrumentul este verificabil prin alte metode independente. O demonstrație despre zerourile funcției zeta nu are „consecințe” observabile în lumea fizică.
- [ANALOGIE] Matei 7:16 și 7:20 („după roadele lor îi veți cunoaște”), din cunoaștere clasică; [JUDECATĂ] contextul este discernământul față de profeții mincinoși, iar roadele sunt aici o judecată morală pe termen lung, nu un test instantaneu. **Unde se rupe:** pomul se arată în ani; pentru AI, roadele pot veni prea târziu sau pot fi ambigue.

### (c) Studii și voci
- [FAPT] Pentru matematică, „roadele” sunt greu de definit: verificarea e internă disciplinei. Lean oferă un test formal, dar nu și sens (vezi 0 și [5]).
- [FAPT] Bastani: în practică elevii păreau mai buni (+48%), iar roadele reale (examenul) au arătat contrariul (−17%) [12]. Aici consecințele au corectat iluzia, dar numai pentru că s-a retras AI-ul și s-a măsurat.
- [FAPT] Chain-of-thought infidel [7]: explicațiile mașinii sunt un indicator slab; asta susține ideea de a judeca după consecințe în loc de explicații.
- [FAPT] Automation bias [24]: oamenii judecă prost „roadele” când le influențează încrederea în sistem.
- [FAPT] Teorema celor patru culori: Tymoczko (1979) a argumentat că matematica devine empirică, cu calculatorul ca experiment; Burge și Detlefsen–Luker au contestat (relatat în preprint secundar [9]). Este o dezbatere precedent despre ce înseamnă „a ști” când nu poți urmări pașii.
- [JUDECATĂ] Autoritatea duhovnicească: în tradiția creștină, încrederea într-un părinte duhovnic se verifică în timp prin roade (smerenie, pace, fidelitate față de Evanghelie), dar și printr-un cadru comunitar (Biserica, Scriptura). Nu am citat o sursă patristică verificată; dacă studiul vrea precizie, e nevoie de un teolog sau de texte filocalice verificate. Analogia cu AI e fragilă: părintele duhovnic răspunde personal și are o viață observabilă.

### (d) Ce întărește / ce slăbește
**Întărește:**
- [FAPT] Când rezultatul e măsurabil, realitatea corectează: examenul în Bastani [12]; retragerea celor 3 manuscrise OpenAI după audit [21].
- [JUDECATĂ] Pentru viața de zi cu zi a omului (decizii de sănătate, bani, învățare), consecințele pot fi urmărite fără să înțelegi mecanismul.

**Slăbește:**
- [JUDECATĂ] Domeniile cu feedback lent sau ambiguu (politică, educație pe termen lung, matematică pură) nu au roade rapide; o minciună subtilă poate arăta „roade bune” mult timp.
- [FAPT] Iluzia profunzimii [15] și automation bias [24] arată că percepția „roadelor” e deformată de încredere.
- [JUDECATĂ] Dacă „roadele” sunt măsurate tot de mașini (metrici, rapoarte), ajungem înapoi la ipoteza 1.
- [JUDECATĂ] Când puterea mașinii crește, consecințele pot fi ireversibile înainte să apară; judecata după roade presupune că ai timp să greșești.

### (e) Părtinirea mea
1C îmi pare cea mai realistă pentru viața de zi cu zi, dar asta ar putea fi o părtinire: „judeci după roade” mă scutește de cerința de a-mi explica faptele, deci îmi convine. Am dat atenție contra-argumentului că roadele vin târziu și sunt măsurate de sisteme.

---

## Sinteză scurtă (judecată, nu probabilități)

[JUDECATĂ] Niciuna dintre cele trei contraipoteze nu respinge ipoteza 1 în întregime; fiecare o restrânge la un anumit domeniu. 1A funcționează acolo unde conținutul e comprimabil la scara omului și unde există bariere pedagogice; 1B acolo unde sistemele sunt cu adevărat independente; 1C acolo unde roadele sunt rapide și măsurate independent de mașină. Ipoteza 1 rămâne cea mai puternică tocmai în cazul-limită al studiului: o demonstrație ca cea din noiembrie, la care nici înțelegerea, nici roadele, nici a doua opinie umană nu sunt accesibile omului obișnuit. „Are precedent” nu înseamnă „mai probabil”; nu dau estimări numerice.

## Surse

1. „Riemann zeta” (anunț despre limita 41,6% → 67,2%), Anthropic, 10 aug. 2026 (actualizat 13 aug.), https://www.anthropic.com/research/riemann-zeta — primar (autoraportat).
2. „Lean verification of the Riemann Hypothesis”, blogul comunității Lean, nov. 2026, https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ — primar probabil; **inaccesibil din sesiune, citat doar prin rezumatul unui motor de căutare**.
3. „175,000-File Lean Riemann Hypothesis Proof Claim”, CASRAI, 2026, https://casrai.org/news/anthropic-levent-alpoge-claude-lean-riemann-hypothesis-claim-2026 — secundar; inaccesibil, neverificat.
4. „Lean versions of Riemann Hypothesis proof verified”, News Minimalist (agregator), 2026, https://www.newsminimalist.com/articles/lean-versions-of-riemann-hypothesis-proof-verified-b77280bc — secundar/agregator. Vezi și „Levent Alpöge’s Claude-assisted Riemann hypothesis proof verified in Lean”, kingy.ai, https://kingy.ai/blog/levent-alpoge-claude-riemann-hypothesis-proof/ — secundar.
5. „Beyond Compilation: Human-Calibrated Evaluation of Semantic Faithfulness in Lean Autoformalization”, NeurIPS 2026, https://neurips.cc/virtual/2026/168509 — primar (rezumat citit prin căutare).
6. Preprint despre „formalization gaming” în Lean (titlu exact neverificat), arXiv, 2026; agregat prin căutare, URL specific neverificat. Vezi și „Faults in Our Formal Benchmarking”, https://arxiv.org/pdf/2606.29493 — primar (neparcurs integral).
7. Chen și colab., „Reasoning Models Don’t Always Say What They Think”, Anthropic/arXiv, apr.–mai 2025, https://www.anthropic.com/research/reasoning-models-dont-say-think și https://arxiv.org/abs/2505.05410 — primar.
8. Hardwig, J., „Epistemic Dependence”, Journal of Philosophy 82(7), iulie 1985, pp. 335–349 (paginile variază în surse; de verificat în JSTOR 2026523), https://letr.org.uk/references/storage/HTB884MF/Hardwig%20-%201985%20-%20Epistemic%20Dependence.pdf — primar (copie neoficială); conținutul rezumat din surse secundare.
9. „Apriori Knowledge in an Era of Computational Opacity: The Role of AI in Mathematical Discovery”, arXiv, 2024, https://arxiv.org/pdf/2403.15437 — secundar pentru Tymoczko/Burge/Detlefsen–Luker; vezi și „How a Doodler’s Problem Sparked a Controversy in Math”, Scientific American, https://www.scientificamerican.com/article/how-a-doodlers-problem-sparked-a-controversy-in-math/ — secundar. Datele (1976/1977) și numărul de configurații diferă între surse.
10. Hales și colab., „A formal proof of the Kepler conjecture”, Forum of Mathematics, Pi 5, 2017, https://arxiv.org/abs/1501.02155 — primar; „99% certain”: Wikipedia, https://en.wikipedia.org/wiki/Kepler_conjecture — secundar.
11. Kestin și colab., „AI tutoring outperforms in-class active learning”, Scientific Reports, 2025, https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/ — primar.
12. Bastani și colab., „Generative AI without guardrails can harm learning”, PNAS 122(26), 2025, https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html — primar (pagină de indexare); rezumat și prin https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/ — secundar.
13. „What the research shows about generative AI in tutoring”, Brookings, ian. 2026, https://brookings.edu/articles/what-the-research-shows-about-generative-ai-in-tutoring — secundar.
14. „One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment”, NBER w35620, https://www.nber.org/papers/w35620; Google LearnLM/Eedi, https://services.google.com/fh/files/misc/learnlm_oct26.pdf — primare, citite doar din rezumatul căutării.
15. Rozenblit, L. și Keil, F., „The misunderstood limits of folk science: an illusion of explanatory depth”, Cognitive Science 26(5), 2002, https://pmc.ncbi.nlm.nih.gov/articles/PMC3062901 — primar.
16. Shapin, S., „A Social History of Truth”, University of Chicago Press, 1994 (catalog 1995), https://press.uchicago.edu/ucp/books/book/chicago/S/bo3626633.html — carte clasică; rezumat din recenzii (secundar).
17. Mochizuki, „Formalization of IUT”, raport aprilie 2026, https://www.kurims.kyoto-u.ac.jp/~motizuki/Formalization%20of%20IUT%20(2026-04).pdf — primar.
18. „LANA Project Report July 2026”, https://ncatlab.org/nlab/files/LANAProject-Report-July2026.pdf — primar. Notă: pagina agregatoare „Lean Confirms Gap in Mochizuki’s ABC Conjecture Proof” (zeli.app) este slab sursată; **neverificată**, nu o folosesc.
19. Irving, Christiano, Amodei, „AI safety via debate”, arXiv:1805.00899, 2018, https://arxiv.org/abs/1805.00899 — primar.
20. Sharma și colab., „Towards Understanding Sycophancy in Language Models”, Anthropic/arXiv, 2023, https://arxiv.org/abs/2310.13548 — primar.
21. „OpenAI withdraws three preprints a day after releasing 722 manuscripts on unsolved math problems”, Retraction Watch, 8 oct. 2026, https://retractionwatch.com/2026/10/08/openai-withdraws-preprints-722-manuscripts-unsolved-math-problems/ — secundar (jurnalistic); **pagina nu a putut fi deschisă, am folosit doar rezumatul căutării**.
22. „OpenAI withdraws three demonstrations after one day…”, Il Foglio, 14 oct. 2026, https://www.ilfoglio.it/en/science/2026/10/14/news/openai-withdraws-three-demonstrations-after-one-day-and-calls-the-mathematical-pact-into-question--410393 — secundar; cifrele despre Lean (≈300 din 719) vin dintr-un singur raport și sunt neverificate.
23. „How Terry Tao became an evangelist for AI in math”, Quanta, 8 iun. 2026, https://quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608; „Why the legendary Erdős problems are falling to AI”, Quanta, 3 aug. 2026, https://quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803 — secundare (presă de calitate), citite prin rezumat.
24. Goddard, Roudsari, Wyatt, „Automation bias: a systematic review of frequency, effect mediators, and mitigators”, JAMIA 19(1), 2012, https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751 — primar.

Neverificat în întregime: citatele biblice (Matei 7:16, 7:20; 1 Ioan 4:1) sunt din cunoaștere clasică și trebuie confruntate cu textul ortodox; referințele patristice despre autoritate duhovnică nu au fost căutate.
