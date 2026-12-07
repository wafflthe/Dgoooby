# ENTIRE DOC IS FOR TESTING, IGNORE THIS
import requests, json

#response = requests.get("http://100.117.106.83:8096")
#print(response.status_code)
print()
#print(response.headers)
print()
#print(response.text)

with open("ctdowns.json", "r", encoding="utf-8") as file:
    data = json.load(file)

ctdn = []
for i in range(len(data)):
    ctdn.append(data[i])

print(ctdn[0]["Name"])
print(len(data))

with open("ctdowns.json", "r", encoding="utf-8") as file:
    data = json.load(file)
for i in range(len(data)):
    if(data[i]["Days"] == 0):
        print(f"{data[i]["Name"]} TODAY!!!!")
        del data[i]
    else:
        print(f"{data[i]["Days"]} days till {data[i]["Name"]}")
        data[i]["Days"] -= 1

#saves updated -= 1 to ctdown
with open("ctdowns.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)