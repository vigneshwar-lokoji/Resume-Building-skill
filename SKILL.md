---
name: tailored-resume
description: "Build an ATS-optimized, one-page, fully-packed tailored resume (and optional cover letter) for Vigneshwar Lokoji from a pasted job description, using Jake's LaTeX template. Use whenever the user pastes a job description and asks for a resume, cover letter, or application-question answers, or types /resume."
trigger: /resume
---

# /resume — Tailored Resume Builder

Turn a pasted job description (JD) into a tailored, ATS-safe, one-page resume (and optional
cover letter / Q&A answers) for **Vigneshwar Lokoji**, using Jake's Resume LaTeX template.

## Usage

```
/resume <paste JD>                 # build a tailored resume
/resume <paste JD> + cover letter  # also build a matching cover letter
```

Most often the user just pastes a JD with no command — treat that as a /resume request.

---

## STEP 0 — Eligibility & honesty gate (DO THIS FIRST, ALWAYS)

Before building anything, read the JD's requirements and judge fit **honestly**. Never fabricate
experience — only reframe what already exists. Then do ONE of:

- **Build normally** if the candidate meets the minimum/required qualifications.
- **Build + flag** if there's a real domain gap or a "desired/preferred" the candidate lacks.
  State plainly what is missing and that it was NOT fabricated. Set realistic expectations.
