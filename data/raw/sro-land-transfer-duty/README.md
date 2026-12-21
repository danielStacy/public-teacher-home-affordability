# Victorian land transfer (stamp) duty

| File | Committed | What it is |
| --- | --- | --- |
| `duties-non-ppr-rates-2021.csv`, `historical-rates-of-non-ppr-2008-2021.csv`, `duties-ppr-rates-as-at-june-2019.csv`, `first-home-duty-rates.csv` | Yes | The State Revenue Office (SRO) rate files, as downloaded. URLs are in [`docs/data-sources.md`](../../../docs/data-sources.md) |
| `land-transfer-duty-rates.csv` | Yes | The general and principal place of residence rate schedules, **extracted** into columns the code can read |
| `duty-concessions.csv` | Yes | The concessions the model applies, **extracted** from SRO pages and the Duties Act |

The SRO files give each rate in words, for example "$350 plus 2.4% of the dutiable value in excess of $25,000", and the rules for first home buyers since 2017 are only on web pages. So the rules are copied into two small CSVs, as with the ATO tax rates. The Duties Act 2000 (Authorised Version No. 141, in `../vic-legislation-duties-act/`, not committed) was used to confirm the rates and to get the first home buyer concession formula.

## How the files were extracted

Extracted by hand on 2026-12-21, then checked with a short script (not kept) that:

- found every threshold, base amount and rate in the SRO file the row cites;
- checked that the bands join up: duty changes by less than $70 between one dollar and the next at each threshold, except at $960,000, where the law switches from 6% of the excess to 5.5% of the whole value;
- reproduced the SRO's worked examples: $400,000 costs $19,070 at general rates and $16,370 with the principal place of residence concession; $550,000 costs $28,070 and $24,970;
- confirmed that the 2014–2017 first home buyer table's $28,070 at $550,000 is the general rate there.

The rates were also compared with the Act: section 28(1) (general rates, page 99), section 57J (principal place of residence rates, page 219) and section 57JA (first home buyers, pages 220–221). In the text extracted from the Act, the raised decimal points in section 28 are lost (1⋅4% reads as 14%). The PDF itself, section 57J and the SRO files all show 1.4% and 2.4%.

**Rounding** (sections 28(1) and 57J): duty is rounded to the nearest whole dollar, and an amount ending in exactly 50 cents rounds down.

## `land-transfer-duty-rates.csv`

| Column | Meaning |
| --- | --- |
| `schedule` | `general` or `principal_place_of_residence` |
| `contract_from`, `contract_to` | Contract dates the schedule applies to; an empty `contract_to` means still current |
| `value_above_aud` | The band applies when the dutiable value is **more than** this amount, up to the next band |
| `method` | `excess`: `base_aud` + `rate` × (value − `excess_over_aud`). `whole_value`: `rate` × the whole value |
| `base_aud`, `rate`, `excess_over_aud` | As in the formula above |
| `source` | The SRO file, and the section of the Act where checked |

The principal place of residence schedule applies only up to $550,000 (see `duty-concessions.csv`). Above that, the general rate applies.

## `duty-concessions.csv`

| Column | Meaning |
| --- | --- |
| `concession` | Name of the concession |
| `from`, `to` | Dates it applies; empty `to` means still current |
| `date_basis` | Whether the dates are contract or settlement dates, as the SRO states them |
| `value_above_aud`, `value_up_to_aud` | Dutiable values it applies to: more than the first, up to and including the second |
| `method` | `schedule`: use the principal place of residence rates. `share`: remove `reduction` of the duty. `sliding`: the first home buyer concession formula below |
| `reduction` | Share of the duty removed, for `share` |
| `source` | Where the rule is stated |

**First home buyer concession** (section 57JA(3)), for values over $600,000 up to $750,000:

duty payable = (value − $600,000) ÷ $150,000 × the duty otherwise payable

For example, a $700,000 home would otherwise pay $37,070, so a first home buyer pays 100,000 ÷ 150,000 × $37,070 = $24,713.

**Notes on each concession**

- `first_home_buyer_reduction`: the SRO gives the 50% reduction for settlements from 1 September 2014 and contracts before 1 July 2017. Smaller reductions (20–40%) applied from July 2011, but the sales data starts in 2015, so they are left out. Above $550,000, the reduction applies to the general rate.
- `residential_waiver_established`: the waiver was 25% for established homes and vacant land, and 50% for new homes. The model treats every sale as established, so only the 25% row is kept. It applied after all other concessions. It comes from the SRO's waiver page; it is not in the Duties Act.
- Not included: off-the-plan concessions, the 2021–22 City of Melbourne concession, foreign purchaser additional duty and pensioner concessions (see `docs/decisions.md`).
