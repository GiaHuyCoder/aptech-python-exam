class Calculator:
    def add(self,a,b):
        return a+b
    def subtract(self,a,b):
        return a-b
    def multiply(self,a,b):
        return a*b
    def divide(self,a,b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Error")

class ScientificCalculator(Calculator):
    def power(self,a,b):
        return a ** b
    
calculator = Calculator()
print("Add:",calculator.add(4,5))
print("Subtract:",calculator.subtract(10,5))
print("Multiply:",calculator.multiply(40,60))
print("Divide:",calculator.divide(20,5))

scientificcalculator = ScientificCalculator()
print("Power:",scientificcalculator.power(8,4))