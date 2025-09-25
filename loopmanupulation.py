for num in range(1,11):
    if num%13 ==0:
        print("found it! the the first number divisible by 13 is num {num}:")
        break
    for i in range(1,11):
        if i==5:
            continue
        print(i)
