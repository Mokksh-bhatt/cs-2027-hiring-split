# CS 2027 Hiring Split Audit

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Dependencies: None](https://img.shields.io/badge/Dependencies-stdlib%20only-orange.svg)

A zero-dependency Python CLI and primary-source CSV dataset auditing the 2026-2027 computer science job market split across the US and India.

![CS 2027 Hiring Split CLI Demo](assets/cs_2027_audit_demo.gif)

- **Live Interactive Web Calculator (zero signup, US + India):** https://mokksh-bhatt.github.io/cs-2027-hiring-split/
- **Watch Short #1 (54s audit):** https://youtube.com/shorts/gKlxDWf8jJI
- **Full 8-min breakdown (CS 2027):** https://youtu.be/PF-QdIAd1l8

## Quickstart (under 60 seconds)

```bash
git clone https://github.com/Mokksh-bhatt/cs-2027-hiring-split.git
cd cs-2027-hiring-split
python cs_2027_audit.py --all
```

Run a single section or test your own tuition loan math:

```bash
python cs_2027_audit.py --postings
python cs_2027_audit.py --paradox
python cs_2027_audit.py --supply
python cs_2027_audit.py --roi --tuition 90000 --apr 7.0 --start-salary 87000 --currency USD
python cs_2027_audit.py --roi --tuition 1800000 --apr 9.5 --start-salary 600000 --currency INR
```

## Key Verified Numbers

| Metric | Value | Source | Period |
| --- | --- | --- | --- |
| Senior-level US software postings share | 69.3% | Indeed Hiring Lab | Q1 2026 |
| Entry-level US software postings share | 4.5% | Indeed Hiring Lab | Q1 2026 |
| Software postings index (Feb 2020 = 100) | 78.9 (up from 61.1) | Indeed Hiring Lab | Q1 2026 |
| CS recent-grad unemployment | 7.0% (CE: 7.8%) | NY Fed | 2026 |
| CS recent-grad underemployment | 19.1% (all majors: 42%+) | NY Fed | 2026 |
| CS early-career median pay | $87,000 (mid: $120,000) | NY Fed | 2026 |
| 4-yr undergrad CS enrollment YoY | -8.4% Spring / -12.4% Prelim Fall | NSCRC | 2026 |
| Nov 2026 AI-cited US job cuts | 20,992 (vs 1,265 Oct; 142,393 YTD) | Challenger, Gray & Christmas | Nov 2026 |

## Primary Sources

- **Indeed Hiring Lab** (software development postings by experience level and index): https://www.hiringlab.org/
- **Federal Reserve Bank of New York** (Labor Market for Recent College Graduates): https://www.newyorkfed.org/research/college-labor-market
- **National Student Clearinghouse Research Center** (enrollment estimates): https://nscresearchcenter.org/
- **Challenger, Gray & Christmas** (November 2026 job cut report): https://www.challengergray.com/

## Video Walkthrough (Live Hop-2 Links)

- **Short #1 (Only 4.5% of Coding Jobs Are Entry-Level Now):** https://youtube.com/shorts/gKlxDWf8jJI
- **Full Audit (Don't Study Computer Science in 2027 Until You See This):** https://youtu.be/PF-QdIAd1l8
- **Short #2 (Scheduled Dec 22, 2026 — $140K vs $28K CS Degree Math):** https://youtube.com/shorts/zeJkuQxDSSo

## License

MIT License. See [LICENSE](LICENSE).
