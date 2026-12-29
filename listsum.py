#02-listsum.py

def list_sum(lst):
    if lst == []:
        return 0
    return lst[0] + list_sum(lst[1:])

input("Recursive sum - add head to sum of tail until empty. press enter")
print("list_sum([1, 2, 3]) =", list_sum([1, 2, 3]))
print("list_sum([4, 5, 6]) =", list_sum([4, 5, 6]))

lst = [int(x) for x in input("Enter 4 numbers separated by spaces: ").split()]
guess = input("What is the sum of " + str(lst) + "?")
input("listsum adds head to listsum(tail) until the list is empty. press enter")
print("sum", list_sum(lst), "your guess:", guess)