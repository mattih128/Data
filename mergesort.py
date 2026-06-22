def ASSIGNMENT(new_list, i, old_list, j):
    new_list[i] = old_list[j]


def mergeSort(list_to_sort_by_merge):
    if (
        len(list_to_sort_by_merge) > 1
        and not len(list_to_sort_by_merge) < 1
        and len(list_to_sort_by_merge) != 0
    ):
        mid = len(list_to_sort_by_merge) // 2
        left = list_to_sort_by_merge[:mid]
        right = list_to_sort_by_merge[mid:]

        mergeSort(left)
        mergeSort(right)

        l = 0
        r = 0
        i = 0

        while l < len(left) and r < len(right):
            if left[l] <= right[r]:
                ASSIGNMENT(new_list=list_to_sort_by_merge, i=i, old_list=left, j=l)
                l += 1
            else:
                ASSIGNMENT(new_list=list_to_sort_by_merge, i=i, old_list=right, j=r)
                r += 1
            i += 1

        while l < len(left):
            list_to_sort_by_merge[i] = left[l]
            l += 1
            i += 1

        while r < len(right):
            list_to_sort_by_merge[i] = right[r]
            r += 1
            i += 1


import matplotlib.pyplot as plt

my_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]
unsorted_list = my_list.copy()

mergeSort(my_list)

indices = range(len(my_list))

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)

axes[0].bar(indices, unsorted_list)
axes[0].set_title("Vor dem Sortieren")
axes[0].set_xlabel("Index")
axes[0].set_ylabel("Wert")

axes[1].bar(indices, my_list)
axes[1].set_title("Nach dem Sortieren")
axes[1].set_xlabel("Index")

fig.suptitle("Merge Sort: Vergleich vor und nach dem Sortieren")
plt.tight_layout()
plt.show()
