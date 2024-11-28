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
        try:
            newdata["price"] = {"price":datafrweb["price_overview"]["final"],"curr":datafrweb["price_overview"]["currency"]}
        except TypeError:
            time.sleep(2)
            continue
    newdata["platforms"] = datafrweb["platforms"]
    newdata["categories"] = datafrweb["categories"]
    newdata["genres"] = datafrweb["genres"]
    revresp = requests.get(url="https://store.steampowered.com/appreviews/"+str(key)+"?json=1&filter_offtopic_activity=0&purchase_type=all&filter=all&day_range=365&language=all&review_type=all&cursor=*")
    revdata = revresp.json()["query_summary"]
    newdata["posrev"] = revdata["total_positive"]
    newdata["negrev"] = revdata["total_negative"]
    newdata["totrev"] = revdata["total_reviews"]
    



    totaldata.update({key:newdata})
    time.sleep(2)
