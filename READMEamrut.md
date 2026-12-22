# AMRUT 2.0 — Knowledge Repository

Knowledge, orders, and guidelines repository for the **AMRUT 2.0** project (Survey of India / MoHUA geo-database mapping).

## Contents

- [`md/`](md/) — captured documents as Markdown (full details, dates, and summaries included in each file)
- Guidelines, orders, and reference material will be added here as they arrive.

## Document index

| Date | Document | Summary |
|---|---|---|
| 2023-12-15 | [AMRUT 2.0 Signed MoU (SoI–MoHUA)](md/2023-12-15_AMRUT-2.0-Signed-MoU.md) | Signed MoU between Survey of India and MoHUA for drone-based GIS mapping of Class-II towns: scope, deliverables (ORI, DSM/DTM, Urban GIS DB, A0 maps), Rs. 18,000/sq.km, 4-stage payment, Annexures I & II, 194 towns |
| 2025-12-10 | [T-2763 — SAP Revision letter](md/2025-12-10_T-2763_SAP-Revision-Letter.md) | SoI order: 192 of 322 AMRUT 2.0 towns need revised State Action Plans |
| — | [Annexure-I — State-wise Area Details](md/Annexure-I_State-Wise-Area-Details.md) | Town-wise area comparison (MoHUA vs State KML vs 1:2K grids); basis of the 192 figure |
| — | [Status of AMRUT 2.0 Funds — tracker](md/Status-of-AMRUT-2.0-Funds-Tracker.md) | Empty tracking template for excess-area (>100 sqkm) payments due from states |

## DSM-to-DTM Conversion Methodology (`methods/`)

| Date | Document | Summary |
|---|---|---|
| 2026-12-17 | [Dale Technologies — Vector Data Methodology & Undertaking](methods/2026-12-17_Dale-Methodology-Vector-Data-and-Undertaking.md) | Building macro vs FE building/waterbody vector filtering for DSM-to-DTM conversion |
| 2026-12-17 | [Dale Technologies — Undertaking of Data Security](methods/2026-12-17_Dale-Undertaking-of-Data-Security.md) | Data security & post-project deletion undertaking for GeM contract `GEMC-511687722861423` |
| 2026-12-21 | [Dale Technologies — Removing LAS Points in Terra Application](methods/2026-12-21_Dale-Removing-LAS-Points-Terra-Application.md) | MicroStation/TerraScan `Classify Points Inside Shapes` workflow (Ground → Unclassified) |

## Conventions

- One Markdown file per captured document, in `md/`, named `YYYY-MM-DD_Title.md` where the document carries a date.
- Each file records: capture date, issuing authority, and full content (verbatim where useful).
- No binary source files are kept — all details are captured in the Markdown itself.
