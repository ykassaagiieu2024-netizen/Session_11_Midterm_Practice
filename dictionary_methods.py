d = {} # empty dictionary
print(dir(d))
d = {"yes":"si", "no":"no", "one":"uno", "two":"dos", "three":"tres"}
print(d)

key = "yes"
if key in d:
    print(d[key])
else:
    print(key, "is not defined")
# exactly the same as
print(d.get(key, "Undefined"))
print(d.get(key)) # by default get returns none if not found
print(d)