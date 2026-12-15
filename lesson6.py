# Списки и методы списков
# names="Саша, Артём, Глеб, Милана, Ева"
# names1="Саша", "Артём", "Глеб", "Милана", "Ева"
# names2=["Саша", "Артём", "Глеб", "Милана", "Ева"]
# print(names)
# print(type(names))
# print(names1)
# print(type(names1))
# print(names2)
# print(type(names2))
# tuple = картеж - неизменяемый список
# list = список
# user_info=['Саша', 45, 5775, True]
# print(type(user_info))
# s="hello"
# print(list(s))
# Индексы, срезы, шаги
# print(names2[0])         # Превое имя
# print(names2[-1])            # Последнее имя
# print(names2[0:3])          # Срез
# print(names2[::2])          # Шаг
# Методы списков
# Список создаётся из строки, разделителем служит знак пробела
# products="хлеб, молоко, яйца, шоколадка, чай, чипсы"
# print(products)
# print(products.split())
# print(products.split(" , "))
# print(products)
# products=products.split(", ")
# info=input("Введите имя, фамилию, год рождения и номер телефона ").split(" ")
# name=info[0]
# surname=info[1]
# year_of_burth=info[2]
# phone_number=info[3]
# print(name, surname, year_of_burth, phone_number)
# student_info=input("Введите имя, кол-во баллов и предмет ").split()
# name, points, subject=student_info[0], student_info[1], student_info[2]
# print("Имя:",name, "\nБаллы:", points, "\nПредмет:", subject)
# a, b=1,  2            # Множественное присваивание
# print(a, b)
marks=[8, 8, 8, 7, 6]
# print(marks)
# marks.append(2)         # Добавляет элемент в конец списка
# print(marks)
# marks.remove('6')         # Удаляет элемент по значению
# print(marks)
# names=input("Введите имена учеников через запятую ").split(", ")
# names.append(input("Имя нового ученика "))
# print(names)
# names.remove(input("Имя ученика, которого вы хотите удалить "))
# print(names)
# names=input("Введите имена 5-и футболистов ").split(", ")
# names.remove(input("Введите имя того, кого хотите заменить "))
# print(names)
# names.append(input("Введите имя того, кого хотите поставить на замену"))
# print(names)
# print(marks.pop(0))         # Удаляет из списка и сохраняет в переменную
# a=[1, 2, 3, 4, 5]
# a.insert(4,2)           # Добавляет значения по индексу
# print(a)
# print(marks.index(8))
# print(marks.index(8, 2))
# marks.clear()           # Удаляет ысе элементы списка
# print(marks)
# grades=marks.copy()
# marks.clear()
# print(marks)
# print(grades)
products=input("Введите список продуктов через пробел ").split()
print(products)
print(products[0])
print(products[-1])
print(products[0:len(products)//2])
print(products[::3])
print(products[::-1])
forgot_product=input("Введите продукт который забыли ввести ")
products.append(forgot_product)
print(products)
bought_product=input("Введите продукт который вы уже купили ").lower()
products.remove(bought_product.lower())
print(products)
missing_product=products.pop(3)
print(missing_product)
print(products)
forgot_product1=input("Введите ещё один продукт который забыли ").capitalize()
products.insert(0,forgot_product1)
print(products)
neednt_product=input("Введите продукт, который перестал быть нужен ")
index=products.index(neednt_product)
print(index)
products.pop(index)
print(products)
new_products_lst=products.copy()
products.clear()
print(products)
print(new_products_lst)