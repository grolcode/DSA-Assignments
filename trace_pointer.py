# determine the output a, b, c, ptr, and *ptr from the code below: 
# int a = 50;
# int *ptr = &a;
# int b = *ptr + 10;
# *ptr = 100;
# int c = *ptr + 10

a = [50] 
ptr = a
b = ptr[0] + 10 
ptr[0] = 100 
c = ptr[0] + 10 
print("a =", a[0], " b =", b, " c =", c, " *ptr =", ptr[0], " ptr is a:", ptr is a)