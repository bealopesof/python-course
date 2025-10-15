programing_dictionary = {"Bug": "An error in a program that prevents it from running as expected.", 
                         "Function": "A piece of code that performs a specific task.",
                         "Loop": "The action of doing something over and over again."}


# print(programing_dictionary["Bug"]) 

programing_dictionary["Loop"] = "The action of doing something over and over again."

empty_dictionary = {}


# programing_dictionary = {}
# print(programing_dictionary)


programing_dictionary["Bug"] = "A moth in your computer."
#print(programing_dictionary)

for key in programing_dictionary:
    print(key)
    print(programing_dictionary[key])