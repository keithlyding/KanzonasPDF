"""When a Kanzonas app checks for updates by itself (the shared rule; see updates/SPEC.md).

The owner's rule (10 Dec 2026): a Kanzonas app asks GitHub for updates only
  - the first time it is opened each day (the computer's own calendar day), and
  - at 8 AM, the computer's own time, if it is open then.
Never at any other time, and never again to retry: a check that can't reach GitHub tells the
user (the app shows that; see SPEC.md) and Help > Check for updates tries again.

Copied unchanged into each app (the record of the copy is in the app; see updates/README.md).
Standard library only, no Qt and no app's name, so every app can use it and it can be tested
without a window. It only decides when; asking GitHub, the update box and Update now stay in
each app's own updates.py.

How an app uses it:
  - at start-up: if start_check_due(now, saved_day) is True, check (a few seconds after the
    window is up); either way, save today_key(now) as the day it was last opened;
  - target = next_eight(now); start a single-shot timer for wait_ms(now, target);
  - when the timer fires: if eight_due(now, target) is True, check; then
    target = next_eight(now) and start the timer again for wait_ms(now, target).
The timer is only a look at the computer's clock: nothing goes over the network unless one of
the two rules says so.
"""

from datetime import datetime, timedelta
import time

SCHEDULE_VERSION = "2.0"

CHECK_HOUR = 8                   # 8 AM, the computer's own time
MAX_WAIT_MS = 3600 * 1000        # the timer looks at the clock at least this often (see below)

# Why the timer is capped at an hour, not set once for 8:00: on some computers a timer doesn't
# count time asleep, and a change of time zone or daylight saving moves 8:00. Looking at the
# clock at least once an hour (no network) keeps the 8 AM check on time after either.


def today_key(now=None, tz=None):
    """The computer's calendar day at now, as text ("2026-12-10"), to save at start-up."""
    if now is None:
        now = time.time()
    return datetime.fromtimestamp(now, tz).strftime("%Y-%m-%d")


def start_check_due(now=None, saved_day=None, tz=None):
    """At start-up: True when this is the first time the app is opened today.

    saved_day is what the app saved at its last start (today_key), or None/"" when it has none.
    A saved day that isn't today (an earlier day, a later one after the clock was set back, or
    something unreadable) means this is the first start today.
    """
    return str(saved_day or "") != today_key(now, tz)


def next_eight(now=None, tz=None):
    """The next CHECK_HOUR:00 after now, in seconds since the epoch.

    Worked out on the wall clock, so on a day with a daylight saving change it is still 8:00
    local time. tz (a tzinfo, for example zoneinfo.ZoneInfo) is for tests; without it, the
    computer's own time zone is used.
    """
    if now is None:
        now = time.time()
    local = datetime.fromtimestamp(now, tz)
    eight = local.replace(hour=CHECK_HOUR, minute=0, second=0, microsecond=0)
    if eight <= local:
        eight += timedelta(days=1)
    return eight.timestamp()


def eight_due(now, target):
    """When the timer fires: True when the 8 AM the timer was aimed at has come.

    Also True when the computer was asleep at 8:00 and the timer fires later that day: that is
    the 8 AM check, late. False when the timer fired early (it was capped, or the clock moved);
    the app then aims again with next_eight.
    """
    return target is not None and now >= target


def wait_ms(now, target):
    """How long the single-shot timer waits: until target, at most MAX_WAIT_MS, at least 1 s."""
    ms = int((target - now) * 1000)
    return max(1000, min(ms, MAX_WAIT_MS))
