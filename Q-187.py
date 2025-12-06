
import json
data={
    "site":"Bangalore",
    "device":12
}
clean_data={k.lower():v for k,v in data.items()}
with open("clean.json","w") as f:
    json.dump(clean_data,f,indent=2)
print("converted json",clean_data)

