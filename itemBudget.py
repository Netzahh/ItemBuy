#!/bin/python3

from item import Item

object1 = Item("x", 10)
object2 = Item("y", 50)
object3 = Item("z", 80)

try:

	item_budget = float(input("Insert your budget: "))

except ValueError:
	exit("Enter a number please.")

for item in [object3, object2, object1]:
	item.buy(item_budget)
