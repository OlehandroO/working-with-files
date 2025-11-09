Задача №1</br>
Должен получится следующий словарь

cook_book = {</br>
  'Омлет': [</br>
    {'ingredient_name': 'Яйцо', 'quantity': 2, 'measure': 'шт.'},</br>
    {'ingredient_name': 'Молоко', 'quantity': 100, 'measure': 'мл'},</br>
    {'ingredient_name': 'Помидор', 'quantity': 2, 'measure': 'шт'}</br>
    ],</br>
  'Утка по-пекински': [</br>
    {'ingredient_name': 'Утка', 'quantity': 1, 'measure': 'шт'},</br>
    {'ingredient_name': 'Вода', 'quantity': 2, 'measure': 'л'},</br>
    {'ingredient_name': 'Мед', 'quantity': 3, 'measure': 'ст.л'},</br>
    {'ingredient_name': 'Соевый соус', 'quantity': 60, 'measure': 'мл'}</br>
    ],</br>
  'Запеченный картофель': [</br>
    {'ingredient_name': 'Картофель', 'quantity': 1, 'measure': 'кг'},</br>
    {'ingredient_name': 'Чеснок', 'quantity': 3, 'measure': 'зубч'},</br>
    {'ingredient_name': 'Сыр гауда', 'quantity': 100, 'measure': 'г'},</br>
    ]</br>
  }</br>
  
Задача №2</br>
Нужно написать функцию, которая на вход принимает список блюд из cook_book и количество персон для кого мы будем готовить

get_shop_list_by_dishes(dishes, person_count)</br>
На выходе мы должны получить словарь с названием ингредиентов и его количества для блюда. Например, для такого вызова

get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)</br>
Должен быть следующий результат:

{</br>
  'Картофель': {'measure': 'кг', 'quantity': 2},</br>
  'Молоко': {'measure': 'мл', 'quantity': 200},</br>
  'Помидор': {'measure': 'шт', 'quantity': 4},</br>
  'Сыр гауда': {'measure': 'г', 'quantity': 200},</br>
  'Яйцо': {'measure': 'шт', 'quantity': 4},</br>
  'Чеснок': {'measure': 'зубч', 'quantity': 6}</br>
}</br>
Обратите внимание, что ингредиенты могут повторяться
