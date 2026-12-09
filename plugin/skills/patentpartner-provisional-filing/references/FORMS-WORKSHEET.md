# PROVISIONAL-FORMS-WORKSHEET.md fields

Used by step 4 of `patentpartner-provisional-filing`. Map each field to `Form PTO/SB/16` and Patent Center Web ADS (`Form PTO/AIA/14`).

Citations in square brackets, such as `[S1]`, refer to [SOURCES.md](SOURCES.md). The standard notice and the other rules in `SKILL.md` still apply.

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
