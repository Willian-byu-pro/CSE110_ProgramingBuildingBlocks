print("a rating from 1–10 on the following:")
print()



large_loan = int(input("How large is the loan? "))

credit_history = int(input("How good is your credit history? "))

income = int(input("How high is your income? "))

doun = int(input("How large is your down payment? "))

if 5 <= large_loan <=10:
    if credit_history >=7 and income >=7:
        print("Sim")
    elif credit_history >=7 or income >=7 and doun >=5:
                print("Sim")
    else:
                print('Não')


elif 0<= large_loan <5:
        if 4> credit_history:
                print("Não")
        elif 7<= income or doun >=7:
                print("Sim")
        elif income >=4 and large_loan >= 4:
                                         print("Sim")
        else :print("Não")
              
else:
        print('Não')



