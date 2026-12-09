
list1 = [10, 20, 30, 40, 50]
list2 = [20, 30, 50, 60, 70]
list3 = [20, 30, 80, 50, 90]

common = set(list1) & set(list2) & set(list3)

print("Common Elements:", common)
