from pulp import LpMaximize, LpProblem, LpVariable, value

model = LpProblem("Drink_Production", LpMaximize)

lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

model += lemonade + juice

model += 2 * lemonade + 1 * juice <= 100
model += 1 * lemonade <= 50
model += 1 * lemonade <= 30
model += 2 * juice <= 40

model.solve()

print("Lemonade:", value(lemonade))
print("Fruit Juice:", value(juice))
print("Total products:", value(model.objective))
