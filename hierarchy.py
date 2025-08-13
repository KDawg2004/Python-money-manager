#Author: Kaevin Barta
#Class: CS-302
#Date: 3/6/25

#This file holds the class hierarchy and implements functions in those classes.

#User base class: to hold onto the name of the objs. Class varibles: name 
#this class is important for comparing the names of general and cost to insure they are the same person
class Usr():
    #constructor
    def __init__(self):
        self._name = "" #protected

    #for data input of name 
    def inputName(self, _name = ""):
        if(_name == ""):#if name was not provided
            self._name = input("What is your name?")
        else:
            self._name = _name
    
    #Comapre name for checking costs and savings user
    def cmpName(self, other : str) -> bool:
        return self._name == other

#Cost class, derived from user class. This holds cost objects that get stored in the BST. Class varibles: amount & costName
class Cost(Usr):
    #constructor
    def __init__(self, amount : float, name : str):
        self.amount = amount
        self.costName = ""#No name to start
        super().inputName(name)#set name in base class

    #addition operator overload
    def __add__(self, other):
        if type(other) == Cost:#check if its a cost obj
            return float(self.amount + other.amount)
        elif not isinstance(other, (float, int)):#check if its a float or an int using functinal programming
            return 0
        return float(self.amount + other)
    
    #subration overloaded operator
    def __sub__(self, other):
        if type(other) == Cost:#check if its a Cost obj
            return float(self.amount - other.amount)
        elif not isinstance(other, (float,int)):#check if its a float or an int
            return 0
        return float(self.amount - other)
    
    #data input for cost name and amount
    def inputCost(self):
        self.costName = str(input("What is the name of your cost? "))
        self.amount = float(input("How much does it cost? "))

#This class serves to keep data that is vital for doing calculations on their finiances. Class varibles: savings & income
class General(Usr):
    #constructor
    def __init__(self, name : str):
        super().inputName(name)
        self.savings = 0
        self.income = 0

    #this will function for data input
    def inputInfo(self, amountSav = 0, amountInc = 0):
        if(amountInc == 0 and amountSav == 0):#this will be the case more then not
            self.savings = float(input("How much do you have save up? ")) 
            self.income = float(input("Estimate how much you make in a month: "))  
        else:
            self.savings = amountSav
            self.income = amountInc
    
    #this function takes their income per month and chunck of their savings 
    #and calculates a number that would be reasonable to spend in a month
    #"chunck" of their savings is a number they could spend every month for a year
    def calculateTotalMoney(self):
        return self.income + float(self.savings/12)

