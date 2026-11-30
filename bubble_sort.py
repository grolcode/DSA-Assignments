
def bubble_sort(a):
    a = a[:]
    n = len(a)

    for i in range(n - 1, 0, -1):
        is_sorted = True  # assume sorted until we see a swap

        for j in range(1, i + 1):
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                is_sorted = False

        print(f"pass {n - i}: {a}")

        if is_sorted:  # no swap in this pass: stop early
            break

    return a


print("start :", [5, 1, 12, -5, 16, 2, 12, 14])
bubble_sort([5, 1, 12, -5, 16, 2, 12, 14])
