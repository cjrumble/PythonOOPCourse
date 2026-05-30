"""Extension 3 demo -- run with:  python demo_kitchen.py"""

from sushi.menu import Nigiri, Roll, Dessert
from sushi.kitchen import Kitchen


def main():
    order = [
        Nigiri("Salmon"),            # 40s
        Roll("Dragon Roll", pieces=8),  # 30 + 5*8 = 70s
        Dessert("Mochi"),            # 15s
        Nigiri("Toro"),              # 40s
    ]
    print("Order:", [f"{i.name} ({i.prep_seconds()}s)" for i in order], "\n")

    print("=== One station (serial) ================================")
    solo = Kitchen(stations=1)
    for task in solo.schedule(order):
        print("  ", task)
    print("  makespan:", solo.makespan(order), "s  (= sum of all prep times)")

    print("\n=== Two stations (parallel) =============================")
    pair = Kitchen(stations=2)
    for task in pair.schedule(order):
        print("  ", task)
    print("  makespan:", pair.makespan(order), "s  (finishes sooner)")

    print("\n=== Ordering: shortest-job-first cuts average wait ======")
    def avg_completion(items):
        # average second at which a dish becomes ready (one station)
        tasks = solo.schedule(items)
        return sum(t.end for t in tasks) / len(tasks)
    sjf = sorted(order, key=lambda i: i.prep_seconds())
    print("  FIFO order:", [i.name for i in order])
    print("    avg ready time:", avg_completion(order), "s")
    print("  SJF  order:", [i.name for i in sjf])
    print("    avg ready time:", avg_completion(sjf), "s  (same makespan, dishes ready sooner on average)")


if __name__ == "__main__":
    main()
