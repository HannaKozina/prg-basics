def age_determ(age):
    if 0 < age <= 12:
        return "Child"
    elif 12 < age <= 17:
        return "Teen"
    elif age >= 18:
        return "Adult"
    else:
        return "Invalid age"


if __name__ == '__main__':
    print(age_determ(11))