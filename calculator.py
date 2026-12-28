while True:
    num1 = float(input("Enter Fast Number:- "))
    num2 = float(input("Enter Secund Number:- " ))

    print("1 is +")
    print("2 is -")
    print("3 is *")
    print("4 is /")
    print("5 is not velid sum")

    choice =input("chos sum and Enter sum Number")

    if choice == "1":
        print("sum is (+) :- ",num1+num2)
    elif choice == "2":
        print("sum is (-) :- ",num1-num2)
    elif choice == "3":
        print("sum is (*) :- ", num1*num2)
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            print("sum is (/) :- ",num1/num2)
    elif choice == "5":
        print("calculator closed")
        break
    else:
        print("Invalid choice")