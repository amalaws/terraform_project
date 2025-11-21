person = {}

# taking basic info
person["Name"] = input("Enter your name: ")
person["Age"] = input("Enter your age: ")

# taking job info
person["Job"] = {}
person["Job"]["YT"] = input("Enter your YouTube role: ")
person["Job"]["MNC"] = input("Enter your MNC role: ")
person["Job"]["side work"] = input("Enter your side work role: ")

# taking salary info
person["Job"]["Salary"] = {}
person["Job"]["Salary"] = int(input("Enter your YouTube income: "))
person["Job"]["Salary"] = int(input("Enter your MNC income: "))
person["Job"]["Salary"]= int(input("Enter your side work income: "))

# printing salary dictionary
print("\nSalary details:")
print(person["Job"]["Salary"])

# printing full dictionary (optional)
print("\nFull person dictionary:")
print(person)
