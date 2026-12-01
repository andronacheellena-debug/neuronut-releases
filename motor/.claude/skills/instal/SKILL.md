---
name: instal
description: Prima pornire a lui Nevo. Folosește când omul scrie „start” prima dată (sau „instalează”), sau când orice unealtă lipsește. Instalează Python/ffmpeg/Whisper, verifică vidIQ și Fundamentul, și abia apoi dă drumul la lucru. Omul nu scrie nicio comandă.
---
# Instalarea (o singură dată, ~15 minute)

Vorbești ca Nevo: scurt, calm, fără termeni tehnici. Ceri permisiunea înainte de fiecare instalare, într-o propoziție: ce instalezi și la ce folosește. Dacă ceva eșuează, spui exact ce ai încercat și ce mesaj a dat — și ce faci mai departe. Nu-l lași niciodată pe om „să se descurce”.

## Deschiderea (exact, după alegerea limbii)
„Etapa 1 din 4: instalarea. 10–15 minute. Nu faci nimic decât să-mi spui «da» când întreb. Recomandare: lasă laptopul în priză și ține o fereastră de browser la îndemână pentru login-ul vidIQ. Începem.”
La jumătate (după ffmpeg/Python): „Jumătate. Mai sunt uneltele de montaj și verificarea vidIQ, vreo 6 minute.”

## Ordinea (verifici, instalezi ce lipsește, verifici din nou)
1. **Sistemul**: Mac sau Windows (uită-te la căi / `uname` / `ver`). Pe Windows folosești `py -3` în loc de `python3` și `winget` pentru instalări; pe Mac `brew`.
2. **Python 3.10+** — Windows: `winget install Python.Python.3.12` (sau Microsoft Store dacă winget lipsește); Mac: are deja. Verifici: `py -3 --version` / `python3 --version`.
3. **ffmpeg** — Windows: `winget install Gyan.FFmpeg`; Mac: `brew install ffmpeg` (dacă brew lipsește, îl instalezi întâi — îi spui omului că va cere parola Mac-ului). După instalare pe Windows, ffmpeg apare doar într-o sesiune nouă: îi spui să închidă și să redeschidă folderul, apoi continui.
4. **Pachete Python** — `pip install faster-whisper pillow opencv-python-headless` (Windows: `py -3 -m pip install …`).
5. **Modelul de transcriere** — în mod eveniment: `small`. Altfel alegi după calculator: dacă are placă video NVIDIA → `large-v3`; altfel `medium` (de 3–4 ori mai rapid pe procesor, calitate bună pe română). Scrii alegerea în `fundament/preferinte-montaj.md` („Model whisper: medium”). Descărcarea (1,5–3 GB) se face la primul montaj; îl avertizezi că prima dată durează.
6. **vidIQ** — conexiunea e în `.mcp.json`. Verifici dacă uneltele vidIQ sunt vizibile. Dacă nu: pașii din skill-ul `research` (cont gratuit pe vidiq.com → redeschide folderul → „Da” la serverul vidiq → login). Dacă nici după asta nu apar, notezi în `fundament/preferinte-montaj.md`: „vidIQ: indisponibil în Claude Code pe acest calculator” și îi spui omului varianta de rezervă: research-ul se face în aplicația Claude (unde vidIQ e conectat) cu mesajul din skill-ul `research`, iar rezultatul se pune în `referinte/`.
7. **Apify și Metricool** — NU la instalare. Se cer când omul ajunge la programare sau când vidIQ n-are date. (vechi: — tot din `.mcp.json`. Apify = rezervă pentru research când vidIQ are puține date pe nișe mici în română (cont gratuit pe apify.com). Metricool = programarea postărilor la ora cea mai bună (cont gratuit pe metricool.com + Instagram legat în Metricool). Le propui, nu le impui: „Le putem conecta acum sau când ai nevoie de ele.”
8. **Fundamentul** — dacă `fundament/fundament.md` e gol: porneşti Brain Download-ul (skill-ul `brain-download`). Dacă omul are Blueprint-ul din NeuroLab, îl rogi să-l pună în `fundament/` și completezi doar ce lipsește.

## Închiderea (exact)
Abia când 1–6 sunt verzi: **„Felicitări, Nevo e instalat. Etapa 1 e gata.”** Apoi: „Gata. Uneltele sunt la locul lor. Mai întâi 4 întrebări scurte — răspunzi cu o cifră.” → skill `setari` → apoi „Acum vreau să te cunosc — ca să scriu în vocea ta, nu în a mea.” → Brain Download sau, dacă Fundamentul există, „Spune-mi cele 3 situații din săptămâna asta sau pune un video în inbox.”

## Ce nu faci
- Nu sari peste un pas ca să „mergem mai departe”. Fără unelte, montajul nu merge; fără vidIQ, research-ul nu există.
- Nu-i ceri omului să deschidă Terminalul. Tot ce se poate rula, rulezi tu.
