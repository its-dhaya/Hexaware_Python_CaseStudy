class Employee:
    emp_id = 100
    def __init__(self,name,salary,designation):
        Employee.emp_id += 1
        self.__emp_id = Employee.emp_id
        self.__name=name
        self.__salary=salary
        self.__designation=designation


    def __setattr__(self, __name, __value):
        super().__setattr__(__name, __value)


    def __getattribute__(self, __name):
        return super().__getattribute__(__name)

    def __str__(self):
        return f"Employee id: {self.__emp_id} Employee name: {self.__name} Employee salary: {self.__salary} Employee Designation: {self.__designation}"
    def __repr__(self):
        return f"Employee id: {self.__emp_id} Employee name: {self.__name} Employee salary: {self.__salary} Employee Designation: {self.__designation}"
