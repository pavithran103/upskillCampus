try:
    from tabulate import tabulate
except ImportError:
    tabulate = None
    print("Warning: 'tabulate' module not found. Table will be printed in plain format.")

import random

def get_user_input():
    print("===== College Timetable Generator =====")

    while True:
        try:
            num_days = int(input("Enter number of working days in a week (e.g., 5): "))
            if num_days <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid positive integer.")

    days = []
    for i in range(num_days):
        day = input(f"Enter name of day {i+1} (e.g., Monday): ").strip().capitalize()
        days.append(day if day else f"Day{i+1}")

    while True:
        try:
            num_slots = int(input("Enter number of lecture slots per day (e.g., 5): "))
            if num_slots <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid positive integer.")

    time_slots = []
    for i in range(num_slots):
        slot = input(f"Enter time slot {i+1} (e.g., 9:00-10:00): ").strip()
        time_slots.append(slot if slot else f"Slot{i+1}")

    while True:
        try:
            num_subjects = int(input("Enter number of subjects: "))
            if num_subjects <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid positive integer.")

    subjects = []
    for i in range(num_subjects):
        subject = input(f"Enter subject {i+1} name: ").strip().capitalize()
        subjects.append(subject if subject else f"Subject{i+1}")

    return days, time_slots, subjects

def generate_timetable(days, time_slots, subjects):
    timetable = {}

    for day in days:
        used_subjects = set()
        slots_for_day = []

        for _ in time_slots:
            available_subjects = list(set(subjects) - used_subjects)

            if not available_subjects:
                used_subjects = set()
                available_subjects = subjects[:]

            subject = random.choice(available_subjects)
            used_subjects.add(subject)
            slots_for_day.append(subject)

        timetable[day] = slots_for_day

    return timetable

def display_timetable(timetable, time_slots):
    headers = ["Day"] + time_slots
    rows = [[day] + timetable[day] for day in timetable]

    print("\n===== Generated Timetable =====\n")
    if tabulate:
        print(tabulate(rows, headers=headers, tablefmt="grid"))
    else:
        print(" | ".join(headers))
        print("-" * 80)
        for row in rows:
            print(" | ".join(row))

def main():
    days, time_slots, subjects = get_user_input()
    timetable = generate_timetable(days, time_slots, subjects)
    display_timetable(timetable, time_slots)

if __name__ == "__main__":
    main()
