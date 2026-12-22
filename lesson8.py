# a=0         #!!! счётчик
# while a<5:
#     print(a)
#     a+=1            #!!! увеличение счётчика
# a=0
# b=int(input("На какое число вы хотите таблицу умножения "))
# while a<11:
#     print(a, "*", b, "=", a*b)
#     a+=1
# prise=float(input("Сколько стоит одна ручка "))
# x=0
# while x<11:
#     print("Кол-во ручек:", x, "Стоимость:", prise*x )
#     x+=1
# target=input("На что вы хотите накопить ")
# target_price=float(input("Сколько стоит ваша цель "))
# progress=0
# while progress<target_price:
#     saved=float(input("Сколько вы положили в копилку"))
#     progress+=saved
#     print("В копилке", progress, "рублей")
#     if progress<target_price:
#         print("Осталось накопить", target_price-progress)
# print("Поздравляем, вы накопили на", target)
# if progress>target_price:
#     print("Вы перекопили на", progress-target_price, "рублей")
# a=0
# while a<11:
#     a+=1
#     if a == 3:
#         continue
#     print(a)
# mark_lst=[]
# while len(mark_lst)<5:
#     mark=int(input("Введите вашу оценку "))
#     if mark<0 or mark>10:
#         continue
#     mark_lst.append(mark)
#     print(mark_lst)
# print("Итоговый список", mark_lst)
# names=input("Введите имена через пробел ").split()
# name=input("Введите имя человека, индекс которого хотите найти ")
# count=0
# while count<len(names):
#     if name==names[count].lower():
#         print(f"имя: {names[count] }"
#           f" индекс: {count}")
#         break
#     count+=1
# a=0
# for a in range (5):
#     print(a)
# r1=range(0, 21, 2)
# print(list(r1))
# names=["Саша", "Лёша", "Маша"]
# for i in names:
#     print(i)
# for i in range(3):
#     print(names[i])
# num=int(input("Введите число "))
# s=0
# for i in range(1, num+1):
#     print(i)
#     s+=i
# print(s)
# num=int(input("Введите число до ста "))
# for i in range(1,num+1):
#     if num%i==0:
#         print(i)