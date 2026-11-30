# swap two variables and add 15 to each
a, b = 10, 20
a, b = b + 15, a + 15 
print("a =", a, " b =", b)
def swap_and_add(pair, n):
 pair[0], pair[1] = pair[1] + n, pair[0] + n
pair = [10, 20]
swap_and_add(pair, 15)
print("pair =", pair) 