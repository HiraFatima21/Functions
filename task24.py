def min_max (num):
    small= num[0]
    large= num[0]
    for number in num:
        if number <small:
         small=number
        if number>large:
         large=number    

    return small,large

print(min_max([45, 12, 78, 3, 56])) 
small,large  = min_max([45, 12, 78, 3, 56]) 