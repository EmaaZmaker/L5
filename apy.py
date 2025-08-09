test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
print("Test Dictionary:", test_dict)
value_to_check = int(input("Enter the value you want to check the frequency of: "))
frequency = list(test_dict.values()).count(value_to_check)
print(f"The value {value_to_check} appears {frequency} time(s) in the dictionary.")
