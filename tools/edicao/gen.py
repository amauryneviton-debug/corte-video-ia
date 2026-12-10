import json,re
segs=[(0.28,1.07,"Você sabe muito..."),(1.88,3.63,"mas ninguém te enxerga como autoridade."),(4.05,5.50,"E o problema não é conhecimento, né?"),(6.50,6.72,"Olha:"),(7.20,9.74,"são três coisas que travam quase todo especialista."),(10.34,11.81,"Primeira: você fala de tudo."),(12.43,15.41,"Quando o seu perfil serve para todo mundo, ele não é a primeira escolha de ninguém."),(15.88,17.14,"Escolha um problema, de um público,"),(17.63,18.10,"e repita.")]
states=[]
for (a,b,t) in segs:
    words=[w for w in t.split() if w.strip('.')!='']
    clean=[re.sub(r'[.,:…]+$','',w).upper() for w in words]
    wt=[len(w)+2 for w in clean]; tot=sum(wt); cur=a; times=[]
    for w in wt:
        d=(b-a)*w/tot; times.append((cur,cur+d)); cur+=d
    groups=[list(range(i,min(i+3,len(clean)))) for i in range(0,len(clean),3)]
    for g in groups:
        for k in g:
            s=times[k][0]; e=times[k+1][0] if k+1<len(times) else b+0.15
            states.append({"words":[clean[j] for j in g],"hi":g.index(k),"s":round(s,3),"e":round(e,3)})
json.dump(states,open('build/states.json','w'),ensure_ascii=False,indent=1)
print(len(states))
