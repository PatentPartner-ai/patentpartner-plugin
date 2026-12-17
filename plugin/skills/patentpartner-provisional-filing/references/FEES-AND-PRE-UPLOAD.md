# FILING-PACKAGE-CHECKLIST.md: fees, pre-upload checks and foreign filing

Used by step 5 of `patentpartner-provisional-filing` for sections A to C of `FILING-PACKAGE-CHECKLIST.md`.

Citations in square brackets, such as `[S1]`, refer to [SOURCES.md](SOURCES.md). The standard notice and the other rules in `SKILL.md` still apply.

## A. USPTO fee table (with as-of date)

Include this exact as-of notice above the table:

> **USPTO fees as published on the USPTO fee schedule (`https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule`, page last updated August 14, 2026) and in `37 C.F.R. §§ 1.16–1.18`, checked November 2026.** The current filing, search, and examination amounts took effect January 19, 2025 (`89 FR 91898`).

| Fee item (`37 C.F.R. §`) | Large (undiscounted) | Small (`§ 1.27`) | Micro (`§ 1.29`) | Notes |
| --- | --- | --- | --- | --- |
| **Provisional filing fee (`§ 1.16(d)`)** | **USD 325** | **USD 130** | **USD 65** | Pay at filing; permitted later payment requires compliance with `37 C.F.R. § 1.53(g)`, including the applicable surcharge and deadline (`35 U.S.C. § 119(e)(2)`) |
| **Provisional application size fee (`§ 1.16(s)`)** | USD 450 | USD 180 | USD 90 | Per additional 50 equivalent sheets or fraction above 100; calculate electronic equivalency (75% factor) and qualifying listing exclusions under `37 C.F.R. § 1.52(f)(2)` |
| **Late provisional fee or cover-sheet surcharge (`§ 1.16(g)`)** | USD 65 | USD 26 | USD 13 | Only if basic fee or cover sheet/ADS is submitted after the provisional filing date |
| **Later Nonprovisional utility filing + search + exam (`§§ 1.16(a), (k), (o)`)** | USD 2,000 (USD 350 + USD 770 + USD 880) | **USD 730** (USD 70 e-filed code `4011` + USD 308 + USD 352) | **USD 400** (USD 70 + USD 154 + USD 176) | Due when the nonprovisional is filed in Patent Center in DOCX (≤3 independent claims, ≤20 total claims, ≤100 sheets) |
| **Nonprovisional non-DOCX surcharge (`§ 1.16(u)`)** | USD 430 | USD 172 | USD 86 | Applies to nonprovisional utility filings not filed in DOCX; **does not apply to provisionals** |
| **Petition to restore provisional benefit, months 12–14 (`§ 1.17(m)(3)`)** | USD 2,260 | USD 904 | USD 452 | For `37 C.F.R. § 1.78(b)` restoration where the subsequent application was filed within the permitted additional 2 months and the delay was unintentional; the petition need not accompany the initial filing |

## B. Pre-upload technical and package checklist

Before the user uploads files in Patent Center (`New submission → Utility Provisional`), check:

- [ ] **Submission mode & formats:** Confirm the submission is identified as a provisional application. Both `PDF` and `DOCX` are supported for the provisional specification (`37 C.F.R. § 1.16(u)` non-DOCX surcharge does not apply to provisionals).
- [ ] **Patent Center rendered preview:** Have the user review Patent Center's rendered documents before final submission, including equations, symbols, tables, figures, and every intended appendix (current DOCX processing uses pre-submission TIFF review). Resolve any validation warnings or unintended conversion changes.
- [ ] **Document descriptions & completeness:** Select accurate Patent Center document descriptions. Never treat a repository URL, missing attachment, or unsupported archive as filed disclosure. Preserve the exact submitted originals and acknowledgement.

