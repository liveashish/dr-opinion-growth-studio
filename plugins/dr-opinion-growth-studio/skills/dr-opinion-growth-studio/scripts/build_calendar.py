#!/usr/bin/env python3
"""Build the monthly content calendar workbook (.xlsx, opens in Google Sheets).

Usage:
  python build_calendar.py calendar.json --out "Dr X - 2027-01 calendar.xlsx"

calendar.json:
{
  "doctor": "Dr. ...", "month": "2027-01",
  "topics": [ {"topic": "...", "source": "PAA / autocomplete / Reddit / season",
               "evidence": "...", "patient_need": 8, "specialty_fit": 9,
               "search_demand": 6, "effort": 7} ],
  "items": [ {"id": "P01", "date": "2027-01-05", "channel": "GBP", "language": "EN + 1 Odia line",
              "pillar": "...", "format": "tip image", "topic": "...", "keyword": "...",
              "hook": "...", "caption_en": "...", "caption_or": "...", "asset": "P01.png",
              "odia_flags": "..." } ]
}
Topic score = patient_need*0.4 + specialty_fit*0.3 + search_demand*0.2 + effort*0.1
(weights adapted from coreyhaines31/marketingskills content-strategy, MIT).
"""
import argparse
import datetime as dt
import json

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

HEAD = PatternFill("solid", fgColor="0F4C5C")
FLAG = PatternFill("solid", fgColor="FFF3CD")
WHITE = Font(color="FFFFFF", bold=True)

CAL_COLS = [
    ("Post", "id", 7), ("Date", "date", 12), ("Day", None, 6), ("Channel", "channel", 12),
    ("Language", "language", 14), ("Pillar", "pillar", 16), ("Format", "format", 14),
    ("Topic", "topic", 30), ("Keyword / patient question", "keyword", 28), ("Hook", "hook", 34),
    ("Caption (English)", "caption_en", 60), ("Caption (Odia)", "caption_or", 60),
    ("Image / video file", "asset", 22), ("Odia check flags", "odia_flags", 30),
    ("Team review", None, 13), ("Doctor approval", None, 15), ("Scheduled in Metricool", None, 12),
    ("Notes", "notes", 30),
]


def header(ws, cols):
    for i, (name, _, width) in enumerate(cols, 1):
        c = ws.cell(row=1, column=i, value=name)
        c.fill, c.font = HEAD, WHITE
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "B2"
    ws.row_dimensions[1].height = 32


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))

    wb = Workbook()
    ws = wb.active
    ws.title = "Calendar"
    header(ws, CAL_COLS)
    for r, it in enumerate(spec.get("items", []), 2):
        for c, (name, key, _) in enumerate(CAL_COLS, 1):
            val = it.get(key, "") if key else ""
            if name == "Day" and it.get("date"):
                try:
                    val = dt.date.fromisoformat(it["date"]).strftime("%a")
                except ValueError:
                    val = ""
            if name == "Team review":
                val = "Pending"
            if name == "Doctor approval":
                val = "Pending"
            if name == "Scheduled in Metricool":
                val = "No"
            cell = ws.cell(row=r, column=c, value=val)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if key == "odia_flags" and val:
                cell.fill = FLAG
    n = len(spec.get("items", [])) + 1
    for col, opts in (("O", '"Pending,OK,Changes needed"'), ("P", '"Pending,Approved,Changes requested"'), ("Q", '"No,Yes"')):
        dv = DataValidation(type="list", formula1=opts, allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"{col}2:{col}{max(n, 2)}")

    ts = wb.create_sheet("Topic research")
    tcols = [("Topic", "topic", 34), ("Where it came from", "source", 22), ("Evidence", "evidence", 50),
             ("Patient need (40%)", "patient_need", 11), ("Specialty fit (30%)", "specialty_fit", 11),
             ("Search demand (20%)", "search_demand", 11), ("Ease (10%)", "effort", 9), ("Score", None, 8)]
    header(ts, tcols)
    rows = []
    for t in spec.get("topics", []):
        score = round(t.get("patient_need", 0) * 0.4 + t.get("specialty_fit", 0) * 0.3 + t.get("search_demand", 0) * 0.2 + t.get("effort", 0) * 0.1, 1)
        rows.append((score, t))
    for r, (score, t) in enumerate(sorted(rows, key=lambda x: -x[0]), 2):
        for c, (name, key, _) in enumerate(tcols, 1):
            cell = ts.cell(row=r, column=c, value=t.get(key, "") if key else score)
            cell.alignment = Alignment(wrap_text=True, vertical="top")

    rm = wb.create_sheet("How to use")
    lines = [
        f"Doctor: {spec.get('doctor', '')}    Month: {spec.get('month', '')}",
        "1. Team review: check every row, especially yellow 'Odia check flags'. Set Team review to OK or Changes needed.",
        "2. Send the approval pack PDF to the doctor on WhatsApp. Mark Doctor approval when they reply.",
        "3. Only approved rows get scheduled in Metricool. Then set 'Scheduled in Metricool' to Yes.",
        "4. Any Odia correction: add it to the Odia glossary in Drive so it is never repeated.",
    ]
    for i, l in enumerate(lines, 1):
        rm.cell(row=i, column=1, value=l)
    rm.column_dimensions["A"].width = 120
    wb.save(a.out)
    print(f"OK {a.out} ({n - 1} posts, {len(rows)} topics)")


if __name__ == "__main__":
    main()
