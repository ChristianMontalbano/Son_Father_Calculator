def age_calculator(father_current_age, son_current_age):
    sons_age_double = son_current_age * 2
    father_past_age = father_current_age - sons_age_double
    return father_past_age


def main():
    father_current_age = int(input("Please put in the father's current age:\n "))
    son_current_age = int(input("Please put in the son's current age:\n"))
    twice_age = age_calculator(father_current_age, son_current_age)

    if twice_age < 0:
        # future
        print(f"Father age: {father_current_age}. son age: {son_current_age}. Father will be twice the son's age in {abs(twice_age)} years.")
    else:
        # past
        print(f"Father age: {father_current_age}. son age: {son_current_age}. Father was twice the son's age {twice_age} years ago.")


main()