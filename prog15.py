list=[1,"ajay",2,3,5,"seema","doorva"]
# def max(high):
#     for x in list:
#         high=0
#         if type(x)==int:
#             if x>high:
#                 high=x
#             return high

high=max(x for x in list if type(x)==int)

index=list.index(high)

list2=list[:index]
list2=list[index:]

print(list2)