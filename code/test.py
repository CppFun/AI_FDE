def infinite_even_numbers():
    num = 0
    while True:
        yield num
        num += 2
