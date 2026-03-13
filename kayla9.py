coins = [25,10,5,1]
amount = 63

count = 0
for coin in coins:
    while amount >= coin:
        amount -= coin
        count += 1

print("Jumlah koin:", count)