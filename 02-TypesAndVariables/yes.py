# def f(n1,n2,n3):
#     return bool(n1 != n2 and n1 != n3 and n2 != n3)

# if __name__ == '__main__':
#     print(f(4,8,4))





# def f(card_number):
#     masked = ''
#     for i in range(len(card_number)):
#         if i < 2 or i >= len(card_number) - 4 :
#             masked += card_number[i]
#         else:
#             masked += '*'
#     return masked

# print(f("5290312400019022"))

# def f(binary_number):
#     for char in str(binary_number):
#         if char != '0' and char != '1':
#             return False
#     return True
# if __name__ == '__main__':
#     print(f('10100101b0'))

# def f(number, even):
#     sum_dig = 0
#     for char in str(number):
#         if even == True and int(char) % 2 == 0:
#             sum_dig += int(char)
#         elif even == False and int(char) %2  != 0:
#             sum_dig +=int(char)
#     return sum_dig


# print(f('3245', False))



# def f(hours, minutes, seconds):
#     return hours * 60 == minutes and minutes * 60 == seconds

# print(f(2, 120, 7200))


# def f(sizes):
#     count_S = 0
#     count_M = 0
#     count_L = 0
#     for char in sizes.split(','):
#         if char == "S":
#             count_S +=1
#         elif char == "M":
#             count_M +=1
#         elif char == 'L':
#             count_L +=1
#     if count_S < count_M and count_S < count_L:
#         return "S"
#     elif count_M < count_S and count_M < count_L:
#         return "M"
#     elif count_L < count_S and count_L < count_M:
#         return "L"
#     elif count_S == count_M or count_S == count_L:
#         return "S"
#     elif count_M == count_L:
#         return 'M'

# print(f('L, S, L, M,L,S,S,L'))

#def f(amount_to_pay):
    # coin5 = amount_to_pay // 5 
    # remain = amount_to_pay % 5

    # coin2 = remain // 2
    # remain2  = remain % 2 



    





    # return coin5 + coin2 + coin1

# print(f(23))


        


