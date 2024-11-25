import json
import requests
import time
with open("dataf.json","r") as dataf:
    data = json.load(dataf)

totaldata = {}

for key in data.keys():
    resp = requests.get(url="https://store.steampowered.com/api/appdetails",params={"appids":key})
    newdata = resp.json()
    print("troll")
    time.sleep(50)
