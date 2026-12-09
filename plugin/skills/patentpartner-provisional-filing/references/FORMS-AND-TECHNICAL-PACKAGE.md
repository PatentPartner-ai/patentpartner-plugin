# What a U.S. provisional filing requires

Used by step 3 of `patentpartner-provisional-filing`.

Citations in square brackets, such as `[S1]`, refer to [SOURCES.md](SOURCES.md). The standard notice and the other rules in `SKILL.md` still apply.

## Part A: Public USPTO administrative forms

A provisional application must include a cover sheet or Application Data Sheet (`37 C.F.R. §§ 1.51(c)(1), 1.76`):

| Public USPTO Form | Official URL | When used |
| --- | --- | --- |
| **Application Data Sheet (`Form PTO/AIA/14`)** or **Patent Center Web ADS** | `https://www.uspto.gov/sites/default/files/documents/aia0014.pdf` | Preferred in Patent Center (`37 C.F.R. § 1.76`). Can be filled directly in the browser via Patent Center's **Web ADS** or uploaded as the official fillable PDF |
| **Provisional Application for Patent Cover Sheet (`Form PTO/SB/16`)** | `https://www.uspto.gov/sites/default/files/documents/sb0016.pdf` | Alternative cover sheet specific to provisional applications (`37 C.F.R. § 1.51(c)(1)`) |
| **Certification of Micro Entity Status — Gross Income Basis (`Form PTO/SB/15A`)** | `https://www.uspto.gov/sites/default/files/documents/sb0015a.pdf` | Required before or with the fee payment **only** if claiming Micro Entity status under `37 C.F.R. § 1.29(a)` |
| **Certification of Micro Entity Status — Higher Education Basis (`Form PTO/SB/15B`)** | `https://www.uspto.gov/sites/default/files/documents/sb0015b.pdf` | Required before or with the fee payment **only** if claiming Micro Entity status under `37 C.F.R. § 1.29(d)` |
| **Fee Transmittal (`Form PTO/SB/17`)** | `https://www.uspto.gov/sites/default/files/documents/sb0017.pdf` | Optional when paying online in Patent Center checkout |

**What is NOT required for a provisional application (`35 U.S.C. § 111(b)(2)`; `MPEP § 201.04`):**
- **No Inventor's Oath or Declaration (`35 U.S.C. § 115`; `Form PTO/AIA/01`).** Save the declaration for the nonprovisional filing.
- **No Information Disclosure Statement (`37 C.F.R. §§ 1.97, 1.98`; `Form PTO/SB/08a`).** Provisional applications are not examined for patentability (`MPEP § 201.04`), so the USPTO does not examine prior-art submissions in a provisional.
- **No priority or benefit claims to earlier applications (`35 U.S.C. § 111(b)(7)`).** A provisional application cannot claim the benefit of an earlier-filed application.

## Part B: The technical package (why a thin provisional buys a thin date)

Under `35 U.S.C. § 111(b)(4)`, the provisional filing date is based on receipt of a specification, with or without claims. Distinguish that minimum filing-date rule from the disclosure and completion requirements below. File all drawings necessary to understand the invention initially; later submission cannot supply missing original disclosure (`35 U.S.C. §§ 113, 132(a)`):

1. **Specification (`35 U.S.C. §§ 111(b)(1)(A), 112(a)`):** A written description of the invention and of the manner and process of making and using it, in full, clear, concise, and exact terms.
2. **Drawings (`35 U.S.C. §§ 111(b)(1)(B), 113`; `37 C.F.R. §§ 1.81, 1.83`):** Drawings where necessary to understand the subject matter sought to be patented.
3. **Claims (`35 U.S.C. § 111(b)(2)` — optional by statute, high-leverage in practice):** While `35 U.S.C. § 111(b)(2)` does not require claims in a provisional, **`35 U.S.C. § 119(e)(1)`** and **`MPEP § 211.05`** grant a later nonprovisional application the provisional's filing date **only** for claimed inventions that are disclosed and enabled in the provisional in compliance with **`35 U.S.C. § 112(a)`**.

Explain the practical consequence plainly to builders:
- A thin disclosure may receive an application number and filing date without examination on the merits (`MPEP § 201.04`). Neither confirms that it supports any particular later claim.
- The problem shows up 12 months later (or during prosecution or litigation) when the nonprovisional claims a specific mechanism, fallback constraint, system component, or method step that was omitted or only hinted at in the provisional. Evaluate support for each later claimed invention as a whole, including the claimed combination; isolated disclosure of individual features is insufficient (`MPEP § 211.05`). A claim unsupported by this provisional cannot obtain this provisional's benefit; its available effective filing date depends on other qualifying filings and support in the later application. `35 U.S.C. § 119(e)(1)` excludes best mode from its priority-support test, while `35 U.S.C. § 112(a)` still states a best-mode disclosure requirement for the specification.
- Drafting a full **Specification**, **Claim Set** (broad independent claims plus narrower dependent fallback claims), and **Figures** (system architecture block diagrams and step-by-step flowcharts with consistent reference numerals) in [Patent Partner](https://patentpartner.ai) before filing the provisional can help organize the disclosure, but does not ensure legal sufficiency. Review the actual documents for support and consistency. `37 C.F.R. § 1.75(d)(1)` concerns support for claim terminology, not a mandated drafting sequence; `37 C.F.R. § 1.83(a)`'s every-claimed-feature rule addresses nonprovisional drawings. For a provisional, include all drawings necessary under `35 U.S.C. §§ 111(b), 113`.
