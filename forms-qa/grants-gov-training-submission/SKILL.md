---
name: grants-gov-training-submission
description: Prepare and submit a synthetic application in the Grants.gov Training applicant workspace, recover the receipt and original form outputs, and assemble form-specific migration evidence.
---

# Submit a test application in Grants.gov Training

Start with the form name and edition and the case you want to exercise. For a migration, use the answers and uploads from the form's PR or validation ticket so someone can repeat the same case in Simpler.Grants.gov. A browser and the operator's own Training access are sufficient. For a first run, the [worked example](references/project-narrative.md) includes two ready-to-upload files.

## 1. Find the package and open the workspace

- Start at [Grants.gov Training](https://training.grants.gov/). Choose **Login** and use the separate Login.gov test account. Let the operator handle sign-in and MFA. After returning to Training, choose **Switch Profile → My Applicant Profile(s)** if the agency profile is active. If there is no applicant profile yet, use **My Account → Manage Profiles → Add Profile**. Use an individual profile when the package permits it. An organization package requires the appropriate organization profile and a user with submission privileges.
- Look for an open Training opportunity under **Search Grants**. On its **Package** tab, check the package ID, target form edition, required cover and other mandatory forms. Prefer the package with the fewest unrelated requirements. The [example and package index](references/project-narrative.md) give starting points. If the edition is missing, identify the missing edition and ask the Training grantor to provide a package. Publishing a new package is a separate grantor action.
- Check **Manage Workspaces** for an existing draft or a receipt that already covers this exact test. Resume the draft, or use the receipt if the request is for evidence. For a new run, choose **Apply** on the opportunity. If the public page only shows details, use the signed-in **Applicant Center → Apply Now**, enter the exact package ID, choose the applicant profile and give the application a recognizable filing name. Record the new workspace ID.

## 2. Complete the cover and target

1. In **Manage Workspace → Forms**, include the target if it is optional. Check the selected rows after the page refreshes. Several targets can share a submission when the package, cover and test answers are compatible. Keep an evidence record for each target.
2. Complete the required cover first. **Reuse** on the cover row can copy a saved synthetic cover of the same edition from an accessible workspace. Reopen it and check the applicant, project title, dates, representative and amounts. For a zero-dollar test, use synthetic contact information and zero funding. Review any copied certification before acting on it.
3. Open the target's **Webform**. Wait for saved and inherited values to appear. Enter the case, attach the exact files to their intended slots, run **Check for Errors**, save, close and reopen. Read back the answers that distinguish this case, including optional fields, repeated rows and filenames. A **Passed** row can still have blank optional answers. In EPA Key Contacts, nine optional values disappeared after bulk entry and Save. Typing them with normal keyboard input, then saving and reopening, preserved them.
4. If the webform rejects a baseline value, record the value and the displayed error. For example, a Training Key Contacts case rejected a five-digit US ZIP and accepted ZIP+4. Label any corrected case and carry that change into the comparison. For inherited fields, verify the final XML too. Project Abstract Summary accepted edits to applicant name and title but exported the values from its SF-424 cover.

## 3. Check, certify and submit once

Confirm the Training hostname, workspace ID, package ID, selected forms, funding amount and representative. When operating on someone's behalf, obtain their approval for that specific Training certification and submission before checking the certification or signing. If the cover requires certification to pass, finish the other fields first, then certify and save after approval.

Confirm every included row shows **Passed**. Run **Check Application** on the Forms tab and capture the no-errors result. Resolve any cross-form errors before continuing. Choose **Sign and Submit**, review the confirmation dialog and confirm once. Save the provider confirmation and record the **GRANT tracking number**, time and applicant status **Submitted**. If a click times out or the session expires, sign back in and check **Workspace → Details** or **Applicant Center → Check Application Status** for a tracking number before retrying. [Workspace status help](https://www.grants.gov/help/manage-workspaces/track-a-workspace-application)

## 4. Retrieve the evidence

- Switch to the Training **agency profile → Grantors → View All Submitted Applications**. Search for the exact tracking number. Record **Validated** when it appears. Select only the intended record and use **Download Application(s)** in the view-only workflow. Agency acknowledgment changes the application's status and is a separate action.
- If you only have applicant access, check **Manage Workspace → Details → tracking-number row → Download** once the status permits it. Inspect what the applicant download contains. If a grantor-produced artifact is missing, give the grantor the tracking number and name the file you need. [Grants.gov Details tab help](https://www.grants.gov/help/manage-workspaces/details-tab)
- Keep the original archive intact. If it contains another ZIP named for the tracking number, open that inner ZIP. Verify the application XML, completed **target** form PDF, manifest and expected attachments. For an upload, check its slot and order in XML and compare the archived bytes to the file supplied. Training can prefix filenames. A printed form may display only some uploads. Check the XML and archive before reporting a missing attachment.
- Save a screenshot of the package check and one of the receipt or validated status. Capture the certification screen when needed for the approval record. Keep screenshots cropped to the relevant Training evidence. Record form edition, package and workspace IDs, tracking number, saved inputs, output files and any difference that matters.

For a migration handoff, say what Training accepted and which values or files you verified. Report the Simpler staging or Grantor1 comparison separately until the same case has run there. When sharing is requested, keep the original ZIP locally and share the target form's PDF and XML, with a link from its own PR or ticket. For IV&V, link the PDFs directly and attach the review ZIP from `compare.py`, which includes both original downloads. [Example validation ticket](https://github.com/HHS/simpler-grants-gov/issues/13490)
