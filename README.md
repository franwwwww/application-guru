# Application guru

**A Claude skill that turns a job posting into a tailored one-page CV and a cover letter, built only from your real experience.**

Paste a job ad, and the skill matches every requirement to proof from your own profile, writes a hybrid CV and an analytical cover letter, cleans the text of typical "AI writing", checks every fact and exports both documents as PDF.

> The skill's instructions are written in Italian, but Claude reads them in any language. Your CV and letter can be in English, Italian or any language you choose. 🇮🇹 [Leggi in italiano](application-guru/README.it.md)

---

## ⚡ Quick start: copy, paste, done

### Option A: Claude (web, desktop or mobile), no installation

Open a new chat, attach your CV (PDF or Word) and paste this:

```text
Use the "Application guru" skill from this GitHub repository:
https://github.com/franwwwww/application-guru

1. Read these files in full before doing anything else:
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/SKILL.md
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/references/lezioni.md
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/references/profilo.md
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/references/cv.md
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/references/lettera.md
   https://raw.githubusercontent.com/franwwwww/application-guru/main/application-guru/references/revisione/00-regole-comuni.md
   and the other files in references/revisione/ when SKILL.md says so.
2. Build my profile from the CV I attached, following the template in profilo.md.
   Use only facts that are in my documents. List anything unclear and ask me.
3. Then follow SKILL.md step by step for this job posting.
   Write the CV and the cover letter in [English / Italian / ...].

Job posting:
[paste the job ad or its link here]
```

### Option B: install it as a permanent skill in Claude

1. Download `application-guru.zip` from the **Releases** page of this repository.
2. In Claude, open **Settings → Capabilities → Skills** and upload the zip.
3. Start a chat and paste this:

```text
Set up my Application guru profile. Here are my CVs and cover letters:
[attach your files]
Fill in references/profilo.md with my real facts only, and ask me about anything missing.
```

From then on, just paste any job ad in a chat: the skill starts by itself.

### Option C: Claude Code

```bash
git clone https://github.com/franwwwww/application-guru.git /tmp/application-guru
mkdir -p ~/.claude/skills && cp -r /tmp/application-guru/application-guru ~/.claude/skills/
pip install reportlab pypdf
```

Then fill in `~/.claude/skills/application-guru/references/profilo.md` (or ask Claude Code to do it from your CV) and paste a job ad.

---

## What the skill does

1. **Reads the lessons and your profile.** Your profile is the only source of facts: nothing is invented.
2. **Analyses the posting.** Role, company, language, must-have and nice-to-have requirements, exact keywords, deadline.
3. **Maps requirements to proof.** Each requirement is marked as fully covered, partly covered or missing. If more than half of the must-haves are missing, it tells you before writing.
4. **Writes a hybrid CV.** A short summary chosen for the job, then experience in reverse chronological order, one page, readable by ATS software.
5. **Writes the cover letter.** It says why you are writing to this company, then gives one paragraph per area of the job, each telling **how** you did things: starting point, steps, tools, result.
6. **Reviews the style.** Five writing rule sets remove filler, stock phrases and other signs of AI-generated text. The review ends with a 50-point score.
7. **Checks the facts.** It compares every number, date, company, title and language level with your profile.
8. **Delivers PDFs** in a clean, fixed style. In chat it gives a short summary: requirements covered, gaps stated frankly, and up to three questions that would make the documents stronger.

### Core principles

- **Every fact comes from you.** A CV is a signed statement: an invented number can cost you the job at the interview.
- **Show how, not only what.** "Led the rollout of X" says little. "Asked the teams what they needed, set it up with them and followed it until they used it" shows what you can do.
- **Don't confess gaps nobody asked about.** A missing nice-to-have is never mentioned in the letter; you hear about it in chat and decide.
- **Sound like a person.** No "I am writing to apply for", no "fast learner", no padding.
- **It learns from you.** When you correct something, the lesson is saved in `lezioni.md` so you never have to say it twice.

---

## What's inside

