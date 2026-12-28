# Time series: background reading

*Reading for Tutorial 10: Time series: dates, times and real data over time. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

Almost every data set in psychology and neuroscience has time in it: the date of each testing session, the time stamp of each answer in a smartphone mood study, the onset of each stimulus in an EEG recording, a participant's age on the day of testing. A **time series** is a set of measurements ordered in time, and working with one starts with something that sounds trivial but is not: writing down *when* something happened in a way a computer can calculate with. This reading explains why dates are tricky, where Python's and pandas' date tools came from, how researchers use time series, and the techniques you will need for the in-class exercise.

## Why dates and times are hard

Numbers are easy for a computer; dates are not. Months have different lengths. Leap years add a day to February in most years divisible by four (the Gregorian calendar, introduced in 1582, skips three of those leap days every 400 years). The same instant has different clock times in different **time zones**, many of which shift by an hour for daylight saving time. Time zones themselves are fairly recent: railways in the United States and Canada adopted standard time zones in 1883, because every town keeping its own local solar time made train timetables chaotic.

People also *write* dates in many ways. `07-11-1985` is read as month-day-year in the United States and as day-month-year in most of Europe, so the same text names two different days. To avoid that confusion the international standard **ISO 8601**, first published in 1988, writes dates from the largest unit to the smallest: `1985-07-11`, and `1985-07-11T14:30:00` for a time. That order also has a handy property: sorting the text alphabetically sorts the dates correctly.

Inside the computer, a moment in time is usually stored as a count of small units (seconds, or nanoseconds) since a fixed starting point. Unix systems count seconds since the start of 1970, in Coordinated Universal Time (UTC). Converting that count to "Tuesday at 2:30 pm in Austin" is exactly the job of date libraries.

## The tools: datetime, NumPy and pandas

**Python's `datetime` module** (part of the standard library since Python 2.3, released in 2003) provides `date` (a calendar day), `time`, `datetime` (a day plus a time) and `timedelta` (a duration). Subtracting two dates gives a `timedelta`. Formatting uses `strftime()` with `%` codes such as `%Y` (year), `%m` (month), `%d` (day) and `%A` (weekday name). Objects can be **naive** (no time zone attached) or **aware** (with a time zone); this course mostly uses naive ones.

**NumPy** added its own types, `datetime64` for a point in time and `timedelta64` for a duration, so that whole arrays of dates can be stored compactly and computed with quickly.

**pandas** builds on both. Wes McKinney started writing pandas in 2008 while working at a quantitative investment firm, because he needed better tools for financial time series (stock prices change every second), and the project was released as open source the following year. That origin is why pandas is so strong with dates: `pd.Timestamp` for a single moment, `pd.to_datetime()` to read dates from text, `pd.date_range()` to make regular sequences of dates, and the **`DatetimeIndex`**, which lets you select rows by date (`data['2019']`), resample to coarser time steps, and group by any part of a date. Tools built for finance turned out to be just as useful for sleep diaries, heart-rate logs and brain recordings.

## Time series in psychology and neuroscience

- **Experience sampling and ecological momentary assessment.** Pioneered by Mihaly Csikszentmihalyi, Reed Larson and colleagues in the 1970s and 1980s with pagers, and now done with smartphones, these studies prompt people several times a day to report their mood or activity. The data are time series per person, full of daily and weekly rhythms.
- **Circadian and sleep research.** Wearables record activity minute by minute for weeks; researchers look for 24-hour rhythms and how they shift on weekends.
- **Physiology and brain signals.** EEG, heart rate, pupil size and fMRI are all time series sampled at fixed rates, from about one sample per second (fMRI) to a thousand or more (EEG).
- **Behavior in the wild.** Counts of app use, public transport rides or, as in the tutorial, bicycles crossing a bridge show how whole populations respond to weather, holidays and world events.

The tutorial's real data come from the **Fremont Bridge** in Seattle, where the city's Department of Transportation installed automatic counters on both sidewalks in October 2012, recording every bicycle hour by hour. The data are public, and the astronomer and data scientist Jake VanderPlas used them as a teaching example in his *Python Data Science Handbook*.

Typical patterns in such data have names. A **trend** is a slow change over months or years. **Seasonality** is a pattern that repeats with a fixed period: daily, weekly or yearly. **Noise** is the remaining irregular variation. Much of time-series analysis is about separating these, and a lot can be done with three pandas operations: **resampling**, **grouping by a part of the date**, and **smoothing**.

