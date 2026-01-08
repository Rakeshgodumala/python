# x = "Pymthon"
# # x=len(x)
# # print(len(x),x)

# y = "Coujrses"
# y=len(y)
# print(y)


# xyz = "Algebra"
# print(len(xyz), xyz, sep ="__")


# w =  "Algebra"
# print(len(w), "sub:",w)



# z = x + y

# print(len(z), z)




# str1 = "Arvind"
# str2 = "Arvuysdund"
# str3 = str1 + str2
# print(len(str3), str3)   

# print(len(str1), str1)
# print(len(str2), str2)



# x = "google"
# y = "microsoft"
# print(x + " " + y)


# str1 = "Apna_college"
# print(len(str1),str1[1])



# xyz = "Akj"
# pqr = "wruu"
# print(len(xyz) , xyz + " "+ pqr , sep ="--")


# slicing***********************


# str1 = "SIKDFUI"
# print(str1[3])

# str2 = 'Omega College'
# print(str2[3:len(str2)])               ga College
 
# str3 = " Beetroots"
# print(str3[-4:-1])                        # oot
# print(str3[-4:len(str3)])                     #  oots


# str5 = "ARVIND COLLEGE"
# print(str5[1:8])              RVIND C



# x = "Learning Python"
# print(x[2:len(x)])




# #endswith*********************

# str = "Sundar Pichai"
# print(str.endswith("chai"))                                 #True

# Capitalize**********

# str1 = "i am working at microsoft"
# # str = str1.capitalize()                                         #I am working at microsoft
# print(str1.capitalize())
# # print(str)                                                   #   I am working at microsoft



# str = "I am learning Python programming."
#str.replace******

# print(str.replace("learning", "Practicing"))           #I am practicing Python programming.
# print(str.replace("r", "s"))                       #I am leasning Python psogsamming.
# print(str.replace("I", "You"))

#str.find******
# print(str.find("python"))     # -1 because not mentioned python it's mentioned Python in str
# print(str.find("Python"))                    # 14  index 
# print(str.find("m"))        # 3  which is m twice but which is in accending first that select
# print(str.find("m"))

# count ************
# str = "I am from Mumbai from Veer Savarakar Antic School"
# print(str.count("from"))                           #2 times repeat word from
# print(str.count("a"))                                #6 times repeat letter a
# print(str.count("from"))

# txt = "565543"
# x = txt.isnumeric() 
# print(x)                                                  True

# txt = "CompanyX&quot"
# x = txt.isalpha()                                 False
# print(x)


# txt = "banana"
# x = txt.center(15)
# print(x)                               #.....banana.....

# txt = "    "
# # x = txt.isspace()
# print(x)
                                                                     #both are True
# txt = "Hello, And Welcome To My World!"
# x = txt.istitle()
# # print(x)

# txt = "THIS IS NOW!"
# x = txt.isupper()
# print(x)



# name = input("Enter your name:")
# print("length your name:", len(name))


 


# str = "I am $ used in Usa Country dollor$ $"
# print(str.count("$"))                                               #3




# marks = 95
# if(marks >= 90):
#     print("Grade","A")
# elif(marks >= 80):
#     print("Grade","B")
# elif(marks > 80):
#     print("Grade","C")
# elif(marks >= 70):
#     print("Grade","C")
# elif(marks > 70):
#     print("Grade","D")
# else:
#     print("Failed")



# light = "red"

# if(light == "red"):
#   print("stop")
# elif(light == "yellow"):
#     print("look")
# elif(light == "green"):
#     print("go")
# else:
#     print("break")


# age = 10
# if(age >=18):
#     print("can vote")
# else:
#     print("can't vote")





# age = 10
# if(age >= 18):
#   print("You are eligible to vote:", age)
# else:
#   print("You are not eligible to vote:", age)









# practice for EXAM

# str="THis is K FEJEFIWL EWDIJJEW"
# print(str.swapcase())





# x = "Nareshit"
# y = "NARESHIT"
# print(x<y)




# x = 5
# def fun():
#     print(x)
#     x = 10
# func()



x = 5

def fun():
    global x
    print(x)
    x = 10

fun()
print(x)

# async def coro():
#    print("Start")
#    await asyncio.sleep(1)
#    print("End")
# async def main():
#   await asyncio.gather(coro(), coro())
# asyncio.run(main())




# class Parent:
#     def _init_(self):
#         self.x = 1
# class Child(Parent):
#     def _init_(self):
#         super().init_()
#         self.y = 2
# c = Child()
# print(c.x, c.y)