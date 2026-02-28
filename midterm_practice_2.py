def get_divisors_number(num):
    """
    return a list of all divisors of num
    :param num: the number to check
    :return: list of all divisors of num
    """
    divisors = []
    for i in range(1, num//2 +1):
        if num % i == 0:
            divisors.append(i) # This makes the code more efficient (takes half the time to run the code).
    return divisors

print(get_divisors_number())