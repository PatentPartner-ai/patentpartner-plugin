---
name: patentpartner-provisional-filing
description: Prepare a U.S. provisional patent application filing packet and USPTO Patent Center setup checklist on the user's machine. Walks an inventor, startup team, or registered patent practitioner through USPTO.gov and ID.me account setup, Customer Number creation, who can be named as the applicant (37 CFR 1.31), small vs. micro entity fee status (37 CFR 1.27, 1.29), the public USPTO forms required for a provisional filing (Form PTO/SB/16 or PTO/AIA/14, plus PTO/SB/15A or 15B), and a pre-upload checklist for the specification, claims, and figures drafted in Patent Partner. Uses no MCP tools by default, never collects credentials or ID documents, and does not file. Information only, not legal advice. Use when the user asks how to set up a USPTO account, what documents or forms are needed to file a provisional patent, whether their startup qualifies for small or micro entity fees, or how to prepare their Patent Partner draft for Patent Center.
---

# Prepare for a U.S. provisional patent filing at the USPTO

Filing a U.S. provisional patent application in **USPTO Patent Center** (`https://patentcenter.uspto.gov`) takes two different kinds of documents (`35 U.S.C. § 111(b)`; `37 C.F.R. § 1.51(c)`):

1. **Public USPTO administrative forms and fee status** — setting up an identity-verified `uspto.gov` account, checking who may act as the applicant (`37 C.F.R. § 1.31`), checking small or micro entity status (`37 C.F.R. §§ 1.27, 1.29`), and supplying the bibliographic cover sheet (`Form PTO/SB/16`) or Application Data Sheet (`Form PTO/AIA/14` / Patent Center Web ADS).
2. **The technical disclosure (Specification, Drawings, and optional Claims)** — the written description (`35 U.S.C. §§ 111(b)(1)(A), 112(a)`) and drawings (`35 U.S.C. §§ 111(b)(1)(B), 113`). A provisional application is not examined on its merits (`MPEP § 201.04`). Receipt of a filing date does not establish compliance with `35 U.S.C. § 112(a)`, completeness of the application, or entitlement of later claims to its benefit. However, a later nonprovisional application gets the benefit of the provisional's filing date under **`35 U.S.C. § 119(e)(1)`** **only** for claimed subject matter that the provisional actually describes and enables under **`35 U.S.C. § 112(a)`** (`MPEP § 211.05`).

