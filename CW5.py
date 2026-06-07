def sum(n):
    digits = 0
    while n>0:
        digits += n % 10
        n //= 10
    print(digits)

sum(123456789)