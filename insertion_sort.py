
def insertion_sort(a):
    a = a[:]

    for i in range(1, len(a)):
        nxt = a[i]  # the item to insert
        j = i - 1

        while j >= 0 and a[j] > nxt:
            a[j + 1] = a[j]  # shift bigger items right
            j -= 1

        a[j + 1] = nxt  # insert into the gap

        print(f"insert {nxt:3}: {a}")

    return a


print("start :", [5, 1, 12, -5, 16, 2, 12, 14])
insertion_sort([5, 1, 12, -5, 16, 2, 12, 14])
