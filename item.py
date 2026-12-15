#!/bin/python3

class Item:

	def __init__(self, name, price):
		self.name = name
		self.price = float(price)

	def budget_check(self, budget):
		if not isinstance(budget, (int,float)):
			print("Invalid caracter, insert a number.")
			exit()
	
	def change(self, budget):
		return (budget - self.price)

	def buy(self, budget):
	
		self.budget_check(budget)
		
		if budget > self.price:
			print(f"You can buy the {self.name} item and have {self.change(budget)} $.")
			exit("Thank you for using our buying item program !")
		elif budget == self.price:
			print(f"You can get the {self.name} item")
			exit("Thank you for using our buying item program !")
		else:
			print(f"You can't afford the {self.name} item")
		