## Core pandas operations, on made-up data

The examples below use a synthetic data set: hourly step counts from one fitness tracker over a few months, with a daily rhythm, more walking on weekends and random noise.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
idx = pd.date_range('2030-01-01', '2030-03-31 23:00', freq='h')      # one row per hour
daily = np.clip(np.sin((idx.hour - 7) / 24 * 2 * np.pi), 0, None)     # active during the day
weekend = np.where(idx.dayofweek >= 5, 1.5, 1.0)
steps = pd.Series(rng.poisson(600 * daily * weekend + 20), index=idx, name='steps')

print(steps.head(3))
print("rows:", len(steps), "| first:", steps.index.min(), "| last:", steps.index.max())
print("one day:", steps.loc['2030-02-14'].sum(), "steps")
```

`pd.date_range()` takes a start, an end (or a number of `periods`) and a frequency code. `freq='h'` means hourly, `'D'` daily, `'W'` weekly. Selecting with a partial date such as `steps.loc['2030-02-14']` or `steps.loc['2030-02']` returns every row in that day or month.

**Resampling** changes the time step. `.resample('D').sum()` adds up the hours of each day; `.resample('ME').mean()` averages within each month ("ME" means *month end*: each monthly row is labelled with the last day of the month). Recent versions of pandas use `'ME'` and `'YE'` for month-end and year-end; older code you find online may use `'M'` and `'Y'`, which newer pandas no longer accepts.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
idx = pd.date_range('2030-01-01', '2030-03-31 23:00', freq='h')
steps = pd.Series(rng.poisson(300, len(idx)), index=idx)

per_day = steps.resample('D').sum()
per_week = steps.resample('W').sum()
print(per_day.head(3))
print("days:", len(per_day), "| weeks:", len(per_week))
print(per_day.resample('ME').mean().round(0))     # average daily total in each month
```

**Smoothing** with a rolling window averages each point with its neighbors, which hides short wiggles and reveals the trend: `per_day.rolling(7).mean()` gives a 7-day moving average. **Shifting** moves values forward or backward in time, which lets you compare each day with the day before: `per_day - per_day.shift(1)`. And `.between_time('09:00', '17:00')` keeps only the rows within those clock times on every day.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(5)
days = pd.date_range('2030-01-01', periods=120, freq='D')
mood = pd.Series(5 + np.linspace(0, 1.5, 120) + rng.normal(0, 1, 120), index=days)  # slow upward trend

smooth = mood.rolling(7).mean()          # the first 6 values are NaN: not enough neighbors yet
change = mood - mood.shift(1)            # today minus yesterday
print(smooth.iloc[5:9].round(2))
print("average day-to-day change:", round(change.mean(), 3))

fig, ax = plt.subplots()
ax.plot(mood.index, mood, alpha=0.4, label='daily mood rating')
ax.plot(smooth.index, smooth, label='7-day moving average')
ax.set_xlabel('date')
ax.set_ylabel('mood (1 to 10)')
ax.legend()
fig.autofmt_xdate()                      # tilt the date labels so they do not overlap
```

The daily ratings jump around, but the moving average shows the slow improvement clearly. Notice the missing values (`NaN`) at the start of the rolling average: a 7-day window needs seven days of data before it can produce its first value.

## Getting ready for the in-class exercise

The in-class exercise asks you to compute with dates (ages, weekdays, calendars of class days) and then to summarize the bicycle data by month, by hour of the day and by year. Here are the techniques on different examples.

**Durations from two dates.** Subtracting dates gives a `timedelta`; its `.days` attribute is a whole number, and integer division `//` gives whole weeks. Note the difference between `import datetime` (then you write `datetime.date(...)`) and `from datetime import datetime` (then you write `datetime(...)`). The exercise uses the first style.

```python
import datetime

first_session = datetime.date(2031, 9, 3)
follow_up = datetime.date(2032, 2, 17)
gap = follow_up - first_session
print(type(gap).__name__, gap)
print("days:", gap.days, "| whole weeks:", gap.days // 7, "| remaining days:", gap.days % 7)
```

**The day of the week**, two ways. Both libraries number the days with Monday as 0 and Sunday as 6.

```python
import datetime
import pandas as pd

d = pd.Timestamp('1969-07-20')                 # the first Moon landing
print(d.day_name(), d.dayofweek)
d2 = datetime.date(1969, 7, 20)
print(d2.strftime('%A'), d2.strftime('%a'), d2.weekday())
```

