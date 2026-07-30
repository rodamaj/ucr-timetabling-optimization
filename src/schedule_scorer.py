import schedule_validator as validator
import schedule_metrics as metrics

# scoring weights in order of importance (lower score = better schedule)
W_LUNCH_BREAK = 20.0
W_TIME_PREFERENCE = 15.0
W_GAPS = 10.0
W_DAYS = 5.0

# targets for time preferences
AM_TARGET = 9.0  # for people who prefer mornings
PM_TARGET = 14.0  # for people who prefer afternoons


class ScoringPreferences:
    def __init__(self):
        self.enable_lunch_break = True
        self.time_preference = "am"
        self.enable_gaps = True
        self.enable_days = True


def calculate_preference_penalty(schedule, time_preference):
    if time_preference is None:
        return 0.0

    avg_start = metrics.average_start_time(schedule)
    target = AM_TARGET if time_preference == "am" else PM_TARGET

    return abs(avg_start - target)


def score_schedule(schedule, prefs=None):
    if prefs is None:
        prefs = ScoringPreferences()

    score = 0.0

    if prefs.enable_lunch_break:
        lunch_penalty = 0.0 if validator.has_lunch_break(schedule) else 1.0
        score += W_LUNCH_BREAK * lunch_penalty

    if prefs.time_preference is not None:
        pref_penalty = calculate_preference_penalty(schedule, prefs.time_preference)
        score += W_TIME_PREFERENCE * pref_penalty

    if prefs.enable_gaps:
        gaps = metrics.count_gaps(schedule)
        score += W_GAPS * gaps

    if prefs.enable_days:
        days = metrics.count_days(schedule)
        score += W_DAYS * days

    return score
