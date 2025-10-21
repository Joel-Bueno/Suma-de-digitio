def sum_int_numbers(target):
    if target == 0:
        return 0
    else:
        return target % 10 + sum_int_numbers(target // 10)

target = int(input("Enter an integer: "))
print("The sum of the digits is:", sum_int_numbers(target))