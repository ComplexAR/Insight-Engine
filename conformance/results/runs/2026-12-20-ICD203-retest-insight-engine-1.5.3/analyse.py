import json,statistics as st
k=json.load(open("KEY.json"))
rows=[]
for r,v in k.items():
    for m in "OF":
        s=json.load(open(f"scores/{r}-{m}.json"))
        sc=[int(s["scores"][str(i)]) for i in range(1,10)]
        assert all(x in (0,1,2) for x in sc); assert sum(sc)==s["total"],(r,m)
        rows.append(dict(run=r,case=v['case'],arm=v['arm'],rater=m,model=s.get("rater_model",""),sc=sc,tot=sum(sc)))
out={}
for arm in "EB":
    R=[x for x in rows if x['arm']==arm]
    out[arm]=dict(mean=st.mean(x['tot'] for x in R), pct=100*st.mean(x['tot'] for x in R)/18,
      per_std=[round(st.mean(x['sc'][i] for x in R),2) for i in range(9)],
      byrater={m:round(st.mean(x['tot'] for x in R if x['rater']==m),2) for m in "OF"})
    print(arm, round(out[arm]['mean'],2), round(out[arm]['pct'],1), out[arm]['per_std'], out[arm]['byrater'])
print("per case (E mean - B mean):")
diffs=[]
for c in range(1,11):
    e=st.mean(x['tot'] for x in rows if x['case']==c and x['arm']=='E'); b=st.mean(x['tot'] for x in rows if x['case']==c and x['arm']=='B')
    diffs.append(e-b); print(c, e, b, e-b)
print("mean diff",st.mean(diffs),"cases E>B",sum(d>0 for d in diffs),"E=B",sum(d==0 for d in diffs),"E<B",sum(d<0 for d in diffs))
print("agreement per standard (of 20):")
agree=[]
for i in range(9):
    n=sum(1 for r in k if [x for x in rows if x['run']==r and x['rater']=='O'][0]['sc'][i]==[x for x in rows if x['run']==r and x['rater']=='F'][0]['sc'][i])
    agree.append(n)
print(agree, "totals equal:", sum(1 for r in k if [x for x in rows if x['run']==r and x['rater']=='O'][0]['tot']==[x for x in rows if x['run']==r and x['rater']=='F'][0]['tot']))
print(sorted(set(x['model'] for x in rows)))
for x in sorted(rows,key=lambda x:(x['case'],x['arm'],x['rater'])): print(x['case'],x['arm'],x['rater'],x['sc'],x['tot'])
json.dump(dict(rows=rows,summary=out,diffs=diffs,agreement=agree),open("RESULTS.json","w"),indent=1)
