class Car:
    """
    Базовый класс автомобиля.

    Представляет обобщённый автомобиль независимо от его назначения.
    """

    def __init__(self, brand: str, max_speed: int, fuel_consumption: float) -> None:
        """
        Инициализация автомобиля.

        Args:
            brand (str): Марка автомобиля.
            max_speed (int): Максимальная скорость (км/ч).
            fuel_consumption (float): Расход топлива (л/100 км).
        """
        self._brand = brand          # защищённый атрибут, не должен изменяться напрямую
        self._max_speed = max_speed
        self._fuel_consumption = fuel_consumption

    def drive(self, distance: float) -> None:
        """
        Совершить поездку на заданное расстояние.

        Args:
            distance (float): Расстояние в километрах.

        Returns:
            None
        """
        ...

    def calculate_fuel(self, distance: float) -> float:
        """
        Рассчитать расход топлива на заданное расстояние.

        Args:
            distance (float): Расстояние в километрах.

        Returns:
            float: Количество израсходованного топлива.
        """
        ...

    def __str__(self) -> str:
        """Человекочитаемое представление автомобиля."""
        return f"Автомобиль {self._brand}, максимальная скорость {self._max_speed} км/ч"

    def __repr__(self) -> str:
        """Техническое представление объекта."""
        return (
            f"{self.__class__.__name__}"
            f"(brand={self._brand!r}, max_speed={self._max_speed}, "
            f"fuel_consumption={self._fuel_consumption})"
        )


class PassengerCar(Car):
    """
    Легковой автомобиль.

    Отличается от базового автомобиля количеством пассажиров
    и особенностями расчёта расхода топлива.
    """

    def __init__(
        self,
        brand: str,
        max_speed: int,
        fuel_consumption: float,
        passengers: int
    ) -> None:
        """
        Инициализация легкового автомобиля.

        Расширяет конструктор базового класса, добавляя
        количество пассажиров.

        Args:
            brand (str): Марка автомобиля.
            max_speed (int): Максимальная скорость (км/ч).
            fuel_consumption (float): Расход топлива (л/100 км).
            passengers (int): Количество пассажиров.
        """
        super().__init__(brand, max_speed, fuel_consumption)
        self.passengers = passengers

    def calculate_fuel(self, distance: float) -> float:
        """
        Рассчитать расход топлива с учётом пассажиров.

        Переопределение метода базового класса, так как
        легковой автомобиль потребляет больше топлива
        при увеличении числа пассажиров.

        Args:
            distance (float): Расстояние в километрах.

        Returns:
            float: Количество израсходованного топлива.
        """
        ...

    def open_trunk(self) -> None:
        """
        Открыть багажник легкового автомобиля.

        Returns:
            None
        """
        ...

    def __str__(self) -> str:
        """
        Переопределённый __str__, так как для легкового автомобиля
        важно отображать количество пассажиров.
        """
        return (
            f"Легковой автомобиль {self._brand}, "
            f"пассажиров: {self.passengers}"
        )


if __name__ == "__main__":
    # пример использования
    car = PassengerCar(
        brand="Toyota",
        max_speed=180,
        fuel_consumption=7.5,
        passengers=4
    )

    print(car)
    print(repr(car))
