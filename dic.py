x={"name":"anu", "age":20, "place": "kochi"}
print(x)
print(type(x))
print(len(x))
for i in x :
    print(i)
for i in x:
    print(x[i])
print(x["place"])
print(x.get("name"))
print(x.keys())
print(x.values())
print(x.items())
print("name" in x)
print("course" not in x)
x["name"]="mirsha"
print(x)
x.update({"name":"mirsha"})
print(x)
a=x.copy()
x.popitem()
print(x)