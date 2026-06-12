websites = [
    "Google",
    "YouTube",
    "GitHub",
    "Wikipedia",
    "Reddit"
]

found = False

search = input("Search: ")


for site in websites:
    if site.lower() == search.lower():
        found = True

if found:
    print("Found:", search)
else:
    print("Not Found")
