import yaml

with open('test.yml', 'r')as file:
    dta = yaml.safe_load(file)

# print all books
print('=== Books ===')
for book in dta['books']:
    print(f"ID: {book[ 'id']}")
    print(f"Title: {book['title']}")
    print(f"Description: {book['description']}")
    print(f"Category: {','.join(book['category']) if isinstance(book['category'], list) else book['category']}")
    print(f"Price: KES {book['price']}")
    print("-" * 40)

#print contets of my shelf
print('===MyShelf===')
for item in dta['MyShelf']:
    print(f"ID: {item[ 'id']}")
    print(f"Title: {item['title']}")
    print(f"Description: {item['description']}")
    print(f"Category: {','.join(item['category']) if isinstance(item['category'], list) else item['category']}")
    print(f"Price: KES {item['price']}")
    print("-" * 40)