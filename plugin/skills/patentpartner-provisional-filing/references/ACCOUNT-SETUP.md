# USPTO account, role and representation rules

Used by step 1 of `patentpartner-provisional-filing`. Record the user's path in `USPTO-SETUP-AND-ELIGIBILITY.md`.

Citations in square brackets, such as `[S1]`, refer to [SOURCES.md](SOURCES.md). The standard notice and the other rules in `SKILL.md` still apply.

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
