# Логические операторы
# and(И)
# or(Или)
#  not(Не)
# print(not True)
# print(not False)
# print(True and True)
# print(True and False)
# print(True or True)
# print(True or False)
# print(5!=4 and 6>5 )
# print(5>4 and not 6<5)
# print(5>4 or 6<5)
# print(not 5==4 or 6==5)
# Операторы пренадлежности
# print("е" in "привет")
# print("м" in "пока")
# print("Олимпиада для 6-9 классов")
# name=input("Введите ваше имя ")
# surname=input("Введите вашу фамилию ")
# clas=int(input("Введите ваш класс без буквы "))
# print(name, surname, "проверьте, можете ли вы участвовать в олимпиаде")
# if clas<=6 and clas>=9:
#     print("Вы можете участвовать")
# else:
#     print("Вам нельзя участвовать")
AB=int(input("Введите первую сторону треугольника "))
BC=int(input("Введите вторую сторону треугольника "))
AC=int(input("Введите третью сторону треугольника "))
if AB+BC>AC and AB+AC>BC and AC+BC>AB:
    print("Такой треугольник существует ")
    if AB==BC==AC:
        print("Это равносторонний треугольник")
    elif AB==AC or AB==BC:
        print("Этот треугольник равнобедренный")
    elif AB!=AC and AB!=BC and AC!=BC:
        print("Этот треугольник разносторонний ")
else:
    print("Такого треугольника не существует ")