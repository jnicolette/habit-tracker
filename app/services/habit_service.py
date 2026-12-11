from datetime import date


class Habit:
    """A single habit. `frequency` is how many times per day it should be done."""

    def __init__(self, name, frequency):
        self.name = name
        self.frequency = int(frequency)
        self.start_date = date.today()
        # {"YYYY-MM-DD": times completed that day}
        self.completed = {}

    def mark_complete(self, count=1, on_date=None):
        """Mark `count` completions on a date (default: today).

        Never goes past the daily frequency. Returns how many were
        actually added, which may be 0 if the daily goal is already met.
        """
        target = self._to_key(on_date)
        done = self.completed.get(target, 0)
        remaining = self.frequency - done

        if remaining <= 0 or count <= 0:
            return 0

        added = min(count, remaining)
        self.completed[target] = done + added
        return added

    def completed_on(self, on_date=None):
        """How many times the habit was completed on a date (default: today)."""
        return self.completed.get(self._to_key(on_date), 0)

    def change_frequency(self, frequency):
        frequency = int(frequency)
        if frequency < 1:
            raise ValueError("frequency must be at least 1")
        self.frequency = frequency

    @staticmethod
    def _to_key(on_date):
        """Accepts a date object, a 'YYYY-MM-DD' string, or None (today)."""
        if on_date is None:
            on_date = date.today()
        if isinstance(on_date, date):
            return on_date.isoformat()
        return date.fromisoformat(on_date).isoformat()  # validates the string

    def __str__(self):
        today = self.completed_on()
        return f"{self.name} ({today}/{self.frequency} today)"


class HabitTracker:
    """Stores and manages Habit objects."""

    def __init__(self):
        self._habits = []

    def add_habit(self, habit):
        self._habits.append(habit)
        print(f"Saved: '{habit.name}' to your tracker.")

    def remove_habit(self, habit):
        self._habits.remove(habit)

    def get_habits(self):
        return list(self._habits)

    def show_all_habits(self):
        print("\n--- Your Habits ---")
        if not self._habits:
            print("(none yet)")
        for habit in self._habits:
            print(habit)


def read_positive_int(prompt):
    """Keep asking until the user types a whole number >= 1."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
            if value >= 1:
                return value
        except ValueError:
            pass
        print("Please enter a whole number of 1 or more.")


def main():
    tracker = HabitTracker()

    while True:
        habit_name = input("\nEnter a habit (or type 'done' to finish): ").strip()
        if habit_name.lower() == "done":
            break
        if not habit_name:
            continue

        habit_freq = read_positive_int("How many times per day? ")
        tracker.add_habit(Habit(habit_name, habit_freq))

    tracker.show_all_habits()


if __name__ == "__main__":
    main()