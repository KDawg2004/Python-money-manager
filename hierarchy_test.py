#Author: Kaevin Barta
#Class: CS302
#Date: 3/6/25
#This file with test my hierarchy

import pytest
from hierarchy import Usr, Cost, General

#Cost object fixture
@pytest.fixture
def costObj1Fixture():
    obj = Cost(10, "car")
    return obj

#Another cost object fixture
@pytest.fixture
def costObj2Fixture():
    obj = Cost(5, "plane")
    return obj

#Usr object fixture
@pytest.fixture
def usrObjFixture():
    obj = Usr()
    return obj

#General object fixture
@pytest.fixture
def generalObjFixture():
    obj = General("savings")#test data 
    return obj

#test addtion operator
def test_add(costObj1Fixture, costObj2Fixture, usrObjFixture):
    assert(costObj1Fixture + costObj2Fixture == 15.0)#regular
    assert(costObj1Fixture + 4 == 14)#int test
    assert(costObj1Fixture + 4.0 == 14)#float test
    assert(costObj1Fixture + usrObjFixture == 0)#invalid obj input
    assert(costObj1Fixture + "h" == 0)#invalid char input

#test subtraction operator
def test_sub(costObj1Fixture, costObj2Fixture, usrObjFixture):
    assert(costObj1Fixture - costObj2Fixture == 5)#regular
    assert(costObj1Fixture - 3 == 7)#int test
    assert(costObj1Fixture - 3.0 == 7)#float test
    assert(costObj1Fixture - usrObjFixture == 0)#invlid obj input
    assert(costObj1Fixture - "h" == 0)#invalid char input

#test the constructor
def test_general(generalObjFixture):
    assert(generalObjFixture.savings == 0)#testing savings
    assert(generalObjFixture.income == 0)#testing income

#test the compare function
def test_cmp(usrObjFixture):
    assert(usrObjFixture.cmpName("") == True)
    assert(usrObjFixture.cmpName("jim") == False)
    assert(usrObjFixture.cmpName(6) == False)

#test the calculate total money method
def test_total(generalObjFixture):
    assert(int(generalObjFixture.calculateTotalMoney()) == 0)


    

