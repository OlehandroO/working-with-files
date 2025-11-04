import pprint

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

def get_shop_list_by_dishes(dishes, person):
    shop_dict = {}
    for dish in dishes:

        if dish not in cook_book:
            print(f"Блюдо '{dish}' нет в списке рецептов")


        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person
            measure = ingredient['measure']

            if name in shop_dict:
                shop_dict[name]['quantity'] += quantity
            else:
                shop_dict[name] = {'quantity': quantity, 'measure': measure}

    return shop_dict





recipe_file = 'recipes.txt'
cook_book = read_recipe(recipe_file)

pprint.pprint(cook_book)

print(get_shop_list_by_dishes(["Фахитос", "Омлет"], 2))