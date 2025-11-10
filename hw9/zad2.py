class Recipe:
    def __init__(self, name, ingredients, time):
        self.name = name
        self.ingredients = ingredients
        self.time = time

    def needed_ingredients(self):
        return f"Ingredients: {self.ingredients}"
    
    def dish_name(self):
        return f"\nDish name: {self.name}\nCooking time: {self.time} min"
    
    def show(self):
        return f"\nName: {self.name}, Ingredients: {self.ingredients}, Time: {self.time} min"
    

dish1 = Recipe("Spaghetti", ["spaghetti", "tomato sauce", "meatballs"], 30)

print(dish1.needed_ingredients())
print(dish1.dish_name())
print(dish1.show())