**Calendars with `pd.date_range()`.** Frequencies such as `'W-MON'` or `'W-FRI'` give every Monday or every Friday between two dates. Two date ranges can be combined with `.union()`, which sorts the result, and a Boolean mask (combined with `|` for "or" and `&` for "and", each comparison in parentheses) removes unwanted dates.

```python
import pandas as pd

mondays = pd.date_range('2031-01-06', '2031-02-28', freq='W-MON')
fridays = pd.date_range('2031-01-06', '2031-02-28', freq='W-FRI')
sessions = mondays.union(fridays)

# drop a two-week lab closure
keep = (sessions < '2031-01-20') | (sessions > '2031-02-02')
sessions = sessions[keep]
sessions = sessions.union(pd.DatetimeIndex(['2031-03-03']))   # one extra session
print(len(sessions))
print(sessions.strftime('%a %Y-%m-%d').tolist())
```

Always print the dates and read them: check the first and last, the gap, and that the weekdays alternate the way they should.

**Resample first, then group by a part of the date.** To average over a repeating cycle, first build the totals at the right time step, then group by the part of the date that repeats. A `DatetimeIndex` gives you `.year`, `.month`, `.dayofweek` and `.hour`, and any of them can be passed to `groupby()`. Below, made-up daily visits to a campus counseling center over four years are added up per month, and the monthly totals are then averaged by **quarter of the year** (`.quarter` is 1 for January to March, and so on).

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
idx = pd.date_range('2030-01-01', '2033-12-31', freq='D')
visits = pd.Series(rng.poisson(50 + 20 * np.cos(2 * np.pi * idx.dayofyear / 365)), index=idx)

monthly = visits.resample('ME').sum()
by_quarter = monthly.groupby(monthly.index.quarter).mean()
print(len(monthly), "monthly totals ->", len(by_quarter), "averages, one per quarter of the year")
print(by_quarter.round(0))
print("busiest quarter:", by_quarter.idxmax())
```

**Grouping by two things at once.** Pass a list of keys to `groupby()`, and `.unstack()` turns the second key into columns, giving a neat table to plot. Here, made-up reaction times are averaged by the day of the week (rows) and by whether the test happened before or after 1 pm (columns).

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(2)
times = pd.date_range('2030-05-01 08:00', periods=400, freq='37min')
rts = pd.DataFrame({'rt': rng.normal(500, 40, 400)}, index=times)

table = rts.groupby([rts.index.dayofweek, rts.index.hour >= 13])['rt'].mean().unstack()
table.columns = ['before lunch', 'after lunch']
print(table.round(1))
```

You can rename the columns afterwards, as here, so the legend of a plot reads clearly. `table.plot()` then draws one line per column.

**Selecting complete periods.** Partial periods at the start or end of a data set make totals look misleadingly small. Select only complete ones with a date range in `.loc`, for example `data.loc['2031':'2033']` keeps every row from the start of 2031 to the end of 2033.

**Common mistakes to avoid.** Swapping month and day when typing a date; forgetting that weekdays are numbered from Monday = 0; averaging hourly counts when the question asks for monthly totals (resample with `.sum()` first, then average); including partial years or months in a comparison; and plots without axis labels or a legend, which make a time series impossible to read.

## Key ideas

- Dates are hard because of calendars, time zones and writing conventions; ISO 8601 (`YYYY-MM-DD`) avoids ambiguity.
- Python's `datetime`, NumPy's `datetime64` and pandas' `Timestamp` and `DatetimeIndex` represent moments and durations; subtracting dates gives a duration.
- pandas grew out of financial time-series work by Wes McKinney (from 2008), which is why its date tools are so rich.
- `.resample()` changes the time step; `groupby()` on `.month`, `.dayofweek` or `.hour` averages over repeating cycles; `.rolling()` smooths.
- Time series reveal trends, seasonal rhythms and responses to events in behavior and physiology.

## Further reading

- pandas user guide, time series and date functionality: <https://pandas.pydata.org/docs/user_guide/timeseries.html>
- Python `datetime` module: <https://docs.python.org/3/library/datetime.html>
- NumPy datetimes and timedeltas: <https://numpy.org/doc/stable/reference/arrays.datetime.html>
- ISO 8601 (Wikipedia): <https://en.wikipedia.org/wiki/ISO_8601>
- Experience sampling method (Wikipedia): <https://en.wikipedia.org/wiki/Experience_sampling_method>
