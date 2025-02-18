from abc import ABC, abstractclassmethod


class CompanyServiceProvider(ABC):

    @abstractclassmethod
    def AddEmployee(self,name,salary,desigination):
        pass

    @abstractclassmethod
    def returnSortedList(self):
        pass
    @abstractclassmethod
    def searchEmployee(self,empid:int):
        pass
    @abstractclassmethod
    def returnSeleniumTesters(self):
        pass
    @abstractclassmethod
    def returnUFTTesters(self):
        pass
    @abstractclassmethod
    def returnMangersWithHighAllowance(self):
        pass
    @abstractclassmethod
    def returnUnAllocatedDevelopers(self):
        pass
    @abstractclassmethod
    def managerWithMaxProjects(self):
        pass
    @abstractclassmethod
    def retrunHighlypaidEmplloyees(self):
        pass





