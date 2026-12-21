from Arithmatic import Addition, Subtraction

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Result = Addition(Value1, Value2)
    print("Addition is : ", Result)

    Result = Subtraction(Value1, Value2)
    print("Subtraction is : ", Result)

if __name__ == "__main__" :
    main()
