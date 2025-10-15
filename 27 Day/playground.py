def add(*args):
    return sum(args)




#print(add(1, 2, 3, 4, 5, 100))  

def calculate(**kewargs): 
    print(kewargs)
    # for key, value in kewargs.items():
    #     print(f"{key}: {value}")

    print(kewargs["add"])
    print(kewargs["multiply"])



calculate(add=3, multiply=5)
