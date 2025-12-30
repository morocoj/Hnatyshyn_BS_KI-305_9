# Файл: Main.py
from Laptop import Laptop

if __name__ == "__main__":
    print("--- Лабораторна робота №9. Варіант 7 ---")
    
    # 1. Створення об'єкту класу Laptop
    # Параметри: CPU, RAM, HDD, Battery, Weight
    my_laptop = Laptop(3.2, 16, 512, 8, 1.5)

    #  Використання методів базового класу Computer
    print("\n--- Перевірка базового функціоналу ---")
    my_laptop.turn_on()
    
    #  Використання методів похідного класу Laptop
    print("\n--- Перевірка специфічного функціоналу ---")
    my_laptop.get_info()
    my_laptop.open_lid()
    my_laptop.close_lid()
    
    # 4. Завершення роботи
    print("\n--- Завершення ---")
    my_laptop.turn_off()