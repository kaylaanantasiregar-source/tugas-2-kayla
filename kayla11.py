password = "1234"

for i in range(10000):
    guess = str(i).zfill(4)
    if guess == password:
        print("Password ditemukan:", guess)
        break