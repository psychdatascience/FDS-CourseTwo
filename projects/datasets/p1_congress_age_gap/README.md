# Who represents us? The age of Congress and the people it elects

> **Real data.** Unlike the other example datasets, these are real, public records: every member of the United States Congress since 1789, and the U.S. Census Bureau's counts of how old Americans are. The data are in the public domain, so you may use and cite them freely. Because they are real, your findings are findings about the world: check them carefully, and say how sure you are.

## The study
Behavioral data science is not only about experiments in a lab. It can also describe how whole groups of people behave, such as the American voters who choose their representatives, and the representatives they choose. In October 2026, the *New York Times* published ["Gerontocracy"](https://www.nytimes.com/interactive/2026/10/04/us/elections/gerontocracy.html), an interactive story on the age gap between American elected officials and the people who elect them. The question is easy to ask and surprisingly rich to answer: how much older are the members of Congress than the people they represent, has it always been this way, and why?

There is no experiment here. An open-data project called [@unitedstates](https://github.com/unitedstates) keeps a carefully checked record of every person who has served in the House of Representatives or the Senate, with their birthday and every term they served ([congress-legislators](https://github.com/unitedstates/congress-legislators)). The Census Bureau's American Community Survey (ACS) estimates how old the people are in every state and every congressional district. Put the two together, and you can compare every representative with the people they represent, today and across 236 years.

Below are **two example projects** built on the same files. Project A replicates the *Times* analysis. Project B asks a different question: *why* Congress got older. Your group can take one of them, combine them, or write your own questions about these data (for example about gender, party or turnover).

## Files
On Canvas, this dataset is in the Project 1 datasets zip (`project1_datasets.zip`), in the folder `p1_congress_age_gap/`. The files were downloaded on January 1, 2027.

| File | One row (or record) is | Rows |
|---|---|---|
| `legislators-historical.json` | one person who served in Congress in the past, with a list of all their terms | 12,234 people, 42,747 terms |
| `legislators-current.json` | one person serving in Congress when the file was made, with a list of all their terms | 537 people, 2,791 terms |
| `legislators-current.csv` | one current member, with their most recent term only (the same people as `legislators-current.json`, in a flat table) | 537 |
| `executive.json` | one president or vice president, with their terms | 80 people, 131 terms |
| `acs2024_median_age.csv` | one place: the United States, a state (plus DC and Puerto Rico), or a congressional district | 490 |
| `acs2024_age_by_sex.csv` | one place, as above, with the number of people in each age group | 490 |
| `acs2024_column_labels.csv` | one column code of the two ACS tables, with its meaning | 52 |
| `state_fips.txt` | one state or territory: its two-digit Census code, postal abbreviation and name | 57 |
| `us_median_age_1820_2000.txt` | a Census Bureau table of the median age of the U.S. population, 1820 to 2000, as published (plain text) | 20 data lines |

The files come from these public sources, where you can also download newer versions:
- Congress and the executive: [unitedstates/congress-legislators](https://github.com/unitedstates/congress-legislators) (public domain). The "current" files describe the 119th Congress (2025–2027). The 120th Congress, elected in November 2026, starts on January 3, 2027: downloading the files again after that date gives you the new Congress.
- Age of the population today: the Census Bureau's [American Community Survey 2024 1-year estimates](https://www.census.gov/programs-surveys/acs/data/summary-file.html), tables B01001 (sex by age) and B01002 (median age by sex), for the nation, the states and the 119th Congress's districts.
- Age of the population in the past: Census 2000 table PHC-T-9, Table 7, "Median Age of the Population: 1820 to 2000". The 2010 and 2020 censuses put the median age at **37.2** and **38.8** years ([Census Bureau, 2023](https://www.census.gov/newsroom/press-releases/2023/2020-census-demographic-profile-and-dhc.html)).

## Codebook
### legislators-historical.json and legislators-current.json
Each file is a list of people. Each person is a nested record (a dictionary) with these parts. Only the fields you are most likely to need are listed; the [congress-legislators README](https://github.com/unitedstates/congress-legislators#data-dictionary) documents them all.

| Field | Type | Meaning, units and allowed values |
|---|---|---|
| `id` → `bioguide` | text | The person's ID in the official Biographical Directory of Congress, for example `C000127`. Use it to identify people. |
| `name` → `first`, `last` | text | First and last name |
| `bio` → `birthday` | date | Date of birth, `YYYY-MM-DD`. Missing for some people, mostly from the early 1800s. |
| `bio` → `gender` | text | `M` or `F` |
| `terms` | list | One record per term the person served, in order. A member of the House has one term per Congress (two years); a senator has one term per six-year election. |
| `terms` → `type` | text | `rep` = House of Representatives, `sen` = Senate |
| `terms` → `start`, `end` | date | First and last day of the term, `YYYY-MM-DD`. |
| `terms` → `state` | text | Two-letter postal abbreviation. Includes non-voting delegates from DC and the territories (`DC`, `PR`, `GU`, `VI`, `AS`, `MP`). |
| `terms` → `district` | integer | House only: the district number. `0` means the state has a single at-large district. |
| `terms` → `party` | text | Party, for example `Democrat`, `Republican`, `Whig`, `Federalist` |
| `terms` → `how` | text | Only present for some terms: how the term began, for example `appointment` for a senator appointed to fill a vacancy |

### legislators-current.csv
The current members, one row each, with the fields of their most recent term as columns: `last_name`, `first_name`, `birthday`, `gender`, `type` (`rep` or `sen`), `state`, `district`, `party`, `bioguide_id` and many contact and ID columns you can ignore.

### executive.json
Same structure as the legislator files. `terms` → `type` is `prez` (president) or `viceprez` (vice president).

### acs2024_median_age.csv
| Column | Type | Meaning, units and allowed values |
|---|---|---|
| `GEO_ID` | text | Census geography code. It starts with `0100000US` for the nation, `0400000US` + 2-digit state code for a state, and `5001900US` + 2-digit state code + 2-digit district number for a district of the 119th Congress. District `00` is an at-large district; `98` is the district of a non-voting delegate (DC, Puerto Rico). |
| `NAME` | text | Name of the place, for example `Congressional District 1 (119th Congress), Alabama` |
| `B01002_E001` | decimal | Median age of everyone living there, in years |
| `B01002_E002`, `B01002_E003` | decimal | Median age of males, of females |
| `B01002_M001` to `B01002_M003` | decimal | Margin of error of each estimate (90% confidence), in years |

### acs2024_age_by_sex.csv
`GEO_ID` and `NAME` as above, then `B01001_E001` to `B01001_E049`: **estimated number of people** in each sex and age group, and `B01001_M001` to `B01001_M049`: their margins of error. What each code means is in `acs2024_column_labels.csv`: for example `B01001_E007` is males aged 18 and 19 (the label file lists the codes without the `E`). The groups are 5 years wide, but not all of them.

### state_fips.txt and us_median_age_1820_2000.txt
`state_fips.txt` is separated by `|`, with columns `STATE` (2-digit code), `STUSAB` (postal abbreviation), `STATE_NAME` and `STATENS` (ignore). Use it to connect the Census codes to the states in the legislator files. `us_median_age_1820_2000.txt` is the Census Bureau's table as it was published, with a header, notes and two lines for 1960: you will need to read it into a table yourself.

## Before you analyze
- **Flatten the nested files.** Each person holds a list of terms. `pd.json_normalize(people, record_path='terms', meta=[...])` turns it into one row per term, with the person's ID and birthday on every row. Combine the historical and current files first.
- **Decide what "the Congress in year X" means.** A term's `start` is the day the person began serving, which is often not the day the Congress began (people arrive after special elections, appointments or deaths). A simple, defensible choice is to take everyone whose term includes a given date, for example the end of the first year of each Congress. Say what you chose.
- **Age is computed, not recorded.** Compute it from `birthday` and the date you chose. Some early birthdays are missing: count how many, and think about whether it matters.
- **Join people to places.** The House is matched to congressional districts (state + district number), the Senate to whole states. Build the same key on both sides: the Census uses 2-digit codes like `48` and `07`, the legislator files use `TX` and `7`. The territories' delegates (GU, VI, AS, MP) have no ACS estimates.
- **Know what the Census number is.** The ACS median age is for *everyone* who lives there, children included. Voters are adults, and their median age is higher. `acs2024_age_by_sex.csv` lets you estimate the median age of the adults yourself.

## Example project A: replicate the *Times* analysis — how big is the age gap?
1. **How old is Congress, and how old is the country?** Compute the age of every current member on one date. Compare the median age of the House, of the Senate and of the country. Show the ages of members next to the age distribution of the American population (the age-by-sex table gives you the population). *Skills: tutorials 06, 07, 09.*
2. **How big is the gap, member by member?** For each representative, compute their age minus the median age of their district; for each senator, minus the median age of their state. Which places have the biggest and smallest gaps? Draw a histogram, and a map or a sorted chart of the states. *Skills: tutorials 08, 09.*
3. **Who elects the oldest members?** Is a member's age related to how old their district is? To their party? Use a regression with both, and a bootstrap confidence interval for the party difference in the gap. *Skills: tutorials 12, 14.*
4. **Has it always been like this?** Compute the median age of Congress for every Congress since 1789, and put it on the same plot as the median age of the population (1820–2020). When was the gap smallest, and when largest? Did the gap grow because Congress got older, because the country got younger or older, or both? *Skills: tutorials 08, 10.*

## Example project B: why is Congress getting older? Arriving older, staying longer
5. **Do members arrive older than they used to?** For each person, find the date of their first term and their age on that day. Plot the age at entry by year of entry, separately for the House and the Senate. *Skills: tutorials 08, 09, 10.*
6. **Do members stay longer than they used to?** Compute each person's total years in Congress and plot it by year of entry. Careers that are still going are not finished: how does that bias the recent years, and how can you handle it (for example, by stopping at an earlier cohort, or by looking at the chance of serving at least 10 years)? *Skills: tutorials 08, 10.*
7. **Which matters more?** Split the rise in the median age of Congress since, say, 1981 into a part due to older newcomers and a part due to longer careers. One way is a counterfactual: recompute today's median age as if newcomers still arrived at the age they did in the 1980s, then as if careers were still as long. *Skills: tutorials 09, 11.*
8. **Would term limits make Congress younger?** Simulate a Congress with a 12-year limit: replace every current member who has served more than 12 years with a newcomer whose age is drawn from recent newcomers' ages at entry, plus the years they would have served. Repeat the simulation many times. How much younger is Congress, and how sure are you? Try other limits, and compare with what question 7 found. *Skills: tutorials 11, 12.*

## Going further
- The *Times* story is about elected officials in general. Add the presidents and vice presidents (`executive.json`): how old was each on inauguration day, and how does that compare with Congress in the same years?
- Compare members with their adult constituents instead of everyone: estimate the median age of people aged 18 and over in each district from the age groups in `acs2024_age_by_sex.csv` (find the age group that contains the middle adult, and interpolate inside it).
- The ACS numbers are estimates with margins of error. Do the margins matter for any of your conclusions?
- How has the share of women changed in Congress, and are women members younger or older than men when they arrive?
- After January 3, 2027, download `legislators-current.json` again: did the 2026 election make Congress younger or older?
