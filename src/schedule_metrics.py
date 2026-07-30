from collections import defaultdict


def count_days(schedule):
    days = set()
    for group in schedule.groups:
        for slot in group.slots:
            days.add(slot.day)
    return len(days)


def count_gaps(schedule):
    days_slots = defaultdict(list)

    # group slots by day
    for group in schedule.groups:
        for slot in group.slots:
            days_slots[slot.day].append((slot.start_time, slot.end_time))

    total_gaps = 0
    for _, intervals in days_slots.items():
        intervals.sort()

        # count gaps between consecutive classes
        for i in range(len(intervals) - 1):
            prev_end = intervals[i][1]
            next_start = intervals[i + 1][0]
            if next_start > prev_end:
                total_gaps += 1

    return total_gaps


def average_start_time(schedule):
    start_times = []
    for day_schedule in schedule.get_day_schedule_map().values():
        start_times.append(
            sorted(day_schedule)[0][0]
        )  # start time of the first slot of the day

    if not start_times:
        return 12.0

    return sum(start_times) / len(start_times)
