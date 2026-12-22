def guess_game(secret, attempt):
    if secret > attempt:
        return "больше"
    elif secret < attempt:
        return "меньше"
    else:
        return "угадал"

print(guess_game(50, 30))
print(guess_game(50, 70))
print(guess_game(50, 50))