from entities.employee import Employee


class Manager(Employee):

    def __init__(self,name,salary,projectAllowance : float, numberOfProjects : int):
        super().__init__( name, salary, "Manager")
        self.__projectAllowance = projectAllowance
        self.__numberOfProjects = numberOfProjects

    def __getattribute__(self, __name):
        return super().__getattribute__(__name)

    def __setattr__(self, __name, __value):
        super().__setattr__(__name, __value)

    def __str__(self):
        return super().__str__()+ f"Project Allowance: {self.__projectAllowance}, Number of Projects: {self.__numberOfProjects}"