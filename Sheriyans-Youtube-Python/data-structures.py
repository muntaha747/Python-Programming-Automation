# # # DATA STRUCTURES LIST, SET, TUPPLE, DICTIONARY
# # # The other way you can do indexing without the for loops are using core indexing.
# # # This is also called list indexing and slicing.
# # a = [12,34,32,43,45,53,54,5,4,322]
# # print(a[0:5:1])
# # print(a[len(a):4:-1])

# # # # In this we are looping on the list using the indexing and giving us the value
# # a = [12,34,32,43,45,53,54,5,4,322]
# # for i in range(0,len(a)-1,1):
# #     print(a[i])
# #     # for i in a:
# #     # print(i) so in this way we can iterate over the list
    
# # a = [12,34,32,43,45,53,54,5,4,322]
# # for i in range(0,len(a)-1,1):
# #     print(i) # this will give us the index number on each iterations. However, this is possible by using the range function.
 
# # a = [12,34,32,43,45,53,54,5,4,322]
# # for i in a:
# #     print(i) # this will give us the values directly without indexing. So over here we are directly accessing the vlaue not indexes. So we are traversing without the indexs.
    
# # # What is the methods and what are the lists methods?
# # How to the check the methods of the list
# # print(dir(list))

# # help(list) # by running this you can see the functions and modules to see with the list
 
# # a = ["apples", "oranges", "mango", "banana"]
# # a.append(47)        # Append also put it in the last of the indexth value.
# # a.append("orange2")
# # a.append(print())
# # a.insert(1,2) # Insert will always always in the middle or in the order. 1 --> it is the first index and 2 is the value to be put in the list of the first indexth.
# # a.extend([7,100,500]) 
# # a.remove(47)
# # print(a)



# ############### Data Structures #############

# # a = 12,13,14,15,16
# # print(a)
# # print(type(a))

# #################### List data Types ######################
# # There are 4 types of Data structures List, Tuple, Set, Dictionary

# ###################### List Data Type Structure ###################

# # # List requirements
# # # Duplicate, mutuable, Ordered, Hetrogenous
# # a = [12, 13, 14 ,15 ,16, 12, 13, "Apple", True, 34.5, False, print()]

# # ## List questions [] always use square brackets and use indexing and slicing
# # a = [12, 13, 14 ,15 ,16, 12, 13, "Apple", True, 34.5, False, print()]
# # print(a[0]) #--> a[0] in this way we can access the contents inside the list by indexing.
# # print(a[-1:0:-1]) #--> This is the slicing of the list by using [0:12:1].

# # # List traversing and methods
# # a = [12, 13, 14 ,15 ,16, 12, 13, "Apple", True, 34.5, False, print()]

# # # 1st way of traversing over the list
# # for i in range(len(a)+1):
# #     print(i)

# # # 2nd way is traversing over the list values.
# # for i in a:
# #     print(i)
    
    
# # # List Methods and what is the diff between function and methods?

# # print(dir(list))

# # # help(list)

# # a = [12, 14 ,15 ,16, 12, 13, "Apple", True, 34.5, False, print()]
# # a.append(6) # --> this is the method
# # a.append(7)
# # a.append(8)
# # a.insert(1,13)
# # a.extend([9,10,11])
# # a.remove(12)
# # print(a)

# ### Mutability in the list###

# # l = [12, 14 ,15 ,16, 12, 13, "Apple", True, 34.5, False, print()]
# # l[0] = 10
# # l[2] = 23
# # print(l)

# l = [-45,55,65,-43,-33,-68,-69,34]
# # print("Positive elements are")
# # for i in l:
# #     if i >= 0:
# #         print(i)
# # print("Negative elements are")
# # for i in l:
# #     if i <= 0:
# #         print(i)

# # l = [12,435,67,89,23,25,69]
# # sum = 0
# # for i in l:
# #     sum += i
# # print(sum / len(l))

# # Question 3? Find the greatest element in the list?

# l = [12,435,67,89,23,25,69]
# # largest = l[0]
# # index = 0
# # for i in range(0,len(l), 1):
# #     if l[i] > largest:
# #         largest = l[i]
# #         index = i
    
# # print(f" Your largest number is {largest} and the index {index}")

# # Question 4? Find the Largest and the second Largest number in the given list?
# # l = [12,12,67,89,23,25,69,435,433,435]
# # largest = l[0]
# # sec_largest = 0
# # for i in l:
# #     if i > largest:
# #         sec_largest = largest
# #         largest = i
# #     elif i > sec_largest and largest > i:
# #         sec_largest = i
        
        
# # print(f"The largest {largest} and the second largest number is {sec_largest}")

# #Question 5? check if the list is sorted or not

# # a = [1,12,13,14,15]
# # for i in range(len(a)-1):
# #     if a[i] < a[i+1]:
# #         continue
# #     else:
# #         print("Your list is not sorted")
# #         break
# # else:
# #     print("Your list is sorted")

# ################################### Tuple ###################################
# # In Tuple we use () not []

