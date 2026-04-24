def calculate_discount(hw, test):
    if 65 <= hw <= 80 and 75 <= test <= 100:
        return 3000
    elif 65 <= hw <= 80 and 55 <= test <= 74:
        return 2500
    elif 65 <= hw <= 80 and 55 <= test <= 74:
        return 2000
    elif 45 <= hw <= 64 and 75 <= test <= 100:
        return 2000
    elif 45 <= hw <= 64 and 55 <= test <= 74:
        return 1000
    else:
        return 0