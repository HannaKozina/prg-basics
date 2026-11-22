def month(n):
    if n == 1:
        return "January"
    elif n == 2:
        return "February"
    # ... continue up to 12 ...
    elif n == 12:
        return "December"
    else:
        return "Invalid month number"

# Optional test block using what you just learned!
if __name__ == "__main__":
    print(month(12))

