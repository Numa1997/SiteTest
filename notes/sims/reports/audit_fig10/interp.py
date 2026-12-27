# error of what the page shows (cubic through 0.2 s samples + formulas) against the same RK4 sampled every 20 ms
import sys, json, math, numpy as np
sys.path.insert(0,'.')
import wind_turbine as W
W.SAVE=2; W.NT=W.STEPS//2+1
n=np.arange(6001); i=np.clip(n//10-1,0,597); t=n/10-i
wts=[-(t-1)*(t-2)*(t-3)/6, t*(t-2)*(t-3)/2, -t*(t-1)*(t-3)/2, t*(t-1)*(t-2)/6]
def cub(y): return sum(wts[k][:,None]*y[i+k] for k in range(4))
worst={}
def upd(name,arr,info):
    a=np.abs(arr); k=np.unravel_index(np.argmax(a),a.shape); v=float(a[k])
    if v>worst.get(name,(0,None))[0]: worst[name]=(v,(info[0],info[1],float(info[2][k[-1]]),float(info[3][k[-1]]),float(k[0]*0.02) if a.ndim==2 else None))
v0=np.array(W.V0)
for c in range(int(sys.argv[1]),28,4):
    follow=W.RPMS[c] is None
    for kind in W.KINDS:
        nd=1 if kind=='steady' else 40
        dv=np.zeros(1) if kind=='steady' else np.array(W.DV)
        vv,dd=np.repeat(v0,nd),np.tile(dv,101)
        o=W.run_batch(kind,vv,dd,W.RPMS[c],follow)
        info=(W.RPMS[c],kind,vv,dd)
        om,I=o[0],o[1]
        wref=1.0 if follow else W.RPMS[c]*2*math.pi/60
        def v_at(ts):
            return vv[None,:]+dd[None,:]*np.array([W.shape(kind,x) for x in ts])[:,None] if kind!='steady' else np.repeat(vv[None,:],len(ts),0)
        va=v_at(n*0.02)
        if kind=='turb': va=np.maximum(0.5,va)
        def q(col):
            qu=W.COLUMNS[col][2]; return cub(np.round(o[col][::10]/qu)*qu)
        wc=q(0); Ic=q(1)
        def torque(w,I_):
            if follow: return np.minimum(W.TMAX,W.KOPT*w*w)
            v0r=va[0]; tau0=W.tau_aero(np.full(len(vv),wref),v0r)
            dtd=(W.tau_aero(np.full(len(vv),wref+1e-4),vv)-W.tau_aero(np.full(len(vv),wref-1e-4),vv))/2e-4
            Kp=2*W.ZC*W.WN*W.J+dtd; Ki=W.J*W.WN**2
            return np.minimum(W.TMAX,np.maximum(0,tau0+Kp*(w-wref)+Ki*I_))
        tg=torque(wc,Ic); tgt=torque(om,I)
        upd('rpm',(wc-om)*60/(2*math.pi),info)
        upd('I_rad',Ic-I,info)
        upd('tau_gen_kNm',(tg-tgt)/1e3,info)
        upd('P_gen_kW',(tg*wc-tgt*om)/1e3,info)
        upd('theta_deg',np.degrees(q(2)-o[2]),info)
        for col,nm in ((3,'Eg_kWh'),(4,'Ea_kWh')): upd(nm,(q(col)-o[col])/3.6e6,info)
        upd('s_air_m',q(6)-o[6],info)
        upd('rpm_min',(wc.min(0)-om.min(0))*60/(2*math.pi),info)
        upd('rpm_max',(wc.max(0)-om.max(0))*60/(2*math.pi),info)
        upd('Pmax_kW',((tg*wc).max(0)-(tgt*om).max(0))/1e3,info)
        del o,om,I,va,wc,Ic,tg,tgt
    print('done',c,flush=True)
json.dump(worst,open('interp%s.json'%sys.argv[1],'w'))
