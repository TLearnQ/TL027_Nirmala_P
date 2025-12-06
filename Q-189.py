
import random, time
def api(req):
    return {"ok": random.random() > 0.4, "data": req["data"]}
req = {"method": "GET","endpoint":"/users","data":{"id":101}}
log, out = [], []
for i in range(1,4):
    r = api(req)
    log.append(f"try {i}: {r}")
    if r["ok"]:
        out.append(r["data"])
        break
    time.sleep(i)  
log.append(f"done: {out}")
print(out)
print(*log, sep="\n")