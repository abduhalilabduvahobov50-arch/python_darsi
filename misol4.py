for son in range(1,31): 
    if son%3 == 0 and son % 5 ==0:
        natija = "FizzBuzz"
    elif son%3 == 0:
        natija = "Fizz"
    elif son%5 == 0:
        natija = "Buzz"
    else:
        natija = son

    print(f"{son} -> {natija}")
