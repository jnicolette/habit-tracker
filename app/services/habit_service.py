from datetime import date

#user-passed attributes: name, frequency
#computer-gen attributes: id, start_date
class Habit:
    """A single habit. `frequency` is how many times per day it should be done."""

    def __init__(self, name, frequency):
        self.id = None #set by HabitService when the habit is created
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


class HabitService:
    """Stores and manages Habit objects."""

    def __init__(self):
        self._habits = {}
        self._next_id = 1

    def create_habit(self, name: str, frequency: int) -> Habit | None:
        """Creates habit objects."""
        if any(h.name.lower() == name.lower() for h in self._habits.values()):
            return None
        #HabitService creates the Habit object dynamically here
        habit = Habit(name=name, frequency=frequency)
        habit.id = self._next_id
        self._habits[habit.id] = habit
        self._next_id += 1
        return habit

    def remove_habit(self, habit_id):
        return self._habits.pop(habit_id, None) is not None

    def get_habit(self, habit_id):
        return self._habits.get(habit_id)

    def get_habits(self):
        return list(self._habits.values())

    def complete_habit(self, habit_id, count=1):
        """returns how many were added, or None if the habit doesn't exist."""
        habit = self._habits.get(habit_id)
        if habit is None:
            return None
        return habit.mark_complete(count)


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


def manual_test():
    svc = HabitService()
    reading = svc.add_habit(Habit("Reading", 2))
    print(svc.add_habit(Habit("reading", 1)))   # None
    print(svc.complete_habit(reading.id, 5))    # 2
    print(svc.complete_habit(99))               # None
    print(svc.remove_habit(reading.id))         # True
    print(svc.remove_habit(reading.id))         # False


if __name__ == "__main__":
    manual_test()    # swap to main() when you want the input loop