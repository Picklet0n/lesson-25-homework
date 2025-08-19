#The list of numbers
Numbers = [1,3,4,6,3,6,3,6,4737,37,2849,2738,27482,383,64193,]

#Creating a list and using list comprehension to find all odd numbers in "Numbers"
odd = [x for x in Numbers if x %2 != 0]

#Printing the end result
print(odd)
