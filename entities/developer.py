from entities.employee import Employee


class Developer(Employee):
    def __init__(self,name,salary,OTAllowance: float ,NightShiftAllowance:bool,allotted):
        super().__init__(name,salary,"Developer")
        self.__OTAllowance = OTAllowance
        self.__NightShiftAllowance = NightShiftAllowance
        self.__allotted = allotted

    def __getattribute__(self, __name):
        return super().__getattribute__(__name)

    def __str__(self):
        return super().__str__() +f" OverTimeAllowance: {self.__OTAllowance} NightShiftAllowance: {self.__NightShiftAllowance} Allotted: {self.__allotted}"