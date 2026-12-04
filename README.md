# US Colleges and Universities: IPEDS Directory 2026 Edition

6,072 US colleges, universities, community colleges and career schools from the federal IPEDS directory file HD2024 of the National Center for Education Statistics, the newest directory NCES publishes (collection year 2024 to 25). 5,924 institutions were active in that year; the other 148 rows are closed or merged institutions and system offices, kept with their status so the file joins to older data. 5,905 active institutions list a website and 5,203 an admissions page. Every row links to the institution's College Navigator record.

EdTech, enrollment marketing, student lending and campus services teams use it to build their full market list by state, sector and size, and to join their CRM to the federal UNITID, EIN and OPE ID.

## Quick start

Python 3.9 or newer, standard library only:

```bash
git clone https://github.com/specstream/us-colleges-universities-dataset-python
cd us-colleges-universities-dataset-python
python3 college_lookup.py --unitid 100654
python3 college_lookup.py --sector "Public, 2 year" --state CA --format csv > ca_community_colleges.csv
python3 college_lookup.py --hbcu --count-by state
python3 college_lookup.py --name "state university" --state OH
python3 college_lookup.py --degree Doctor --size "20,000" --format json
```

Filters: `--unitid`, `--name`, `--state`, `--city`, `--sector`, `--control`, `--size`, `--degree`, `--hbcu`, `--tribal`, `--medical`, `--hospital`, `--with-website`, `--all` (adds institutions not active in 2024). Output: `--format table|csv|json`, or `--count-by state|sector|control|size|highest_degree|locale`.

In your own code:

```python
from college_lookup import load

rows = [r for r in load() if r["state"] == "TX" and r["control"] == "Public"]
print(len(rows), rows[0]["institution_name"], rows[0]["website"])
```

## Files

| File | Rows | Format |
|:---|:---|:---|
| `data/us_colleges_universities_ipeds_2026.csv` | 6,072 | UTF 8 CSV with a header row |

## Columns

| Column | What it holds |
|:---|:---|
| `unitid` | IPEDS unit ID, the federal key of the institution |
| `institution_name` | Institution name as reported to IPEDS |
| `alias` | Other names the institution reports |
| `city`, `state`, `zip` | Institution city, state code and 5 digit ZIP |
| `county` | County name |
| `website` | The institution's own website |
| `admissions_url` | Its admissions page |
| `sector` | IPEDS sector, for example Public, 4 year or above |
| `level` | 4 year or above, 2 year, or less than 2 years |
| `control` | Public, Private nonprofit or Private for profit |
| `highest_degree` | Highest award offered |
| `size` | Enrollment band, from under 1,000 to 20,000 students or more |
| `locale` | City, suburb, town or rural, with its size |
| `hbcu`, `tribal`, `hospital`, `medical` | Yes or No: historically Black college, tribal college, has a hospital, grants a medical degree |
| `ein` | Employer Identification Number of the institution |
| `opeid` | Office of Postsecondary Education ID (federal student aid) |
| `latitude`, `longitude` | Location of the institution |
| `status` | Active, or not active in 2024 |
| `source_url` | The institution's record on College Navigator |

## Active institutions by sector

| Sector | Institutions |
|:---|:---|
| Private nonprofit, 4 year or above | 1,601 |
| Private for profit, less than 2 year | 1,390 |
| Public, 4 year or above | 848 |
| Public, 2 year | 835 |
| Private for profit, 2 year | 505 |
| Private for profit, 4 year or above | 326 |
| Public, less than 2 year | 229 |
| Private nonprofit, 2 year | 134 |
| Private nonprofit, less than 2 year | 56 |

## States with the most active institutions

| State | Institutions |
|:---|:---|
| California | 636 |
| New York | 403 |
| Texas | 395 |
| Florida | 326 |
| Pennsylvania | 306 |
| Ohio | 270 |
| Illinois | 226 |
| Michigan | 160 |
| North Carolina | 160 |
| New Jersey | 148 |

## Special missions

| Group | Institutions |
|:---|:---|
| Historically Black colleges and universities | 102 |
| Tribal colleges and universities | 35 |
| Grant a medical degree | 210 |
| Award doctoral degrees | 1,255 |
| 20,000 students or more | 213 |

## How it was built

The rows come from the IPEDS Institutional Characteristics directory file HD2024, published by NCES at nces.ed.gov/ipeds. Only institution level fields were kept. The file names each institution's chief administrator and lists a general phone number; neither is in this dataset, and an alias that repeats the chief administrator's own name is removed. The file holds no email address and no phone number. Names and cities keep their words, with a space where IPEDS writes a dash. Codes are written out in words from the IPEDS data dictionary.

## The full data on SpecStream

* [US colleges and universities](https://specstream.ai/data/us-colleges-and-universities): every active institution by state, sector and mission, each list ready to download
* [Community colleges](https://specstream.ai/data/us-colleges-and-universities/community-colleges), [HBCUs](https://specstream.ai/data/us-colleges-and-universities/hbcu) and [doctoral universities](https://specstream.ai/data/us-colleges-and-universities/doctoral-universities)
* [US credit unions](https://specstream.ai/data/us-credit-unions): every credit union in the NCUA Call Report with assets, members and website

## Licence and source

The code is under the MIT licence. The data file is published under CC BY 4.0 by SpecStream. Source: Integrated Postsecondary Education Data System (IPEDS), National Center for Education Statistics, US Department of Education. NCES does not endorse this file. Cite it as: SpecStream (2026), US Colleges and Universities: IPEDS Directory 2026 Edition.
