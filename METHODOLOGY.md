# How we reviewed 100 UK-facing supplement listings

First audit · 9 December 2026

## Sampling

We started with a dated list of named product URLs from eligible shops selling to UK shoppers. We normalised brand names to identify duplicates. Within each brand we preferred direct brand sources and considered stock status, then used a deterministic product hash to break ties. A brand hash set the order for accessibility and duplicate checks. We retained one readable listing per brand until the sample reached 100.

Nine observations came from brand pages. Three retailers provided the other 91. This is a snapshot of accessible listings. We did not weight brands by sales or inspect every product in each range. The sample cannot establish the rate of disclosure across the UK market.

## Evidence rules

Review the selected page and the relevant evidence it links to. Use **Confirmed** for evidence meeting the full check, **Partial** for a related statement that falls short and **Unconfirmed** when the check cannot be established. Review each column separately.

| Field | Evidence for confirmation | What falls short |
| --- | --- | --- |
| Laboratory | Accessible results or a lot lookup for the identified product | A general testing statement |
| Ingredients | Quantities for the complete formula, including an explicit single-ingredient composition | Only some ingredient quantities |
| Sourcing | Geographic origin tied to a named ingredient | A general sourcing claim |
| Manufacturing | Manufacturing evidence that can be checked independently | A country or manufacturer name alone |
| Certification | A matching product record available from the issuing body | A certification logo alone |
| Pricing | An explicit cost per serving on the listing | Information that requires the shopper to calculate it |

A pack total and serving count alone do not establish an explicit per-serving disclosure. We only record whether the disclosure was present. The public data contain no monetary amounts.

## Worked decision

A fictional listing says “lab tested” and supplies no report or results lookup. Record **Partial** for Laboratory. If a linked issuer record establishes a matching certification, record **Confirmed** for Certification. The second finding does not change the first.

## Counting and revisions

Count each decision once per criterion. The three counts must sum to the number of unique listings for every row. The CSV date is the observation date. All other numerical fields are counts. We publish no composite score or brand ranking.

Keep evidence notes and URLs in a separate private working file. Preserve each edition, date any correction and describe the changed rule or count in the revision history. Compare waves only after checking differences in page mix, sampling and criteria.
