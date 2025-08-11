my_list = [] # This initializes an empty list.
print(my_list)  # This prints the current state of the list, which is empty at this point.

my_list.append(10)  # This adds the integer 10, 20, 30, 40 to the list.
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)  # This prints the updated state of the list, which now contains the integers added.

my_list.insert(1, 15)  # This inserts the integer 15 at index 2 of the list.
print(my_list)  

other_list = [50, 60, 70]  # This initializes another list with integers 50, 60, and 70.

my_list.extend(other_list)  # This extends the first list by appending elements from the second list.
print(my_list)  # This prints the final state of the list, which now contains all the integers added so far.

my_list.pop()   # This removes the last element from the list which is 70.
print(my_list)  

my_list.sort()  # This sorts the list in ascending order.

print(my_list.index(30))  # This finds and prints the index of the integer 30 in the list.
