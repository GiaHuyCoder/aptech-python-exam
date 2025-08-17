def divide_numbers(a,b):
    try:
        return a / b 
    except ZeroDivisionError:
        print("Cannot divide by zero")
        
print(divide_numbers(10,4))
print(divide_numbers(20,5))
print(divide_numbers(1000,0))