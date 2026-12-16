# RideConnect

Peer-to-peer ride sharing for the VIT Vellore campus. Students and staff who are already driving somewhere (home, the railway station, the airport, the hospital) offer their empty seats, and others going the same way book a seat and split the trip cost. Think of it as Uber without the fleet: every driver is a verified member of the campus.

BCSE301P Software Engineering Lab - team project.

| | |
|---|---|
| Student | Somasekar Naidu L |
| Reg. No | 24BCE0912 |
| Course | BCSE301P Software Engineering Lab |
| Faculty | Prof Anil Kumar K, SCOPE |
| Process model | Feature-Driven Development (FDD), 2-week iterations |

## Team

| Member | Reg. No | Role (Exp 1-3) |
|---|---|---|
| Somasekar Naidu L | 24BCE0912 | _to be filled_ |
| _member 2_ | | |
| _member 3_ | | |
| _member 4_ | | |

## Main features (semester scope)

- Driver verification (licence and vehicle documents checked by an admin)
- Posting a ride offer with route, departure time and number of seats
- Searching rides and matching riders to drivers whose route passes near them
- Seat booking with capacity limits, accept / reject by the driver
- Fare split and in-app payment through a payment gateway
- Live trip tracking and an SOS button that alerts the campus security office
- Ratings for drivers and riders, and notifications for every booking change

Out of scope this semester: surge pricing, commercial drivers, insurance claims.

## Repository layout

```
rideconnect/
├── README.md
├── data/                          sample dataset and generator script
└── docs/
    ├── exp1-process-model.md      Experiment 1 report (Markdown)
    └── exp1-process-model/
        ├── exp1-process-model.docx
        ├── rideconnect-exp1-tables.xlsx   all tables and the bar chart (Google Sheets export)
        ├── decision-matrix.xlsx
        └── screenshots/           desktop screenshots used in the report
```

Later experiments will add `docs/exp2-wbs/` to `docs/exp10-ui/`, `src/` and `tests/`.

## Experiments

| Exp | Topic | Tag |
|---|---|---|
| 1 | Process model selection | `exp1-final` |

## Tables and chart

All tables for Experiment 1 and the weighted-score bar chart were made in Google Sheets. `rideconnect-exp1-tables.xlsx` is a copy of that spreadsheet; the decision matrix uses formulas, so changing a weight or score updates the result.
