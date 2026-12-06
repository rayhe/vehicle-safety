import json, urllib.request, urllib.parse, time
from concurrent.futures import ThreadPoolExecutor
BASE="https://api.nhtsa.gov/recalls/recallsByVehicle"
# (make, model) pairs for the 23 sweep campaigns, modelYear=2026
QUERIES=[
 ("ford","bronco sport"),("ford","escape"),("ford","explorer"),("ford","transit"),
 ("ford","mustang"),("lincoln","nautilus"),("lincoln","navigator"),
 ("jeep","compass"),("ram","promaster"),("bmw","m3"),("bmw","m4"),
 ("rivian","r1s"),("rivian","r1t"),("zeekr","rt"),("ic bus","evsb"),
 ("grand design","lineage"),("grand design","momentum"),("brinkley","model i"),
 ("entegra","anthem"),("entegra","aspire"),("kme","severe service"),("kme","panther"),
 ("spartan","metrostar"),("spartan","gladiator"),("tiffin","cornerstone"),("tiffin","zephyr"),
 ("medix","type ii ambulance"),("blue bird","all american"),("blue bird","vision"),
 ("ford","f-150"),("ford","expedition"),
]
def q(args):
    make,model=args
    url=BASE+"?"+urllib.parse.urlencode({"make":make,"model":model,"modelYear":2026})
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"vehicle-safety-census/1664"})
        with urllib.request.urlopen(req,timeout=30) as r:
            return (make,model,json.load(r).get("results",[]) or [])
    except urllib.error.HTTPError as e:
        return (make,model,[] if e.code in (400,404) else "ERR"+str(e))
    except Exception as e:
        return (make,model,"ERR"+str(e))
def inwin(ds):
    try:
        dd,mm,yyyy=ds.split("/")
        if yyyy!="2026": return False
        if mm=="11": return 21<=int(dd)<=30
        if mm=="12": return 1<=int(dd)<=5
        return False
    except Exception: return False
found={}
with ThreadPoolExecutor(max_workers=15) as ex:
    for make,model,rows in ex.map(q,QUERIES):
        if isinstance(rows,str):
            print(f"FAIL {make}/{model}: {rows}",flush=True); continue
        for r in rows:
            cn=r.get("NHTSACampaignNumber","")
            if cn.startswith("26V") and inwin(r.get("ReportReceivedDate","")):
                found.setdefault(cn,{"campaign":cn,"date":r.get("ReportReceivedDate"),
                    "component":r.get("Component"),"summary":r.get("Summary"),
                    "ota":r.get("overTheAirUpdate"),"park_it":r.get("parkIt"),
                    "park_outside":r.get("parkOutSide"),"via":f"{make}/{model}"})
for cn in sorted(found):
    f=found[cn]
    print(cn,f["date"],f["component"],"|", (f["summary"] or "")[:100],"| via",f["via"],"| park_it:",f["park_it"],"park_out:",f["park_outside"],"ota:",f["ota"])
print("TOTAL 2026-touching in-window campaigns:",len(found))
json.dump(found,open("/tmp/census1664-2026.json","w"),indent=1)