This skill handles the administrative setup, public forms worksheet, and pre-upload checklist locally on the user's machine. For the technical package:
- If the user is starting from a code repository and does not yet have an invention disclosure, run [`patentpartner-disclosure`](../patentpartner-disclosure/SKILL.md) first to write `DISCLOSURE-<n>-<short-name>.md` and `DATES.md`.
- Once the user has a disclosure, they upload it to a project in [Patent Partner](https://patentpartner.ai) to draft the **Specification**, **Claims**, and **Figures**.

## What this is and is not

- **Information only, not legal advice.** Patent Partner is drafting software, not a law firm. Neither Patent Partner nor this skill gives legal advice, creates an attorney-client relationship, or files applications at the USPTO.
- **No legal conclusions.** State the rules, forms, fees, and facts on the record. Never write "patentable", "novel", "infringe", "you own this", "you qualify for micro entity", or "your filing date is safe". Decisions about whether and when to file, who the inventors, applicant, or owner are, whether an assignment is needed, and which entity status applies belong to the user or a registered patent practitioner.
- **No credential or identity handling.** Never ask for, accept, store, or relay passwords, multi-factor authentication codes, government ID images, ID.me links, tax returns, social security numbers, or payment details. The user completes every sign-in, ID.me verification, form signature, and Patent Center upload themselves in their own browser.
- **As-of date and re-check rule.** The USPTO rules, form numbers, and fee amounts in this skill reflect official `uspto.gov` and `ecfr.gov` sources checked through **November 2026** (fee schedule amounts effective January 19, 2025 under `89 FR 91898`, page last updated August 14, 2026; micro-entity income cap updated September 15, 2026). The USPTO updates Patent Center workflows, forms, and fees regularly (fees often change in October, and the micro-entity income cap changes every September or October). **The standard notice.** Say this once near the top of your response and once at the top of each written file, and do not repeat it elsewhere: "Information only, not legal advice. Rules and fees checked November 2026 (record any date you rechecked); confirm the current rule and fee on the linked USPTO page before paying or filing."

## Who sees what

Say this to the user once, in two or three sentences, before collecting bibliographic or entity facts. It is a notice, not a gate: continue unless they say stop.

- **The coding agent.** The agent running this skill sends the conversation and any local files it reads or writes to its model provider under the user's existing account and privacy settings. Use the existing user-authorized agent account and workspace, subject to applicable company AI rules. Do not copy private materials to another model, web service, online PDF converter, or document processor. Public-rule lookups must use generic legal/procedural queries or official URLs and must not include invention details, source excerpts, names, addresses, or financial facts. Blank-form downloads and public-rule requests transmit ordinary request metadata; they must not transmit private session content.
- **Patent Partner.** Receives nothing from this skill. This skill calls no Patent Partner tools.
- **The USPTO.** Receives nothing from this skill. The user signs in to `account.uspto.gov` and `patentcenter.uspto.gov` and uploads their own filing files directly.

## Where things go

When preparing a filing packet, write to a local folder outside every git repository: `~/patentpartner-filings/<project>-<YYYY-MM-DD>/` unless the user names another path. Create it readable by the user only (`chmod 700`). Do not knowingly place it inside a synced or shared folder (`iCloud Drive`, `Dropbox`, `OneDrive`, `Google Drive`, a synced `Desktop` or `Documents` folder, or a network share). If you cannot verify whether the folder syncs, state `"storage not checked"` in the handover.

| File | Sent anywhere by this skill? | Holds |
| --- | --- | --- |
| `USPTO-SETUP-AND-ELIGIBILITY.md` | No | Personalized USPTO.gov / ID.me / Patent Center setup steps, Customer Number steps, applicant/representation rules (`37 C.F.R. § 1.31`), and small/micro entity worksheet (`37 C.F.R. §§ 1.27, 1.29`) |
| `PROVISIONAL-FORMS-WORKSHEET.md` | No | Field-by-field values for the Provisional Cover Sheet (`Form PTO/SB/16`) or Application Data Sheet (`Form PTO/AIA/14` / Web ADS), plus Micro Entity certification notes (`Form PTO/SB/15A` or `PTO/SB/15B`) |
| `FILING-PACKAGE-CHECKLIST.md` | No | Required vs. optional provisional parts (`35 U.S.C. § 111(b)`), technical-support checklist (`35 U.S.C. §§ 112(a), 113, 119(e)`), fee table, and post-filing calendar milestones |

If the user asks only a question (for example, "how do I set up a USPTO account?" or "can our LLC file without an attorney?"), answer directly in chat with the citations and checked date, and offer to write the local folder if they want a saved worksheet.

## Patent Center walkthrough

When the user is ready to enter the application in Patent Center, follow the [Patent Center walkthrough](references/PATENT-CENTER-WALKTHROUGH.md). For **Attorney docket #**, use the filer's existing docket convention or leave the optional field blank.

## Pre-filing dates intake

Before presenting a packet as ready for user review, read the authorized `DATES.md` (if [`patentpartner-disclosure`](../patentpartner-disclosure/SKILL.md) was run) or ask for equivalent event dates. Preserve links between each event, disclosed subject matter, and candidate version. Include publications, demos, public uses, commercial offers/sales, and confidentiality facts; "not found" is not "did not occur."

Explain that `35 U.S.C. § 102(b)(1)` provides limited inventor-originated exceptions, not a general safe year to wait. Confidential sales can matter, independent third-party disclosures can matter, and filing a new provisional does not reset an earlier disclosure's clock. Flag dated events and unknowns for prompt practitioner review without declaring rights preserved or lost.

## 1. Check USPTO account, role, and representation rules

Every electronic filer at the USPTO is governed by four baseline rules (`[S1, S2, S3, S7, S12, S13]`):

1. **One personal account per person.** A `uspto.gov` account (`https://account.uspto.gov`) always belongs to one individual human and cannot be shared. A company or LLC cannot have its own login, and an ID.me company account cannot be linked. Each person may have only one registered Patent Center account — there is no separate "work" account (`[S1]`).
2. **Identity verification is mandatory.** Guest and unregistered electronic filing ended September 11, 2025 (`[S1, S2]`). Independent inventors and registered practitioners complete the USPTO's **ID.me** or mailed, notarized paper verification and enrollment route (`[S1]`). Sponsored support users follow the separate practitioner-sponsorship process; current USPTO guidance does not require them to become ID.me verified, while the sponsoring practitioner must fulfill applicable identity-verification and supervision responsibilities (`[S1, S10]`).
3. **Who must use a registered patent practitioner (`37 C.F.R. § 1.31`).**
   - A human inventor-applicant domiciled in the United States or its territories may generally represent themselves (*pro se*) (`[S3, S12]`).
   - Representation by a registered patent practitioner (a patent attorney or patent agent registered with the USPTO Office of Enrollment and Discipline) is **required** if:
     - **A juristic entity (an LLC, corporation, or other organization) is the applicant.** Under `37 C.F.R. § 1.31` and `MPEP § 401`, a juristic entity *"must be represented by a patent practitioner even if the juristic entity is the applicant"* (`[S3, S12]`).
     - **Any applicant, including a sole applicant, is foreign-domiciled.** Effective July 20, 2026 (`91 FR 13510`), representation by a registered practitioner is required whenever any applicant is not domiciled in the United States or its territories, applied by the date each paper is received, including in older applications (`[S7, S12]`).
4. **Applicant and owner are different things (`MPEP § 605.01`).** Naming an applicant on a filing does not by itself transfer ownership (`[S13]`). An inventor-applicant can file in their own personal Patent Center account while ownership or assignment is handled separately by agreement, or a company can appear as applicant/assignee on the Application Data Sheet when represented by a registered practitioner. Who should be named as applicant and when to record an assignment are questions for the user or their practitioner.

Walk the user through the setup path that matches their role and record it in `USPTO-SETUP-AND-ELIGIBILITY.md`:

### Path A: Independent inventor or startup founder

1. **Create a personal `uspto.gov` account** at `https://account.uspto.gov` and configure multi-factor authentication (MFA). Email is no longer accepted as an authentication method; choose one of the supported MFA options (`[S1, S2]`).
2. **Verify identity (`[S1]`).**
   - **Online via ID.me:** Sign in to the `uspto.gov` account and select **Verify with ID.me**. Choose either **Self-Service** (matches a selfie to a government photo ID, typically under 15 minutes) or a live **Video Chat Agent** (no biometrics). Once completed, `"ID.me Verified"` appears on the USPTO profile, and the account name and email lock. The USPTO receives only the verified name from ID.me, not the ID documents (`[S1]`).
   - **Paper alternative:** Mail the original, physically notarized **Patent Electronic Systems Verification Form** to the USPTO. Faxed or copied forms and remote online notarization (RON) are not accepted (`[S1]`).
3. **Self-enroll in Patent Center (`[S1]`).**
   - On the ID.me route, open `https://patentcenter.uspto.gov`, self-enroll as **Independent Inventor**, and enter and verify any existing Customer Number. Online self-enrollment is available only for ID.me-verified accounts; paper-verified users are enrolled through the USPTO's paper verification process. Without registration, a user cannot file follow-on papers or manage applications. Independent inventors cannot sponsor other users (`[S1]`).
4. **Choose how to provide the correspondence address.**
   - Enter the mailing address directly for this provisional or use a Customer Number. If you want a Customer Number, request one in Patent Center under **Manage → Customer Numbers** after registration (`[S4]`). The number links the same address to applications that use it.
   - Do **not** upload the paper **Request for Customer Number (`Form PTO/SB/125`)** into Patent Center; the form instructions state that registered users should use the online Patent Center process and that paper `PTO/SB/125` forms are submitted only by fax or mail (`[S4]`).

### Path B: Registered patent practitioner

1. **Same personal account and identity verification steps** as Path A, in the practitioner's own individual name (`[S1]`).
2. **Register in Patent Center (`[S1, S9]`).** On the ID.me route, self-enroll as **Registered patent practitioner**, enter and verify the USPTO registration (or recognition) number, and associate the Customer Numbers linked to that number. On the paper route, the USPTO's paper verification and enrollment process completes registration (`[S1, S9]`).
3. **Customer Number for the practice (`[S4]`).** Request or manage Customer Numbers online under **Manage → Customer Numbers** in Patent Center and associate the practitioner's registration number (`[S4]`).
4. **Support staff sponsorship (`[S1, S10]`).** Paralegals and support staff must create their own personal `uspto.gov` accounts and be sponsored by a registered practitioner under **Manage → Manage sponsorship** in Patent Center; they do not self-enroll as inventors or practitioners. The sponsoring practitioner is responsible for verifying the identity of each sponsored person, may sponsor only individuals whose work they direct and control, and may never share credentials or sponsor automated tools (`[S1, S10]`).
5. **Changing firms: keep the same account (`[S1, S6, S10, S11]`).** Never open a second account (`[S1]`).
   - **Email change:** For an ID.me-verified account, contact the **Patent Electronic Business Center (EBC)** with the current email, new email, full account name, role (`Practitioner`), and registration number; the `"ID.me Verified"` indicator is removed and the USPTO strongly recommends re-verification. Paper-verified users submit an updated verification form to the EBC (`[S1]`).
   - **OED contact info:** Update office address, email, and telephone with the Office of Enrollment and Discipline within 30 days (`37 C.F.R. § 11.11(a)(1)`, `[S6]`).
   - **Customer Numbers and Power of Attorney:** Remove yourself from the prior firm's Customer Number as appropriate. Continuing to represent a client who appointed the old firm's Customer-Number practitioners requires a new Power of Attorney (`MPEP § 403`, `[S11]`).
   - **Sponsorships:** Remove ended staff sponsorships from the old firm and sponsor support staff at the new firm as needed (`[S10]`).
6. **Trademark crossover (`[S1]`).** An ID.me verification completed for USPTO trademark filing carries over to Patent Center (still complete Patent Center self-enrollment), but trademark sponsorships do not carry over (`[S1]`).

## 2. Check entity status (Undiscounted, Small, or Micro)

Before paying any USPTO fee, walk the user through the entity-status rules (`37 C.F.R. §§ 1.27, 1.29`; `[S5, S8, S14, S15]`) and record the facts (without stating a legal conclusion) in `USPTO-SETUP-AND-ELIGIBILITY.md`:

- **Fee discounts (`[S5, S8, S14]`):**
  - **Large (undiscounted):** standard rate.
  - **Small entity (`37 C.F.R. § 1.27`):** **60% reduction** on most patent fees.
  - **Micro entity (`37 C.F.R. § 1.29`):** **80% reduction** on most patent fees. Both micro-entity bases require qualifying as a small entity first, without relying on the federal-government use license exception in `37 C.F.R. § 1.27(a)(4)` (`[S5, S15]`).
- **Small entity (`37 C.F.R. § 1.27`; `13 C.F.R. § 121.802`; `[S8, S14]`):**
  - Eligible categories: (1) an individual person, (2) a small business concern having **500 or fewer employees** including affiliates (`13 C.F.R. § 121.802`), or (3) a qualifying nonprofit organization (`37 C.F.R. § 1.27(a)(1)–(3)`).
  - **No-transfer requirement:** Every party holding rights in the invention must qualify as a small entity, and the inventors/applicants must not have assigned, granted, conveyed, or licensed — and must be under no obligation under contract or law to assign, grant, convey, or license — any rights in the invention to any party that would not qualify for small-entity status (`37 C.F.R. § 1.27(a)`).
  - **Ownership and obligation intake:** Ask about existing assignments, PIIAs, licenses, sublicenses, and contractual options or obligations involving invention rights, including onward obligations of an assignee (`37 C.F.R. § 1.27(a)(2)–(3)`). Record parties and unresolved questions without deciding contractual effect. These interests matter even if unrecorded or absent from the ADS.
  - Naming a domestic inventor as applicant does not remove the startup's or its licensees' interests from the small/micro analysis. An assignee-only ADS entry is distinct from naming that entity as applicant.
  - **How asserted:** Checked on the cover sheet / Web ADS or established by paying the exact small-entity basic filing fee (`37 C.F.R. § 1.27(c)`). No separate certification form is required.
- **Micro entity — Gross-Income Basis (`37 C.F.R. § 1.29(a)`; `Form PTO/SB/15A`; `[S5, S15]`):**
  - Must meet all four conditions on the date the fee is paid:
    1. **Small entity:** Qualifies as a small entity under `37 C.F.R. § 1.27` without relying on `§ 1.27(a)(4)`.
    2. **Four-application cap (`37 C.F.R. § 1.29(a)(2), (b)`):** Neither the applicant nor any inventor or joint inventor has been named as an inventor on more than **four previously filed U.S. patent applications**.
       - *What counts:* U.S. nonprovisional utility, design, plant, reissue, U.S. national-stage (`35 U.S.C. § 371`), and international design (Hague) applications naming the United States (`[S5]`).
       - *What does NOT count:* U.S. provisional applications, foreign applications, international (PCT) applications for which the basic national fee under `35 U.S.C. § 371(c)` was not paid, and applications assigned (or under an obligation to assign) to a previous employer as a result of previous employment where the inventor retains no ownership interest (`37 C.F.R. § 1.29(a)(2), (b)`; `[S5]`).
    3. **Gross-income cap (`37 C.F.R. § 1.29(a)(3)–(4)`):** Neither the applicant, nor any inventor, nor any party to whom an ownership interest has been or is obligated to be transferred had a gross income in the calendar year preceding the calendar year in which the fee is paid exceeding the USPTO **Maximum Qualifying Gross Income** (**`$262,380` as of September 15, 2026**; prior cap was `$251,190` from September 9, 2025 to September 14, 2026 — always re-check `https://www.uspto.gov/patents/laws/micro-entity-status` on the date of payment, `[S5]`).
       - *Startup LLC or corporation rule (`[S5]`):* When an LLC, corporation, or other business entity is an applicant, assignee, or party entitled to rights, the USPTO measures its gross income as the **"total income"** reported on its federal tax return (IRS Form 1065 line 8 for partnerships/multi-member LLCs, or IRS Form 1120 line 11 for corporations) in the preceding calendar year (`[S5]`). Confirm the entity's tax classification and relevant tax-year form; the cited return lines are examples, not rules for every LLC or corporation. For a joint individual return, use the income the person would report separately under applicable tax rules (`[S5]`). Convert non-U.S.-dollar income using the preceding calendar year's IRS-reported average exchange rate (`37 C.F.R. § 1.29(c)`), not the payment-day rate. Obtain only the user's necessary factual answers, not tax returns.
    4. **Signed certification (`Form PTO/SB/15A`):** A signed **Certification of Micro Entity Status (Gross Income Basis)** (`Form PTO/SB/15A`, `https://www.uspto.gov/sites/default/files/documents/sb0015a.pdf`) must be filed in the application before or with the first micro-entity fee payment (`37 C.F.R. § 1.29(e)`).
- **Micro entity — Institution of Higher Education Basis (`37 C.F.R. § 1.29(d)`; `Form PTO/SB/15B`; `[S8, S15]`):**
  - Separate basis (using `Form PTO/SB/15B`, `https://www.uspto.gov/sites/default/files/documents/sb0015b.pdf`) for an applicant who qualifies as a small entity (without relying on `§ 1.27(a)(4)`) and whose employer is an eligible U.S. institution of higher education from which the applicant receives the majority of their income, or who has granted or is obligated to grant that institution a license or other ownership interest in the particular application (`35 U.S.C. § 123(d)`; `37 C.F.R. § 1.29(d), (h)`; `MPEP § 509.04(b)`). Each applicant must qualify under an applicable micro-entity basis; one co-applicant's university connection does not qualify the others, and a university does not qualify merely because it is a university.
- **Keeping or losing micro status (`37 C.F.R. § 1.29(e)–(j)`; `[S5]`):**
  - Micro-entity eligibility must be re-evaluated each time a fee is paid, because both the filer's prior-year income and the USPTO cap change over time.
  - If micro-entity eligibility is lost, the applicant must file a **notification of loss of entitlement to micro entity status** before or at the time of the next fee payment; simply paying the small or large fee amount without filing the notice is insufficient (`37 C.F.R. § 1.29(i)`).
  - Fraudulent establishment or payment, including improper action with intent to deceive, is addressed by `37 C.F.R. § 1.29(j)` (`[S5]`). Do not label every inaccurate certification fraudulent.
  - `37 C.F.R. § 1.29(k)` provides a correction procedure for qualifying good-faith errors, including required submissions and deficiency payments. Flag a discovered error promptly for practitioner review; a future loss-of-status notice alone does not correct past underpayments.

## 3. What documents a U.S. provisional filing requires

Explain clearly which parts are required by statute and rule (`35 U.S.C. § 111(b)`; `37 C.F.R. § 1.51(c)`), which parts are not required for a provisional, and why the technical parts matter most:

### Part A: Public USPTO administrative forms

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

### Part B: The technical package (why a thin provisional buys a thin date)

Under `35 U.S.C. § 111(b)(4)`, the provisional filing date is based on receipt of a specification, with or without claims. Distinguish that minimum filing-date rule from the disclosure and completion requirements below. File all drawings necessary to understand the invention initially; later submission cannot supply missing original disclosure (`35 U.S.C. §§ 113, 132(a)`):

1. **Specification (`35 U.S.C. §§ 111(b)(1)(A), 112(a)`):** A written description of the invention and of the manner and process of making and using it, in full, clear, concise, and exact terms.
2. **Drawings (`35 U.S.C. §§ 111(b)(1)(B), 113`; `37 C.F.R. §§ 1.81, 1.83`):** Drawings where necessary to understand the subject matter sought to be patented.
3. **Claims (`35 U.S.C. § 111(b)(2)` — optional by statute, high-leverage in practice):** While `35 U.S.C. § 111(b)(2)` does not require claims in a provisional, **`35 U.S.C. § 119(e)(1)`** and **`MPEP § 211.05`** grant a later nonprovisional application the provisional's filing date **only** for claimed inventions that are disclosed and enabled in the provisional in compliance with **`35 U.S.C. § 112(a)`**.

Explain the practical consequence plainly to builders:
- A thin disclosure may receive an application number and filing date without examination on the merits (`MPEP § 201.04`). Neither confirms that it supports any particular later claim.
- The problem shows up 12 months later (or during prosecution or litigation) when the nonprovisional claims a specific mechanism, fallback constraint, system component, or method step that was omitted or only hinted at in the provisional. Evaluate support for each later claimed invention as a whole, including the claimed combination; isolated disclosure of individual features is insufficient (`MPEP § 211.05`). A claim unsupported by this provisional cannot obtain this provisional's benefit; its available effective filing date depends on other qualifying filings and support in the later application. `35 U.S.C. § 119(e)(1)` excludes best mode from its priority-support test, while `35 U.S.C. § 112(a)` still states a best-mode disclosure requirement for the specification.
- Drafting a full **Specification**, **Claim Set** (broad independent claims plus narrower dependent fallback claims), and **Figures** (system architecture block diagrams and step-by-step flowcharts with consistent reference numerals) in [Patent Partner](https://patentpartner.ai) before filing the provisional can help organize the disclosure, but does not ensure legal sufficiency. Review the actual documents for support and consistency. `37 C.F.R. § 1.75(d)(1)` concerns support for claim terminology, not a mandated drafting sequence; `37 C.F.R. § 1.83(a)`'s every-claimed-feature rule addresses nonprovisional drawings. For a provisional, include all drawings necessary under `35 U.S.C. §§ 111(b), 113`.

## 4. Prepare `PROVISIONAL-FORMS-WORKSHEET.md`

Offer placeholders so the user can complete sensitive address and financial fields privately. Collect only the facts needed for the selected form; do not request residential street addresses merely because a mailing-address field exists. Explain that filed application records may later become publicly accessible under `37 C.F.R. § 1.14` (for example, when relied on in a later published application). Ask the user once for the bibliographic facts below (never guess legal names, cities of residence, or entity status; mark any unanswered item `[TO BE FILLED BY USER]`) and write `PROVISIONAL-FORMS-WORKSHEET.md` mapped directly to **`Form PTO/SB/16`** (`37 C.F.R. § 1.51(c)(1)`) and **Patent Center Web ADS (`Form PTO/AIA/14`, `37 C.F.R. § 1.76`)**:

1. **Title of the Invention (`37 C.F.R. § 1.72(a)`):**
   - Technically accurate, descriptive title, 500 characters or fewer (avoid trademarks or internal code names).
2. **Inventor Information (Natural persons only — `35 U.S.C. §§ 100(f), 115(a)`):**
   - Only human beings who conceived the invention may be named as inventors (never an LLC, corporation, or AI tool).
   - For each inventor: Given Name, Middle Name/Initial, Family Name, Residence City, Residence State (if U.S.) or Residence Country (if non-U.S.), and Mailing Address.
3. **Applicant & Representative Information (`37 C.F.R. §§ 1.31, 1.42, 1.76(b)(7)`):**
   - Whether the Applicant is the inventor(s) or a juristic entity (LLC/corporation).
   - *Flag immediately:* If the Applicant is an LLC or corporation, or if any applicant is foreign-domiciled, note on the worksheet that **`37 C.F.R. § 1.31` requires representation by an authorized patent practitioner**, with practitioner signatures where required by `37 C.F.R. § 1.33(b)`. Authorized sponsored staff may transmit properly signed papers through their own accounts (`37 C.F.R. § 1.42(d)`). Transmission authority and signature authority are separate.
   - If represented: Practitioner Name, USPTO Registration Number, and any applicable Customer Number. Record the optional Attorney docket number separately.
4. **Correspondence Address (`37 C.F.R. § 1.33`):**
   - USPTO Customer Number (preferred, linked in Patent Center) or direct mailing address, email address, and telephone number.
5. **Entity Status Selection (`37 C.F.R. §§ 1.27, 1.29`):**
   - `[ ]` Undiscounted (Large)
   - `[ ]` Small Entity (`37 C.F.R. § 1.27`)
   - `[ ]` Micro Entity (`37 C.F.R. § 1.29` — attach signed `Form PTO/SB/15A` or `Form PTO/SB/15B`)
6. **U.S. Government Agency Property Interest (`37 C.F.R. § 1.51(c)(1)(vi)`; `35 U.S.C. § 202(c)(6)`):**
   - Ask about federal contracts, grants, cooperative agreements, and SBIR/STTR funding; leave unknown answers unresolved. Where a government-support statement is required, include the prescribed statement in the specification itself — checking the cover-sheet box does not satisfy `35 U.S.C. § 202(c)(6)` (`MPEP § 310`; `37 C.F.R. § 401.14(f)(4)`). Flag agency reporting, election, and filing obligations for separate review.
   - `[ ]` The invention was **not** made by an agency of the U.S. Government or under a contract with an agency of the U.S. Government.
   - `[ ]` The invention **was** made by an agency of the U.S. Government or under a contract with an agency of the U.S. Government (specify agency name and contract number).
7. **Signature Requirements (`37 C.F.R. § 1.4(d)`):**
   - Identify the authorized signer(s), not merely the Patent Center account holder (`37 C.F.R. §§ 1.4(d), 1.32, 1.33(b), 1.76(e)`). For unrepresented U.S.-domiciled joint inventor-applicants, **all** joint inventor-applicants must sign the ADS and papers governed by `37 C.F.R. § 1.33(b)`, unless a valid power of attorney (`Form PTO/AIA/81`) authorizes one or more joint inventors to act for all (`37 C.F.R. § 1.32`).
   - For micro-entity certification (`MPEP § 509.04(c)`), each unrepresented joint inventor-applicant signs a separate applicable `Form PTO/SB/15A` or `PTO/SB/15B`, unless an authorized joint inventor signs under that power of attorney (or an authorized practitioner of record or acting under `37 C.F.R. § 1.34` signs).
   - Where `37 C.F.R. § 1.31` requires practitioner representation, obtain the required practitioner signature; a corporate officer's title alone does not authorize signing the micro certification (`37 C.F.R. § 1.33(b)`).
   - Each signer personally applies a compliant S-signature (`/Given Name Family Name/`) or handwritten signature. Never insert another person's signature or infer signing authority from account access.

If the user wants blank reference copies of the official USPTO PDFs in their local folder, fetch them only from `https://www.uspto.gov/sites/default/files/documents/` (`sb0016.pdf`, `aia0014.pdf`, `sb0015a.pdf`, `sb0015b.pdf`, `sb0125.pdf`) and verify HTTP 200 and non-empty PDF headers.

## 5. Prepare `FILING-PACKAGE-CHECKLIST.md` (fees, pre-upload checks, and deadlines)

Write `FILING-PACKAGE-CHECKLIST.md` with three sections:

### A. USPTO fee table (with as-of date)

Include this exact as-of notice above the table:

> **USPTO fees as published on the USPTO fee schedule (`https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule`, page last updated August 14, 2026) and in `37 C.F.R. §§ 1.16–1.18`, checked November 2026.** The current filing, search, and examination amounts took effect January 19, 2025 (`89 FR 91898`).

| Fee item (`37 C.F.R. §`) | Large (undiscounted) | Small (`§ 1.27`) | Micro (`§ 1.29`) | Notes |
| --- | --- | --- | --- | --- |
| **Provisional filing fee (`§ 1.16(d)`)** | **$325** | **$130** | **$65** | Pay at filing; permitted later payment requires compliance with `37 C.F.R. § 1.53(g)`, including the applicable surcharge and deadline (`35 U.S.C. § 119(e)(2)`) |
| **Provisional application size fee (`§ 1.16(s)`)** | $450 | $180 | $90 | Per additional 50 equivalent sheets or fraction above 100; calculate electronic equivalency (75% factor) and qualifying listing exclusions under `37 C.F.R. § 1.52(f)(2)` |
| **Late provisional fee or cover-sheet surcharge (`§ 1.16(g)`)** | $65 | $26 | $13 | Only if basic fee or cover sheet/ADS is submitted after the provisional filing date |
| **Later Nonprovisional utility filing + search + exam (`§§ 1.16(a), (k), (o)`)** | $2,000 ($350 + $770 + $880) | **$730** ($70 e-filed code `4011` + $308 + $352) | **$400** ($70 + $154 + $176) | Due when the nonprovisional is filed in Patent Center in DOCX (≤3 independent claims, ≤20 total claims, ≤100 sheets) |
| **Nonprovisional non-DOCX surcharge (`§ 1.16(u)`)** | $430 | $172 | $86 | Applies to nonprovisional utility filings not filed in DOCX; **does not apply to provisionals** |
| **Petition to restore provisional benefit, months 12–14 (`§ 1.17(m)(3)`)** | $2,260 | $904 | $452 | For `37 C.F.R. § 1.78(b)` restoration where the subsequent application was filed within the permitted additional 2 months and the delay was unintentional; the petition need not accompany the initial filing |

### B. Pre-upload technical and package checklist

Before the user uploads files in Patent Center (`New submission → Utility Provisional`), check:

- [ ] **Submission mode & formats:** Confirm the submission is identified as a provisional application. Both `PDF` and `DOCX` are supported for the provisional specification (`37 C.F.R. § 1.16(u)` non-DOCX surcharge does not apply to provisionals).
- [ ] **Patent Center rendered preview:** Have the user review Patent Center's rendered documents before final submission, including equations, symbols, tables, figures, and every intended appendix (current DOCX processing uses pre-submission TIFF review). Resolve any validation warnings or unintended conversion changes.
- [ ] **Document descriptions & completeness:** Select accurate Patent Center document descriptions. Never treat a repository URL, missing attachment, or unsupported archive as filed disclosure. Preserve the exact submitted originals and acknowledgement.

- [ ] **Specification + Claims file:** Reviewed by the inventor(s) (and practitioner, if applicable) for technical accuracy. Compare the actual filing documents with the reviewed disclosure and its unresolved-gap list (`EVIDENCE-MAP.md`). Preserve the distinctions among traced implementation, user-reported facts, proposed embodiments, measured results, and expected results. Do not treat disappearance of a tag as confirmation, or require a genuinely proposed embodiment to be falsely described as implemented. Identify withheld details, unsupported ranges, missing mechanisms, and unresolved claim-to-disclosure gaps for user/practitioner resolution. Do not read or disclose secret evidence merely to fill a gap, invent a substitute, or certify legal sufficiency. No internal code identifiers, file paths, API keys, credentials, or third-party confidential names appear in the text.
- [ ] **Drawings file (`PDF`):** Every figure referenced in the Brief Description of the Drawings is present, sheets are numbered (`1/N`, `2/N`, ...), and reference numerals in the figures match the specification text (`37 C.F.R. §§ 1.81, 1.83, 1.84`).
- [ ] **Application size fee (`37 C.F.R. §§ 1.16(s), 1.52(f)`):** Calculate the applicable paper-size equivalent. For electronic submission, `37 C.F.R. § 1.52(f)(2)` uses **75%** of the specification and drawing pages as rendered into USPTO records (including claims and any abstract — e.g., 120 rendered pages equal 90 equivalent sheets). Apply the size fee per additional 50 equivalent sheets or fraction above 100. Exclude qualifying electronic listings under `37 C.F.R. § 1.52(f)(2)(i)–(ii)`, including a compliant `Sequence Listing XML` under `§ 1.831(a)` and a compliant ASCII-text `Computer Program Listing Appendix` under `§ 1.96(c)`. A code appendix supplied as ordinary PDF/DOCX pages counts toward the sheet total. This page-count exclusion does not eliminate any separately applicable oversized-sequence-listing fee under `§§ 1.52(f)(3), 1.21(o)`.
- [ ] **Cover Sheet (`Form PTO/SB/16`) or Web ADS (`Form PTO/AIA/14`):** All inventor legal names, residences, correspondence Customer Number/address, and title match the specification.
- [ ] **Entity status & representation:** If claiming Micro Entity status, signed `Form PTO/SB/15A` (or `15B`) is included. If `37 C.F.R. § 1.31` requires practitioner representation, the applicant is represented and papers requiring practitioner signatures under `§ 1.33(b)` are properly signed. An authorized human may transmit them through an appropriate personal account (`37 C.F.R. § 1.42(d)`). Missing or improper signatures require correction and do not necessarily prevent an initial filing date.

### C. Foreign-filing license and export check (`35 U.S.C. §§ 184–185`; `37 C.F.R. § 5.11`)

Ask where the invention was made and whether foreign filing, PCT-first filing, or overseas preparation is planned. If work occurred in the United States, flag `35 U.S.C. §§ 184–185` and `37 C.F.R. § 5.11` before any foreign transmission or filing. Nationality and applicant domicile do not answer this question.

- A foreign-filing license is generally required for U.S.-made inventions before foreign filing when no corresponding U.S. application exists or it was filed less than 6 months earlier (`35 U.S.C. § 184`). Identify the receiving Office: filing a PCT application with the USPTO as Receiving Office (`RO/US`) is excepted from the foreign-filing-license requirement in `37 C.F.R. § 5.11(a)`. Direct filing with `RO/IB` or a foreign office remains subject to that rule's conditions and exceptions. Separately assess overseas transmission and preparation: `§ 5.11(b)` addresses specified foreign-filing purposes and WIPO online preparation for RO/US, but a USPTO foreign-filing license does not authorize overseas preparation solely for a subsequent U.S. filing (`MPEP § 140`). Refer that export-control determination to export counsel; do not infer either that every overseas transfer requires a license or that a USPTO license supplies authorization for every transfer.
- Filing a U.S. provisional application implicitly petitions for a foreign-filing license (`37 C.F.R. § 5.12(a)`), but filing alone does not guarantee a grant. Tell the user to check the later **Official Filing Receipt** (not the immediate electronic acknowledgement receipt) for the foreign-filing license grant and its effective date. The 6-month rule also requires that no secrecy order applies (`35 U.S.C. § 184`). Refer distributed-development, additional subject-matter (`35 U.S.C. § 184(b)`), secrecy-order, and export-control questions to a registered practitioner or export counsel; do not certify clearance.

### D. Post-filing receipt and calendar rules

Before submission, explain that electronic receipt dates in Patent Center use **Eastern Time** in the United States (`37 C.F.R. § 1.6(a)(4)`), and that uploading or saving a draft in Patent Center is not a submission. Tell the user to save the **Patent Center Electronic Acknowledgement Receipt**, payment confirmation, and exact submitted files, and to verify the receipt's date and document inventory. Separately instruct them to review the later **Official Filing Receipt** for verified filing date, inventors, title, and foreign-filing-license grant. An acknowledgement receipt does not establish substantive sufficiency or completion of all formal requirements and record these statutory rules in `FILING-PACKAGE-CHECKLIST.md` (state the rules and illustrate with their filing date only if provided; always note that a registered patent practitioner should verify all docketed deadlines):

- **Completion and missing-parts follow-up (`37 C.F.R. § 1.53(g)`; `35 U.S.C. § 119(e)(2)`):** Confirm basic fee payment, cover-sheet/ADS completion, and any application size fee. Monitor the correspondence address and Patent Center for USPTO notices and docket their stated response periods (`37 C.F.R. § 1.53(g)` provides a 2-month-from-filing period only when specified items are omitted and no correspondence address was provided; do not assume every notice has that period). Payment of the basic provisional filing fee is required to rely on the provisional's benefit (`35 U.S.C. § 119(e)(2)`).

1. **The 12-month window (`35 U.S.C. § 119(e)(1)`; `37 C.F.R. § 1.78(a)(1)`):**
   - A provisional application holds its filing date for **12 calendar months** (`MPEP § 201.04`). It cannot be extended or renewed (`35 U.S.C. § 111(b)(5)`).
   - Ordinarily, file the subsequent U.S. nonprovisional or international PCT application designating the United States within 12 months, subject to the applicable restoration rules. U.S. benefit requires at least one common inventor (`37 C.F.R. § 1.78(a)(2)`) and the other `§ 1.78` conditions:
   - **U.S. `35 U.S.C. § 111(a)` nonprovisional:** Include the specific reference to the provisional in a properly signed Application Data Sheet (`37 C.F.R. § 1.78(a)(3)`), preferably at filing; the ordinary reference window is during pendency and within the later of 4 months from the actual nonprovisional filing date or 16 months from the provisional filing date (`37 C.F.R. § 1.78(a)(4)`).
   - **PCT international phase:** Make the priority claim in the PCT Request under `PCT Rule 4.10`; international-phase priority corrections/additions and restoration follow `PCT Rule 26bis`, not a domestic U.S. ADS instruction. U.S. national-stage (`35 U.S.C. § 371`) reference timing is separately governed by `37 C.F.R. § 1.78(a)(4)`.
   - **Separate remedy for a missed benefit reference (`37 C.F.R. § 1.78(c)`):** A timely-filed subsequent application can still miss the `§ 1.78(a)(4)` 4-month/16-month ADS reference deadline. `37 C.F.R. § 1.78(c)` permits a petition for an unintentionally delayed benefit claim (with the ADS reference, the `37 C.F.R. § 1.17(m)(1)` or `(2)` fee, and a statement that the entire delay was unintentional). This remedy has no 14-month-from-provisional cutoff, though it does not cure an application filed too late for `§ 1.78(b)` (where both filing and reference were late, both remedies may be required).
2. **File-and-claim-benefit vs. conversion (`MPEP § 201.04`; `35 U.S.C. § 154(a)(3)`):**
   - When a nonprovisional claims the benefit of a provisional under `35 U.S.C. § 119(e)`, the provisional year is **not** counted against the 20-year patent term (`35 U.S.C. § 154(a)(3)`). Converting a provisional directly under `37 C.F.R. § 1.53(c)(3)` measures the 20-year term from the provisional's filing date, losing up to a year of patent term (`MPEP § 201.04`).
3. **Weekend and D.C. federal holiday rollover (`35 U.S.C. §§ 21(b), 119(e)(3)`; `37 C.F.R. § 1.7(b)`):**
   - If the last day of the 12-month period falls on a Saturday, Sunday, or federal holiday within the District of Columbia, the deadline extends to the next succeeding business day (`MPEP § 201.04`).
4. **2-month unintentional-delay restoration window (`35 U.S.C. § 119(e)(1)`; `37 C.F.R. §§ 1.78(b), 1.17(m)(3)`):**
   - For U.S. restoration under `37 C.F.R. § 1.78(b)`, the **subsequent application** must be filed within 2 months after the expiration of the 12-month period, and the delay in filing the subsequent application must have been unintentional. The restoration petition itself is filed in the subsequent application and need not accompany its initial filing (`37 C.F.R. § 1.78(b)`). It requires the provisional reference in an ADS (unless already timely supplied), the `37 C.F.R. § 1.17(m)(3)` petition fee ($2,260 / $904 / $452), and the required statement that the delay was unintentional. Prompt practitioner review is needed, and weekend/holiday rules apply (`"14 months"` is shorthand, not an invariant calendar endpoint; nor does U.S. restoration automatically preserve priority in every foreign jurisdiction). A subsequent application filed outside the permissible `§ 1.78(b)` period cannot obtain restoration under this provision.
5. **Pre-filing public disclosures and foreign patent rights (`35 U.S.C. § 102(b)(1)(A)`; `MPEP §§ 201.04, 2152`):**
   - In the United States, an inventor's own public disclosure made 1 year or less before the effective filing date is not prior art under `35 U.S.C. § 102(b)(1)(A)`. However, the USPTO warns that a pre-filing public disclosure *"although protected in the United States, may preclude patenting in foreign countries"*, and the ordinary foreign/PCT priority period is 12 months (`MPEP § 201.04`); any holiday or restoration exception depends on the applicable filing route and jurisdiction (`MPEP § 201.04`). Refer any pre-filing disclosure or foreign-filing question to a registered patent practitioner.

## 6. Check before handing over

- Identify **November 2026** as this skill's source baseline, and separately record the actual date and sources rechecked during the current execution. Never state that a rule, fee, form, or workflow was freshly verified unless its live source was retrieved and checked during this execution; otherwise label it baseline information requiring current confirmation on the linked USPTO page.
- The standard notice (see "What this is and is not") appears once near the top of the response and once at the top of each written file.
- The `37 C.F.R. § 1.31` practitioner requirement is stated clearly whenever a juristic entity (LLC/corporation) is the applicant or any applicant is foreign-domiciled, along with the `MPEP § 605.01` distinction between applicant and owner.
- No legal conclusions ("patentable", "novel", "infringe", "you own this", "you qualify") appear.
- No passwords, MFA codes, ID.me links/documents, tax returns, or payment details were requested or stored.
- Identify the exact documents intended for USPTO submission (Specification, Drawings, ADS / `Form PTO/SB/16`, and any applicable signed `Form PTO/SB/15A` or `15B`). Local preparation worksheets (`USPTO-SETUP-AND-ELIGIBILITY.md`, `PROVISIONAL-FORMS-WORKSHEET.md`, `FILING-PACKAGE-CHECKLIST.md`, `DATES.md`, `CANDIDATES.md`, and `EVIDENCE-MAP.md`) are **not** USPTO upload documents.
- Check resolved output paths, cloud-sync/backup uncertainty, and restrictive permissions on both the directory and files (`chmod 700` / `chmod 600`). Never describe unchecked storage as guaranteed local-only.

## 7. Hand over

Give the user, in order:
1. Their applicable setup path (Path A or Path B) and any representation requirement triggered under `37 C.F.R. § 1.31`.
2. Which public USPTO forms apply (`Form PTO/AIA/14` Web ADS or `Form PTO/SB/16`, plus `Form PTO/SB/15A` or `15B` if micro entity) and the provisional filing fee at the three tiers ($325 / $130 / $65 as of November 2026).
3. The paths of any local worksheet files written (`~/patentpartner-filings/<project>-<YYYY-MM-DD>/`) and whether storage sync status was checked.
4. Where their technical package stands: if they need a disclosure from code, point to [`patentpartner-disclosure`](../patentpartner-disclosure/SKILL.md); if they are ready to draft or retrieve their Specification, Claims, and Figures, point to [Patent Partner](https://patentpartner.ai).

## Sources (checked November 2026)

- **[S1] Getting started: Patent Center new users** — `https://www.uspto.gov/patents/apply/applying-online/getting-started-new-users`
- **[S2] Patent Center & security measures** — `https://www.uspto.gov/patents/apply/patent-center`; `https://www.uspto.gov/about-us/news-updates/uspto-implementing-additional-security-measures-patent-center-0`
- **[S3] MPEP § 401 (quoting 37 C.F.R. § 1.31)** — `https://www.uspto.gov/web/offices/pac/mpep/s401.html`
- **[S4] Request for Customer Number (`Form PTO/SB/125`, rev. November 2025) & USPTO Forms Index** — `https://www.uspto.gov/sites/default/files/documents/sb0125.pdf`; `https://www.uspto.gov/patents/apply/forms`
- **[S5] Micro entity status (§§ 2.2.1–2.2.2, 2.3; `$262,380` cap effective Sept. 15, 2026)** — `https://www.uspto.gov/patents/laws/micro-entity-status`
- **[S6] 37 C.F.R. § 11.11 (OED practitioner contact information)** — `https://www.ecfr.gov/current/title-37/section-11.11`
- **[S7] Foreign applicants and patent practitioners (memo, July 17, 2026; `91 FR 13510`)** — `https://www.uspto.gov/sites/default/files/documents/memo-uscounsel-17jul2026.pdf`
- **[S8] Provisional & Nonprovisional (Utility) Application Filing Guides** — `https://www.uspto.gov/patents/basics/apply/provisional-application`; `https://www.uspto.gov/patents/basics/apply/utility-patent`
- **[S9] Practitioner Patent Center Self-Enrollment Quick Start Guide** — `https://www.uspto.gov/sites/default/files/documents/practitioner-patent-center-self-enrollment-QSG.pdf`
- **[S10] Legal Framework for Patent Electronic System (Sept. 11, 2025), §§ E, E4** — `https://www.uspto.gov/sites/default/files/documents/2025LegalFrameworkPES.pdf`
- **[S11] MPEP § 403 (Customer Number Practice)** — `https://www.uspto.gov/web/offices/pac/mpep/s403.html`
- **[S12] U.S. Counsel Rule FAQs (Q1–5, Q10) & 37 C.F.R. § 1.31** — `https://www.uspto.gov/sites/default/files/documents/counsel-rule-faqs.pdf`; `https://www.ecfr.gov/current/title-37/section-1.31`
- **[S13] MPEP § 605.01 (Applicant vs. owner)** — `https://www.uspto.gov/web/offices/pac/mpep/s605.html`
- **[S14] Save on fees with small and micro entity status (`37 C.F.R. § 1.27`; `13 C.F.R. § 121.802`)** — `https://www.uspto.gov/patents/apply/save-on-fees`; `https://www.ecfr.gov/current/title-37/section-1.27`; `https://www.ecfr.gov/current/title-13/section-121.802`
- **[S15] MPEP §§ 509.04, 509.04(b) & 37 C.F.R. § 1.29** — `https://www.uspto.gov/web/offices/pac/mpep/s509.html`; `https://www.ecfr.gov/current/title-37/section-1.29`
- **[S16] Provisional Application Requirements, 12-Month Window & § 112(a) Support (`MPEP §§ 201.04, 211.01(a), 211.05`; `37 C.F.R. §§ 1.51(c), 1.76, 1.78`; `Form PTO/SB/16`, `PTO/AIA/14`, `PTO/SB/15A`, `PTO/SB/15B`)** — `https://www.uspto.gov/web/offices/pac/mpep/s201.html`; `https://www.uspto.gov/web/offices/pac/mpep/s211.html`; `https://www.ecfr.gov/current/title-37/section-1.51`; `https://www.ecfr.gov/current/title-37/section-1.76`; `https://www.ecfr.gov/current/title-37/section-1.78`; `https://www.uspto.gov/sites/default/files/documents/sb0016.pdf`; `https://www.uspto.gov/sites/default/files/documents/aia0014.pdf`; `https://www.uspto.gov/sites/default/files/documents/sb0015a.pdf`; `https://www.uspto.gov/sites/default/files/documents/sb0015b.pdf`
- **[S17] USPTO Fee Schedule (`89 FR 91898`, effective Jan. 19, 2025; page updated Aug. 14, 2026) & `37 C.F.R. §§ 1.16–1.18, 1.52(f), 1.53(g)`** — `https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule`; `https://www.ecfr.gov/current/title-37/section-1.16`; `https://www.ecfr.gov/current/title-37/section-1.17`; `https://www.ecfr.gov/current/title-37/section-1.18`; `https://www.ecfr.gov/current/title-37/section-1.52`; `https://www.ecfr.gov/current/title-37/section-1.53`
- **[S18] Foreign-Filing Licenses (`35 U.S.C. §§ 184–185`; `37 C.F.R. §§ 5.11, 5.12`), Government-Supported Inventions (`35 U.S.C. § 202(c)(6)`; `MPEP § 310`; `37 C.F.R. § 401.14(f)(4)`), & PCT Priority (`PCT Rules 4.10, 26bis`)** — `https://www.ecfr.gov/current/title-37/section-5.11`; `https://www.uspto.gov/web/offices/pac/mpep/s310.html`; `https://www.wipo.int/pct/en/texts/rules/r4.html`; `https://www.wipo.int/pct/en/texts/rules/r26bis.html`
