import requests
import time
import json

url = "https://steamspy.com/api.php"
params = {"request":"all",
          "page":1}

resp = requests.get(url=url,params=params)
data = {}
while resp.status_code != 500:
    data.update(resp.json())
    params["page"] += 1
    print(params["page"])
    resp = requests.get(url=url,params=params)
    time.sleep(0.41)

with open("dataf.json","w") as datafile:
    json.dump(data,datafile,indent=2)
