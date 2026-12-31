nums = [1,2,3,4,5,6] 

evens = [nu for nu in nums if nu % 2 == 0]

odds = [nu for nu in nums if nu%2 != 0]

print(f"{evens}, {odds}")
