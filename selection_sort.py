
def selection_sort(a):
    a = a[:]
    n = len(a)

    for i in range(n - 1, 0, -1):
        max_idx = i

        for j in range(i):
            if a[j] >= a[max_idx]:
                max_idx = j

        a[i], a[max_idx] = a[max_idx], a[i]

        print("Pass", n - i, ":", a)

    return a


numbers = [5, 1, 12, -5, 16, 2, 12, 14]

print("Start:", numbers)
print("Sorted:", selection_sort(numbers))
