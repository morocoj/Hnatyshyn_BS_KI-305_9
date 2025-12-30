# Файл: Computer.py

class Computer:

    # Базовий клас, що описує звичайний комп'ютер.
    def __init__(self, cpu_freq, ram_size, hdd_size):
        """
        Конструктор класу Computer.
        :param cpu_freq: Частота процесора (ГГц)
        :param ram_size: Обсяг оперативної пам'яті (ГБ)
        :param hdd_size: Обсяг жорсткого диска (ГБ)
        """
        self._cpu_freq = cpu_freq      # Захищений атрибут
        self._ram_size = ram_size
        self._hdd_size = hdd_size
        self._is_on = False            # Стан живлення

    def turn_on(self):
        """Вмикає комп'ютер."""
        if not self._is_on:
            self._is_on = True
            print("Комп'ютер увімкнено. Завантаження ОС...")
        else:
            print("Комп'ютер вже працює.")

    def turn_off(self):
        """Вимикає комп'ютер."""
        if self._is_on:
            self._is_on = False
            print("Комп'ютер вимкнено.")
        else:
            print("Комп'ютер і так вимкнений.")

    def get_specs(self):
        """Повертає рядок з характеристиками."""
        return f"CPU: {self._cpu_freq}GHz, RAM: {self._ram_size}GB, HDD: {self._hdd_size}GB"