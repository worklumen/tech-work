# Dale Technologies — Methodology for Using FE Vector Data (Buildings & Waterbodies) in DSM-to-DTM Conversion

| Field | Detail |
|---|---|
| **Correspondence Ref.** | 716191/2026/KERALA & LAKSHADWEEP WING |
| **File No.** | KLGDC-T044-B/1/2026-KER-SZ (Computer No. 33131) |
| **Date** | 17 December 2026 (2:54:44 PM +0530) |
| **From** | Samay Kumar Chintada, Manager Projects, Dale Technologies (`samay@daletechnologies.in`, Mob: +91-9110519265) |
| **To** | Kerela Wing (`ker.gdc.soi@gov.in`) |
| **Cc** | Raju Soi (`raju.soi@gov.in`), Madhuchembath Soi (`madhuchembath.soi@gov.in`), S Koti (`koti@dale-technologies.com`), Lal (`lal@dale-technologies.com`), Vamshi Mandarapu (`vamshi@dale-technologies.com`) |
| **Subject** | Re: Regarding Amrut FE Vector data |
| **Attachments** | 1. Methodology using vector data (1 MB)<br>2. Undertaking of data security.pdf (288 KB) |
| **Source File** | `methods/KLGDC-T044-B_1_2026-KER-SZ_correspondence_716191_2026_KERALA  LAKSHADWEEP WING_22-12-2026_12-51-22pm.pdf` |
| **Captured** | 2026-12-22 |

---

## Email Trail

### 17 December 2026 — Samay Kumar Chintada
> Dear Sir,
>
> With continuation of the meeting regarding to share the FE (Building footprint & waterbodies) data under the DSM to DTM conversion project,
>
> Please find the attached Methodology to remove the points inside the buildings and waterbodies using the vector data & undertaking certificate of data security certificate with this email.
>
> Regards,  
> Samay.ch

### 10 December 2026 — Samay Kumar Chintada
> Dear Sir,
>
> As per the review meeting of DSM to DTM progress on 09.12.26, We are requesting you to please provide the Vector data of AMRUT 2.0 cities Building footprints and water related data, It will help us to speed up the DSM to DTM project.
>
> Thanking you for the kind understand..!

---

## Methodology Summary

### 1. Building Footprint Filtering (Macro vs Vector Data)
- **Using Building Macro (`Classify Building Surfaces`):**
  - `From class`: `1 - Default`
  - `Floor to`: `2 - Ground`
  - `Roof to`: `6 - Building roof`
  - `Wall to`: `9 - Wall`
  - `Floor normal <`: `10.0 deg from vertical`
  - `Roof normal <`: `10.0 deg from vertical`
  - `Wall normal <`: `10.0 deg from horizontal`
  - `Wall height >`: `1.50 m`
  - `Expansion radius`: `0.200 m`
  - `Plane tolerance`: `0.025 m`
  - `Minimum area`: `2.0 m²`
  - `Inside fence only`: Unchecked
- **Using Building Vector Data:**
  - Building footprint polygons are overlaid on the LAS point cloud in MicroStation/TerraScan.
  - All LAS points falling inside the building footprint vector are cleanly removed/filtered out.

### 2. Pond / Waterbody Filtering
- Feature Extraction (FE) pond/waterbody vector polygons are overlaid on the LAS point cloud.
- All LAS points falling inside the pond/waterbody boundary are removed/filtered out (reclassified cleanly within the polygon boundary).

---

## Attached Undertaking
Includes the signed **Undertaking of Data Security of Vector Data** dated `17-12-2026` from Dale Technologies Pvt. Ltd. for `GEMC-511687722861423` (see [2026-12-17_Dale-Undertaking-of-Data-Security.md](2026-12-17_Dale-Undertaking-of-Data-Security.md)).