- **Recommend skipping** if there is a HARD GATE the candidate cannot meet. Explain why, and ask
  for explicit confirmation before building. Known hard gates seen so far:
  - Current-student / active-enrollment requirement (M.S. completed May 16, 2026 — he's a grad now).
  - U.S. citizenship / security clearance (Secret, etc.) for federal/defense roles.
  - F-1 OPT exclusions or "must hold X cert upon hire" (e.g. Epic proficiency on day one).
  - Seniority mismatch — e.g. "most senior level", supervisory/team-lead, performance-review
    authority. He is analyst-level with NO supervisory experience.
  - A specific multi-year domain requirement he lacks (e.g. "3–5 years healthcare billing/AR").

Always say which keywords/requirements are missing. Honesty is non-negotiable and the user values it.

---

## STEP 1 — Gather candidate facts

**READ ALL SOURCE FILES BEFORE WRITING ANYTHING (mandatory).** Do NOT rely solely on the
canonical facts below — those are a minimal summary. The source files contain rich quantified
details, specific tool names, project architectures, and outcomes that are frequently more
relevant than the summary. Read ALL of these before selecting bullets:

- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Bio.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Data Analytics Experience.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Data Engineering Experience.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Data Science Experience.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Software Engineering Experience.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Teaching Academic Experience.md`
- `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/info/Projects.md`

**Experience track selection (which `.md` file is authoritative for which JD):**

| Target role family | Primary experience file |
|--------------------|-------------------------|
| Data Analyst, Business Analyst, Reporting Analyst, Category Analyst, Operations Analyst | `Data Analytics Experience.md` |
| Data Engineer, ETL Engineer, Cloud Data Engineer, Platform Engineer | `Data Engineering Experience.md` |
| Data Scientist, ML Engineer, AI Engineer, Applied Scientist, MLOps Engineer, Senior Data Analyst with ML focus | `Data Science Experience.md` |
| Full Stack Developer, Software Engineer, Front-End / Back-End Engineer, Java Developer, JavaScript Developer, React / Angular / Vue / Node.js Developer, Application Developer, Web Developer, DevOps Engineer | `Software Engineering Experience.md` |
| Mathematics / High School / College Math Teacher, TA, Instructor | `Teaching Academic Experience.md` |
| Cross-functional / hybrid (e.g. "Analytics Engineer", "Data Analyst with ML") | Mix bullets from the most relevant 2 files |

**FRUIT-BOWL SOURCING RULE (user-confirmed 2026-07-22 — supersedes any "do not mix" notes
inside individual track files):** the candidate genuinely worked multiple roles at every employer,
so ALL track files are true and freely mixable. The primary file sets each role's title and lead
bullets, but bullets are sourced **requirement-by-requirement**: walk the JD's required/preferred
list and for EACH requirement pull the single strongest genuine bullet from ANY track file, placed
at the employer where it happened. Example: an AI/ML Engineer JD that also wants CI/CD ownership →
SageMaker/LSTM bullets from `Data Science Experience.md` PLUS the GitHub Actions + CodePipeline
CI/CD bullet from `Software Engineering Experience.md`, both at TCS. Constraints that still apply:
the time-defensibility table, the domain-consistency rule, canonical titles/dates, and ONE coherent
blended role title per employer (e.g. "Data Scientist / ML Engineer" — never two separate entries
for the same tenure).

Key details frequently missed when NOT reading source files:
- **FAI (Analytics/Engineering track)**: Power BI dashboards; Python extraction scripts;
  AWS S3/Azure Blob staging; advanced SQL (window functions, SCD); upstream data quality pipeline.
- **FAI (Data Science track)**: Amazon Athena + S3 SQL optimization across **10M+ insurance
  policies** (60% latency reduction); **SpaCy + BERT NLP pipeline** extracting risk factors from
  unstructured title documents; full **CRISP-DM lifecycle** saving 1,200+ human hours annually;
  AWS IAM + CloudWatch security/observability.
- **TCS (Analytics track)**: Central liaison across 5 teams (ServiceNow, SOC, Server, Network,
  SRQ); real-time SLA breach monitoring; Microsoft 365 + Intune license auditing; REST API + JSON.
- **TCS (Data Science track)**: **AWS SageMaker** predictive maintenance (27% downtime reduction,
  $1.8M annual savings); **AWS Step Functions + Glue + IaC** CI/CD MLOps pipelines (99.9% deployment
  reliability); **A/B testing** inventory routing (12% transportation cost reduction across 15+
  distribution centers); **AWS Lambda** serverless anomaly detection (40 hrs/week saved).
- **TAMU (Analytics track)**: **37% student retention improvement** (Canvas LMS API + quiz
  analytics); ServiceNow ticket automation (17% volume → 0% manual); Canvas custom REST API
  with OAuth/pagination; Duo Mobile 23% telecom users = $29K savings backstory.
- **TAMU (Data Science track)**: AI research on time-series forecasting processing terabytes of
  sensor data; **LSTM deep learning** models for environmental trend prediction; 19% baseline
  accuracy improvement via EDA, feature engineering, cross-validation; mentored 15+ junior data
  scientists.
- **Salwin (SWE track)**: React.js + Tailwind reusable UI components for enterprise client portal;
  third-party API integration + legacy JS refactor (20% page load latency reduction);
  Agile / Jira / Git foundations under senior mentorship.
- **FAI (SWE track)**: Angular + Java Spring Boot SPA managing 10M+ insurance policies; high-throughput
  data processing + SQL architecture optimization (60% retrieval latency reduction); OAuth 2.0 +
  JWT auth; internal reporting automation (1,200+ hrs/yr saved).
- **TCS / Owens Corning (SWE track)**: React.js + Node.js microservices web app for 10,000+ DAU;
  AWS API + DB optimization (40% response time improvement); GitHub Actions + AWS CodePipeline
  CI/CD (99.9% deployment success); React migration (25% engagement increase); mentored 5 junior devs.
- **TAMU (SWE track)**: Vue.js + Python Django + PostgreSQL full-stack data visualization dashboard
  streaming terabytes of sensor data; custom REST APIs connecting ML models to browser interface
  for 15+ researchers; 19% performance improvement via state mgmt + caching.
- **Projects**: MCoA Agent 100% accuracy vs 0% baseline; Inbox Agent 6 LLM agents + Pub/Sub +
  Telegram; SAR thesis 8 architectures, Swin2SR PSNR 24.268dB, RCAN SSIM 0.9267; RUL RMSE
  25→15 cycles on NASA C-MAPS; Bayesian inference in R (brms/rstan); Walmart time-series
  structural break analysis; Ask-me-live hackathon (38 hours, RAG, AssemblyAI).

Canonical facts (keep current — also in memory `job_hunt_profile.md`):
- **M.S. Data Science, Texas A&M University–Corpus Christi — COMPLETED May 16, 2026** (CGPA 3.8).
  Write completion date as "May 2026". NEVER "Expected May 2026".
- B.Sc. Mathematics, Computer Science & Electronics, Osmania University, Hyderabad, 2020 (CGPA 3.3).
- Roles: Salwin Solutions (2018–2020, Data Science / Analytics Intern — use for DS/Analytics
  resumes only, not for Engineering or Teaching tracks), First American Title (Feb 2021–Dec 2021,
  Financial/Data Analyst), TCS (Jan 2022–Dec 2023, Data/Operations Analyst), TAMU-CC (Aug 2024–
  May 2026, Graduate Analyst/Instructor).
- **Total professional experience claim**: "6+ years" is now defensible when Salwin internship is
  included on Data Science / Data Analytics / hybrid resumes. Keep "5+" on resumes that do NOT
  show Salwin (e.g. teaching-only or engineering-only when Salwin is omitted).
- Real AI projects: Inbox Agent (Gmail, LangGraph, Vertex AI, Telegram, webhooks); MCoA GUI
  web-scraping agent (Gemini 1.5 Pro + Playwright). Deep-learning leaf-image classification (current).
- Contact: lokojivigneshwar@gmail.com, +1 361-696-1211. Indian locations written "Hyderabad, TG".
- Work auth: Authorized to work in the U.S.; no sponsorship required.
- Certs: Google Advanced Data Analytics Professional; Data Visualization: Power BI & Tableau;
  AWS Certified AI Practitioner.

Quantified wins to reuse (true): $29,000 annual savings (TAMU); manual effort 38%→2% and renewed
10-year client contract (TCS); 8,000+ users analyzed; ~79,000 records; 4.3/5 teaching rating;
12 lecture modules; 8/8 AP students to top scores.

---

## STEP 1.5 — RECRUITER REJECTION PRE-PASS (mandatory — run BEFORE writing any resume content)

Spawn a recruiter-critic agent via the Agent tool (`subagent_type: general-purpose`,
user-sanctioned 2026-07-22; run the same analysis inline only if agent spawning is unavailable).
The prompt must be self-contained and include (a) the FULL JD text and (b) a condensed candidate
fact sheet (titles, employers, dates, degree, relevant tool list, quantified wins for this role
family — pulled from the track files in Step 1). Instruct the agent to act as the hiring company's
recruiter AND their AI resume analyzer, and return:

1. **Top rejection reasons** — the 5 most likely reasons this candidate gets screened out for THIS
   role (missing must-haves, title mismatch, seniority signal, domain gap, weak keyword presence).
2. **REQUIRED-keyword checklist** — exact JD phrasing, including BOTH acronym and spelled-out
   forms where they differ (e.g. "NLP" + "Natural Language Processing").
3. **PREFERRED-keyword list** — same format.
4. **7-second verdict** — what must be visible in the top third of page 1 for a recruiter to keep reading.
5. **Raw match score (0–100)** — how the unmodified profile scores against the JD.

Then build the resume specifically to **neutralize every fixable rejection reason** — honestly
(reframe and fruit-bowl-mix real experience; NEVER fabricate). Rejection reasons that cannot be
fixed honestly (hard gates, missing domain years) go into the Step 0 honesty flag / report-back.

---

## STEP 2 — Tailor the content to the JD

### 7-SECOND / TOP-THIRD RULE (mandatory)

A recruiter decides in ~7 seconds. Exactly four slots are visible in that scan — each must carry
the strongest JD-matching material:

1. **Summary sentence 1** opens with the JD's exact title + years + top 2 required skills
   ("Machine Learning Engineer with 6+ years in Python and MLOps...") — nothing generic.
2. **Skills line 1** = the JD's "required" tools verbatim, in the JD's own order of emphasis.
3. **Lead employer's bullet 1** = the single strongest quantified win matching the JD's #1
   responsibility.
4. **Role titles** echo the target title at every employer where defensible.

Key terms appear with BOTH forms on first use where the JD or ATS might search either
(acronym + long form). After first use, the short form is fine.

- Mirror the JD's EXACT keywords and phrasing in Summary, Skills, and bullets.
- Reposition the job TITLE and the candidate's role titles to echo the target role.
- REORDER experience so the most relevant role leads (e.g. lead First American for a finance role,
  lead TAMU/Teaching for an education role).
- Group Skills into 4 labeled lines tuned to the JD (e.g. "Reporting & Analytics", "Analysis",
  "Tools & Systems", "Professional"). Front-load required tools (esp. anything marked "required").
- Keep quantified wins.
- Set the header location to the job's city + "(Open to Relocation / Hybrid)" as appropriate.

### Structure decision: Projects section vs. experience-folded (MANDATORY judgment)

Before writing, decide which structure to use based on the JD's experience requirement:

- **Recent-grad / 0–1 year roles** → KEEP a Projects section (2–3 tailored projects). The reader
  expects projects to compensate for short professional history.
- **Experienced roles (1+ year required, "Analyst," "Sr. Analyst," "Engineer," "Associate,"
  "Specialist," anything in mid-career band)** → DROP the Projects section entirely. Fold the
  relevant technical work from `Projects.md` into Experience bullets at the role where it
  belongs chronologically. A Projects section on an experienced-candidate resume signals
  "early-career" and undercuts the 5+-year framing. Use the freed space for an extra dense
  bullet per role.
- **Education / Teaching roles** → KEEP a Projects section if it contains teaching artifacts
  (lecture modules, curriculum, AP outcomes); otherwise drop it.
- **If unsure** → default to NO Projects section for any role asking for "professional experience"
  rather than "internship/recent grad."

### Folding projects into experience (the playbook)

The technical work in `Projects.md` is genuine. When folding into Experience bullets, the only
reframing is the *context* (it happened as part of the job rather than as a personal project).
Keep titles, employers, and dates exactly as canonical. Only the bullet descriptions change.

**Time-defensibility rules (do not violate — recruiters will catch timeline impossibilities):**

| Tool / Framework         | Safe to claim at FAI (2021) | Safe at TCS (2022–2023) | Safe at TAMU (2024–2026) |
|--------------------------|----------------------------|-------------------------|--------------------------|
| LangGraph                | NO                         | NO                      | YES                      |
| Vertex AI (production)   | NO                         | NO                      | YES                      |
| Gemini / Claude / GPT-4  | NO                         | NO (limited beta)       | YES                      |
| RAG / agent workflows    | NO                         | NO                      | YES                      |
| Multimodal LLM agents    | NO                         | NO                      | YES                      |
| Playwright / Selenium    | YES                        | YES                     | YES                      |
| REST APIs / JSON parsing | YES                        | YES                     | YES                      |
| Python automation        | YES                        | YES                     | YES                      |
| Power BI / Tableau / SQL | YES                        | YES                     | YES                      |
| AWS S3 / cloud staging   | YES                        | YES                     | YES                      |
| Deep learning (PyTorch)  | YES (basic)                | YES                     | YES                      |
| FFT / Wavelet / signal   | YES                        | YES                     | YES                      |
| Bayesian / MCMC          | YES                        | YES                     | YES                      |
| AWS SageMaker            | YES                        | YES                     | YES                      |
| AWS Step Functions, Glue | YES                        | YES                     | YES                      |
| AWS Lambda (serverless)  | YES                        | YES                     | YES                      |
| Amazon Athena            | YES                        | YES                     | YES                      |
| AWS IAM, CloudWatch      | YES                        | YES                     | YES                      |
| SpaCy + BERT NLP         | YES                        | YES                     | YES                      |
| LSTM / RNN deep learning | YES                        | YES                     | YES                      |
| A/B testing frameworks   | YES                        | YES                     | YES                      |
| CRISP-DM methodology     | YES                        | YES                     | YES                      |
| MLOps CI/CD + IaC        | YES                        | YES                     | YES                      |
| React.js                 | YES                        | YES                     | YES                      |
| Angular                  | YES                        | YES                     | YES                      |
| Vue.js                   | YES                        | YES                     | YES                      |
| Node.js                  | YES                        | YES                     | YES                      |
| Java Spring Boot         | YES                        | YES                     | YES                      |
| Python Django            | YES                        | YES                     | YES                      |
| PostgreSQL               | YES                        | YES                     | YES                      |
| Tailwind CSS             | YES                        | YES                     | YES                      |
| OAuth 2.0 / JWT          | YES                        | YES                     | YES                      |
| GitHub Actions           | NO (use Jenkins/CodeBuild) | YES                     | YES                      |
| AWS CodePipeline         | YES                        | YES                     | YES                      |
| Microservices arch       | YES                        | YES                     | YES                      |
| Jira / Agile sprints     | YES                        | YES                     | YES                      |

**Project-to-role mapping defaults (when folding for a given target role type):**

- **AI / Agentic AI / ML Engineer roles** → put Inbox Agent + MCoA + RAG work at TAMU; mention
  LangGraph, Vertex AI, Gemini, Claude prominently in TAMU bullets.
- **Data Engineer roles** → put pipeline/automation work at TCS (Python automation, REST/JSON
  parsing, web scraping) and FAI (Python+Pandas+SQLAlchemy, AWS S3 staging, validation pipelines,
  ELT). Add LangGraph/Vertex AI/agent orchestration as TAMU bullets if the JD calls for AI/LLM
  data engineering.
- **Data Scientist / ML roles** → put deep learning (CNN-LSTM, FFT/Wavelet signal processing,
  PyTorch, NASA C-MAPS RUL estimation) at FAI if the role calls for ML/signal work; SAR thesis
  (Swin2SR, RCAN, 8 SR architectures) at TAMU; Bayesian inference can go at TAMU or as a
  research bullet at TCS.
- **Business / Reporting Analyst roles** → no project-folding needed; the Power BI / SQL /
  validation work is already in the canonical experience.
- **Corporate Dev / Strategy roles** → Walmart-FRED forecast modeling folds into TCS as a
  time-series forecasting bullet; MCoA folds as "Python automation tooling — web scraping
  and visual extraction patterns" at TCS.

**Interview prep flag (state this in the report-back):** when bullets fold projects into
experience, remind the user to be ready in the interview to discuss those bullets as if they
happened in the job context — who the stakeholder was, who else was on the team, what the
manager said. The technical answers are real; only the framing needs rehearsal.

**Domain-consistent project folding (MANDATORY — user-confirmed):** When folding project work
into an employer's bullets, the project must be **domain-consistent with that employer**.
Mismatched domain framing reads as a confused resume and a recruiter will flag it.

- TAMU (education / academic institution) → fold projects with education, student, retention,
  research, mentorship, or general data-platform angles (e.g. Canvas LMS API + 37% retention,
  Duo Mobile $29K savings analysis, deep-learning research, SAR thesis).
  DO NOT fold finance/market-forecast (Walmart-FRED), insurance NLP, or supply-chain ML at TAMU.
- TCS / Owens Corning (consulting / manufacturing) → supply chain, operations, automation,
  cross-team liaison, MLOps / SageMaker, A/B testing, anomaly detection. SAFE to fold finance-
  adjacent forecasting if framed as operational/cost forecasting.
- FAI (title insurance / financial services) → financial reporting, transaction analytics,
  underwriting NLP, vendor data validation. Walmart-FRED forecasting CAN fit here as
  finance-adjacent work; Bayesian inference CAN fit as risk modeling.
- Salwin (early career SWE/data intern) → keep light, foundational. Don't claim heavy ML or
  AI agent work here.

If a JD needs a specific story (e.g. "market forecast modeling") but the only employer where
that fits domain-wise is FAI, use FAI as the home for that bullet — don't force it into TAMU
just because TAMU is the most recent role. Pick the home by *credibility*, not by recency.

---

## STEP 3 — Build, compile, VERIFY, FILL, deliver

Use Jake's template (see `assets/resume_template.tex` and `assets/coverletter_template.tex` for
the exact preamble & custom commands). Format rules:
- One page; `\pdfgentounicode=1` (ATS-safe); justified body; flush-left `\small{...}` skill blocks;
  preamble `\topmargin -.9in`, `\textheight +1.9in`; inter-section `\vspace{-14pt/-16pt/-18pt}`.
  Cover letter uses the simpler letter preamble.
- **SPACING STANDARDS (mandatory — tightens layout without overlapping text):**
  - Header-to-Summary gap: `\vspace{-22pt}` (NOT `-18pt`). The tighter gap removes the blank
    strip between the name/contact line and the Summary section rule.
  - Bullet inter-item spacing: `\resumeItemListStart` MUST use
    `\begin{itemize}[leftmargin=0.15in, itemsep=0pt, topsep=2pt, parsep=0pt]`.
    `parsep=0pt` removes paragraph-spacing inside multi-line bullets; `itemsep=0pt` makes
    spacing between bullets uniform (with `itemsep=2pt` the gap between adjacent bullets
    varied visibly when one bullet ended mid-line). This is safe ONLY when paired with
    `\vspace{-2pt}` in `\resumeItem` — see next rule.
  - `\resumeItem` trailing space: keep `\vspace{-2pt}` (the original). Combining `itemsep=0pt`
    with `\vspace{-4pt}` causes bullet text to overlap. DO NOT reduce below `-2pt`.
  - These changes free roughly 0.4–0.6in vs. the old defaults — fill with one extra bullet
    on the lead role or expand an existing short bullet before checking the bottom margin.
- **MARGIN / EDGE-ALIGNMENT RULE (mandatory — both edges flush to the section rule):**
  - `\resumeSubHeadingListStart` MUST use `leftmargin=0in` (NOT `0.15in`). The `0.15in` value
    tab-indents every Experience/Education/Leadership/Project subheading ~0.15in to the right of
    the full-width section rule, while plain `\small{...}` Summary/Skills blocks sit flush — the
    mismatch looks like a stray tab. `0in` makes subheadings flush-left with the rule, matching
    Summary/Skills. (Bullets keep their own `\resumeItemListStart` `leftmargin=0.15in` — they
    SHOULD be indented under their heading.)
  - All three subheading tabulars (`\resumeSubheading`, `\resumeSubSubheading`,
    `\resumeProjectHeading`) MUST be `\begin{tabular*}{\textwidth}` (NOT `0.97\textwidth`). The
    `0.97` value was paired with the old `0.15in` indent; with `leftmargin=0in` it leaves the
    right-side dates/locations inset ~0.03in short of the right rule. Full `\textwidth` makes the
    right column (dates, locations, "Expected ..." labels) reach the right margin rule cleanly.
  - The shipped `assets/resume_template.tex` already encodes both fixes — copy it verbatim and do
    NOT reintroduce `0.15in`/`0.97\textwidth`.
- **BULLET LINE-FILL RULE (mandatory — check in rendered PNG):**
  When a bullet's text perfectly fills exactly N lines at 100% width (both lines flush to the
  right margin), LaTeX renders a phantom empty line below it — wasting vertical space and
  looking odd. For every bullet, ensure ONE of:
  - **Line 2 (or last line) is 80–90% full** — trim a few words so the final line doesn't
    hit the right margin.
  - **Push to N+1 lines** — add a few words so the text naturally wraps to an additional
    partial line.
  Never leave a bullet where the last line is 100% full. Check this visually in the rendered
  PNG during the density-check loop (Step 3/Step 4).

Pipeline (run inside `Outputs/text files/YYYY-MM-DD/`):
0. **KEYWORD AUDIT (deterministic, before first compile):** grep the `.tex` case-insensitively for
   EVERY keyword on the Step 1.5 REQUIRED checklist (both acronym and long forms count as a hit).
   Target: **100% of required keywords present** (or explicitly flagged as unfixable in the
   honesty report) and **≥70% of preferred**. If a required keyword is missing, fruit-bowl-source
   a genuine bullet or Skills entry that carries it BEFORE compiling. Do not proceed with gaps.
1. `pdflatex -interaction=nonstopmode <File>.tex`
2. Confirm `pdfinfo <File>.pdf | grep Pages` == `Pages: 1`.
3. `pdftoppm -png -r 110 <File>.pdf preview` then **Read the PNG** to inspect layout.
3a. **VISUAL GAP CHECK (mandatory — inspect the PNG every build).** After reading the PNG, scan
   for noticeable white-space gaps BETWEEN sections — especially between Summary and Skills, or
   between Skills and Experience. These gaps signal under-filled content above, NOT a bottom-margin
   problem. Fix strategy (in order of preference):
   - **Add a bullet** to the thinnest experience block (First American first, then TCS, then TAMU).
     Always keep First American at ≥ 2 bullets. A new bullet fills one wrapped line and closes
     the visual gap.
   - **Expand a bullet** — add a tool, scope detail, or outcome to an existing short bullet so it
     wraps to a second line.
   - **Extend the Summary** by one phrase (~10–15 words) if bullets are already well-elaborated.
   After any gap-fill, recompile and rerun the bottom-margin script (Step 3b) — a gap-fill that
   closes mid-page space may simultaneously push the page to TOO_TIGHT. If it does, trim the
   Summary as the shock-absorber (Step 3b rules apply).
3b. **DETERMINISTIC BOTTOM-MARGIN CHECK (mandatory — do NOT rely on eyeballing).** Run:
   `python3 ~/.claude/skills/tailored-resume/assets/check_bottom_margin.py <File>.pdf`
   It rasterizes the page, finds the lowest line of ink, and measures the gap below it in inches:
   - `TOO_TIGHT` (gap < 0.30in, exit 1): the Certifications line is hugging the edge — **trim ONE
     Summary line and recompile.** A single short trim often shortens text WITHOUT dropping a wrapped
     line (gap won't change) — keep trimming until a whole wrapped line drops and the script prints `OK`.
   - `LOOSE` (gap > 0.90in, exit 3): page under-filled — elaborate a bullet or add a project (Step 4).
   - `OK` (0.30–0.90in, exit 0): packed with a clean, visible margin — proceed.
   The thumbnail can make a 0.07in gap look fine; this script is the source of truth. Loop
   compile → check → trim/fill until it prints `OK` BEFORE moving the PDF.
4. **DENSITY RULE (mandatory, every time, without being asked):** the page must be FULL —
   no empty space at the bottom, AND nothing overflowing past the bottom margin (Certifications
   must sit fully inside the page). If there's a gap: elaborate bullets (more tools/scope/methods/
   quantified outcomes) and/or add a tailored project. If it overflows: tighten/merge a bullet
   or trim 1–2 phrases from the Summary.
   Re-compile and re-inspect until packed-but-not-cut-off. Still ONE page.
4b. **OVERFLOW / OVERLAP CHECK (mandatory, AFTER step 4's gap-fill):** once the page looks full,
   re-inspect the rendered PNG specifically for content running off the page or borders/text
   overlapping. Confirm ALL of these before delivering:
   - The **Certifications** line (the last line) is fully visible with white space BELOW it —
     not touching or bleeding past the bottom edge.
   - No text is clipped at the bottom/right margins; no section rule overlaps text.
   - `pdfinfo | grep Pages` still reports `Pages: 1` (a hidden overflow line can silently push
     to page 2 — verify the count, don't assume).
   If any check fails, the page is over-packed: trim 1–2 phrases from the Summary and/or
   merge a bullet, then re-compile and re-inspect. Do NOT move/deliver the PDF until the last
   line sits cleanly inside the page with margin beneath it. The common failure mode is the gap-fill
   in step 4 pushing Certifications off the page — always confirm the fix didn't overshoot.
   - **TIGHT-BORDER RULE:** the authority on this is the Step 3b script, NOT your eye. If it prints
     `TOO_TIGHT`, remove ONE line/sentence from the Summary and recompile; repeat until the script
     prints `OK`. The Summary is the safe shock-absorber: trim it before touching bullets or projects.
     Note: trimming a few words often does NOT drop a wrapped line (the measured gap stays the same) —
     cut a full line's worth of words (≈10–15) so an entire wrapped line collapses.
5. Move the PDF: resume → `Outputs/Resume/YYYY-MM-DD/` (YYYY-MM-DD = the resume's CREATION date;
   if the dated folder doesn't exist yet, create it), cover letter (only if requested) →
   `Outputs/cover letter/YYYY-MM-DD/`.
6. Delete build artifacts (.aux .log .out .png) from `Outputs/text files/YYYY-MM-DD/`.
7. **RECORD IN TRACKING CSV (mandatory).** After moving the resume PDF, write its absolute
   path into `Job_Hunt/Job_Matches.csv` in the `resume_path` column of the matching row
   (match by company/title/url). Columns order:
   `match,match_score,title,company,location,remote,salary,citizenship_or_clearance_required,posted_date,role_relevant,skills_matched,skills_missing,reason,url,searched_role,jd_path,resume_path,status`
   — `resume_path` is the 2nd-to-last field (between `jd_path` and `status`). Paths may contain
   spaces but no commas, so leave them unquoted to match the file's existing style. If no matching
   row exists, append a new row with at least title/company/url/resume_path filled in.

---

## STEP 4 — Output folder structure (STRICT, user-confirmed)

Base: `/home/vigneshwar-lokoji/Asus/asus/final folder/hunt/Job_Hunt/Outputs/`
- `Resume/YYYY-MM-DD/`       → final resume PDFs ONLY, foldered by creation date — create the
  dated folder if missing. (User instruction 2026-07-22; supersedes the old `gemini resume/`
  destination — do NOT save new resumes there.)
- `cover letter/YYYY-MM-DD/` → final cover-letter PDFs ONLY.
- `text files/YYYY-MM-DD/`   → ALL `.tex` (resume AND cover letter), ALL `.md` notes, ALL `.txt`
  (pasteable cover-letter text, Q&A answers). The user considers `.tex` a "text file".
- `email/YYYY-MM-DD/`        → recruiter/application email replies & Q&A as `.txt`.
- Keep the Outputs root clean. Compile in `text files/YYYY-MM-DD/`, then move the PDF out.

Naming: `<Company_or_Role>_Resume.tex/pdf`, `<...>_CoverLetter.tex/pdf`.

---

## STEP 5 — Report back

**WHEN A RESUME IS CREATED (no explanation mode — user-confirmed preference):**
- State only the file path and a one-line confirmation (e.g. "0.447in OK, one page").
- Add ONE line of screening metrics: required-keyword coverage and the recruiter-critic's raw vs.
  post-build match estimate (e.g. "Keywords 14/14 required, 8/10 preferred; critic score 71 → 93").
  Any required keyword honestly unfillable is named here — nothing else.
- Do NOT explain how the resume was tailored, do NOT include JD-to-bullet mapping tables, do NOT
  offer interview prep.
- **Cover letters ONLY on explicit request** (user instruction 2026-07-22 — reverses the earlier
  build-by-default rule). Do NOT build a cover letter unless the user asks for one in that turn.
- This mode applies to standard resume builds. The user does NOT want the walkthrough after each build.

**WHEN A RESUME IS NOT CREATED (skip / honesty flag mode):**
- Explain clearly why the role is being skipped: list hard gates, missing required experience,
  and any honest reframe limits.
- Always offer a concrete next step (paste another JD, look for a different role family).

Cover letters (only when explicitly requested): 4 short paragraphs — (1) role + why-fit hook,
(2) walk through relevant roles with quantified wins, (3) tools/methods + communication,
(4) honest gap disclosure (if any) + close.
Q&A answers: keep to 3–4 sentences unless told otherwise.

---

## Reference

Full human-readable playbook: `Outputs/text files/RESUME_PLAYBOOK.md`.
Memory profile: `~/.claude/projects/-home-vigneshwar-lokoji-Desktop/memory/job_hunt_profile.md`.
