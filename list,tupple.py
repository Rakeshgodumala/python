# marks = [60, 47, 83.5, 69, 38, 59, 71]
# print(len(marks))


# # string slicing
# str =[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# print(str[0:20:2])

# odd = [7,4, 12,8]
# # odd[0]=1
# # odd[1:4] = [89,15,5]
# odd.sort()
# print(odd)


# num = [ 2,4,6,1,18,24,12,13]
# print(num[::-1])
# print(num.reverse())




# lst = [4,2,5,7,3,7,1,0,-2,-4,88]
# lst.sort()
# print(lst) 

# lst.sort(reverse=True)
# print(lst)


# lst.append("i")
# print(lst)


# lst.insert(1,5)
# lst.insert(2,"p")
# print(lst)










# str = [4,24,4,5,4,34,1,4,4,3,4,4,12,4]
# sli = str[1:5]
# print(sli)

# str = "abcdef"
# print(str[-3:-1])
# print(str)

#list slicing
# marks = [20, 55, 44,24]
# print(marks[0:len(marks)])


# list = [4, 7, 1, 2, 8]
# print(list.append(6))
# print(list)


# print(list.sort())
# print(list)

# print(list.reverse())                                                  /[8, 2, 1, 7, 4]
# print(list)

# print(list.sort(reverse=True))
# print(list)                                                                       /[8, 7, 4, 2, 1]










# marks = [2,3,5,6,7,11,4,5,6,7]
# for mark in marks:
#     if mark%2==0:
#         print("even num", mark)
#     else:
#         print("odd num", mark)
 



#*************************************************************tupple***************************************

# num = (1, 5, 7,9)
# print(type(num), num)


# tup = (1,)
# print(type(tup),tup)                                ********      #<class 'tuple'> (1,)



# tup = (1)
# print(type(tup),tup)                                ******      #<class 'int'> (1)


# a = (1, 5, 7,3,6)
# print(a[1:len(a)])                                  #   (5, 7, 3, 6)

# tup = (3, 6, 9, 2, 5)                                  #3   index(2) here 2 is present at index 3   3=0  6=1   9=2  2=3rd index
# print(tup.index(2))

# tup = (3, 6, 9, 2, 5)     
# print(tup.index(9))                                           # 2                   










# import json
# # some JSON:
# x =  '{ "name":"John", "age":30, "city":"New York"}'
# # parse x:
# y = json.loads(x)
# # the result is a Python dictionary:
# print(y["age"])