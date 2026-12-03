def check_voter(name, age):
    check = lambda age: age >= 18

    if check(age):
        print(name, "is eligible for voting")
        return True
    else:
        print(name, "is not eligible for voting")
        return False


check_voter("RK", 20)
check_voter("VC", 16)
check_voter("PK", 18)