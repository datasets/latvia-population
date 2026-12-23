Latvia had 1.85 million people at the start of 2026, almost a third fewer than the 2.67 million of 1990. That is about as many as it had a century ago. This dataset gives Latvia's population each year since 1920, with births, deaths, marriages, divorces and net migration.

Updated annually, in June (see Upkeep). The newest year is 2025 for births, deaths and migration, and 2026 for population.

## What stands out

- **The population has fallen every year but one since 1990.** The exception is 2022, the year of Russia's full-scale invasion of Ukraine, when 22,000 more people moved to Latvia than left.
- **Migration took more people than deaths outnumbering births did.** Since 1990 about 460,000 more people have left than arrived, and there have been 380,000 more deaths than births.
- **It used to be the other way round.** Between 1946 and 1988, under Soviet rule, about 760,000 more people moved in than left. About 302,000 of that was in 1946 and 1947 alone.
- **2025 had the fewest births on record.** There were 11,900, down from a peak of 42,000 in 1987. There were 26,000 deaths, more than two for every birth.
- **Far fewer babies die.** In 1920, 128 of every 1,000 babies died before their first birthday. In 2025 it was 3.
- **There are fewer than half as many weddings as in 1990.** Couples married 10,500 times in 2025, against 23,600 in 1990. Allowing for the smaller population, that is 5.6 per 1,000 people, down from 8.9. Divorces fell from 10,800 to 5,100, or from 4.0 to 2.8 per 1,000.

## Data

- `data/latvia-population.csv`: one row per year, with numbers and rates per 1,000 people. `population_date` says which day the population was counted, and `note` marks breaks.

Before 1946 the population is known only for the four census years: 1920, 1925, 1930 and 1935. Migration figures start in 1946. Missing values are blank.

## Caveats

- **The war years have gaps, and the deaths are too low.** There is nothing for 1944, and no deaths for 1945. For 1941–1943 the table shows about 30,000 deaths a year, not much above peacetime. That clearly leaves out most of the people killed. In 1935 [94,000 Jews lived in Latvia](https://encyclopedia.ushmm.org/content/en/article/latvia), and most were murdered under German occupation.
- **Borders changed.** In 1944 the Soviet Union moved [part of the Abrene district](https://en.wikipedia.org/wiki/Abrene_District) from Latvia to Russia. The 1935 population is for today's territory. The source doesn't say which borders the earlier counts use, but its birth rates suggest the slightly larger country of the time. So the population probably grew more between 1930 and 1935 than the figures show.
- **The way people are counted changed in 2023.** The statistical office revised 2023 onwards with a new method and now counts foreign students. So the population rises by 19,500 between the start of 2022 and 2023, but the bureau counts only 7,300 of that as growth. The rest comes from the new method. Earlier figures were also corrected after the 2000 and 2011 censuses.
- **Net migration is an estimate.** Many people leave without telling the authorities, so the office works out who still lives in Latvia from official registers.

## Source and licence

Source: Central Statistical Bureau of Latvia. IRS010. [Population at the beginning of year, population change and key vital statistics](https://data.stat.gov.lv/pxweb/en/OSP_PUB/START__POP__IR__IRS/IRS010/). Official Statistics Portal. Accessed 23 December 2026. The table as downloaded is in [`archive/`](https://github.com/datasets/latvia-population/tree/main/archive).

Licence: CC BY 4.0. The portal's [licence and copyright notice](https://stat.gov.lv/en/about-osp) says its statistics "can be used for non-commercial and commercial purposes, provided that the data source (responsible authority) and the official statistics portal are referenced", and that its conditions "correspond to the Creative Commons Attribution (CC BY 4.0) licence". DataHub reshaped the table and added the dates and notes; the bureau has not approved this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/latvia-population/blob/main/.github/workflows/update.yml) checks the table in June, July and October. The bureau adds a year around the start of June, last on 2 June 2026. The build stops if labels or census dates change, a year is missing, or the figures stop adding up. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
