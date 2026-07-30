from collections import defaultdict


def has_lunch_break(schedule):
    days_slots = defaultdict(list)

    for group in schedule.groups:
        for slot in group.slots:
            days_slots[slot.day].append((slot.start_time, slot.end_time))

    # verificar cada dia
    for _, intervals in days_slots.items():
        occupied = set()
        for start, end in intervals:
            for hour in range(start, end):
                occupied.add(hour)

        # buscar al menos 1 hora libre entre 11-14
        has_free_hour = any(hour not in occupied for hour in [11, 12, 13])

        if not has_free_hour:
            return False

    return True
