from collections import Counter, defaultdict

nums = [1,2,3,4,5,5]
squares = {n:n**2 for n in nums}
print(squares)

a = {"bob":10, "alice":5}
b = {"chris":6,"michael":7}
print(a | b)
print({**a,**b})

a_inverted = {v:k for k,v in a.items()}
print(a_inverted)

#default values
data = a.get("bob",0)

#counter
words =["bar","bar","foo","foo"]
counts = Counter(words)

#grouping
records = [("michael",23),("amir",18),
           ("simon",24),("michael",14)]
grouped={}

for k,v in records:
    grouped.setdefault(k,[]).append(v)
print(grouped)

grouped_2 = defaultdict(list)
for k,v in records:
    grouped[k].append(v)
print(grouped_2)

#sorting values
d = {"huel":10,"tea":14,"soda":12}
sorted_drinks =dict(sorted(d.items(), 
     key=lambda x: x[1], reverse=True))
print(d.items())
print(sorted_drinks)

#filtering
filtered_dict = {k:v for k,v in d.items() if v!=10}
print(filtered_dict)

#zip
prizes = [250,150,50]
teams = ['a','b','c']
print(dict(zip(prizes, teams)))

#flatten 
users = [
    {"id": 1, "name": "a"},
    {"id": 2, "name": "b"}
]
flat = {u["id"]: u["name"] for u in users}

first_key = next(iter(d))
print(first_key)

second_key = list(d)[1]

#nested dict
matrix = defaultdict(dict)
matrix['r1']['c1']=5
print(matrix)