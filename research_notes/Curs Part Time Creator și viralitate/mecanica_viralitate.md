# Mecanica viralității în short-form video (TikTok, Reels, YouTube Shorts) — note de cercetare, nov 2026

Metodologie / limitări (important pentru report writer): domeniile tiktok.com (transparency), buffer.com, socialmediatoday.com au fost blocate pentru WebFetch în sesiune (getaddrinfo ENOTFOUND). Toate informațiile de mai jos provin din rezultatele WebSearch (titluri, snippet-uri, rezumate), NU din citirea integrală a paginilor. Cifrele sunt atribuite sursei care le raportează; unde o sursă e vendor/blog, e marcat. Link-urile video apar în rezultate de căutare, dar conținutul lor NU a fost vizionat.

## 1. Ce spun sursele oficiale despre semnalele de ranking (TikTok, Instagram, YouTube)

### Takeaway
Platformele confirmă oficial doar categorii de semnale, nu ponderi: TikTok (interacțiuni, informații video, setări cont/dispozitiv), Instagram (Mosseri: watch time, likes per reach, sends per reach), YouTube (metrica "Viewed vs Swiped away"/"Stayed to watch"). Ponderile exacte, mărimea lotului de test și pragurile de retenție NU sunt publice.

### Cited Findings
- TikTok: sistemul estimează cât de probabil este ca utilizatorul să interacționeze cu fiecare video; cele cu estimările cele mai mari ajung în feed. Semnale: interacțiuni (videouri vizionate, terminate ("finished"), apreciate, sărite), informații despre video, setări de cont/dispozitiv — [TikTok Transparency](https://www.tiktok.com/transparency/recommendation-system/?lang=hi); [TikTok Newsroom 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- TikTok spune că factorii sunt "weighted based on their value to a user" și că reevaluează periodic factorii și ponderile (deci ponderi nepublicate și variabile) — [TikTok Newsroom](https://newsroom.tiktok.com/how-tiktok-recommends-videos-for-you?lang=en)
- TikTok aplică diversitate (videouri consecutive verificate pentru similaritate), conținutul trebuie să treacă moderarea; utilizatorii noi primesc inițial un feed general de videouri populare — [TikTok Transparency](https://www.tiktok.com/transparency/recommendation-system/?lang=hi); [Social Media Today](https://www.socialmediatoday.com/news/how-TikToks-algorithm-works-as-explained-by-TikTok/580153/)
- Formularea exactă "watched in full" nu a fost găsită pe pagina oficială; cea mai apropiată este "finished". "Completion rate = factor #1" apare doar în bloguri terțe (ex. Sendible) — [Sendible](https://www.sendible.com/insights/how-does-tiktok-algorithm-work)
- Instagram / Mosseri: a numit watch time, likes per reach și sends per reach drept semnale principale; watch time contează cel mai mult, în special la Reels; likes per reach contează mai mult pentru conținutul văzut de followeri, sends per reach mai mult pentru non-followeri — [Buffer, Instagram algorithm 2026](https://buffer.com/resources//instagram-algorithms/); [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- Mosseri despre sends: "out of all the people who saw your video... how many of them sent it to a friend in a DM"; a spus că sends per reach corelează mai mult cu reach-ul total decât orice altceva, în experiența lui — [Search Engine Journal](https://searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389); [Social Media Today](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/716540/)
- Instagram oficial: Reels funcționează ca Explore — se strâng candidați, apoi se ordonează după cât de interesant pare pentru spectator (activitatea spectatorului, interacțiuni anterioare cu postatorul, semnale despre reel, popularitatea postatorului) — [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained)
- Instagram oficial: un reel nou e arătat mai întâi unui set mic de non-followeri estimați ca interesați; cele care performează ajung progresiv la audiențe mai largi, independent de numărul de followeri — [Instagram Creators](https://creators.instagram.com/blog/helping-creators-of-all-sizes-break-through)
- Instagram oficial: conținutul original primește prioritate; conturile care repostează în mare parte sunt excluse din suprafețele de recomandare; eligibilitate recuperabilă pe fereastră de 30 de zile — [Instagram Creators, originality](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram); [Instagram Help](https://help.instagram.com/1800814370401535/)
- Instagram: reels până la 3 minute eligibile pentru suprafețe non-follower (ian 2025) — [Instagram Creators](https://creators.instagram.com/blog/the-latest-with-instagram) (conflict: o altă sursă terță spune până la 20 min, neverificat — [SocialPilot](https://www.socialpilot.co/blog/instagram-reels-algorithm))
- Instagram "Trial Reels": arăți reel-ul întâi non-followerilor, înainte de followeri — [Instagram Creators](https://creators.instagram.com/blog/instagram-trial-reels)
- Instagram a adăugat metrica "View Rate" (procentul de followeri și non-followeri care continuă după primele 3 secunde) — [TechCrunch, ian 2025](https://techcrunch.com/2025/01/29/instagram-gives-creators-more-insight-into-their-reels-performance). Nu există declarație primară Mosseri că pragul de 3 secunde este semnal de ranking.
- YouTube Shorts: Studio arată "Shown in feed" și procentul "Viewed vs Swiped away" (redenumit "Stayed to watch" în Help: procentul de afișări în care spectatorul a rămas după primele secunde) — [YouTube Help](https://support.google.com/youtube/answer/12942217?hl=en&co=YOUTUBE._YTVideoType%3Dshorts); [YouTube Community, anunț metrică](https://support.google.com/youtube/community-video/273390203/new-youtube-shorts-metric-viewed-vs-swiped-away?hl=en)
- Modelul "test + extindere" pentru Shorts (arăți unui grup mic, citești watch/swipe, extinzi sau oprești) este descris de terți (vidIQ, forum comunitate), NU confirmat de YouTube; CTR nu e input pentru Shorts (se glisează, nu se dă click) — [vidIQ](https://vidiq.com/tr/blog/post/youtube-shorts-algorithm); [Buffer](https://buffer.com/resources/youtube-shorts-algorithm/)
- Conflict: un raport spune că Mosseri a prioritizat "share rate" în locul watch time — [Social Media Today](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/716540/?utm_id=0) vs. încadrarea Buffer (watch time primul) — [Buffer](https://buffer.com/resources//instagram-algorithms/)

### Inferences
- Pentru toate trei, "cât de mult și cât de complet se uită oamenii" (watch time/finish/stayed-to-watch) este baza; la Instagram, sends sunt cheia pentru reach la non-followeri. Un conținut "trimisibil" ("trimite-i asta cuiva") are un avantaj structural.
- Din moment ce ponderile nu sunt publice, orice "formulă cu procente" din bloguri e speculație (inclusiv dev.to "3 factori cu ponderi", care nu e de la Mosseri).

### Gaps
- Nu s-a putut citi integral pagina TikTok Transparency/Newsroom (domeniu blocat); nu am confirmat citatele cuvânt cu cuvânt.
- Nu am găsit o declarație oficială YouTube (Creator Insider) despre mărimea lotului de test sau praguri; nu am găsit sursă primară Mosseri pentru "3 secunde".

## 2. Modelul "test batch / seed audience" și semnalele (completion, rewatch, shares, saves, comments, likes)

### Takeaway
Toate sursele de specialitate descriu același tipar (lot mic → măsurare → extindere în valuri), dar cifrele (200–500 vizualizări, prag 50% sau 70% completion) sunt folclor de creator/vendor, nu date oficiale.

### Cited Findings
- Descrierea lotului de test: estimări de ~100–500 spectatori; TikTok nu publică mărimea; sursele nu sunt de acord dacă lotul e format din followeri sau non-followeri (o sursă spune că din late 2025 trece întâi prin followeri) — [Sendible](https://www.sendible.com/insights/how-does-tiktok-algorithm-work); [Opus](https://www.opus.pro/blog/tiktoks-new-algorithm-2026); [Quso](https://quso.ai/research/how-the-tiktok-algorithm-works)
- Completion rate: plasat la/aproape de vârf în majoritatea ghidurilor; praguri contradictorii (50% în 2024 vs 70% în 2026, în surse diferite) — [Opus](https://www.opus.pro/blog/tiktoks-new-algorithm-2026); [eClincher](https://www.eclincher.com/articles/how-the-tiktok-algorithm-works-in-2026)
- Rewatch vs completion: surse diferite se contrazic (una pune rewatch peste completion; altele invers) — [Opus](https://www.opus.pro/blog/tiktoks-new-algorithm-2026); [Sendible](https://www.sendible.com/insights/how-does-tiktok-algorithm-work)
- Shares: tratate ca semnal puternic, sub completion/watch time (surse terțe) — [Hootsuite](https://blog.hootsuite.com/tiktok-algorithm/)
- CapCut notează că platforma NU a spus că numărul de loop-uri crește singur ponderea de recomandare; rewatch-ul depinde de retenție — [CapCut](https://www.capcut.com/create/short-form-video-loop-count)
- Benchmark retenție YouTube Shorts (Quso, set de date cu retenție validă): mediană ~45% average view-through; top 10% ~91%; restul 90% ~40% (metodologie nepublicată în snippet) — [Quso](https://quso.ai/research/video-retention-benchmarks)
- Hook rate (3s) pentru reclame short-form: medie ~25–30%, top 40–50% (Motion, citat via NestScale; vendor); alt NestScale: 20–25% medie — [NestScale](https://nestscale.com/blog/increase-tiktok-hook-rate.html)
- "Plafonarea după lotul inițial" (~200 views) descrisă anecdotic de creatori — [Quso](https://quso.ai/research/how-the-tiktok-algorithm-works)
- Anecdotă YouTube: un Short cu doar 42,8% "stayed" a ajuns la ~985.000 views; deci swipe-away ridicat nu exclude reach-ul — [YouTube Community](https://support.google.com/youtube/community-video/273390203/new-youtube-shorts-metric-viewed-vs-swiped-away?hl=en) (anecdotă, neverificată)

### Inferences
- Pentru curs: predă mecanismul ca "teste în valuri", dar avertizează că pragurile numerice nu sunt confirmate.
- Orice statistică "84% din views prezise de retenția la secunda 3" (dev.to) sau "85% retenție = dublă șansă de viral" (Medium) nu are sursă; nu o folosiți.

### Gaps
- Nu există studiu academic/benchmark independent cu rate de hook pentru conținut organic (doar reclame).
- Nu am găsit date oficiale pentru ponderea comentariilor, salvărilor și like-urilor pe TikTok/Shorts.

## 3. Hook-uri în primele 1–3 secunde, structura de retenție (open loops, rehook, final în buclă) și formule de script

### Takeaway
Consensul creatorilor: hook vizual + verbal + text în sub 3 secunde, promisiune clară a payoff-ului, bucle de curiozitate deschise și închise la final, final care se leagă de început. Cifrele de lift din bloguri sunt neverificate.

### Cited Findings
- Curiosity loop = întrebare ridicată și lăsată fără răspuns; bucla se închide doar când dai răspunsul; evită final de tip "vezi videoclipul complet" (scade retenția) — [Social Media Examiner](https://www.socialmediaexaminer.com/youtube-shorts-hooks-and-curiosity-loops-that-explode-your-views/)
- Final în buclă: propoziția finală se leagă de începutul videoului ca să pară că ești "la mijlocul" ideii; pentru produse, termină pe același cadru — [Medium](https://medium.com/@techwithlandon/want-over-70-retention-on-your-short-form-videos-heres-how-to-do-it-5ce7bae94a43); [CapCut](https://www.capcut.com/create/looping-narrative-hooks-watch-time)
- Jenny Hoyos (via Creator Science): un Short bun = hook-ul ar funcționa ca titlu + thumbnail la long-form; hook vizual, simplu, înțeles și fără sunet; "ce promiți că faci, termină imediat după ce ai făcut" — [Creator Science](https://podcast.creatorscience.com/jenny-hoyos/); [vidIQ](https://vidiq.com/blog/post/how-jenny-hoyos-gets-10m-views-per-youtube-short); producție raportată ~10–20 ore/Short — [Tubefilter](https://www.tubefilter.com/2023/09/27/creators-on-the-rise-jenny-hoyos/)
- Hormozi: model "Hook – Retain – Reward" din cartea *$100M Leads* (conform rezumatelor video terțe); ~75% din timp pe planificare (claim din video terț) — [YouTube: Hook Retain Reward](https://www.youtube.com/watch?v=yAIjRJmBwAc); [YouTube: 75% planning](https://www.youtube.com/shorts/Y2e3xz4MBek)
- Brendan Kane: subtitlul cărții *Hook Point* = "How to Stand Out in a 3-Second World"; cadru "visual metaphor format"; afirmațiile de rezultate sunt marketing propriu — [Hook Point](https://intro.hookpoint.com/); [Success.com](https://success.com/the-secret-to-going-viral-with-brendan-kane)
- Tipuri de hook (vizual/text/sunet combinate; pattern interrupt, call-out personal, cifră surprinzătoare) — creatori pe TikTok: [TikTok @sheilagamo](https://www.tiktok.com/@sheilagamo/video/7626783765138033938); [TikTok @juliabroome](https://www.tiktok.com/@juliabroome/video/7534764321855868215)
- Structură generică propusă de creatori: Hook + Problem + Solution + CTA — [TikTok @globalpatriot](https://www.tiktok.com/@globalpatriot/video/7499625301803044126) (calitate scăzută a sursei)

### Formule de script (sinteză proprie pe baza surselor de mai sus; exemplele sunt ilustrative, nu citate)
- Structură: HOOK (0–3s: promisiune/contrariere/pattern interrupt) → CONTEXT scurt (3–8s: de ce contează, 1 propoziție) → VALOARE în 2–4 pași cu rehook între ei ("dar partea importantă e abia la pasul 3") → PAYOFF (răspunsul la bucla din hook) → CTA minimă sau final-buclă (ultima frază continuă prima).
- Șabloane de hook: "Nu mai face X dacă vrei Y" / "Am făcut X timp de N zile, iată ce s-a întâmplat" / "Toată lumea greșește asta la X" / "Ce nu îți spune nimeni despre X" / cifră surprinzătoare + promisiune. Format Hoyos: hook înțeles doar din imagine.

### Inferences
- Rehook-urile și final-în-buclă servesc direct semnalele oficiale (finish, watch time, rewatch). Nu există dovadă controlată pentru un anumit șablon.

### Gaps
- Lift-urile procentuale pe tip de hook (+42% curiosity gap etc.) sunt nesursate; nu am găsit un studiu cu metodologie.
- Nu am putut verifica dacă Hormozi a renunțat la short-form (un titlu video sugerează o schimbare de strategie, snippet trunchiat).

## 4. Lungime optimă

### Takeaway
Datele sunt contradictorii: ghidurile vendor recomandă 15–35 s; analiza Buffer pe 1,1 M TikToks arată că videourile peste 1 minut obțin mai mult reach, dar cele scurte au completion mai bun. Hook-ul contează mai mult decât lungimea.

### Cited Findings
- Buffer (mar 2025, 1,1M TikToks): videouri >1 min au în medie +43,2% reach și +63,8% watch time față de 30–60 s; +70,3% reach față de 10–30 s; +95,7% față de 5–10 s — [Buffer](https://buffer.com/resources/longer-tiktoks-get-more-views-data/); [Marketing Dive](https://www.marketingdive.com/news/research-tiktok-longer-videos-get-more-reach/743067/)
- Buffer (2024): utilizatorii termină mai probabil videouri mai scurte; un hook bun contează mai mult decât lungimea — [Buffer](https://buffer.com/resources/best-tiktok-video-length/)
- Tubular Labs: 1–2 min generează cele mai multe views per video pe TikTok — [Tubular playbook](https://lp.chartbeat.com/hubfs/TUB-Guides%20Resources/Tubular-Playbook--5-Steps-to-Video-Length-Optimization.pdf)
- Hootsuite recomandă 20–35 s TikTok, 15–45 s Shorts — [Hootsuite](https://blog.hootsuite.com/social-media-video-length/)
- Adobe Express (mar 2026, sondaj creatori): 49% spun că Shorts sub 30 s sunt cele mai eficiente top-of-funnel (opinie, nu performanță) — [Adobe](https://www.adobe.com/express/learn/blog/youtube-shorts-length-study)
- Limite: Reels și Shorts permit 3 min — [Kapwing](https://www.kapwing.com/resources/short-form-video-statistics-tiktok-reels-and-shorts-by-the-numbers-in-2026/)

### Inferences
- Regulă practică: cât de scurt poate fi videoul fără a pierde valoarea; lungimea e mijloc pentru watch time, nu țintă. Testează 15–30 s vs 45–90 s în nișa proprie.

### Gaps
- Nu există date comparabile pentru Reels și Shorts pe lungime vs reach la nivel de platformă (doar TikTok are Buffer/Tubular).

## 5. Frecvență de postare și consistență

### Takeaway
Mai multă frecvență corelează cu mai multe views per post pe TikTok, în principal prin mai multe "șanse la viral"; consistența bate volumul extrem.

### Cited Findings
- Buffer (11M+ postări TikTok): 2–5/săpt ≈ +17% views/post, 6–10/săpt ≈ +29%, 11+/săpt ≈ +34% față de 1/săpt; autorul argumentează că efectul vine din probabilitatea mai mare ca o postare să devină virală (distribuție foarte asimetrică) — [Buffer](https://buffer.com/resources/how-often-should-you-post-on-tiktok/)
- Buffer (26 săpt, >100K utilizatori): cei mai buni sunt posterii regulați, nu cei zilnici/high-volume; consistență ~20 săpt → engagement maxim, apoi randament descrescător — [Buffer](https://buffer.com/resources/buffer-data/); [Buffer 2026](https://buffer.com/resources/state-of-social-media-engagement-2026/)
- Raportul Buffer 2026 (52M+ postări): orice postare e mai bună decât lipsa; timing și frecvență sunt secundare calității conținutului — [Buffer](https://buffer.com/resources/state-of-social-media-engagement-2026/)
- Instagram: Reels au +36% reach față de carusel, dar caruselele +12% engagement (Buffer) — [Buffer](https://buffer.com/resources/state-of-social-media-engagement-2026/)

### Inferences
- Buffer vinde software de programare (interes comercial). Pentru creator part-time: 3–5 postări/săptămână, constant, e țintă realistă.

### Gaps
- Hootsuite și Sprout nu au apărut în căutare; nu am date Reels/Shorts specifice pe frecvență.

## 6. Nișă, titluri/caption, sunete

### Takeaway
Puține date solide. Instagram confirmă oficial originalitatea ca factor; restul (hashtag-uri, sunete trending, ore de postare) vine din opinii de creatori fără dovezi.

### Cited Findings
- Originalitatea conținutului e prioritizată de Instagram (vezi secțiunea 1) — [Instagram Help](https://help.instagram.com/1800814370401535/)
- Creatori TikTok recomandă sunete/formate trending și text pe ecran, fără dovezi dure ("no source provides hard evidence") — [TikTok @globalpatriot](https://www.tiktok.com/@globalpatriot/video/7499625301803044126)
- Reels: dovezi mixte; surse terțe recomandă hook text/vizual înțeles fără sunet (Hoyos, vezi secțiunea 3) — [Creator Science](https://podcast.creatorscience.com/jenny-hoyos/)
- Alegerea nișei: Mosseri/TikTok spun că feedul se personalizează pe interese; un video e arătat unor spectatori "estimați ca interesați" — deci claritatea subiectului ajută testul — [Instagram Creators](https://creators.instagram.com/blog/helping-creators-of-all-sizes-break-through); [TikTok Transparency](https://www.tiktok.com/transparency/recommendation-system/?lang=hi)

### Inferences
- Un subiect clar și îngust ajută sistemul să găsească lotul de test potrivit (inferență din sursele oficiale, nu afirmație oficială).

### Gaps
- Nicio dovadă solidă despre impactul hashtag-urilor, SEO în caption sau sunetelor trending pe distribuție.

## 7. Mituri frecvente

### Cited Findings
- "Ponderi exacte ale semnalelor" — nepublicate; Buffer avertizează explicit împotriva postărilor cu multiplicatori precis — [Buffer](https://buffer.com/resources//instagram-algorithms/)
- "Primele 3 secunde sunt semnal de ranking oficial la Instagram" — nu există declarație primară; e metrică de analitice (View Rate) — [TechCrunch](https://techcrunch.com/2025/01/29/instagram-gives-creators-more-insight-into-their-reels-performance)
- "Mai scurt = mai bine" — contrazis de datele Buffer/Tubular pe TikTok — [Buffer](https://buffer.com/resources/longer-tiktoks-get-more-views-data/)
- "Rewatch/loop crește singur reach-ul" — platforma nu a confirmat — [CapCut](https://www.capcut.com/create/short-form-video-loop-count)
- "Praguri fixe (50%/70% completion, 200 views)" — folclor — [Quso](https://quso.ai/research/how-the-tiktok-algorithm-works)
- Statistici nesursate de evitat: 68% TikTok/54% Reels views fără sunet; 84% views prezise de secunda 3; 65% pierd în 3 secunde — [dev.to](https://dev.to/bulkdl/hook-engineering-the-science-of-the-first-3-seconds-in-short-form-video-2026-2jp9); [Medium](https://medium.com/@techwithlandon/want-over-70-retention-on-your-short-form-videos-heres-how-to-do-it-5ce7bae94a43)
- Povești de rezultate ale creatorilor (Hoyos 10M/video, Kane 60 mld views, Galloway "0 la $1M") sunt auto-raportate — [Marketing Examined](https://marketing-examined.beehiiv.com/p/jenny-hoyos-shortform-video-playbook); [Hook Point](https://intro.hookpoint.com/)

## 8. Link-uri video (apărute în rezultate de căutare; conținutul NU a fost vizionat/verificat)

Metodă: apariție în rezultate WebSearch restricționate la youtube.com / tiktok.com. Atribuirea către creator se bazează pe titlu/snippet.

### Alex Hormozi (sau despre metoda lui; unele sunt canale terțe)
- Hook Retain Reward (analiză terță): https://www.youtube.com/watch?v=yAIjRJmBwAc
- Hook, Retain, Reward: https://www.youtube.com/watch?v=lgAPZzNGEFE
- Hook method broken down (Short): https://www.youtube.com/shorts/DRhDCuA_1yg
- How to Make Visual Hooks Like Alex Hormozi: https://www.youtube.com/watch?v=z62FjNmLo8M
- Content Strategy 75% planning (Short): https://www.youtube.com/shorts/Y2e3xz4MBek
- 3 lessons from Hormozi's content strategy shift: https://www.youtube.com/watch?v=gIU0PksduaM

### Jenny Hoyos
- How Jenny Hoyos Actually Makes Viral Shorts: https://www.youtube.com/watch?v=5Dy1UDCvmkw
- Jenny Hoyos: How to Make YouTube Shorts Go Viral: https://www.youtube.com/watch?v=2jR2s5ccf_M
- Her Viral Formula Breaks 100 Million Views: https://m.youtube.com/watch?v=ZpjGGbrcC8E
- Short: https://www.youtube.com/shorts/G8LxcvKyzJM

### Brendan Kane
- Science of Going Viral to 1 Million Followers (podcast ep. 127): https://www.youtube.com/watch?v=Z0IdzhtbFXI
- The Secret to Going Viral AND Growing Millions of Followers: https://www.youtube.com/watch?v=5pmX6aEnhVM
- Hook Point – One Million Followers: https://www.youtube.com/watch?v=PgAOjWdRMg0
- Canal: https://www.youtube.com/channel/UCfrjUcZF7cetjNWqUgqnj5g

### Paddy Galloway (YouTube, nu strict Shorts)
- 2-Hour YouTube Masterclass: https://www.youtube.com/watch?v=Z2uoA3bhJT0
- The Strategy That Makes Paddy Galloway $100k/Month: https://www.youtube.com/watch?v=MzTDbg1jbZI
- YouTube Expert Breakdown: https://www.youtube.com/watch?v=WpghnKjBBG8
- The Untold Truth About YouTube Titles: https://www.youtube.com/watch?v=hHPdzYf0Qso
- 1-Page YouTube Strategy (Short): https://www.youtube.com/shorts/y_9LnYsDTsY

### Colin and Samir
- Colin and Samir + Terri Joe Present Short Form: https://www.youtube.com/watch?v=C69T9lZvh5k
- How to Make a YouTube Short Fast (Short): https://www.youtube.com/shorts/9YUQDThIU0A
- Amelia Dimoldenberg, "How to Go Viral" (Jiggle Jiggle): https://www.youtube.com/watch?v=u44iaqr9Jjk

### YouTube oficial / explicații algoritm
- New YouTube Shorts Metric – Viewed vs Swiped Away: https://youtube.com/watch?v=15zBy8hbPeI
- Chose to View vs Swiped Away (Short): https://www.youtube.com/shorts/7WRiVm39qSM
- YouTube Shorts Strategy 2026: Hooks, Length, Algorithm and Monetization: https://www.youtube.com/watch?v=8z4QODTkaHc

### Instagram Reels (Vanessa Lau NU confirmată)
- Singurul rezultat atribuit lui Vanessa Lau: "How Instagram Algorithm works" (embed, aprox. 4 ani vechi, deci posibil depășit): https://www.youtube.com/embed/b2GeZ73ilK4
- Videouri generice (autori neverificați): https://www.youtube.com/watch?v=Vf-wV9I4fjY ; https://www.youtube.com/watch?v=0p55zAX7sl8

### TikTok
- @samonbrands, "How the TikTok algorithm works in 2026": https://www.tiktok.com/@samonbrands/video/7656729081580391713
- Hook strategy (@sheilagamo): https://www.tiktok.com/@sheilagamo/video/7626783765138033938
- 15 hooks (@jacksonstips): https://www.tiktok.com/@jacksonstips/video/7467988860862024982
- Hook ideas (@juliabroome): https://www.tiktok.com/@juliabroome/video/7534764321855868215

### Gaps (video)
- Nu am găsit video verificabil pentru: Jade Beason, Dan Koe, Gary Vee, Jeremy Haynes, Sam Nelson (căutarea "Sam Nelson" a returnat rezultate irelevante; nu e confirmat creator relevant). Vanessa Lau: doar un video vechi de algoritm Instagram. Recomand verificare manuală a linkurilor înainte de includere în curs.
