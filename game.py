import random

def first_step(doblest):
    sancho = random.randint(1,3)
    if sancho == 1:
        doblest = doblest + 1
        print("Санчо Панс присоединяется к Дон Кихоту")
        print(f"Доблесть равна {doblest}")
        return doblest
    elif sancho == 2:
        print("Ничья")
        print(f"Доблесть равна {doblest}")
        return first_step(doblest)
    elif sancho == 3:
        doblest = doblest - 1
        print("Дон Кихот проиграл")
        print(f"Доблесть равна {doblest}")
        if doblest == 0:
            print("Дон Кихот потерял всю свою доблесть")
            return doblest
        return doblest
doblest = first_step(1)
if doblest == 0:
    print("Дон Кихот стал крестьянином и потерял рыцарский статус")

def second_step(doblest):
    name = input("Введите имя вашей возлюбленной: ")
    print(f"За {name}!")
    sheep = random.randint(1,2)
    if sheep == 1:
        doblest = doblest + 1
        print(f"Доблесть равна {doblest}")
        print(f"Дон Кихот победил, теперь {name} - его возлюбленная")
    else:
        doblest = max(0, doblest - random.randint(1, 2))
        print(f"Доблесть равна {doblest}")
        print(f"Стадо овец сильнее Дон Кихота, {name} считает его посмешищем")
        if doblest == 0:
            print("Дон Кихот потерял всю свою доблесть")
    return doblest, name
if doblest>0:
    doblest, name = second_step(doblest)

if doblest == 0:
    print("Дон Кихот стал крестьянином и потерял рыцарский статус")

def third_step(doblest, name):
    meln = random.randint(1,2)
    if meln == 1:
        doblest = doblest + 1
        print(f"Доблесть равна {doblest}")
        print(f"Дон Кихот победил мельницу")
    else:
        doblest = max(0, doblest - 1)
        print(f"Доблесть равна {doblest}")
        print(f"Дон Кихот проиграл мельнице")
    if doblest>=3:
        print(f"Дон Кихот стал доблестным рыцарем, избранница - {name}")
    elif doblest > 0:
        print(f"Дон Кихот остался рыцарем без избраницы")
    else:
        print(f"Дон Кихот проиграл всё мельнице и стал крестьянином")
if doblest > 0:
    third_step(doblest, name)