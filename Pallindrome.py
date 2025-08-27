def palindrome(word):
  length= len(word)
  for i in range (length // 2):
    if word[i] != word[length -1 -i] :
      return False
  return True








words = input("input a paragraph : ")
a=0
low = words.split()
for i in range(len(low)):
  if palindrome(low[i]):
    print (low[i] , end =" ")
    a=a+1

print ("")
print (a)


