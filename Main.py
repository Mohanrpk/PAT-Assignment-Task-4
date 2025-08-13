#To find even and odd numbers 

List =[10, 501, 22, 37, 100, 999, 87, 351]

even = (num for num in List if num %2 == 0)
odd = (num for num in List if num %2 != 0)

print("Even numbers:" , list(even))
print("Odd numbers:" , list(odd))


# To find prime numbers 

List= [10, 501, 22, 37, 100, 999, 87, 351]

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

prime = (num for num in List if is_prime(num))
print("Prime numbers:" , list(prime))


# To find Happy numbers 

List= [10, 501, 22, 37, 100, 999, 87, 351]

def is_happy(n):
    seen = set()
    while n != 1:
        if n in seen:
            return False
        seen.add(n)
        
        # Convert number to string, square each digit, and sum them
        total = 0
        for digit in str(n):
            total += int(digit) ** 2
        n = total
    return True


# To find the sum of first and last digit of an integer

number = input("Enter a number: ")

first = int(number[0])
last = int(number[-1])

print("Sum of first and last digit:", first + last)



# To find all the ways to make Rs. 10 using, Rs.1, Rs.2, Rs.5, Rs.10 coins


for a in range(11):       # ₹1 coins: 0 to 10
    for b in range(6):    # ₹2 coins: 0 to 5
        for c in range(3):# ₹5 coins: 0 to 2
            for d in range(2):# ₹10 coins: 0 or 1
                total = a*1 + b*2 + c*5 + d*10
                if total == 10:
                    print(f"₹1 x {a}, ₹2 x {b}, ₹5 x {c}, ₹10 x {d}")

# To find common number in three lists

list1 = [1, 2, 3, 4]
list2 = [2, 3, 5, 6]
list3 = [3, 7, 8, 9]

intersection_set = set(list1) & set(list2) & set(list3)
print("Intersection:", intersection_set)


a = {4, 5, 1, 2, 0, 4}
unique_numbers = set(a)
print("Unique numbers:", unique_numbers)

# First non-repeating element in given integer

a = [4, 5, 1, 2, 0, 4]

from collections import Counter

a = [4, 5, 1, 2, 0, 4]
counts = Counter(a)

for num in a:
    if counts[num] == 1:
        print("First non-repeating element:", num)
        break

# Minimum element in the sort list

a = [5, 2, 1, 3, 4]
b = a.sort()
min_element = a[0]
print("Minimum element:", min_element)

#To find triplet which sums to 59

my_list = [10, 20, 30, 9]
for i in range(len(my_list) - 2):
    print(my_list[i], my_list[i+1], my_list[i+2])
    
    if my_list[i] + my_list[i+1] + my_list[i+2] == 59:
        print("Found a triplet:", my_list[i], my_list[i+1], my_list[i+2])


# To find sub-list which sums to zero

list= [4, 2, -3, 1, 6]

print(len(list))

for i in range(len(list)):
    for j in range(i+1, len(list)+1):
        if sum(list[i:j]) == 0:
            print(list[i:j])
            exit()
