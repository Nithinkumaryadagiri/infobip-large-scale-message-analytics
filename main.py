from collections import defaultdict
def percentile(values,p):
    if not values: return 0
    s=sorted(values); i=min(len(s)-1,max(0,int(round(p/100*(len(s)-1))))); return s[i]
def summarise(rows):
    groups=defaultdict(list)
    for r in rows: groups[(r["channel"],r["country"])].append(r)
    out={}
    for k,rs in groups.items():
        delivered=sum(r["status"]=="delivered" for r in rs)
        out[k]={"volume":len(rs),"delivery_rate":round(delivered/len(rs),3),"p95_latency_ms":percentile([r["latency_ms"] for r in rs],95)}
    return out
def alerts(summary,min_rate=0.95,max_p95=2000):
    return [k for k,v in summary.items() if v["delivery_rate"]<min_rate or v["p95_latency_ms"]>max_p95]
if __name__=="__main__":
    rows=[{"channel":"sms","country":"HR","status":"delivered","latency_ms":300},{"channel":"sms","country":"HR","status":"failed","latency_ms":4000},{"channel":"whatsapp","country":"DE","status":"delivered","latency_ms":500}]
    s=summarise(rows); print(s); print("alerts",alerts(s))
