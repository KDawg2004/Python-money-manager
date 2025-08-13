#Author: Kaevin Barta
#Class: CS302
#Date: 3/17/25

#This file is to test my dstruct implemention

import pytest
from dstructs import BST
from hierarchy import Cost

@pytest.fixture
def BSTFixture(costObjFixture, costObj2Fixture):
    obj = BST()
    obj.insert(costObjFixture)
    obj.insert(costObj2Fixture)
    return obj

@pytest.fixture
def emptyBSTFixture():
    obj = BST()
    return obj

@pytest.fixture
def costObjFixture():
    obj = Cost(5, "plane")
    return obj

@pytest.fixture
def costObj2Fixture():
    obj = Cost(10, "car")
    return obj

def test_sum(BSTFixture, emptyBSTFixture):
    assert BSTFixture.sumAll() == 15
    assert emptyBSTFixture.sumAll() == 0

def test_max(BSTFixture, emptyBSTFixture):
    assert BSTFixture.findMax().cost.amount == 10
    assert emptyBSTFixture.findMax() == None

def test_count(BSTFixture, emptyBSTFixture):
    assert BSTFixture.count() == 2
    assert emptyBSTFixture.count() == 0


    
    