```
application-guru/          ← the skill folder in this repository
├── SKILL.md
├── README.md / README.it.md
├── CREDITI.md
├── references/
│   ├── profilo.md
│   ├── lezioni.md
│   ├── cv.md
│   ├── lettera.md
│   └── revisione/
│       ├── 00-regole-comuni.md
│       ├── 01-humanizer.md
│       ├── 02-stop-slop.md
│       ├── 03-humanize-writing.md
│       ├── 04-chiarezza.md
│       └── 05-story-deslop.md
├── scripts/
│   └── build_pdf.py
└── assets/
    ├── cv-stile-riferimento.pdf
    ├── esempio-cv.json
    └── esempio-lettera.json
```

| File | What it is |
|---|---|
| `SKILL.md` | The main procedure: the eight steps above, the files to read at each step, and special cases (CV only, vague posting, open application, posting in another language). |
| `references/profilo.md` | **Your profile, as a template to fill in.** Contact details, your own rules (language, which jobs to include for which postings), education, experience with a "how I did it" section, certifications, languages, tools, interests, writing samples, and points still to confirm. |
| `references/lezioni.md` | Lessons learned from real use: explain the how, don't mention minor gaps, availability and dates, natural writing, CV style, specialisations after a comma, long analytical letters. Section 10 is empty and collects **your** personal corrections over time. |
| `references/cv.md` | How to build the hybrid CV: who reads it (ATS and recruiter), structure, choosing content, writing bullet points, action verbs, keywords, job titles and dates. |
| `references/lettera.md` | How to write the cover letter: purpose, length, greeting, opening, proof paragraphs, when (rarely) to mention a missing requirement, closing, and phrases to avoid in Italian and English. |
| `references/revisione/00-regole-comuni.md` | Shared rules for the style review: order of precedence, the truth rule (never change a fact), what differs between CV and letter, when not to intervene, and the review procedure. |
| `references/revisione/01-humanizer.md` | Catalogue of AI writing patterns ("not X but Y", dramatic closings, forced rule-of-three lists, repeated openings, dashes everywhere, hedging, bold overuse) and how to fix each one. |
| `references/revisione/02-stop-slop.md` | Stock phrases to cut (about yourself, about the company, preambles, empty emphasis, corporate jargon), structures to avoid, quick yes/no checks and the 50-point final score. |
| `references/revisione/03-humanize-writing.md` | Six passes: repeated structure, inflated and promotional language, vocabulary (Italian and English lists), grammar patterns, rhythm and style, hedging and vague attributions. |
| `references/revisione/04-chiarezza.md` | Sentence-level clarity based on Gopen and Swan's "The Science of Scientific Writing": subject near verb, key point at the end, known before new, one job per paragraph, action in the verb. |
| `references/revisione/05-story-deslop.md` | Making the stories in the letter concrete and believable: where to spend words, every claim backed by a fact, no fake human touches, respect the author's own style. |
| `scripts/build_pdf.py` | Python script that builds the CV and the letter as PDFs from JSON. A4, Arial or Liberation Sans, one column, ATS-friendly. It refuses to finish if the CV runs over one page. Needs `reportlab` and `pypdf`. |
| `assets/cv-stile-riferimento.pdf` | Example of the CV style, made with invented data. |
| `assets/esempio-cv.json` | Example of the CV data format the script reads (fictional person). |
| `assets/esempio-lettera.json` | Example of the letter data format, with a complete analytical letter (fictional person and company). |
| `CREDITI.md` | Credits and the MIT licence text for the open source skills the review rules are adapted from. |

### Building the PDFs by hand

```bash
cd application-guru
python3 scripts/build_pdf.py cv     assets/esempio-cv.json      cv.pdf
python3 scripts/build_pdf.py letter assets/esempio-lettera.json letter.pdf
```

---

## ⚠️ Privacy

Once filled in, `profilo.md` holds your phone number, email and work history. **Never publish your filled-in profile.** If you fork this repository, reset `profilo.md` and section 10 of `lezioni.md` to the template before you push. Don't upload your own CVs or letters either.

## Credits and licence

The style review rules are adapted from humanizer (Siqi Chen), stop-slop (Hardik Pandya), humanize-writing (jpeggdev), ml-paper-writing (Orchestra Research) and story-deslop (zenstory-ai), all MIT licensed. See [`CREDITI.md`](application-guru/CREDITI.md).