# # a = (1,2,3,4,5)
# # print(type(a))
# # Tuples are immutable, duplicates are allowed, can access tuple with the index values, tuples are also hetrogenous in the nature
# # Can have multiple data type in tuple like string, number, bool and the float
# # print(a[2])
# # for i in a:
# #     print(i)
    
# # for i in range(len(a)+1):
# #     print(i)

# # # Methods in the tuple there are only two types of method index and count
# # index = a.index(5) # This will be check the index of the tuple
# # print(index)
# # count = a.count(5) # This method will count how many times a number occured in the tuple
# # print(count)

# # a,b,c,d = (1,2,3,4) # In this we are putting the value of the each variable in each digit.
# # print(a)

# ################################################## Set #######################################################

# # s = {1,2,3,4,5,5,6} # Set doesn't have the duplicate elements also set cannot be accessed with the index values.
# # # Set also does not support duplication and fully unordered. Also set is semi hetrogenous, string, number, tuples.
# # # Set is mutable and you can edit or change the value of the sets.
# # print(s) 

# # a = 12
# # b = hash(a)
# # print(b)

# # s = {"hello",1,2,3,4,5,6,6,6,7,8,9}

# # for i in s:
# #     print(i)

# # Set Methods.
# # s.add(786)
# # print(s)
# # s.pop()
# # print(s)



# # ########## Union (Combining both the sets) #################
# # a = {1,2,3,4,5,6,7}
# # b = {6,7,8,9,10,11,12}
# # union1 = a|b  # combining both the sets # union = a.union(b) # or you can write like this union = a|b
# # print(union1)

# # ########## Intersection ###########
# # a = {1,2,3,4,5,6,7}
# # b = {6,7,8,9,10,11,12}
# # intersection = a.intersection(b) # Intersection are the common in both the sets of a & b.
# # print(a|b)
# # print(intersection) # or write a&b
# # print(a&b)

# # ######### Difference in both the sets #######
# # a = {1,2,3,4,5,6,7,8}
# # b = {6,7,8,9,10,11,12}
# # diff1 = a.difference(b) # or diff1 = a-b
# # diff2 = b.difference(a) # or diff2 = b-a
# # print(diff1)  # print(a-b)
# # print(diff2)  # print(b-a)
# # ######### Symmetric Difference in both the Sets #########
# # a = {1,2,3,4,5,6,7,8}
# # b = {6,7,8,9,10,11,12}

# # s = b.symmetric_difference(a) # a^b
# # print(s)

# ################################################# Dictionary Data Type #############################################
# # Dictionary are mutable, ordered and hetrogenous in the nature.

# # d = {10:100, 20:200, 30:300}
# # # to access the dictionary keys
# # print(d[10])
# # print(d[20])
# # print(d[30])
# # d[10] = 1000 #Updating the key value
# # print(d[10])
# # print(d) # we can update the values but we cannot update the keys in the dictionary
# # d.update({50:500}) # Updated a new value and key pair in the dictionary
# # d[60] = 600 # Creating the new key and value this way also
# # print(d)
# # del d[30]
# # print(d)

# ######### Traversing on the dictionary ########

# # d = {10:100, 20:200, 30:300, 40:400, 50:500, 60:600}

# # for i in d:
# #     print(i) # with i we can access directly the keys of the dictionary.
# #     print(d[i]) # with d[i] we can directly access the values of the dictionary.
    
# # for i in d.values():
# #     print(i)
    
# # for i in d.keys():
# #     print(i)
    
# # # help(dict) # to check the dictionary methods

# # # d.clear()
# # # print(d) 

# # # a = [1,2,3,4,5,6]

# # # b = a
# # # b[0] = 100
# # # print(b)
# # # print(a) # this process is called deep copy



# # d = {10:100, 20:200, 30:300, 40:400, 50:500, 60:600}

# # d2 = d.copy() # By using this function .copy() we make sure the two diff dictionaries doesn't get copy.
# # d2[40] = 444
# # print(d2)
# # print(d)

# # print(d.items())

# # Merging both the dictionaries d1 and d2.
# d1 = {10:100, 20:200, 30:300, 40:444}
# d2 = {40:400, 50:500, 60:600}
# for i in d2:
#     print(d2[i])
#     d1[i] = d2[i]
# print(d1) # We are merging two dictionaries.

# a = [1,1,1,2,2,3,4,4,4,4,4,4,5,5,5,6,7,89,9,9,9,9,9]

# dict = {}
# for i in a:
#     if i in dict.keys():
#         dict[i] += 1
#     else:
#         dict[i] = 1
# print(dict)


# Question 3 combining the two dictionaries and sum up?

# d1 = {10:100,20:200,30:300,40:400}
# d2 = {40:444,50:500,60:600,70:700}

# for i in d2:
#     if i in d1.keys():
#         d1[i] += d2[i]
#     else:
#         d1[i] = d2[i]
# print(d1)


# dict1 = {10:100,20:200,30:300,40:400,50:500}
# dict2 = {30:300,40:400,50:500,60:600,70:700}
# for i in dict1:
#     if i in dict2.keys():
#         dict2[i] += dict1[i]
#     else:
#         dict2[i] = dict1[i]
# print(dict2)

