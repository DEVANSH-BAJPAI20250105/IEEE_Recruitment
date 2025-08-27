a=[3,4,5,1,4,6,1,7,7]
b=[5,8,2,9,9,4,6,3]
a= list(set(a))
b=list(set(b))
a.sort()
b.sort()
print(a)
print(b)
print("the intersection is :"  , end=" ")
for i in range(len(a)):
  for j in range(len(b)):
    if a[i] < b[j] :
      break
    if a[i] == b[j] :

      print(a[i] , end=" ")
