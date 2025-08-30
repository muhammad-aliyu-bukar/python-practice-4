def ack(m, n):
    if m == 0:
        return n + 1
    elif m > 0 and n == 0:
        return ack(m - 1, 1)
    else:
        return ack(m - 1, ack(m, n - 1))

print(ack(3, 4))
# i swear to god i dont fully understand it happen but it work 
# promise to make more resarch on whole thing