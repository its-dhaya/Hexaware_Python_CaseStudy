from customerrors.employeenotfound import EmployeeNotFoundException
from entities.developer import Developer
from entities.manager import Manager
from entities.tester import Tester
from services.companyserviceprovider import CompanyServiceProvider


class CompanyServiceProvider(CompanyServiceProvider):

    def __init__(self,companyobj):
        self.__companyobj = companyobj

    def AddEmployee(self, name, salary, desigination, **kwargs):
        emp = None

        if desigination.lower() == 'developer':
            emp = Developer(
                name=name,
                salary=salary,
                OTAllowance=kwargs.get('OTAllowance', 0),
                NightShiftAllowance=kwargs.get('NightShiftAllowance', 0),
                allotted=kwargs.get('allotted', False)
            )

        elif desigination.lower() == 'tester':
            emp = Tester(
                name=name,
                salary=salary,
                selenium=kwargs.get('selenium', False),
                uft=kwargs.get('uft', False),
                manual=kwargs.get('manual', False),
                bugAllowance=kwargs.get('bugAllowance', 0)
            )

        elif desigination.lower() == 'manager':
            emp = Manager(
                name=name,
                salary=salary,
                allowance=kwargs.get('allowance', 0),
                no_of_projects=kwargs.get('no_of_projects', 0)
            )

        else:
            print("Invalid Designation! Please enter either 'Developer', 'Tester', or 'Manager'.")
            return None

        emp_list = self.__companyobj.__getattribute__("_Company__employee_list")
        emp_list.append(emp)
        self.__companyobj.__setattr__("_Company__employee_list", emp_list)
        print(f"Employee {emp._Employee__name} ({desigination}) Added Successfully...!")
        return emp

    def returnSortedList(self):
        emp_list = self.__companyobj.__getattribute__("_Company__employee_list")
        sorted_list = sorted(emp_list, key = lambda s : s._Employee__salary ,reverse = True)
        print("Sorted List Through Salary")
        return sorted_list


    def searchEmployee(self, empid: int)->object:
        req_emp = None
        for emp_list in self.__companyobj.__getattribute__("_Company__employee_list"):
            if empid == emp_list._Employee__emp_id:
                req_emp = emp_list
                break
        if req_emp is None:
            raise EmployeeNotFoundException(f"Employee with ID {empid} not found")
        return req_emp

    def returnSeleniumTesters(self):
        selenium_tester = []

        for emp in self.__companyobj.__getattribute__("_Company__employee_list"):
            if isinstance(emp, Tester) and emp._Tester__skilledInSelenium:
                selenium_tester.append(emp)

        if selenium_tester is None:
            print("Selenium Tester Not Found")
        return selenium_tester

    def returnUFTTesters(self):
        uft_Tester = []

        for emp in self.__companyobj.__getattribute__("_Company__employee_list"):
            if isinstance(emp, Tester) and emp._Tester__skilledInUFT:
                uft_Tester.append(emp)

        if uft_Tester is None:
            print("Selenium Tester Not Found")
        return uft_Tester

    def returnMangersWithHighAllowance(self):
        req_mangers = []
        for emp in self.__companyobj.__getattribute__("_Company__employee_list"):
            if isinstance(emp,Manager) and emp._Manager__projectAllowance > 50000:
                req_mangers.append(emp)
        if req_mangers is None:
            print("Manger Not Found")
        return req_mangers

    def returnUnAllocatedDevelopers(self):
        unallocated_dev = []
        for emp in self.__companyobj.__getattribute__("_Company__employee_list"):
            if isinstance(emp,Developer) and not emp._Developer__allotted:
                unallocated_dev.append(emp)
        if unallocated_dev is None:
            print("Unallocated Developers Not Found")
        return unallocated_dev


    def managerWithMaxProjects(self)-> object:
        manager = []
        for emp in self.__companyobj.__getattribute__("_Company__employee_list"):
            if isinstance(emp, Manager):
                manager.append(emp)

        if manager:
            return max(manager,key = lambda m : m.__getattribute__("_Manager__numberOfProjects"))

        else:
            print("Manager Not Found with Max Projects")
            return None



    def retrunHighlypaidEmplloyees(self):
        emp_list = self.__companyobj.__getattribute__("_Company__employee_list")
        total_payments = []

        for emp in emp_list:
            total_payment = emp._Employee__salary

            # Check for Developer and add allowances
            if isinstance(emp, Developer):
                total_payment += emp._Developer__OTAllowance + emp._Developer__NightShiftAllowance

            # Check for Manager and add project allowance
            elif isinstance(emp, Manager):
                total_payment += emp._Manager__projectAllowance

            # Check for Tester and add skill allowance if applicable
            elif isinstance(emp, Tester):
                total_payment += emp._Tester__testAllowance

            total_payments.append((emp, total_payment))

        # Sort employees by total payment in descending order
        sorted_employees = sorted(total_payments, key=lambda x: x[1], reverse=True)

        # Get top 5 employees
        top_5_employees = [emp[0] for emp in sorted_employees[:5]]

        print("Top 5 Highly Paid Employees:")

        return top_5_employees





