#!/usr/bin/env python3
"""
cs_2027_audit.py - Zero-dependency audit CLI for 2026-2027 CS hiring data.

Reads verified primary-source CSVs in ./data/ and prints compact, high-contrast
reports sized for 76-column terminal windows (readable at 200% zoom on 1080p).
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
WIDTH = 76


class Palette:
    def __init__(self, enabled: bool) -> None:
        self.reset = "\033[0m" if enabled else ""
        self.bold = "\033[1m" if enabled else ""
        self.dim = "\033[2m" if enabled else ""
        self.green = "\033[92m" if enabled else ""
        self.red = "\033[91m" if enabled else ""
        self.yellow = "\033[93m" if enabled else ""
        self.cyan = "\033[96m" if enabled else ""
        self.white = "\033[97m" if enabled else ""


def read_csv_rows(filename: str) -> list[dict[str, str]]:
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing data file: {path}")
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def rule(char: str = "=", width: int = WIDTH) -> str:
    return char * width


def header(title: str, subtitle: str, p: Palette) -> None:
    print()
    print(f"{p.cyan}{rule('=')}{p.reset}")
    print(f"{p.bold}{p.white} {title}{p.reset}")
    print(f"{p.dim} {subtitle}{p.reset}")
    print(f"{p.cyan}{rule('=')}{p.reset}")


def ascii_bar(pct: float, max_pct: float = 100.0, width: int = 34) -> str:
    filled = max(1, round((pct / max_pct) * width)) if pct > 0 else 0
    return "#" * filled + "." * max(0, width - filled)


def monthly_payment(principal: float, annual_apr_pct: float, years: int) -> float:
    if principal <= 0:
        return 0.0
    months = years * 12
    r = (annual_apr_pct / 100.0) / 12.0
    if r == 0:
        return principal / months
    return principal * (r * math.pow(1.0 + r, months)) / (math.pow(1.0 + r, months) - 1.0)


def format_money(amount: float, currency: str, monthly: bool = False) -> str:
    if currency == "INR":
        if monthly or amount < 100_000:
            return f"INR {amount:,.0f}"
        lakhs = amount / 100_000.0
        return f"INR {lakhs:,.2f}L"
    return f"${amount:,.0f}"


def section_postings(p: Palette) -> None:
    rows = read_csv_rows("postings_by_level_2026.csv")
    ny_rows = read_csv_rows("nyfed_cs_2026.csv")
    index_val = next(
        (r["value"] for r in ny_rows if "Postings Index" in r["metric"]),
        "78.9",
    )

    header(
        "1. INDEED Q1 2026 SOFTWARE POSTINGS SPLIT",
        "Source: Indeed Hiring Lab | US software development postings",
        p,
    )

    for row in rows:
        label = row["level"]
        pct = float(row["share_pct"])
        bar = ascii_bar(pct, max_pct=75.0, width=28)
        color = p.green if pct >= 50 else (p.yellow if pct >= 15 else p.red)
        tag = "  <-- SQUEEZE" if pct < 10 else ""
        print(f" {label:<22} {color}{bar}{p.reset} {p.bold}{pct:5.1f}%{p.reset}{p.red}{tag}{p.reset}")

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}Postings Index (Feb 2020=100):{p.reset} {p.cyan}{index_val}{p.reset}  (up from 61.1 mid-2025 low)")
    print(f" {p.bold}Takeaway:{p.reset} 15.4 senior roles exist for every 1 entry-level posting.")


def section_paradox(p: Palette) -> None:
    rows = read_csv_rows("nyfed_cs_2026.csv")
    header(
        "2. NY FED 2026 CS RECENT-GRAD PARADOX",
        "Source: Federal Reserve Bank of New York (2026, ages 22-27)",
        p,
    )

    for row in rows:
        metric = row["metric"]
        if "Postings Index" in metric:
            continue
        val = row["value"]
        comp = row["comparison_all_majors"]
        if "(%)" in metric:
            v_str = f"{float(val):.1f}%"
            c_str = f"all majors {comp}%"
            color = p.red if "Unemployment" in metric else p.green
        else:
            v_str = f"${float(val):,.0f}"
            if comp == "48000-52000":
                c_str = "all majors $48K-$52K"
            elif "-" in comp:
                c_str = f"all majors ${comp}"
            else:
                c_str = f"all majors ${float(comp):,.0f}"
            color = p.green
        print(f" {metric:<33} {color}{p.bold}{v_str:>9}{p.reset}  {p.dim}({c_str}){p.reset}")

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}Takeaway:{p.reset} Hardest door to open (7.0% unemp), #1 payoff once inside.")


def section_supply(p: Palette) -> None:
    nscrc_rows = read_csv_rows("nscrc_cs_enrollment_2026.csv")
    layoff_rows = read_csv_rows("challenger_ai_layoffs_2026.csv")

    header(
        "3. ENROLLMENT COLLAPSE & NOV 2026 AI-WASHING",
        "Sources: NSCRC (2026) | Challenger, Gray & Christmas (Nov 2026)",
        p,
    )

    print(f" {p.bold}US CS Enrollment YoY Change:{p.reset}")
    for row in nscrc_rows:
        chg = float(row["change_pct"])
        label = f"{row['period']} {row['series']}"
        short_lbl = (
            label.replace("Preliminary ", "Prelim ")
            .replace(" Enrollment", "")
            .replace("Undergrad ", "")
        )
        print(f"  {short_lbl:<42} {p.red}{p.bold}{chg:+6.1f}%{p.reset}")

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}US Announced Job Cuts (Challenger, Nov 2026):{p.reset}")
    for row in layoff_rows:
        val = int(float(row["value"]))
        comp = row["comparison"]
        extra = f"  [{comp}]" if comp != "N/A" else ""
        color = p.red if "Nov 2026 AI" in row["metric"] else p.yellow
        print(f"  {row['metric']:<32} {color}{p.bold}{val:>9,}{p.reset}{p.dim}{extra}{p.reset}")

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}Takeaway:{p.reset} AI-cited cuts jumped 16.6x in one month (1,265 -> 20,992).")


def eval_scenario(
    name: str,
    debt: float,
    apr: float,
    years: int,
    start_salary: float,
    currency: str,
    p: Palette,
) -> None:
    pmt = monthly_payment(debt, apr, years)
    total_paid = pmt * years * 12
    interest = max(0.0, total_paid - debt)
    ratio = (debt / start_salary) * 100.0 if start_salary > 0 else 0.0
    status_txt = "PASS" if ratio <= 50.0 else "FAIL"
    status_col = p.green if status_txt == "PASS" else p.red

    print(f" {name:<25} Debt {format_money(debt, currency):>10} | Y1 {format_money(start_salary, currency):>10}")
    print(
        f"   {years}y@{apr:.1f}% -> {format_money(pmt, currency, monthly=True)}/mo | Int {format_money(interest, currency):>10}"
        f" | Debt/Y1 {ratio:5.1f}%  {status_col}{p.bold}[{status_txt}]{p.reset}"
    )


def section_roi(
    p: Palette,
    custom_tuition: float | None = None,
    apr: float = 7.0,
    years: int = 10,
    custom_salary: float | None = None,
    currency: str = "USD",
) -> None:
    header(
        "4. US & INDIA DEGREE ROI BREAK-EVEN SIMULATOR",
        "Rule of thumb: Total debt <= 50% of realistic Year-1 gross pay",
        p,
    )

    if custom_tuition is not None:
        salary = custom_salary if custom_salary is not None else (87_000 if currency == "USD" else 800_000)
        print(f" {p.bold}Custom Scenario ({currency}):{p.reset}")
        eval_scenario("Custom Path", custom_tuition, apr, years, salary, currency, p)
        print(f" {rule('-', WIDTH - 2)}")

    print(f" {p.bold}US Paths (USD, 10-yr loan @ {apr:.1f}% APR, NY Fed $87K Y1):{p.reset}")
    eval_scenario("Private 4-Yr ($140K)", 140_000, apr, years, 87_000, "USD", p)
    eval_scenario("2+2 In-State ($28K)", 28_000, apr, years, 87_000, "USD", p)
    eval_scenario("Self-Taught + Repo", 0, apr, years, 87_000, "USD", p)

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}India Paths (INR, 10-yr loan @ 9.5% APR, entry baselines):{p.reset}")
    eval_scenario("Private BTech (28L)", 2_800_000, 9.5, years, 600_000, "INR", p)
    eval_scenario("Tier-2 Private (8L)", 800_000, 9.5, years, 600_000, "INR", p)
    eval_scenario("Public / Tier-1 (2L)", 200_000, 9.5, years, 1_200_000, "INR", p)

    print(f" {rule('-', WIDTH - 2)}")
    print(f" {p.bold}Takeaway:{p.reset} High debt turns a 7.0% unemployment wait into a trap.")


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Audit 2026-2027 CS hiring, paradox, supply, layoffs, and degree ROI."
    )
    ap.add_argument("--all", action="store_true", help="Run all 4 audit sections")
    ap.add_argument("--postings", action="store_true", help="Indeed Q1 2026 postings split")
    ap.add_argument("--paradox", action="store_true", help="NY Fed 2026 CS grad paradox")
    ap.add_argument("--supply", action="store_true", help="NSCRC enrollment + Challenger Nov 2026 layoffs")
    ap.add_argument("--roi", action="store_true", help="US & India degree ROI simulator")
    ap.add_argument("--tuition", type=float, default=None, help="Custom loan/tuition amount")
    ap.add_argument("--apr", type=float, default=7.0, help="Annual interest rate percentage")
    ap.add_argument("--years", type=int, default=10, help="Repayment term in years")
    ap.add_argument("--start-salary", type=float, default=None, help="Expected Year-1 gross pay")
    ap.add_argument("--currency", choices=["USD", "INR"], default="USD", help="Currency for custom ROI")
    ap.add_argument("--no-color", action="store_true", help="Disable ANSI color codes")
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    p = Palette(enabled=(not args.no_color and sys.stdout.isatty()) or (not args.no_color and args.all))

    selected_any = any([args.all, args.postings, args.paradox, args.supply, args.roi])
    run_all = args.all or not selected_any

    if run_all or args.postings:
        section_postings(p)
    if run_all or args.paradox:
        section_paradox(p)
    if run_all or args.supply:
        section_supply(p)
    if run_all or args.roi:
        section_roi(
            p,
            custom_tuition=args.tuition,
            apr=args.apr,
            years=args.years,
            custom_salary=args.start_salary,
            currency=args.currency,
        )

    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
