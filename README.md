# 🌿 Pool of Bethesda
## Geography of the Soul Audit

The Geography of the Soul Audit is a spiritual formation assessment inspired by the themes and framework presented in *Pool of Bethesda* by Daryl Horton.

The audit helps participants identify their current spiritual geography, understand how closely they align with key archetypes, and discover practical next steps for growth.

## 📖 From the Book to the Journey

The Geography of the Soul Audit helps readers of *Pool of Bethesda* identify their current spiritual geography and explore practical next steps for growth.

🌿 [Launch the Geography of the Soul Audit](https://pool-of-bethesda-audit.streamlit.app/)
---

## ✨ Features

### Interactive Assessment
A guided 12-question assessment built with Streamlit.

### Archetype Profile Matching
Responses are analyzed across four dimensions:

- Motivation
- Activity
- Maturity
- Stance

Results are compared against archetype profiles using normalized scoring.

### Archetypes

- The Pool Dweller
- The Waiting Room Resident
- The Wilderness Survivor
- The Field Steward

### Primary & Secondary Archetypes

The assessment identifies:

- Primary Archetype
- Primary Similarity Score
- Secondary Archetype
- Secondary Similarity Score

### Personalized Growth Plan

Each archetype includes:

- Diagnosis
- Spiritual Entropy Point
- Metabolic Gap
- Current Strengths
- Growth Watch Areas
- Three Immediate Labors
- Next Horizon

### Professional PDF Report

Generate a branded assessment report that includes:

- Cover page
- Assessment summary
- Diagnostic profile
- Archetype analysis
- Growth recommendations

---

## 🏗 Project Structure

```text
indicator_tool/
│
├── app.py
├── content.py
├── models.py
├── scoring.py
├── state.py
├── pdf_generator.py
├── requirements.txt
│
├── assets/
│   ├── bethesda_cover.jpeg
│   └── bethesda_logo.jpeg
│
├── data/
│   └── questions.json
│
├── tests/
│   ├── fixtures.py
│   ├── test_scoring.py
│   └── test_archetypes.py
│
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/geography-of-the-soul-audit.git

cd geography-of-the-soul-audit
```

Create a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🧪 Running Tests

Run all tests:

```bash
pytest
```

Verbose output:

```bash
pytest -v
```

---

## 📖 About the Framework

The assessment is built around the movement:

> From Waiting to Purpose

Participants are evaluated not on doctrinal knowledge but on how faith is functioning in practice.

The framework explores:

- Relief vs. Restoration
- Maintenance vs. Stewardship
- Waiting vs. Working
- Survival vs. Witness

The goal is not merely identification but movement toward purpose, stewardship, and spiritual maturity.

---

## 👤 Author

**Daryl Horton**

Creator of *[Pool of Bethesda](https://link.amazon/B0da2tXOa)* and the [Geography of the Soul Audit](https://pool-of-bethesda-audit.streamlit.app/).

---

## 📄 License

All rights reserved.

The source code, assessment framework, archetype definitions, branding, and associated content are the intellectual property of Daryl Horton unless otherwise stated.
