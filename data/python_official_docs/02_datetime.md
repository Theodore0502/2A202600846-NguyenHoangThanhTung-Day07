Title: Live Content

Description: Fetched live

Source: https://docs.python.org/3/library/datetime.html

---
datetime — Basic date and time types — Python 3.14.5 documentation



### Navigation

* [index](../genindex.html "General Index")
* [modules](../py-modindex.html "Python Module Index") |
* [next](zoneinfo.html "zoneinfo — IANA time zone support") |
* [previous](datatypes.html "Data Types") |
* ![Python logo](../_static/py.svg)
* [Python](https://www.python.org/) »

* [3.14.5 Documentation](../index.html) »
* [The Python Standard Library](index.html) »
* [Data Types](datatypes.html) »
* `datetime` — Basic date and time types
* |
* Theme
  Auto
  Light
  Dark
   |

# `datetime` — Basic date and time types[¶](#module-datetime "Link to this heading")

**Source code:** [Lib/datetime.py](https://github.com/python/cpython/tree/3.14/Lib/datetime.py)

---

The `datetime` module supplies classes for manipulating dates and times.

While date and time arithmetic is supported, the focus of the implementation is
on efficient attribute extraction for output formatting and manipulation.

Tip

Skip to [the format codes](#format-codes).

See also

Module [`calendar`](calendar.html#module-calendar "calendar: Functions for working with calendars, including some emulation of the Unix cal program.")
:   General calendar related functions.

Module [`time`](time.html#module-time "time: Time access and conversions.")
:   Time access and conversions.

Module [`zoneinfo`](zoneinfo.html#module-zoneinfo "zoneinfo: IANA time zone support")
:   Concrete time zones representing the IANA time zone database.

Package [dateutil](https://dateutil.readthedocs.io/en/stable/)
:   Third-party library with expanded time zone and parsing support.

Package [DateType](https://pypi.org/project/DateType/)
:   Third-party library that introduces distinct static types to for example,
    allow [static type checkers](../glossary.html#term-static-type-checker)
    to differentiate between naive and aware datetimes.

## Aware and naive objects[¶](#aware-and-naive-objects "Link to this heading")

Date and time objects may be categorized as “aware” or “naive” depending on
whether or not they include time zone information.

With sufficient knowledge of applicable algorithmic and political time
adjustments, such as time zone and daylight saving time information,
an **aware** object can locate itself relative to other aware objects.
An aware object represents a specific moment in time that is not open to
interpretation. [[1]](#id4)

A **naive** object does not contain enough information to unambiguously locate
itself relative to other date/time objects. Whether a naive object represents
Coordinated Universal Time (UTC), local time, or time in some other time zone is
purely up to the program, just like it is up to the program whether a
particular number represents metres, miles, or mass. Naive objects are easy to
understand and to work with, at the cost of ignoring some aspects of reality.

For applications requiring aware objects, [`datetime`](#datetime.datetime "datetime.datetime") and [`time`](#datetime.time "datetime.time")
objects have an optional time zone information attribute, `tzinfo`, that
can be set to an instance of a subclass of the abstract `tzinfo` class.
These [`tzinfo`](#datetime.tzinfo "datetime.tzinfo") objects capture information about the offset from UTC
time, the time zone name, and whether daylight saving time is in effect.

Only one concrete [`tzinfo`](#datetime.tzinfo "datetime.tzinfo") class, the [`timezone`](#datetime.timezone "datetime.timezone") class, is
supplied by the `datetime` module. The `timezone` class can
represent simple time zones with fixed offsets from UTC, such as UTC itself or
North American EST and EDT time zones. Supporting time zones at deeper levels of
detail is up to the application. The rules for time adjustment across the
world are more political than rational, change frequently, and there is no
standard suitable for every application aside from UTC.

## Constants[¶](#constants "Link to this heading")

The `datetime` module exports the following constants:

datetime.MINYEAR[¶](#datetime.MINYEAR "Link to this definition")
:   The smallest year number allowed in a [`date`](#datetime.date "datetime.date") or [`datetime`](#datetime.datetime "datetime.datetime") object.
    [`MINYEAR`](#datetime.MINYEAR "datetime.MINYEAR") is 1.

datetime.MAXYEAR[¶](#datetime.MAXYEAR "Link to this definition")
:   The largest year number allowed in a [`date`](#datetime.date "datetime.date") or [`datetime`](#datetime.datetime "datetime.datetime") object.
    [`MAXYEAR`](#datetime.MAXYEAR "datetime.MAXYEAR") is 9999.

datetime.UTC[¶](#datetime.UTC "Link to this definition")
:   Alias for the UTC time zone singleton [`datetime.timezone.utc`](#datetime.timezone.utc "datetime.timezone.utc").

    Added in version 3.11.

## Available types[¶](#available-types "Link to this heading")

*class* datetime.date
:   An idealized naive date, assuming the current Gregorian calendar always was, and
    always will be, in effect. Attributes: [`year`](#datetime.date.year "datetime.date.year"), [`month`](#datetime.date.month "datetime.date.month"), and
    [`day`](#datetime.date.day "datetime.date.day").

*class* datetime.time
:   An idealized time, independent of any particular day, assuming that every day
    has exactly 24\*60\*60 seconds. (There is no notion of “leap seconds” here.)
    Attributes: [`hour`](#datetime.time.hour "datetime.time.hour"), [`minute`](#datetime.time.minute "datetime.time.minute"), [`second`](#datetime.time.second "datetime.time.second"), [`microsecond`](#datetime.time.microsecond "datetime.time.microsecond"),
    and [`tzinfo`](#datetime.time.tzinfo "datetime.time.tzinfo").

*class* datetime.datetime
:   A combination of a date and a time. Attributes: [`year`](#datetime.datetime.year "datetime.datetime.year"), [`month`](#datetime.datetime.month "datetime.datetime.month"),
    [`day`](#datetime.datetime.day "datetime.datetime.day"), [`hour`](#datetime.datetime.hour "datetime.datetime.hour"), [`minute`](#datetime.datetime.minute "datetime.datetime.minute"), [`second`](#datetime.datetime.second "datetime.datetime.second"), [`microsecond`](#datetime.datetime.microsecond "datetime.datetime.microsecond"),
    and [`tzinfo`](#datetime.datetime.tzinfo "datetime.datetime.tzinfo").

*class* datetime.timedelta
:   A duration expressing the difference between two [`datetime`](#datetime.datetime "datetime.datetime")
    or [`date`](#datetime.date "datetime.date") instances to microsecond resolution.

*class* datetime.tzinfo
:   An abstract base class for time zone information objects. These are used by the
    [`datetime`](#datetime.datetime "datetime.datetime") and [`time`](#datetime.time "datetime.time") classes to provide a customizable notion of
    time adjustment (for example, to account for time zone and/or daylight saving
    time).

*class* datetime.timezone
:   A class that implements the [`tzinfo`](#datetime.tzinfo "datetime.tzinfo") abstract base class as a
    fixed offset from the UTC.

    Added in version 3.2.

Objects of these types are immutable.

Subclass relationships:

![timedelta, tzinfo, time, and date inherit from object; timezone inherits from tzinfo; and datetime inherits from date.](../_images/datetime-inheritance.svg)

### Common properties[¶](#common-properties "Link to this heading")

The [`date`](#datetime.date "datetime.date"), [`datetime`](#datetime.datetime "datetime.datetime"), [`time`](#datetime.time "datetime.time"), and [`timezone`](#datetime.timezone "datetime.timezone") types
share these common features:

* Objects of these types are immutable.
* Objects of these types are [hashable](../glossary.html#term-hashable), meaning that they can be used as
  dictionary keys.
* Objects of these types support efficient pickling via the [`pickle`](pickle.html#module-pickle "pickle: Convert Python objects to streams of bytes and back.") module.

### Determining if an object is aware or naive[¶](#determining-if-an-object-is-aware-or-naive "Link to this heading")

Objects of the [`date`](#datetime.date "datetime.date") type are always naive.

An object of type [`time`](#datetime.time "datetime.time") or [`datetime`](#datetime.datetime "datetime.datetime") may be aware or naive.

A [`datetime`](#datetime.datetime "datetime.datetime") object `d` is aware if both of the following hold:

1. `d.tzinfo` is not `None`
2. `d.tzinfo.utcoffset(d)` does not return `None`

Otherwise, `d` is naive.

A [`time`](#datetime.time "datetime.time") object `t` is aware if both of the following hold:

1. `t.tzinfo` is not `None`
2. `t.tzinfo.utcoffset(None)` does not return `None`.

Otherwise, `t` is naive.

The distinction between aware and naive doesn’t apply to [`timedelta`](#datetime.timedelta "datetime.timedelta")
objects.

## `timedelta` objects[¶](#timedelta-objects "Link to this heading")

A [`timedelta`](#datetime.timedelta "datetime.timedelta") object represents a duration, the difference between two
[`datetime`](#datetime.datetime "datetime.datetime") or [`date`](#datetime.date "datetime.date") instances.

*class* datetime.timedelta(*days=0*, *seconds=0*, *microseconds=0*, *milliseconds=0*, *minutes=0*, *hours=0*, *weeks=0*)[¶](#datetime.timedelta "Link to this definition")
:   All arguments are optional and default to 0. Arguments may be integers
    or floats, and may be positive or negative.

    Only *days*, *seconds* and *microseconds* are stored internally.
    Arguments are converted to those units:

    * A millisecond is converted to 1000 microseconds.
    * A minute is converted to 60 seconds.
    * An hour is converted to 3600 seconds.
    * A week is converted to 7 days.

    and days, seconds and microseconds are then normalized so that the
    representation is unique, with

    * `0 <= microseconds < 1000000`
    * `0 <= seconds < 3600*24` (the number of seconds in one day)
    * `-999999999 <= days <= 999999999`

    The following example illustrates how any arguments besides
    *days*, *seconds* and *microseconds* are “merged” and normalized into those
    three resulting attributes:

    ```
    >>> import datetime as dt
    >>> delta = dt.timedelta(
    ...     days=50,
    ...     seconds=27,
    ...     microseconds=10,
    ...     milliseconds=29000,
    ...     minutes=5,
    ...     hours=8,
    ...     weeks=2
    ... )
    >>> # Only days, seconds, and microseconds remain
    >>> delta
    datetime.timedelta(days=64, seconds=29156, microseconds=10)
    ```

    Tip

    `import datetime as dt` instead of `import datetime` or
    `from datetime import datetime` to avoid confusion between the module
    and the class. See [How I Import Python’s datetime Module](https://adamj.eu/tech/2019/09/12/how-i-import-pythons-datetime-module/).

    If any argument is a float and there are fractional microseconds,
    the fractional microseconds left over from all arguments are
    combined and their sum is rounded to the nearest microsecond using
    round-half-to-even tiebreaker. If no argument is a float, the
    conversion and normalization processes are exact (no information is
    lost).

    If the normalized value of days lies outside the indicated range,
    [`OverflowError`](exceptions.html#OverflowError "OverflowError") is raised.

    Note that normalization of negative values may be surprising at first. For
    example:

    ```
    >>> import datetime as dt
    >>> d = dt.timedelta(microseconds=-1)
    >>> (d.days, d.seconds, d.microseconds)
    (-1, 86399, 999999)
    ```

    Since the string representation of `timedelta` objects can be confusing,
    use the following recipe to produce a more readable format:

    ```
    >>> def pretty_timedelta(td):
    ...     if td.days >= 0:
    ...         return str(td)
    ...     return f'-({-td!s})'
    ...
    >>> d = timedelta(hours=-1)
    >>> str(d)  # not human-friendly
    '-1 day, 23:00:00'
    >>> pretty_timedelta(d)
    '-(1:00:00)'
    ```

Class attributes:

timedelta.min[¶](#datetime.timedelta.min "Link to this definition")
:   The most negative [`timedelta`](#datetime.timedelta "datetime.timedelta") object, `timedelta(-999999999)`.

timedelta.max[¶](#datetime.timedelta.max "Link to this definition")
:   The most positive [`timedelta`](#datetime.timedelta "datetime.timedelta") object, `timedelta(days=999999999,
    hours=23, minutes=59, seconds=59, microseconds=999999)`.

timedelta.resolution[¶](#datetime.timedelta.resolution "Link to this definition")
:   The smallest possible difference between non-equal [`timedelta`](#datetime.timedelta "datetime.timedelta") objects,
    `timedelta(microseconds=1)`.

Note that, because of normalization, `timedelta.max` is greater than `-timedelta.min`.
`-timedelta.max` is not representable as a [`timedelta`](#datetime.timedelta "datetime.timedelta") object.

Instance attributes (read-only):

timedelta.days[¶](#datetime.timedelta.days "Link to this definition")
:   Between -999,999,999 and 999,999,999 inclusive.

timedelta.seconds[¶](#datetime.timedelta.seconds "Link to this definition")
:   Between 0 and 86,399 inclusive.

    Caution

    It is a somewhat common bug for code to unintentionally use this attribute
    when it is actually intended to get a [`total_seconds()`](#datetime.timedelta.total_seconds "datetime.timedelta.total_seconds")
    value instead:

    ```
    >>> import datetime as dt
    >>> duration = dt.timedelta(seconds=11235813)
    >>> duration.days, duration.seconds
    (130, 3813)
    >>> duration.total_seconds()
    11235813.0
    ```

timedelta.microseconds[¶](#datetime.timedelta.microseconds "Link to this definition")
:   Between 0 and 999,999 inclusive.

Supported operations:

| Operation | Result |
| --- | --- |
| `t1 = t2 + t3` | Sum of `t2` and `t3`. Afterwards `t1 - <span cla` |