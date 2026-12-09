class WeekDayError(Exception):
    pass


_WEEKDAYS = ["Pzt", "Sal", "Çrş", "Prş", "Cum", "Cts", "Paz"]


class Weeker:
    def __init__(self, day):
        if day not in _WEEKDAYS:
            raise WeekDayError()

        self.__day = day

    def __str__(self):
        return self.__day

    def add_days(self, n):
        current_index = _WEEKDAYS.index(self.__day)
        self.__day = _WEEKDAYS[(current_index + n) % 7]

    def subtract_days(self, n):
        current_index = _WEEKDAYS.index(self.__day)
        self.__day = _WEEKDAYS[(current_index - n) % 7]


try:
    weekday = Weeker("Pzt")
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker("Pazartesi")
except WeekDayError:
    print("Üzgünüm sana bu şekilde hizmet edemem.")
