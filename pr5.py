data = ["salom", "dastur", 2.5, "yordam", 34, "kitob"]

lugat = {
    "salom": "hello",
    "dastur": "program",
    "yordam": "help",
    "kitob": "book"
}

natija = {}
for x in data:
    if isinstance(x, str) and x in lugat:
        natija[x] = lugat[x]

print(natija)
