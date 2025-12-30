# Файл: Laptop.py
from Computer import Computer

class Laptop(Computer):
    
    # Похідний клас, що описує ноутбук. Спадкується від Computer.
    
    def __init__(self, cpu_freq, ram_size, hdd_size, battery_life, weight):
        # Конструктор класу Laptop
        # Викликає конструктор базового класу через super().

        # Виклик конструктора батьківського класу
        super().__init__(cpu_freq, ram_size, hdd_size)
        
        # Унікальні поля для ноутбука
        self._battery_life = battery_life  # Час роботи від батареї
        self._weight = weight              # Вага
        self._is_lid_open = False          # Стан кришки

    def open_lid(self):
        #Відкриває кришку ноутбука
        self._is_lid_open = True
        print("Кришку ноутбука відкрито.")

    def close_lid(self):
        """Закриває кришку ноутбука і переводить у сплячий режим."""
        self._is_lid_open = False
        print("Кришку ноутбука закрито. Перехід у режим очікування.")

    def get_info(self):
        """Виводить повну інформацію про ноутбук, використовуючи метод батька."""
        # Отримуємо базові характеристики через метод базового класу
        base_specs = self.get_specs()
        print(f"Ноутбук характеристики:\n"
              f"  - {base_specs}\n"
              f"  - Батарея: {self._battery_life} год\n"
              f"  - Вага: {self._weight} кг")