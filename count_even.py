even_list = [1, 2, 3, 4, 6]
count = 0
def count_even(even):
	count = 0
	for i in even_list:
		if i % 2 ==0:
			count +=1
	return count
print(count_even("even_list"))
