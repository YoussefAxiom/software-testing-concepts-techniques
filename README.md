# Software testing: executed test cases and observations

The practical package for the **Introduction to Software Testing Concepts & Techniques** course on MaharaTech (ITIDA). Where the ISTQB package next door designs tests, this one runs them and records what actually happened.

**Course:** Introduction to Software Testing Concepts & Techniques, MaharaTech (ITIDA), completed December 2026.
**Certificate:** [verify it](https://maharatech.gov.eg/mod/customcert/verify_certificate.php?code=jiIWdcwGDd) · Credential ID `jiIWdcwGDd` · [image](certificate/certificate.png)

**System under test:** [automationexercise.com](https://automationexercise.com/), a public shop published for testing practice.
**Session:** 29 December 2026, 15:05–15:07 EET, Chrome, signed out, empty cart. No account created, nothing purchased.

## Result of the session

| | |
| --- | --- |
| Cases designed | 8 |
| Cases run | 7 |
| Passed | 6 |
| Failed | 0 |
| Observations raised | 1, usability, not a functional defect |
| Blocked, not run | 1, kept read-only on purpose |

These numbers are not typed from memory: `check_run.py` reads `test-cases.csv` and `execution-log.md`, counts the verdicts, and fails if the two disagree case by case. An earlier version of this table said 8 run and 7 passed, which the CSV contradicts - the corrected table above is the one the checker produces.

The full run is in [`execution-log.md`](execution-log.md). The one observation is written up in [`observations.md`](observations.md) with what was seen, why it is not filed as a defect, and what would make it one.

## What was actually checked

- The home page renders with its navigation and 34 featured products, each with a name and a price
- The catalogue page shows the same 34 products
- Product detail 1 matches its catalogue tile: Blue Top, Rs. 500, Women > Tops, in stock
- A search for `zzzqqq` returns zero products
- The empty cart says it is empty and links back to the catalogue
- A login with a wrong password is refused with a message, and the user stays on the login page
- The eight brand counts in the catalogue sidebar add up to the 34 products on the page

## Files

| File | What it is |
| --- | --- |
| `test-cases.csv` | The cases, with the technique that produced each one |
| `execution-log.md` | Every case, what was expected, what was observed, and the verdict |
| `observations.md` | The one usability observation, with the evidence |
| `certificate/certificate.png` | The certificate, captured from the issuer's verification page |

## How to read a verdict here

`Pass` means the observed behaviour matched the expected result written down before the run. `Observation` means the page did something a shopper would notice but nothing that contradicts what the page promises. Nothing was marked pass because it "looked fine".

## The checker

`check_run.py` treats the execution log as the evidence and the CSV as the summary, then makes them agree or fails:

- every case in the CSV has a section in the log, and every log section has a row in the CSV
- the verdict in the CSV matches the verdict in the log, ignoring a trailing `, see observations.md`
- a `Pass`, `Fail` or `Observation` with no observed result is an error, because a verdict without an observation is a claim
- a `Blocked` case needs no observation, only the reason it was not run

```bash
python check_run.py test-cases.csv execution-log.md
python -m unittest -v     # 8 tests
```

## Interview question

**Why does it matter that a summary table and a prose log can drift apart?**

Because the log is the evidence and the table is what everyone reads. When they drift, the table makes a claim nothing supports, and nobody notices until someone checks - which is usually a customer. This repository had exactly that: the table said 8 cases run and 7 passed, while the CSV held 6 passes, 1 observation and 1 blocked case. The fix is not care, it is a check that runs on every push and fails on disagreement.

## Traceability

`requirements.csv` lists what the session was supposed to verify; `traceability.csv` links each requirement to the case that covers it; `check_traceability.py` fails if the link is missing in either direction.

```bash
python3 check_traceability.py
```

```
8 requirements, 8 cases, 8 links

REQ-01  TC-01  The home page shows the navigation and the featured products
REQ-02  TC-02  The catalogue lists every product with a name and a price
REQ-03  TC-03  A product detail page shows the same name and price as its catalogue tile
REQ-04  TC-04  Searching for a term that matches nothing returns no products
REQ-05  TC-05  The cart reports that it is empty when nothing has been added
REQ-06  TC-06  A login with a wrong password is refused and the user stays on the login page
REQ-07  TC-07  The brand filter counts in the sidebar add up to the products shown
REQ-08  TC-08  Adding a product to an empty cart creates one line at the catalogue price

every requirement is covered and every case belongs to a requirement
```

It earned its place on the first run: the matrix was written from the case list and `TC-08`, the case that was blocked, belonged to no requirement at all. Either the case was testing something nobody asked for or a requirement was missing from the list - a requirement was missing, and `REQ-08` was written for it.

## Interview question: when is a full regression run the right call, and when is a selective one?

A full run is right when the change touches something shared - a build file, an authentication layer, a data migration - because the blast radius is unknown and the cheap answer is "prove everything still works". A selective run is right when the change is local and the traceability matrix can name the cases that reach it: change the cart total calculation, run the cart cases plus the ones that assert a total, and skip the search cases. The trap is a selective run whose selection is a guess rather than a mapping, which is exactly what the matrix above exists to prevent.
