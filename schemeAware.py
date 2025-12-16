import yaml

REQUIRED_FIELDS = {
    "id": int,
    "title": str,
    "category": (str, list),
    "description": str,
    "price": int,
}

def validate_item(item, section_name):
    for field, expected_type in REQUIRED_FIELDS.items():
        if field not in item:
            raise ValueError(
                f"[{section_name}] Missing required field: '{field}' in item with data {item}"
            )
        if not isinstance(item[field], expected_type):
            raise TypeError(
                f"[{section_name}] Field '{field}' should be {expected_type}, "
                f"got {type(item[field])} in item {item}"
            )
        
def short(text, length=80):
    return text[:length] + "..." if len(text) > length else text

#load YAML
with open("test.yml", "r") as file:
    data = yaml.safe_load(file)

#Validate books
for book in data.get("books", []):
    validate_item(book, "books")

for book in data.get("MyShelf", []):
    validate_item(book, "MyShelf")

print('YAML shema validation passed \n')

#print catalog
print('BOOK CATALOG\n')

for i, book in enumerate(data["books"], start=1):
    category = (
        ", ".join(book["category"])
        if isinstance(book["category"], list)
        else book["category"]
    )

    print(f"{i}. {book['title']}")
    print(f"   Category : {category}")
    print(f"   Price    : KES {book['price']}")
    print(f"   Summary  : {short(book['description'])}")
    print()

print("📌 MY SHELF\n")

for i, book in enumerate(data["MyShelf"], start=1):
    category = (
        ", ".join(book["category"])
        if isinstance(book["category"], list)
        else book["category"]
    )

    print(f"{i}. {book['title']}")
    print(f"   Category : {category}")
    print(f"   Price    : KES {book['price']}")
    print(f"   Summary  : {short(book['description'])}")
    print()
