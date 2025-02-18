from entities.company import Company
from entities.developer import Developer
from entities.manager import Manager
from entities.tester import Tester
from services.companyserviceproviderimpl import CompanyServiceProvider
from customerrors.employeenotfound import EmployeeNotFoundException

# Employee Data
dev1 = Developer("Albert", 50000, 1000, 5000, True)
dev2 = Developer("Kumar", 50000, 1000, 5000, False)

tester1 = Tester("Dinesh", 60000, True, False, True, 5000)
tester2 = Tester("Kishore", 62000, False, True, False, 5500)
tester3 = Tester("Mathew", 62000, True, True, True, 5500)

manager1 = Manager("Allen", 100000, 60000, 5)
manager2 = Manager("Raj", 110000, 55000, 7)

employee_list = [dev1, dev2, tester1, tester2, tester3, manager1, manager2]

companyobj = Company("Hexaware", "Chennai", employee_list)

# Service Object
serviceobj = CompanyServiceProvider(companyobj)


def display_menu():
    print("\n=== Employee Management Menu ===")
    print("1. Add Employee")
    print("2. Display Employees List")
    print("3. Display Sorted Employee List")
    print("4. Search for an Employee")
    print("5. Display Selenium Testers")
    print("6. Display UFT Testers")
    print("7. Display Managers with High Allowance")
    print("8. Display Unallocated Developers")
    print("9. Display Manager with Max Projects")
    print("10. Display Top 5 Highly Paid Employees")
    print("11. Exit")


while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        salary = float(input("Enter Salary: "))
        role = input("Enter Role (developer/tester/manager): ").lower()

        if role == "developer":
            ot_allowance = float(input("Enter OT Allowance: "))
            night_shift_allowance = float(input("Enter Night Shift Allowance: "))
            allotted = input("Is Allotted? (True/False): ").capitalize() == "True"
            serviceobj.AddEmployee(name, salary, role, OTAllowance=ot_allowance,
                                   NightShiftAllowance=night_shift_allowance, allotted=allotted)

        elif role == "tester":
            selenium = input("Skilled in Selenium? (True/False): ").capitalize() == "True"
            uft = input("Skilled in UFT? (True/False): ").capitalize() == "True"
            jemeter = input("Skilled in JMeter? (True/False): ").capitalize() == "True"
            allowance = float(input("Enter Test Allowance: "))
            serviceobj.AddEmployee(name, salary, role, skilledInSelenium=selenium, skilledInUFT=uft,
                                   skilledInJemeter=jemeter, testAllowance=allowance)

        elif role == "manager":
            bonus = float(input("Enter Bonus: "))
            projects = int(input("Enter Number of Projects: "))
            serviceobj.AddEmployee(name, salary, role, bonus=bonus, projects=projects)
        else:
            print("Invalid role. Please enter developer, tester, or manager.")

        print("Employee added successfully!")

    elif choice == "2":
        print("\nEmployees List:")
        for emp in companyobj._Company__employee_list:
            print(emp)

    elif choice == "3":
        print("\nSorted Employee List:")
        result = serviceobj.returnSortedList()
        for res in result:
            print(res)

    elif choice == "4":
        emp_id = int(input("Enter Employee ID to Search: "))
        try:
            print("Employee Found")
            print(serviceobj.searchEmployee(emp_id))
        except EmployeeNotFoundException as e:
            print(f"Error: {e}")

    elif choice == "5":
        print("\nSelenium Testers:")
        result = serviceobj.returnSeleniumTesters()
        for res in result:
            print(res)

    elif choice == "6":
        print("\nUFT Testers:")
        result = serviceobj.returnUFTTesters()
        for res in result:
            print(res)

    elif choice == "7":
        print("\nManagers With High Allowance:")
        result = serviceobj.returnMangersWithHighAllowance()
        for res in result:
            print(res)

    elif choice == "8":
        print("\nUnallocated Developers:")
        result = serviceobj.returnUnAllocatedDevelopers()
        for res in result:
            print(res)

    elif choice == "9":
        print("\nManager With Max Projects:")
        result = serviceobj.managerWithMaxProjects()
        print(result)

    elif choice == "10":
        print("\nTop 5 Highly Paid Employees:")
        result = serviceobj.retrunHighlypaidEmplloyees()
        for emp in result:
            print(f"Name: {emp._Employee__name}, Total Payment: {emp._Employee__salary}")

    elif choice == "11":
        print("Exiting Program. Goodbye!")
        break

    else:
        print("Invalid choice. Please select a valid option.")
