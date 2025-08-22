vowels = "aeiou"
count = 0
#check_vowels = input("check_vowel").lower()
def count_vowels(text):
	count = 0
	for char in text.lower():
		if char in vowels:
			count +=1
	return count
print(count_vowels("Python is fun"))
	#print(char)
