"""The kitchen -- schedules cooking using each dish's own prep time.

Extension 3 · Single Responsibility + polymorphism + a real scheduler.

The Kitchen does ONE thing: turn a list of dishes into a timeline of who cooks
what, when. It doesn't price, seat, or bill -- that's other classes' jobs. It
leans on each MenuItem's prep_seconds() (polymorphism: it never asks "what kind
of dish is this?"), and assigns dishes across one or more parallel stations with
greedy list scheduling -- each dish goes to the station that frees up earliest.
"""

from dataclasses import dataclass


@dataclass
class CookTask:
    """One scheduled dish: which station, and its start/end second."""
    item: object        # any MenuItem (duck-typed: must have .name & prep_seconds())
    station: int
    start: int
    end: int

    def __str__(self):
        return f"station {self.station}: {self.item.name} [{self.start}s → {self.end}s]"


class Kitchen:
    def __init__(self, stations=1):
        if stations < 1:
            raise ValueError("A kitchen needs at least one station")
        self.stations = stations

    def schedule(self, items):
        """Greedy list scheduling across `stations` parallel cooks.

        Returns a list of CookTask in the order dishes were submitted.
        """
        free_at = [0] * self.stations          # when each station next frees up
        tasks = []
        for item in items:
            station = min(range(self.stations), key=lambda s: free_at[s])
            start = free_at[station]
            end = start + item.prep_seconds()   # polymorphic: each dish answers
            free_at[station] = end
            tasks.append(CookTask(item, station, start, end))
        return tasks

    def makespan(self, items):
        """Total wall-clock seconds until the LAST dish is ready."""
        tasks = self.schedule(items)
        return max((t.end for t in tasks), default=0)
