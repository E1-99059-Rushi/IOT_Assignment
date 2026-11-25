
def show_details(name, age, city):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city.upper()}")
    print("-"*30)
    if age < 18:
        print("Status: Minor")
    elif age <= 59:
        print("Status: Adult")
    else:
        print("Status: Senior Citizen")


name = input("Enter name : ")
age = int(input("Enter age: "))
city = input("Enter city : ")

show_details(name,age,city)
