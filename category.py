import yaml

def short(text, length=80):
    """Returns a shortened version of the description"""
    return text[:length] + '...' if len(text) > length else text

#load YAML
with open("test.yml","r") as file:
    data = yaml.safe_load(file)

# print books
print("\n  BOOK CATALOG\n")

for i, book in enumerate(data["books"], start=1):
    category = (
        ",".join(book["category"])
        if isinstance(book["category"], list)
        #
        else (book["category"])
    )

    print(f"{i}. {book['title']}")
    print(f" Category: {category}")
    print(f" Price: KES {book['price']}")
    print(f" Summary: {short(book['description'])}")
    print()

# print contents of your shelf
print ("\n BOOK in MY SHELF \n")

for i, book in enumerate(data["MyShelf"], start=1):
    category = (
        ",".join(book["category"])
        if isinstance(book["category"], list)
        else book['category']
    )

    print(f"{i}. {book['title']}")
    print(f" Category: {category}")
    print(f" Price: KES {book['price']}")
    print(f" Summary: {short(book['description'])}")
    print()