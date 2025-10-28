a=15
b=12
class A:
    a=12
    def prop1():
        print("I am the first statement")
    def prop2():
        print("I am the second statement")
    prop1()
    prop2()


class B(A):
    def prop3():
        print("I am the third statement from child class")
    def prop4():
        print(a+b)
    prop3()
    prop4()