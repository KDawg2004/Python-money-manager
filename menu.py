#Author: Kaevin Barta
#Class: CS302
#Date: 3/10/25
#This file holds the menu class which can be called in main.py
#Uses binary search tree operations on costs and General class to calculate data

from dstructs import BST
from hierarchy import General, Cost

class Menu():
    def __init__(self):
        self.BST = BST()
        self.General = General("savings")
        self.costs = []

    def startMenu(self):
        choice = 0
        while(choice < 8):
            print("Welcome to Easy Money Manager")
            print("-----------------------------")
            print("Press 1 to add needed info or update info")
            print("Press 2 to add a cost")
            print("Press 3 to calculate finacial health")
            print("Press 4 to get you net income")
            print("Press 5 to print tree inorder")
            print("Press 6 to see your highest cost")
            print("Press 7 to delete a cost")
            print("Press 8 to quit")
            choice = input("Select Choice: ")

            try:#check data type of choice
                choice = int(choice)
                if(choice >= 9 or choice <= 0):
                    choice = 0
                    print("Invalid choice")
                
                match choice:
                    case 1:
                        self.General.inputInfo()

                    case 2:
                        newCost = Cost(0, "")
                        newCost.inputCost()
                        self.BST.insert(newCost)

                    case 3:
                        self.calculateHealth()

                    case 4:
                        print(f"You total is {self.General.calculateTotalMoney() - self.BST.sumAll()}")

                    case 5:
                        self.BST.inOrderDisplay()

                    case 6: 
                        temp = self.BST.findMax()
                        if temp:
                            temp.displayNode()
                        else:
                            print("List is empty!")
                    
                    case 7:
                        stringToRemove = input("What cost would you like to remove?")
                        self.BST.removeCost(stringToRemove)
                    
                    case _:
                        print("Bye Bye!")
            except ValueError:#wrong data
                print("Wrong data, only enter whole numbers!")
                choice = 0
            

    #takes total money minus the total costs and figures out where ur at
    def calculateHealth(self):
        temp = self.General.calculateTotalMoney() - self.BST.sumAll()
        if(temp < 0):
            print("You have bad Finiacial health")
        elif(temp < 200):
            print("You have okay finicial health")
        elif(temp < 600):
            print("You have good finicial health")
        else:
            print("You have very well finicial health")