- [ ] **Specification + Claims file:** Reviewed by the inventor(s) (and practitioner, if applicable) for technical accuracy. Compare the actual filing documents with the reviewed disclosure and its unresolved-gap list (`EVIDENCE-MAP.md`). Preserve the distinctions among traced implementation, user-reported facts, proposed embodiments, measured results, and expected results. Do not treat disappearance of a tag as confirmation, or require a genuinely proposed embodiment to be falsely described as implemented. Identify withheld details, unsupported ranges, missing mechanisms, and unresolved claim-to-disclosure gaps for user/practitioner resolution. Do not read or disclose secret evidence merely to fill a gap, invent a substitute, or certify legal sufficiency. No internal code identifiers, file paths, API keys, credentials, or third-party confidential names appear in the text.
- [ ] **Drawings file (`PDF`):** Every figure referenced in the Brief Description of the Drawings is present, sheets are numbered (`1/N`, `2/N`, ...), and reference numerals in the figures match the specification text (`37 C.F.R. §§ 1.81, 1.83, 1.84`).
- [ ] **Application size fee (`37 C.F.R. §§ 1.16(s), 1.52(f)`):** Calculate the applicable paper-size equivalent. For electronic submission, `37 C.F.R. § 1.52(f)(2)` uses **75%** of the specification and drawing pages as rendered into USPTO records (including claims and any abstract — e.g., 120 rendered pages equal 90 equivalent sheets). Apply the size fee per additional 50 equivalent sheets or fraction above 100. Exclude qualifying electronic listings under `37 C.F.R. § 1.52(f)(2)(i)–(ii)`, including a compliant `Sequence Listing XML` under `§ 1.831(a)` and a compliant ASCII-text `Computer Program Listing Appendix` under `§ 1.96(c)`. A code appendix supplied as ordinary PDF/DOCX pages counts toward the sheet total. This page-count exclusion does not eliminate any separately applicable oversized-sequence-listing fee under `§§ 1.52(f)(3), 1.21(o)`.
- [ ] **Cover Sheet (`Form PTO/SB/16`) or Web ADS (`Form PTO/AIA/14`):** All inventor legal names, residences, correspondence Customer Number/address, and title match the specification.
- [ ] **Entity status & representation:** If claiming Micro Entity status, signed `Form PTO/SB/15A` (or `15B`) is included. If `37 C.F.R. § 1.31` requires practitioner representation, the applicant is represented and papers requiring practitioner signatures under `§ 1.33(b)` are properly signed. An authorized human may transmit them through an appropriate personal account (`37 C.F.R. § 1.42(d)`). Missing or improper signatures require correction and do not necessarily prevent an initial filing date.

## C. Foreign-filing license and export check (`35 U.S.C. §§ 184–185`; `37 C.F.R. § 5.11`)

Ask where the invention was made and whether foreign filing, PCT-first filing, or overseas preparation is planned. If work occurred in the United States, flag `35 U.S.C. §§ 184–185` and `37 C.F.R. § 5.11` before any foreign transmission or filing. Nationality and applicant domicile do not answer this question.

- A foreign-filing license is generally required for U.S.-made inventions before foreign filing when no corresponding U.S. application exists or it was filed less than 6 months earlier (`35 U.S.C. § 184`). Identify the receiving Office: filing a PCT application with the USPTO as Receiving Office (`RO/US`) is excepted from the foreign-filing-license requirement in `37 C.F.R. § 5.11(a)`. Direct filing with `RO/IB` or a foreign office remains subject to that rule's conditions and exceptions. Separately assess overseas transmission and preparation: `§ 5.11(b)` addresses specified foreign-filing purposes and WIPO online preparation for RO/US, but a USPTO foreign-filing license does not authorize overseas preparation solely for a subsequent U.S. filing (`MPEP § 140`). Refer that export-control determination to export counsel; do not infer either that every overseas transfer requires a license or that a USPTO license supplies authorization for every transfer.
- Filing a U.S. provisional application implicitly petitions for a foreign-filing license (`37 C.F.R. § 5.12(a)`), but filing alone does not guarantee a grant. Tell the user to check the later **Official Filing Receipt** (not the immediate electronic acknowledgement receipt) for the foreign-filing license grant and its effective date. The 6-month rule also requires that no secrecy order applies (`35 U.S.C. § 184`). Refer distributed-development, additional subject-matter (`35 U.S.C. § 184(b)`), secrecy-order, and export-control questions to a registered practitioner or export counsel; do not certify clearance.
