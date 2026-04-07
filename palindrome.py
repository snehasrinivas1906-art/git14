#write a code to check given word is palidrome or not 
word=input("Enter word:")
if(word==word[::-1]):
	print("is palindrome")
else:
	print("not palindrome")
