import numpy as np, pandas as pd
rng=np.random.default_rng(42)
import os
out=os.path.dirname(os.path.abspath(__file__))
os.makedirs(out+"/clean_data",exist_ok=True)
dates=pd.date_range("2022-01-07","2027-12-31",freq="W-FRI")
n=len(dates); woy=dates.isocalendar().week.to_numpy(int); t=np.arange(n)/52
hol=np.isin(woy,[6,36,47,52])
season=1+0.08*np.sin(2*np.pi*(woy-10)/52)+np.where(woy==47,.30,0)+np.where(np.isin(woy,[50,51]),.35,0)+np.where(hol,.05,0)
temp=60+22*np.sin(2*np.pi*(woy-16)/52); fuel=3.4+.05*t; cpi=100*1.04**t; unemp=6.5-.15*t
sales=[]; fc=[]
for s in range(1,11):
    sf=rng.uniform(.6,1.5)
    for d in range(1,11):
        base=rng.uniform(5000,40000)*sf
        w=base*season*(1+.04*t)*rng.normal(1,.07,n)
        pred=w*rng.normal(1,.06,n)
        w=w.round(2); pred=pred.round(2)
        sales.append(pd.DataFrame({"Store":s,"Dept":d,"Date":dates.strftime("%d-%m-%Y"),"Weekly_Sales":w,"IsHoliday":hol,
          "Temperature":(temp+rng.normal(0,4,n)).round(2),"Fuel_Price":(fuel+rng.normal(0,.08,n)).round(3),
          "CPI":cpi.round(3),"Unemployment":unemp.round(3),"Data_Type":"SYNTHETIC"}))
        fc.append(pd.DataFrame({"Date":dates.strftime("%Y-%m-%d"),"Store":s,"Dept":d,"Actual_Sales":w,"Predicted_Sales":pred,
          "Error":(w-pred).round(2),"Abs_Percent_Error":(np.abs(w-pred)/w*100).round(4),"Data_Type":"SYNTHETIC"}))
pd.concat(sales).to_csv(out+"/clean_data/clean_data.csv",index=False)
f=pd.concat(fc); f.to_csv(out+"/forecast_output.csv",index=False)
print(len(f),f.Date.min(),f.Date.max(),f.Abs_Percent_Error.mean())
