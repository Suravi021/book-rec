from typing import list 
def wrapper(text):
    def deco(cls):
        print("hello" + text)
        return cls 
    return deco 

@wrapper("Suravi")
def myClass():
    print("MY name is")

myClass()


def a(b : list):
    print(b)