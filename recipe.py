def read_recipe(recipe_file):
    cook_book = {}
    with open(recipe_file, 'r') as f:
        while True:
            dish_name = f.readline().strip()
            if not dish_name:
                break
            ingredient_count = int(f.readline().strip())
            ingredients = []
            for i in range(ingredient_count):
                ingredient_line = f.readline().strip()
                ingredients_list = []
                for j in ingredient_line.split('|'):
                    ingredients_list.append(j.strip())
                name, quantity, measure = ingredients_list[0], ingredients_list[1], ingredients_list[2]
                ingredients.append({
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': measure
                })
            cook_book[dish_name] = ingredients
            f.readline()
    return cook_book


print(read_recipe("recipes.txt"))