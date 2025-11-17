from functools import reduce
from operator import itemgetter

#sorting
words = ["apple","banana","pie","stegosaurus"]
sorted_words = sorted(words)
print(sorted_words)

users = [{"name":"michael","email":"michael@gmail.com","age":23},
         {"name":"josh","email":"josh@gmail.com","age":24},
         {"name":"josh","email":"josh@gmail.com","age":24}]

sorted_users = sorted(users, key=lambda x : x["name"])
print(sorted_users)
sorted_users = sorted(users, key=itemgetter("age"), reverse=True)
print(sorted_users)

#filtering
filtered_users = list(filter(lambda x: x['name']=='michael',users))
print(filtered_users)

age_at_agi_users = list(map(lambda x: {**x,"age":x["age"]+5},users))
print(age_at_agi_users)

first_even_age = next((user for user in users if user["age"]%2==0),None)
print(first_even_age)

#existence
has_even_age = any(user["age"]%2 for user in users)
print(has_even_age)

#universal
all_even_age = all(user['age']%2==0 for user in users)
print(all_even_age)

#print(list(set(users)))
#detect duplicate dicts
seen = set()
unique = []
for u in users:
    # frozenset makes the dict hashable
    marker = frozenset(u.items())
    if marker not in seen:
        seen.add(marker)
        unique.append(u)

print(unique)


#reduce
nums = [1,2,2,3,3,5,7]
sum_nums = reduce(lambda a, b:a+b,nums,2)
print(sum_nums)

#reverse
print(nums[::-1])

#counter
C

#count
frequency = {}
for n in nums:
    frequency[n] = frequency.get(n,0)+1
print(frequency)