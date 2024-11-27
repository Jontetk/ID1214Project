import json
import requests
import time
from collections import defaultdict
with open("dataf.json","r") as dataf:
    datafrfile = json.load(dataf)

totaldata = {}

for key,values in datafrfile.items():
    resp = requests.get(url="https://store.steampowered.com/api/appdetails",params={"appids":key})
    datafrweb = defaultdict(lambda:None)
    datafrweb.update(resp.json()[key]["data"])
    newdata = {"name":values["name"]}
    owns = values["owners"].split(" .. ")
    for i in range(0,len(owns)):
       owns[i] = int(owns[i].replace(",",""))
    newdata["awgown"] = (owns[0]+owns[1])/2
    newdata["isfree"] = datafrweb["is_free"]
    newdata["dlc"] = datafrweb["dlc"]
    newdata["suplang"] = datafrweb["supported_languages"]
    if newdata["isfree"]:
        newdata["price"] = {"price":0,"curr":"EUR"}
    else:
        newdata["price"] = {"price":datafrweb["price_overview"]["final"],"curr":datafrweb["price_overview"]["currency"]}
    newdata["platforms"] = datafrweb["platforms"]
    newdata["categories"] = datafrweb["categories"]
    newdata["genres"] = datafrweb["genres"]
    totaldata.update({key:newdata})
    time.sleep(5)
