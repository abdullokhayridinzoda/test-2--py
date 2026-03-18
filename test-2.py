# def prime(n):
#     if n<10:
#         return 'true'
#     else:
#         return 'false'

# print(prime(7))
# print(prime(10))

#------------------------------------------------------

# def prime(n):
#      m=n[::-1]
#      if n==m:
#           return 'true'
#      else:
#           return 'false'
    
# print(prime('level'))

#------------------------------------------------------

# def n(a):
#     summ=1
#     for i in a:
#         summ*=i
#     return summ
# a=[2,3,4]
# print(n(a))

#------------------------------------------------------

# def n(a):
#     return sum(a)
# a=[1,2,3,4]
# print(n(a))

#------------------------------------------------------

# def make():
#     n=0
#     def col(m):
#         nonlocal n
#         n+=m
#         return n
#     return col

# add = make()

# print(add(5))   
# print(add(3))   
# print(add(10))  

#------------------------------------------------------

# def n(a):
#     if a==1:
#         return a
#     return a * n(a-1)
# print(n(5))

#------------------------------------------------------

# def a(n):
#     return n.count(' ')

# print(a("Python is fun"))

#  Замыкание это когда функсия находится  в нутри фуексии