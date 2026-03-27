class Calculator:
    num = 100

    def __init__(self,a,b):

        self.firstNumber = a
        self.secondNumber = b

        print("I am called automatically when object will be created for class")

    def getdata(self):
        print("i am executing as method in class")

    def summation(self):
        return self.firstNumber + self.secondNumber + Calculator.num


obj = Calculator(2,3)
obj.getdata()
print(obj.summation())

