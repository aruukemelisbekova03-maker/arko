all_cars = {}
from random import randint
import random
from datetime import datetime
rnd = random.randint(100000, 999999)
while True:
    try:
        print("1. Выдача талона")
        print("2. Сдача талона")
        print("3. Выход")
        num = int(input("Введите ваш вибор: "))
        if num == 1:
            now_1 = datetime.now()
            car_num = input("Введите номер машины: ")
            if len(car_num) == 6:
                all_cars[car_num] = rnd
            else:
                print("Введите правильный номер машины!")
                another_car_num = input("Введите номер машины: ")
            print("Талон выдан")
            print(f"Номер талона: {rnd}")
            print(f"Номер машины: {another_car_num}")
            all_cars[car_num] = rnd
            print(all_cars)
            print(f"Время выдачи: {now_1.strftime('%Y, %M:%S')}")
        elif num == 2:
            now_2 = datetime.now()
            old_talon = input("Введите номер талона: ")
            print(f"Номер талона: {rnd}")
            print(f"Номер машины: {car_num}")
            print(f"Время выдачи: {now_2.strftime('%Y, %M:%S')}")
            rge = (now_2 - now_1)
            print(f"Продолжительность парковки: {rge}")
            first_hour = 100
            next_hour = 50
            hours = int(rge.total_seconds() % 3600 > 0)
            if rge.total_seconds() % 3600 > 0:
                hours += 1
            if hours <= 1:
                price = first_hour
            else:
                price = first_hour + (hours - 1) * next_hour
                print(f" Сумма к оплате {price} сом")
            if old_talon in all_cars:
                del all_cars[car_num]
                print(all_cars)
        elif num == 3:
            break
    finally:
        print("Все успешно сохранено!")

