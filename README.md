# Riksdagen Persons

This repository contains data related to Members of Parliament, Ministers, Speakers, and other Political figures who participate in the workings of the Riksdag.

## Repo Structure

### The `data/` directory

Contains metadata on individuals. 


### The `test/` directory

Contains integrity tests related to the riksdagen-persons repository and to the estimation of quality and coverage of the data in `data/`.


## Data

The `data/` directory contains a number of csv files in Normal form where the `person_id` served as a primary key.

### Committee metadata

Dates retain their supplied year, month or day precision. Blank dates mean
unknown or not supplied; a blank end does not establish an ongoing period.

Committee types are `standing`, `joint`, `eu_committee`, `special`, `temporary`
and `other`. The `temporary` category identifies the First and Second Chambers'
`tillfälliga utskott`; `special` identifies `särskilda utskott`. The `other`
category retains committee bodies whose classification has not been refined.

| File | Columns |
| --- | --- |
| `data/committee.csv` | `committee_id`, `committee`, `committee_type`, `start`, `end` |
| `data/committee_abbreviation.csv` | `committee_id`, `abbreviation`, `start`, `end`, `primary_abbreviation` |
| `data/committee_role.csv` | `committee_role_code`, `role`, `role_class` |
| `data/committee_membership.csv` | `person_id`, `committee_id`, `start`, `end`, `committee_role_code` |
| `data/committee_external_identifiers.csv` | `committee_id`, `authority`, `identifier` |

Committee `start` and `end` describe establishment and dissolution. An abbreviation
is identified by its committee, spelling and start date. External authorities are
`riksdagen_org_code`, `wikidata`, `wikipedia_sv` and `wikipedia_en`.
The [CSVW metadata](data/csvw-metadata.json) defines keys, required fields and relationships.

### `data/chair_mp.csv`
- chair_id
- parliament_year
- start
- end
- person_id

### `data/chairs.csv`
- chair_id
- chamber
- chair_nr

### Chamber Seating Data

- `data/chamber_layouts.csv`: chamber-use periods and buildings.
- `data/chair_seating_plans.csv`: dated, source-specific observations.
- `data/chair_groups.csv`: sections, arcs, banks, rows and their hierarchy.
- `data/chair_seat_positions.csv`: plan-local positions, orientation, dimensions and local row/column.
- `data/chair_seat_numbering.csv`: source labels, drawing states and links to existing numbered MP chairs.

Schematic coordinates are not measured distances. Position IDs do not assert
physical continuity across years, and unnumbered or hidden slots do not assert
vacancy. The former `chair_neighbours.csv` is no longer part of the data model.

### `data/constituency.csv`

- constituency_id
- chamber
- start_date
- end_date
- name

### `data/constituency_mandates.csv`

- constituency_id
- start_date
- end_date
- mandates_total

Mandate counts include adjustment mandates (`utjämningsmandat`) where applicable.

### `data/described_by_source.csv`
- person_id
- source
- volume

### `data/explicit_no_party.csv`
- person_id
- wiki_id
- pages
- ref
- vol

### `data/external_identifiers.csv`
- person_id
- authority
- identifier

### `data/government.csv`
- start
- end
- government
- government_id

### `data/location_specifier.csv`
- person_id
- location

### `data/member_of_parliament.csv`
- person_id
- start
- end
- district
- role

### `data/minister.csv`
- person_id
- start
- end
- government
- role

### `data/name.csv`
- person_id
- name
- primary_name

### `data/nobility.csv`
Nobility titles of people such as _greve_ (count) or _friherre_ (baron). The `title` values are normalized to their modern spellings.

- person_id
- start
- end
- title

### `data/party_abbreviation.csv`
- party
- abbreviation
- ocr_correction

### `data/party.csv`
- party_id
- party
- inception
- inception_precision
- dissolution
- dissolution_precision
- successor_id (deprecated)
- swerik_party_id
- swerik_successor (deprecated)

### `data/party_affiliation.csv`
- person_id
- start
- end
- party
- party_id

### `data/party_successor.csv`
- party_id
- successor_party_id

### `data/party_leaders.csv`

This initial table includes leadership periods that clearly overlap a period when the party was represented in parliament. The leader need not personally have been an MP. Retained periods keep their recorded dates, including portions outside parliamentary representation; uncertain boundary cases are deferred.

- person_id
- name
- start_date
- end_date
- party_id

### `data/person.csv`
- person_id
- born
- dead
- gender
- riksdagen_id

### `data/place_of_birth.csv`
- person_id
- link
- place

### `data/place_of_death.csv`
- person_id
- link
- place

### `data/portraits.csv`
- person_id
- portrait

### `data/references_map.csv`
- person_id
- bibtex_key
- wiki_id
- page

### `data/riksdag-year.csv`
- parliament_year
- specifier
- chamber
- start
- end

### `data/speaker.csv`
- person_id
- start
- end
- role

### `data/twitter.csv` (deprecated)
- person_id
- twitter
 
### `data/wiki_id.csv`
- person_id
- wiki_id





# Mailing list

For updates right to your email, join our mailing list for parliamentary research infrastructure [here](https://lists.uu.se/sympa/subscribe/parliamentary-research-infrastructure).
