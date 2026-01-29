import json
import xml.etree.ElementTree as ET

with open("employees.json", "r") as f:
    data = json.load(f)

root = ET.Element("employees")

for emp in data:
    e = ET.SubElement(root, "employee", {"id": str(emp["id"])})
    ET.SubElement(e, "name").text = emp["name"]
    ET.SubElement(e, "department").text = emp["department"]

tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write("employees.xml", encoding="utf-8", xml_declaration=True)
print("employees.xml created")

tree = ET.parse("employees.xml")
root = tree.getroot()

ai_employees = []

for emp in root.findall("employee"):
    dept = emp.find("department").text
    if dept == "AI":
        ai_employees.append({
            "id": int(emp.get("id")),
            "name": emp.find("name").text,
            "department": dept
        })

with open("employees_ai.json", "w") as f:
    json.dump(ai_employees, f, indent=4)
print("employees_ai.json created")
