# Application guru

Una skill per Claude che, partendo da un annuncio di lavoro, scrive un **CV ibrido su misura** e una **lettera di presentazione**, usando solo le tue esperienze reali.

*A Claude skill that turns a job posting into a tailored one-page CV and cover letter, built only from your real experience. Instructions are in Italian; the documents can be written in English, Italian or any language you set.*

## Cosa fa

- Legge l'annuncio, estrae requisiti e parole chiave e li collega alle prove nel tuo profilo.
- Scrive un CV di una pagina e una lettera analitica, spiegando **come** hai fatto le cose, non solo cosa hai ottenuto.
- Non inventa niente: ogni fatto deve venire dal tuo profilo o da quello che scrivi in chat.
- Ripassa i testi con regole anti "scrittura da AI" adattate all'italiano e alle candidature.
- Genera i PDF con uno stile pulito e leggibile dagli ATS (`scripts/build_pdf.py`).
- Impara dalle tue correzioni: le annota in `references/lezioni.md`.

## Come si usa

1. Scarica la cartella `application-guru` (o il file `.zip` dalla pagina Releases, se c'è).
2. Compila `references/profilo.md` con i tuoi dati. Il modo più veloce: carica i tuoi vecchi CV in una chat con Claude e chiedigli di riempire il profilo seguendo il modello.
3. Aggiungi la skill a Claude: comprimi la cartella in `.zip` e caricala dalle impostazioni delle skill (Impostazioni → Capacità → Skill). In Claude Code puoi copiarla in `~/.claude/skills/`.
4. Incolla un annuncio di lavoro in chat: la skill parte da sola.

Per i PDF servono Python 3, `reportlab` e `pypdf`.

## ⚠️ Privacy

Il profilo compilato contiene i tuoi dati personali (telefono, email, esperienze). **Se pubblichi una tua versione della skill, rimetti prima `profilo.md` e la sezione 10 di `lezioni.md` allo stato di modello**, e non caricare i tuoi CV o le tue lettere.

## Struttura

```
application-guru/
├── SKILL.md                     procedura principale
├── references/
│   ├── profilo.md               il tuo profilo (modello da compilare)
│   ├── lezioni.md               regole apprese + tue lezioni personali
│   ├── cv.md                    come scrivere il CV
│   ├── lettera.md               come scrivere la lettera
│   └── revisione/               regole di ripasso dello stile
├── scripts/build_pdf.py         genera CV e lettera in PDF
├── assets/                      esempi con dati inventati
└── CREDITI.md                   crediti e licenze delle parti derivate
```

## Crediti

Le regole di ripasso sono adattamenti di skill open source con licenza MIT: vedi `CREDITI.md`.
