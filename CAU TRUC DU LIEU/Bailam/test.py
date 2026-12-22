import random
import time

# Sắp xếp chọn trực tiếp:
def selection_sort(a):
    for i in range(len(a)-1):
        k = i
        for j in range(i+1, len(a)):
            if a[j] < a[k]:
                k = j
        if k != i:
            a[i],a[k] = a[k],a[i]

# Sắp xếp nổi bọt:
def bubble_sort(a):
    for i in range(len(a)-1,0,-1):
        for j in range(i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]

# Sắp xếp nổi bọt tối ưu:
def bubble_sort_optimize(a):
    for i in range(len(a)-1,0,-1):
        swapped = False
        for j in range(i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                swapped = True
        if not swapped:
            break

# Sắp xếp chèn:
def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i-1
        while j>=0 and key<a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key