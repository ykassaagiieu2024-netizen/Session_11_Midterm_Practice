d = {} # empty dictionary
print(d, type(d))
d = {"yes":"si", "no":"no", "one":"uno", "two":"dos", "three":"tres"}
print(d, type(d))

print(f"in spanish yes is: {d['yes']}")

key = "three"
print(f"in spanish {key} is: {d[key]}")

for k in d:
    print(k, d[k])

print(len(d))

# We can delete stuff from a dictionary

del(d["three"])
print(d)
print(len(d))