import xml.etree.ElementTree as ET

tree = ET.parse('library.xml')
root = tree.getroot()

for book in root.findall('book'):
    title = book.find('title').text
    year = book.find('year').text
    print(f"{title} ({year})")

title = input("Enter new book title: ")
author = input("Enter author name: ")
year = input("Enter publication year: ")

new_id = str(len(root.findall('book')) + 1)
new_book = ET.SubElement(root, 'book', {'id': new_id})
ET.SubElement(new_book, 'title').text = title
ET.SubElement(new_book, 'author').text = author
ET.SubElement(new_book, 'year').text = year

for book in root.findall('book'):
    y = book.find('year')
    if int(y.text) < 2022:
        y.text = '2023'

for book in root.findall('book'):
    t = book.find('title')
    if 'beginner' in t.text.lower():
        root.remove(book)

ET.indent(tree, space="  ")
tree.write('updated_library.xml', encoding='utf-8', xml_declaration=True)
print("Updated XML saved as updated_library.xml")
