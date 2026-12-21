import Arithmatic

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Result = Arithmatic.Addition(Value1, Value2)
    print("Addition is : ", Result)

    Result = Arithmatic.Subtraction(Value1, Value2)
    print("Subtraction is : ", Result)

if __name__ == "__main__" :
    main()
