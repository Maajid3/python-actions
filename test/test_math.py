from src.Math import add,sub

def test_add():
    assert add(1,2)==3
    assert add(4,2)==6
    assert add(5,2)==7

def test_Sub():
    assert sub(1,2)==-1
    assert sub(3,1)==2
    assert sub(10,5)==5

