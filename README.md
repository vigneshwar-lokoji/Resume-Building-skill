# Resume Building Skill for Claude Code

## Overview

This is a **Claude Code skill** that automatically generates ATS-optimized, one-page, fully-packed tailored resumes for **Vigneshwar Lokoji** from job descriptions using **Jake's LaTeX resume template**.

The skill transforms a pasted job description into a professionally formatted resume that:
- ✅ Matches job requirements (ATS-safe keyword optimization)
- ✅ Fits on one page with strategic bullet points
- ✅ Uses Jake's proven resume LaTeX template (clean, professional design)
- ✅ Optionally generates matching cover letters
- ✅ Provides honest eligibility assessment before building

---

## What This Skill Does

When you trigger `/resume` and paste a job description, the skill:

1. **Evaluates fit honestly** — checks if the candidate meets minimum qualifications
2. **Gathers rich candidate facts** — reads from comprehensive experience files (Data Analytics, Data Engineering, Data Science, Software Engineering, Teaching)
3. **Tailors content** — selects and reframes most relevant experience for the target role
4. **Generates LaTeX** — builds a one-page resume using Jake's template
5. **Optional: Creates cover letter** — if requested, generates a matching cover letter
6. **Delivers output** — ready-to-compile LaTeX code and downloadable PDF

---

## Installation

### Option 1: Via CLI (Recommended)
```bash
git clone https://github.com/vigneshwar-lokoji/Resume-Building-skill.git
cp -r Resume-Building-skill ~/.claude/skills/tailored-resume
```

### Option 2: Manual Folder Upload
1. Download this repository
2. Copy the folder to `~/.claude/skills/tailored-resume`
3. Restart Claude Code

---

## Usage

### Basic Resume
```
/resume [paste job description]
```

### Resume + Cover Letter
```
/resume [paste job description] + cover letter
```

### Without command
Just paste a job description — the skill recognizes it automatically.

---

## How It Works

### Step 1: Eligibility Gate
Before generating anything, the skill evaluates:
- Does the candidate meet minimum/required qualifications?
- Are there domain gaps in "desired/preferred" skills?
- Are there hard blockers (e.g., security clearance, seniority level)?

**Hard gates that may trigger a skip recommendation:**
- Current-student requirement (candidate is M.S. graduate as of May 16, 2026)
- U.S. citizenship / security clearance for federal roles
- F-1 OPT exclusions
- Multi-year domain specialization not in background

### Step 2: Experience Selection
The skill reads from **source experience files**:
- `Data Analytics Experience.md` — Analyst roles, BI/dashboards, SQL
- `Data Engineering Experience.md` — ETL, cloud platforms, data pipelines
- `Data Science Experience.md` — ML, deep learning, A/B testing, CRISP-DM
- `Software Engineering Experience.md` — Web dev, APIs, full-stack
- `Teaching Academic Experience.md` — Math/CS instruction, mentoring
- `Projects.md` — Side projects, GitHub portfolio
- `Bio.md` — Core qualifications, education, certifications

### Step 3: Tailoring
Bullets are selected and reframed to match job keywords while staying truthful:
- Never fabricates experience
- Emphasizes relevant metrics and outcomes
- Uses industry terminology from the JD
- Maintains chronological accuracy

### Step 4: LaTeX Generation
Outputs a clean, one-page resume using **Jake's LaTeX template**:
- Professional serif typography
- Strategic whitespace
- ATS-friendly plain text conversion
- PDF-ready code

---

## Resume Template (Jake's)

The skill uses [Jake Gutierrez's GitHub resume template](https://github.com/jakegut/resume), a widely-respected LaTeX resume template known for:
- Elegant, minimal design
- ATS (Applicant Tracking System) compatibility
- Perfect one-page fit
- Industry-standard structure

---

## Example Output

**Input:** Amazon Data Engineer job description  
**Output:** One-page resume emphasizing:
- AWS (S3, Glue, Lambda, SageMaker) projects
- ETL pipeline architecture
- Data quality and optimization wins
- SQL / distributed systems experience

**Result:** A CV tailored to Amazon's tech stack and role level.

---

## Features

### ✅ Honesty-First Approach
- Never fabricates skills or experience
- Flags missing qualifications upfront
- Recommends skipping if hard gates exist
- Sets realistic expectations

### ✅ Multi-Track Support
- **Data Analytics** — BI dashboards, SQL, Python reporting
- **Data Engineering** — ETL, cloud platforms, Python/Scala
- **Data Science** — ML, deep learning, experimentation
- **Software Engineering** — Full-stack, APIs, frontend/backend
- **Teaching** — Math/CS instruction, curriculum, mentoring

### ✅ Flexible Output
- LaTeX source code (ready to compile)
- PDF download
- Optional cover letter
- Optional Q&A answers for specific prompts

### ✅ ATS-Optimized
- Keyword-matched to job description
- Plain-text parseable
- No fancy Unicode or graphics
- Chronological, role-based structure

---

## Candidate Profile

**Name:** Vigneshwar Lokoji  
**Education:** M.S. Data Science (completed May 16, 2026)  
**Specializations:**
- Data Analytics (BI, SQL, Python)
- Data Engineering (AWS, ETL, distributed systems)
- Data Science (ML, deep learning, A/B testing)
- Software Engineering (React, Node.js, full-stack)
- Teaching (High School/College Math, mentoring)

**Experience:**
- 5+ years across FAI, TCS, TAMU, Salwin, and freelance
- Proven track record: dashboard optimization (60% latency), ML pipeline automation, cost savings ($1.8M+), student retention improvements (37%)

---

## Requirements

- **Claude Code** (with Skills enabled)
- **Access to source experience files** (see paths in SKILL.md)
- **LaTeX compiler** (optional, for PDF generation)

---

## Integration

This skill works within **Claude Code** — a lightweight coding assistant from Anthropic. It's triggered by:
- `/resume` command
- Pasting a job description directly

No external APIs or authentication required.

---

## License

This skill is created for personal use by Vigneshwar Lokoji. The resume template is based on [Jake Gutierrez's resume template](https://github.com/jakegut/resume).

---

## Support & Feedback

For questions, issues, or improvements, open an issue on this repository or contact Vigneshwar Lokoji.

---

## Related Projects

- **Tailored Resume Skill** — This repository
- **Job Hunt Profile** — Career planning and opportunity tracking
- **Teaching Portfolio** — Academic portfolio for teaching career transition
- **Subscriber Counter Site** — Side project in progress

---

**Last Updated:** June 23, 2026  
**Skill Name:** `tailored-resume`  
**Trigger:** `/resume`
