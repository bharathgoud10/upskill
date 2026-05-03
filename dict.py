dict1 = {"name": "sai", "id": 1, "age": 25, "city": ["Hyderabad","Mumbai","Bangalore"],"country": {"India": "Delhi", "USA": "Washington DC"}}

print(dict1.get('name'))  
#sai
print(dict1["name"])
#sai
print(dict1.get('city')[0])
#Hyderabad
print(dict1['city'][1])
#Mumbai
print(dict1.get('country')['India'])
#Delhi