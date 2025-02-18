from entities.employee import Employee


class Tester(Employee):
    def __init__(self,name,salary,skilledInSelenium:bool , skilledInUFT:bool , skilledInJemeter:bool,testAllowance:float):
        super().__init__(name, salary, "Tester")
        self.__skilledInSelenium = skilledInSelenium
        self.__skilledInUFT = skilledInUFT
        self.__skilledInJemeter = skilledInJemeter
        self.__testAllowance = testAllowance

    def __getattribute__(self, __name):
        return super().__getattribute__(__name)

    def __setattr__(self, __name, __value):
        super().__setattr__(__name, __value)

    def __str__(self):
        return super().__str__() +f" SkilledInSelenium {self.__skilledInSelenium} SkilledInUFT: {self.__skilledInUFT} SkilledInJemeter: {self.__skilledInJemeter} TestAllowance: {self.__testAllowance}"

