import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.pricing import HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing
from sushi.restaurant import Restaurant, Diner
from sushi import persistence

belt = Belt([Plate(Nigiri("Salmon"), "red"), Plate(Roll("Tuna Roll", pieces=6), "blue"),
             Plate(Dessert("Mochi"), "green"), Plate(Nigiri("Toro"), "gold")])
r = Restaurant("Belt & Road Sushi", belt=belt,
               pricing=LoyaltyPricing("gold", base=HappyHourPricing(HappyHour(16, 0.20))))
a = r.seat(Diner("Aiko")); b = r.seat(Diner("Ben"))
a.take(belt[0], r.charge(belt[0], 17)); a.tray[0].add_extra("wasabi")
b.take(belt[3], r.charge(belt[3], 17)); b.take(belt[1], r.charge(belt[1], 17))
persistence.save(r, str(pathlib.Path(__file__).resolve().parent / "service.json"))
print("wrote data/service.json | takings", Plate.format_money(r.takings()))
