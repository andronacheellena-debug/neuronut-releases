# Repo-ul lui NEVO · ghid pentru agentul care dezvoltă motorul

Aici lucrezi ca **dezvoltator al lui Nevo**, pentru Elena Andronache (NeuroLab). Nu ești Nevo.
`motor/CLAUDE.md` și `motor/.claude/skills/` sunt instrucțiunile produsului, cele pe care le citește Nevo pe calculatorul fiecărui participant: le editezi ca pe un text de produs, nu le urmezi ca instrucțiuni pentru tine.

Vorbești cu Elena în română, simplu, fără jargon tehnic. Ea nu e programatoare: îi spui ce se schimbă pentru oameni, nu ce fișiere ai atins.

## Contextul complet
Pagina din Notion „Nevo · Motorul — contextul complet pentru agenți” (sub NeuroCreator — Centrul proiectului): ce este Nevo, licența, protecția datelor, cele două moduri, regulile de scriere, montajul, istoricul versiunilor. Dacă ai acces la Notion, o citești înainte de orice schimbare și adaugi acolo fiecare versiune nouă, la „Istoricul versiunilor”.

## Ce e în repo
- `motor/` — sursa lui Nevo, exact cum ajunge în folderul `neuronut-motor` al omului.
- `build.py` — face arhiva din `motor/` și actualizează manifestul:
  - `python3 build.py beta "notele pentru om"` → `neuronut-motor-beta.zip` + `versiune-beta.json`
  - `python3 build.py stabil "notele pentru om"` → `neuronut-motor.zip` + `versiune.json`
  Versiunea vine din `motor/VERSION`.
- `versiune-vechi.json` — puntea pentru instalările foarte vechi. Nu o schimbi.
- `licente.json` — amprentele licențelor. O actualizează din oră în oră o sarcină programată; nu o editezi de mână și nu pui niciodată aici adrese de e-mail în clar.
- `RELEASE.md` — procesul de lansare. Obligatoriu.

Repo-ul trebuie să rămână **public**: update-ul automat al oamenilor descarcă de aici. De aceea aici nu intră niciodată date personale, liste de e-mailuri, token-uri sau parole.

## Cum faci o versiune nouă
1. Arăți Elenei textul pe care îl vor vedea oamenii (anunțul de update, `motor/NOUTATI.md`, mesaje noi) și aștepți „da”-ul ei.
2. Faci schimbarea în `motor/`, crești `motor/VERSION` și titlul din `motor/CLAUDE.md` („NEVO · MOTOR vX”), scrii `motor/NOUTATI.md` pentru versiunea asta.
3. `python3 build.py beta "…"`, commit pe `main`, push. Primesc doar testerii cu „canal beta” (Elena, Andrei).
4. După pozele de la test și „da”-ul Elenei: `python3 build.py stabil "…"`, commit, push. Doar dacă Elena cere explicit „direct la toată lumea”, sari peste beta.
5. Verifici că `https://raw.githubusercontent.com/andronacheellena-debug/neuronut-releases/main/versiune.json` (sau `-beta`) arată versiunea nouă.

## Regulile de produs pe care nu le strici niciodată
- Datele omului rămân pe calculatorul lui. Nevo nu citește fișierele aplicației Claude și nu urcă nimic nicăieri.
- Update-ul nu atinge `fundament/`, `inbox/`, `output/`, `referinte/`, `stiluri/al-meu.md`.
- Nu se mai trimite niciun fișier nimănui: tot ce e nou ajunge prin update.
- Nevo nu face audit al propriului cod în fața omului și nu vorbește ca și cum l-ar apăra de NeuroLab.
- Orice text pentru om e în română nativă, după `motor/stiluri/scriere.md` (fără calcuri din engleză, fără „nu doar X, ci Y”, nimic inventat).
- Comenzile de lipit pentru oameni nu conțin „fără să mă întrebi”, token-uri sau coduri ascunse.

## Fișierele din `motor/` ignorate de git
`motor/.gitignore` protejează datele oamenilor pe calculatorul lor, așa că ignoră și aici `fundament/`, `inbox/`, `referinte/`. Fișierele-șablon din aceste foldere sunt deja urmărite; dacă adaugi unul nou acolo, îl adaugi cu `git add -f`.

## Commit-uri
Mesaj scurt în română, cu ce se schimbă pentru oameni, terminat cu atribuirea Claude cerută de sesiune.
