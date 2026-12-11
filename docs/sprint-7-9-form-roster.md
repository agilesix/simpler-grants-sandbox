---
type: Note
title: Sprint 7.9 · 25 legacy forms by batch
description: >-
  December 8 snapshot of the exact form editions and submission shares behind
  the proposed 25 legacy migrations.
generated:
  by: openai/codex
  at: '2026-12-11T14:32:46.797Z'
superbee_updated_by: openai/codex
---
**Sprint 7.9 proposal · December 8, 2026.** The 25 generated forms in production include **14 new legacy forms** and **11 reimplementations**. The recommended lineup adds **11 new legacy forms**, bringing the projected total to **25**. The [25-form milestone](https://github.com/HHS/simpler-grants-gov/issues/12522) counts migrations cumulatively.

| Group | Forms in coverage estimate | Adds to legacy count | % of submissions |
| --- | --- | ---: | ---: |
| Existing SGG forms | 20 | 0 | 29.35% |
| New legacy forms in production | 14 | 14 | 22.34% |
| New legacy forms proposed for Sprint 7.9 | 11 | 11 | 32.07% |
| **Projected total** | **45** | **25** | **83.76%** |

**New** means SGG had no implementation at the start of Quad 7. **Existing** forms contribute to coverage. Their reimplementations add zero to the legacy target. The percentages use **4,072,033 historical form submissions** from the [pinned catalog](https://github.com/HHS/simpler-grants-gov/tree/5420f739054953feac46565055b57a329b0e6ec8/forms/site/src/content/forms). Whole-application coverage requires separate verification against the [milestone criteria](https://github.com/HHS/simpler-grants-gov/issues/12522).

## Batch totals

| Batch | New in production | New proposed | Existing in production | % of submissions |
| --- | ---: | ---: | ---: | ---: |
| Single-attachment forms ([#13331](https://github.com/HHS/simpler-grants-gov/issues/13331)) | 1 | 0 | 4 | 5.60% |
| Short free-text forms ([#13333](https://github.com/HHS/simpler-grants-gov/issues/13333)) | 2 | 0 | 1 | 1.22% |
| Key contacts & people ([#13332](https://github.com/HHS/simpler-grants-gov/issues/13332)) | 4 | 0 | 3 | 17.38% |
| SF-424 variants ([#13334](https://github.com/HHS/simpler-grants-gov/issues/13334)) | 4 | 0 | 2 | 12.08% |
| Multiple-attachment forms ([#13335](https://github.com/HHS/simpler-grants-gov/issues/13335)) | 3 | 0 | 1 | 7.54% |
| Research yes/no questionnaires ([#13337](https://github.com/HHS/simpler-grants-gov/issues/13337)) | 0 | 5 | 0 | 14.82% |
| Agency supplements ([#13340](https://github.com/HHS/simpler-grants-gov/issues/13340)) | 0 | 4 | 0 | 6.93% |
| R&R detailed budgets ([#13342](https://github.com/HHS/simpler-grants-gov/issues/13342)) | 0 | 2 | 0 | 10.33% |
| **Total shown by batch** | **14** | **11** | **11** | **75.88%** |

The batch tables cover 36 forms. The nine additional existing forms used in the coverage estimate are listed below.

## Forms by batch

### Single-attachment forms ([#13331](https://github.com/HHS/simpler-grants-gov/issues/13331))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| In production | Project Narrative Attachment | [F539 v1.2](https://www.grants.gov/forms/form-items-description/fid/539) | [#12995](https://github.com/HHS/simpler-grants-gov/issues/12995) | [#13420](https://github.com/HHS/simpler-grants-gov/pull/13420) | Existing | 1.90% |
| In production | Other Attachments | [F542 v1.2](https://www.grants.gov/forms/form-items-description/fid/542) | [#12999](https://github.com/HHS/simpler-grants-gov/issues/12999) | [#13424](https://github.com/HHS/simpler-grants-gov/pull/13424) | Existing | 1.69% |
| In production | Budget Narrative Attachment | [F543 v1.2](https://www.grants.gov/forms/form-items-description/fid/543) | [#12998](https://github.com/HHS/simpler-grants-gov/issues/12998) | [#13423](https://github.com/HHS/simpler-grants-gov/pull/13423) | Existing | 1.53% |
| In production | ED Abstract | [F267 v1.1](https://www.grants.gov/forms/form-items-description/fid/267) | [#13000](https://github.com/HHS/simpler-grants-gov/issues/13000) | [#13426](https://github.com/HHS/simpler-grants-gov/pull/13426) | **New** | 0.29% |
| In production | Project Abstract | [F541 v1.2](https://www.grants.gov/forms/form-items-description/fid/541) | [#13308](https://github.com/HHS/simpler-grants-gov/issues/13308) | [#13425](https://github.com/HHS/simpler-grants-gov/pull/13425) | Existing | 0.18% |

### Short free-text forms ([#13333](https://github.com/HHS/simpler-grants-gov/issues/13333))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| In production | Project Abstract Summary | [F591 v2.0](https://www.grants.gov/forms/form-items-description/fid/591) | [#13307](https://github.com/HHS/simpler-grants-gov/issues/13307) | [#13441](https://github.com/HHS/simpler-grants-gov/pull/13441) | Existing | 1.11% |
| In production | NSF Deviation Authorization | [F306 v1.1](https://www.grants.gov/forms/form-items-description/fid/306) | [#12996](https://github.com/HHS/simpler-grants-gov/issues/12996) | [#13440](https://github.com/HHS/simpler-grants-gov/pull/13440) | **New** | 0.05% |
| In production | NSF Suggested Reviewers | [F308 v1.1](https://www.grants.gov/forms/form-items-description/fid/308) | [#12997](https://github.com/HHS/simpler-grants-gov/issues/12997) | [#13504](https://github.com/HHS/simpler-grants-gov/pull/13504) | **New** | 0.05% |

### Key contacts & people ([#13332](https://github.com/HHS/simpler-grants-gov/issues/13332))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| In production | Project/Performance Site Locations | [F723 v4.0](https://www.grants.gov/forms/form-items-description/fid/723) | [#12972](https://github.com/HHS/simpler-grants-gov/issues/12972) | [#13049](https://github.com/HHS/simpler-grants-gov/pull/13049) | Existing | 8.78% |
| In production | R&R Senior/Key Person Profile (Expanded) | [F774 v4.0](https://www.grants.gov/forms/form-items-description/fid/774) | [#12594](https://github.com/HHS/simpler-grants-gov/issues/12594) | [#13053](https://github.com/HHS/simpler-grants-gov/pull/13053) | **New** | 7.89% |
| In production | Key Contacts | [F683 v2.0](https://www.grants.gov/forms/form-items-description/fid/683) | [#12587](https://github.com/HHS/simpler-grants-gov/issues/12587) | [#12910](https://github.com/HHS/simpler-grants-gov/pull/12910) | Existing | 0.36% |
| In production | EPA Key Contacts | [F674 v2.0](https://www.grants.gov/forms/form-items-description/fid/674) | [#12588](https://github.com/HHS/simpler-grants-gov/issues/12588) | [#13048](https://github.com/HHS/simpler-grants-gov/pull/13048) | Existing | 0.30% |
| In production | NSF Senior/Key Person Profile (Expanded) | [F828 v3.3](https://www.grants.gov/forms/form-items-description/fid/828) | [#12593](https://github.com/HHS/simpler-grants-gov/issues/12593) | [#13054](https://github.com/HHS/simpler-grants-gov/pull/13054) | **New** | 0.05% |
| In production | R&R Senior/Key Person Profile | [F772 v3.0](https://www.grants.gov/forms/form-items-description/fid/772) | [#12595](https://github.com/HHS/simpler-grants-gov/issues/12595) | [#13052](https://github.com/HHS/simpler-grants-gov/pull/13052) | **New** | 0.01% |
| In production | NASA PI and AOR | [F314 v1.0](https://www.grants.gov/forms/form-items-description/fid/314) | [#13296](https://github.com/HHS/simpler-grants-gov/issues/13296) | [#13469](https://github.com/HHS/simpler-grants-gov/pull/13469) | **New** | <0.01% |

### SF-424 variants ([#13334](https://github.com/HHS/simpler-grants-gov/issues/13334))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| In production | SF-424 (R&R) | [F768 v5.0](https://www.grants.gov/forms/form-items-description/fid/768) | [#12601](https://github.com/HHS/simpler-grants-gov/issues/12601) | [#13570](https://github.com/HHS/simpler-grants-gov/pull/13570) | **New** | 8.05% |
| In production | SF-424 | [F713 v4.0](https://www.grants.gov/forms/form-items-description/fid/713) | [#12596](https://github.com/HHS/simpler-grants-gov/issues/12596) | [#13569](https://github.com/HHS/simpler-grants-gov/pull/13569) | Existing | 3.26% |
| In production | SF-424 Short Organizational | [F711 v3.0](https://www.grants.gov/forms/form-items-description/fid/711) | [#12597](https://github.com/HHS/simpler-grants-gov/issues/12597) | [#13567](https://github.com/HHS/simpler-grants-gov/pull/13567) | Existing | 0.49% |
| In production | SF-424 Individual | [F668 v2.0](https://www.grants.gov/forms/form-items-description/fid/668) | [#12599](https://github.com/HHS/simpler-grants-gov/issues/12599) | [#13566](https://github.com/HHS/simpler-grants-gov/pull/13566) | **New** | 0.13% |
| In production | SF-424 Mandatory | [F712 v3.0](https://www.grants.gov/forms/form-items-description/fid/712) | [#12598](https://github.com/HHS/simpler-grants-gov/issues/12598) | [#13568](https://github.com/HHS/simpler-grants-gov/pull/13568) | **New** | 0.08% |
| In production | SF-424 (R&R) Multi-Project Cover | [F769 v4.0](https://www.grants.gov/forms/form-items-description/fid/769) | [#13322](https://github.com/HHS/simpler-grants-gov/issues/13322) | [#13571](https://github.com/HHS/simpler-grants-gov/pull/13571) | **New** | 0.07% |

### Multiple-attachment forms ([#13335](https://github.com/HHS/simpler-grants-gov/issues/13335))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| In production | PHS 398 Research Plan | [F797 v5.0](https://www.grants.gov/forms/form-items-description/fid/797) | [#13001](https://github.com/HHS/simpler-grants-gov/issues/13001) | [#13520](https://github.com/HHS/simpler-grants-gov/pull/13520) | **New** | 5.25% |
| In production | Attachments | [F540 v1.2](https://www.grants.gov/forms/form-items-description/fid/540) | [#13272](https://github.com/HHS/simpler-grants-gov/issues/13272) | [#13523](https://github.com/HHS/simpler-grants-gov/pull/13523) | Existing | 1.86% |
| In production | PHS 398 Career Development Award Supplemental | [F799 v6.0](https://www.grants.gov/forms/form-items-description/fid/799) | [#13003](https://github.com/HHS/simpler-grants-gov/issues/13003) | [#13522](https://github.com/HHS/simpler-grants-gov/pull/13522) | **New** | 0.34% |
| In production | PHS 398 Research Training Program Plan | [F798 v5.0](https://www.grants.gov/forms/form-items-description/fid/798) | [#13002](https://github.com/HHS/simpler-grants-gov/issues/13002) | [#13521](https://github.com/HHS/simpler-grants-gov/pull/13521) | **New** | 0.08% |

### Research yes/no questionnaires ([#13337](https://github.com/HHS/simpler-grants-gov/issues/13337))

The [questionnaire batch status](../batches/13337.md) tracks the three-form stack, Grantor1 setup, and the separate NASA draft.

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| Draft · Grantor1 comparison pending | Research And Related Other Project Information | [F619 v1.4](https://www.grants.gov/forms/form-items-description/fid/619) | [#13011](https://github.com/HHS/simpler-grants-gov/issues/13011) | [#13545](https://github.com/HHS/simpler-grants-gov/pull/13545) | **New** | 7.59% |
| Definition prep · install needs shared features | PHS 398 Cover Page Supplement | [F698 v5.0](https://www.grants.gov/forms/form-items-description/fid/698) | [#13009](https://github.com/HHS/simpler-grants-gov/issues/13009) | — | **New** | 5.70% |
| Draft · Grantor1 comparison pending | Research & Related Personal Data | [F357 v1.2](https://www.grants.gov/forms/form-items-description/fid/357) | [#13007](https://github.com/HHS/simpler-grants-gov/issues/13007) | [#13544](https://github.com/HHS/simpler-grants-gov/pull/13544) | **New** | 0.96% |
| Draft · Grantor1 comparison pending | SBIR/STTR Information | [F787 v3.0](https://www.grants.gov/forms/form-items-description/fid/787) | [#13012](https://github.com/HHS/simpler-grants-gov/issues/13012) | [#13546](https://github.com/HHS/simpler-grants-gov/pull/13546) | **New** | 0.56% |
| Separate draft · fiscal years open | NASA - Other Project Information | [F303 v1.0](https://www.grants.gov/forms/form-items-description/fid/303) | [#13295](https://github.com/HHS/simpler-grants-gov/issues/13295) | [#13612](https://github.com/HHS/simpler-grants-gov/pull/13612) | **New** | <0.01% |

### Agency supplements ([#13340](https://github.com/HHS/simpler-grants-gov/issues/13340))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| Fork PR open | PHS Assignment Request | [F833 v4.0](https://www.grants.gov/forms/form-items-description/fid/833) | [#13004](https://github.com/HHS/simpler-grants-gov/issues/13004) | [fork #117](https://github.com/agilesix/simpler-grants-gov/pull/117) | **New** | 5.83% |
| Fork PR open | NIFA Supplemental Information | [F483 v1.2](https://www.grants.gov/forms/form-items-description/fid/483) | [#13021](https://github.com/HHS/simpler-grants-gov/issues/13021) | [fork #119](https://github.com/agilesix/simpler-grants-gov/pull/119) | **New** | 0.45% |
| Fork PR open | AFRI Project Type | [F796 v2.0](https://www.grants.gov/forms/form-items-description/fid/796) | [#13005](https://github.com/HHS/simpler-grants-gov/issues/13005) | [fork #116](https://github.com/agilesix/simpler-grants-gov/pull/116) | **New** | 0.33% |
| Fork PR open | ED SF-424 Supplement | [F813 v4.0](https://www.grants.gov/forms/form-items-description/fid/813) | [#13010](https://github.com/HHS/simpler-grants-gov/issues/13010) | [fork #122](https://github.com/agilesix/simpler-grants-gov/pull/122) | **New** | 0.32% |

### R&R detailed budgets ([#13342](https://github.com/HHS/simpler-grants-gov/issues/13342))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| Local candidate | R&R Budget | [F770 v3.0](https://www.grants.gov/forms/form-items-description/fid/770) | [#13317](https://github.com/HHS/simpler-grants-gov/issues/13317) | — | **New** | 6.35% |
| Local candidate | PHS 398 Modular Budget | [F403 v1.2](https://www.grants.gov/forms/form-items-description/fid/403) | [#13301](https://github.com/HHS/simpler-grants-gov/issues/13301) | — | **New** | 3.98% |

## Fallback if Cover Page slips

Replace **PHS 398 Cover Page Supplement** ([#13009](https://github.com/HHS/simpler-grants-gov/issues/13009)) with the form below. This changes the proposed roster and keeps the projected legacy count at **25**, with **83.48%** of historical form submissions. Use this route if the [PDF importer](https://github.com/HHS/simpler-grants-gov/issues/13526) or an agreed native-entry approach can preserve the child XML and separate justification.

### R&R subaward budget attachments ([#13336](https://github.com/HHS/simpler-grants-gov/issues/13336))

| Status | Form | Edition | Ticket | Install PR | Type | % of submissions |
| --- | --- | --- | --- | --- | --- | ---: |
| Waiting on import or native entry | R&R Subaward Budget 5YR 30ATT | [F782 v3.0](https://www.grants.gov/forms/form-items-description/fid/782) | [#13313](https://github.com/HHS/simpler-grants-gov/issues/13313) | — | **New** | 5.43% |

## Existing forms that only contribute to coverage in this proposal

These nine are in the original SGG inventory. With the 11 existing forms in the batch tables, they account for all 20 pre-Quad 7 forms in the coverage estimate.

| Form | Edition | Batch | Ticket | Type | % of submissions |
| --- | --- | --- | --- | --- | ---: |
| Disclosure of Lobbying Activities (SF-LLL) | [F670 v2.0](https://www.grants.gov/forms/form-items-description/fid/670) | [Disclosures](https://github.com/HHS/simpler-grants-gov/issues/13341) | [#13013](https://github.com/HHS/simpler-grants-gov/issues/13013) | Existing | 2.71% |
| Budget Information for Non-Construction Programs (SF-424A) | [F241 v1.0](https://www.grants.gov/forms/form-items-description/fid/241) | [SF-424A-style budget tables](https://github.com/HHS/simpler-grants-gov/issues/13343) | [#13274](https://github.com/HHS/simpler-grants-gov/issues/13274) | Existing | 1.96% |
| Assurances for Non-Construction Programs (SF-424B) | [F240 v1.1](https://www.grants.gov/forms/form-items-description/fid/240) | [SF-424B/D assurances](https://github.com/HHS/simpler-grants-gov/issues/13338) | [#13014](https://github.com/HHS/simpler-grants-gov/issues/13014) | Existing | 1.18% |
| Grants.gov Lobbying Form | [F255 v1.1](https://www.grants.gov/forms/form-items-description/fid/255) | [Attestation certifications](https://github.com/HHS/simpler-grants-gov/issues/13339) | [#13286](https://github.com/HHS/simpler-grants-gov/issues/13286) | Existing | 0.98% |
| EPA Form 4700-4 | [F773 v5.0](https://www.grants.gov/forms/form-items-description/fid/773) | [Org profile & capability questionnaires](https://github.com/HHS/simpler-grants-gov/issues/13345) | [#13278](https://github.com/HHS/simpler-grants-gov/issues/13278) | Existing | 0.30% |
| CD511 Form | [F276 v1.1](https://www.grants.gov/forms/form-items-description/fid/276) | [Attestation certifications](https://github.com/HHS/simpler-grants-gov/issues/13339) | [#13275](https://github.com/HHS/simpler-grants-gov/issues/13275) | Existing | 0.23% |
| Assurances for Construction Programs (SF-424D) | [F238 v1.1](https://www.grants.gov/forms/form-items-description/fid/238) | [SF-424B/D assurances](https://github.com/HHS/simpler-grants-gov/issues/13338) | [#13270](https://github.com/HHS/simpler-grants-gov/issues/13270) | Existing | 0.21% |
| Budget Information for Construction Programs (SF-424C) | [F408 v2.0](https://www.grants.gov/forms/form-items-description/fid/408) | [SF-424A-style budget tables](https://github.com/HHS/simpler-grants-gov/issues/13343) | [#13273](https://github.com/HHS/simpler-grants-gov/issues/13273) | Existing | 0.20% |
| Supplementary Cover Sheet for NEH Grant Programs | [F530 v3.0](https://www.grants.gov/forms/form-items-description/fid/530) | [Small budget supplements](https://github.com/HHS/simpler-grants-gov/issues/13344) | [#13324](https://github.com/HHS/simpler-grants-gov/issues/13324) | Existing | 0.12% |

## Qualification still to confirm

The production rows are verified against the [December 2 production deployment](https://github.com/HHS/simpler-grants-gov/actions/runs/46959596376). Confirm the four installed legacy People forms qualify: R&R Senior/Key Person Profile, R&R Senior/Key Person Profile (Expanded), NSF Senior/Key Person Profile (Expanded), and NASA PI and AOR. Excluding all four drops the recommended projection to **21 legacy forms and 75.81% of historical form submissions**. Every proposed form still needs its milestone evidence.

[Recommended lineup](../decisions/milestone-3-sprint-7-9-recommended.md) · [Fallback lineup](../decisions/milestone-3-sprint-7-9-subaward-fallback.md) · [Production baseline](../receipts/milestone-3-production-baseline.md) · [Original SGG inventory](https://github.com/HHS/simpler-grants-gov/tree/6f5b294ed4cb606aef82ae3c5da6cb3f95dafb40/api/src/form_schema/forms) · [Status table example](https://github.com/HHS/simpler-grants-gov/issues/12519#issuecomment-7174311717)
