#Author: kaevin Barta
#Class: CS302
#Date: 3/10/25
#This file holds the implemention of the Node class and BST, nodes hold Cost data

from hierarchy import Cost

class Node():
    #constructor, takes cost obj
    def __init__(self, costObj : Cost):
        #private
        self.cost = costObj
        self.__right = None
        self.__left = None

    #displays individual nodes
    def displayNode(self):
      print(f"Cost: {self.cost.costName} Amount: {self.cost.amount}")
    
    #getters
    def getRight(self):
        return self.__right
    
    def getLeft(self):
        return self.__left
    
    #setters
    def setRight(self, node):
        self.__right = node

    def setLeft(self, node):
        self.__left = node




class BST():
    #constructor, no args
    def __init__(self):
        self.root = None
    
    #wrapper insert, takes a cost obj, turns it into node for recursive function
    def insert(self, costObj : Cost):
        newNode = Node(costObj)
        self.root = self.__insert__(self.root, newNode)

    #recursive insert, takes a node
    def __insert__(self, root : Node, newNode : Node):
        if(root == None):#base case
            root = newNode
            return root
        
        if(root.cost.amount > newNode.cost.amount):#find a spot for the node
            root.setLeft(self.__insert__(root.getLeft(), newNode))#reconnect nodes
        else:
            root.setRight(self.__insert__(root.getRight(), newNode))
        
        return root
    
    #wrapper display, throws root into recursive function
    def inOrderDisplay(self):
        self.__inOrderDisplay__(self.root)

    #recusive function, displays nodes in order by cost
    def __inOrderDisplay__(self, root : Node):
        if(root == None):#Base case
            return
        
        self.__inOrderDisplay__(root.getLeft())
        print(f"Cost: {root.cost.costName} Amount: {root.cost.amount}")
        self.__inOrderDisplay__(root.getRight())

    #Remove cost wrapper, uses find function to locate information on node to remove
    def removeCost(self, toRemove : str):
        nodeToRemove = self.__find__(self.root, toRemove)
        if nodeToRemove:
            self.root = self.__removeCost__(self.root, nodeToRemove)
        else:
            print("No node with that data")

    #Remove cost recusive function, compares gt or ls by amount, compares equallity by name
    def __removeCost__(self, root : Node, toRemove : Node) -> Node:
        if(root == None):#Base case
            return root
        
        if(root.cost.costName == toRemove.cost.costName):#compare it by name because two items can share cost
            if(root.getLeft() == None):#check if it has one or none children
                return root.getRight()#this will replace or bypass the current node and reconnect up the right to curr
            elif(root.getRight() == None):
                return root.getLeft()#this will bypass the current node and reconnect up the left to curr
            
            temp = self._inOrderSuccessor_(root.getRight())#two children
            root.cost = temp.cost#update curr
            root.setRight(self.__removeCost__(root.getRight(), temp))#delete inorder succsor
        elif(root.cost.amount > toRemove.cost.amount):#comapre by amount for searching
            root.setLeft(self.__removeCost__(root.getLeft(), toRemove))
        else:
            root.setRight(self.__removeCost__(root.getRight(), toRemove))

        return root
    
    #gets inorder succsor, should be passed right child node
    def _inOrderSuccessor_(self, root : Node):
        if(root.getLeft() == None):
            return root
        return self._inOrderSuccessor_(root.getLeft())
    
    #finds a node based on its name which requires checking the whole tree maybe
    def __find__(self, root : Node, name : str):
        if (root == None) or (name == root.cost.costName):
            return root
        
        left = self.__find__(root.getLeft(), name)

        if left:#did the base case hit a match?
            return left#if so return that data
        
        return self.__find__(root.getRight(), name)
    
    def count(self) -> int:
        if not self.root:
            return 0
        return self.__count__(self.root)
    
    def __count__(self, root : Node):
        if(root == None):
            return 0
        return 1 + self.__count__(root.getLeft()) + self.__count__(root.getRight())#sum all counts
    
    def findMax(self) -> Node:
        if (self.root == None):
            return self.root
        return self.__findMax__(self.root)

    def __findMax__(self, root : Node)->Node:
        if(root.getRight() == None):#all the way right
            return root
        
        return self.__findMax__(root.getRight())
    
    def sumAll(self) -> float:
        if not self.root:
            return 0
        return self.__sumAll__(self.root)
    
    def __sumAll__(self, root : Node)-> float:
        if(root == None):#Base case
            return 0
        
        left = self.__sumAll__(root.getLeft())#holds the left sum
        
        right = self.__sumAll__(root.getRight())#holds the right sum

        return root.cost.amount + left + right#sum the total





    
