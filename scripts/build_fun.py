#!/usr/bin/env python3
"""Precompute six-degrees stats + fun boards -> site/fun-data.js
Graph: advisor edges (undirected) + coauthor edges. Deterministic sampling.
"""
import json, random, collections, math, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(os.path.join(ROOT,'site/graph-data.js')).read()
G=json.loads(s[len('window.GRAPH='):].rstrip().rstrip(';'))
persons={p['id']:p for p in G['persons']}
adj=collections.defaultdict(set)
for e in G['edges']:
    a,b=e.get('source') or e.get('a'), e.get('target') or e.get('b')
    if a and b and a!=b: adj[a].add(b); adj[b].add(a)
for e in G['advisor_edges']:
    adj[e['advisor']].add(e['student']); adj[e['student']].add(e['advisor'])
nodes=[p['id'] for p in G['persons'] if adj.get(p['id'])]
# components
seen=set(); comps=[]
for n in nodes:
    if n in seen: continue
    q=[n]; seen.add(n); comp=[]
    while q:
        x=q.pop(); comp.append(x)
        for y in adj[x]:
            if y not in seen: seen.add(y); q.append(y)
    comps.append(comp)
comps.sort(key=len,reverse=True)
giant=set(comps[0])
def bfs(src):
    dist={src:0}; q=collections.deque([src])
    while q:
        x=q.popleft()
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; q.append(y)
    return dist
rng=random.Random(20261231)
sample=rng.sample(sorted(giant),400)
tot=0; pairs=0; le6=0; diam=0; hist=collections.Counter()
avg_dist={}
for src in sample:
    d=bfs(src); vals=[v for k,v in d.items() if k!=src]
    avg_dist[src]=sum(vals)/len(vals)
    for v in vals:
        tot+=v; pairs+=1; hist[v]+=1; diam=max(diam,v)
        if v<=6: le6+=1
stats={
 'persons':len(G['persons']),'connected':len(nodes),'components':len(comps),
 'giant':len(giant),'giant_pct':round(100*len(giant)/len(G['persons']),1),
 'sample_sources':len(sample),'avg_path':round(tot/pairs,2),
 'le6_pct':round(100*le6/pairs,1),'sample_diameter':diam,
 'hist':{str(k):round(100*hist[k]/pairs,1) for k in sorted(hist)},
 'method':'advisor+coauthor undirected; 400 deterministic random sources in giant component, exact BFS each',
}
# advisor descendants / depth
kids=collections.defaultdict(list)
for e in G['advisor_edges']: kids[e['advisor']].append(e['student'])
desc={}; depth={}
def calc(n,stack):
    if n in desc: return desc[n],depth[n]
    if n in stack: return 0,0
    stack.add(n); tot_d=0; mx=0; seen_d=set()
    # descendant set via DFS
    st=list(kids.get(n,[]))
    while st:
        x=st.pop()
        if x in seen_d: continue
        seen_d.add(x); st.extend(kids.get(x,[]))
    seen_d.discard(n)
    for c in kids.get(n,[]):
        _,cd=calc(c,stack); mx=max(mx,cd+1)
    stack.discard(n); desc[n]=len(seen_d); depth[n]=mx
    return desc[n],depth[n]
for n in list(kids): calc(n,set())
students={n:len(set(kids.get(n,[]))) for n in persons}
def nm(p): return {'id':p['id'],'name':p['name'],'name_zh':p.get('name_zh'),'name_zh_type':p.get('name_zh_type'),'inst':(p.get('institutions') or [''])[0],'nickname_zh':p.get('nickname_zh'),'nickname_en':p.get('nickname_en')}
def board(items,n=20): return [dict(nm(persons[i]),value=v,detail=d) for i,v,d in items[:n]]
# 战力: 100*(0.5*log-norm weighted +0.3*log-norm h +0.2*log-norm students); missing h=0 disclosed
maxw=max((p.get('weighted') or {}).get('score',0) for p in G['persons']) or 1
maxh=max((p.get('h_index') or {}).get('h',0) for p in G['persons']) or 1
maxs=max(students.values()) or 1
def ln(x,m): return math.log1p(x)/math.log1p(m)
power=[]
for p in G['persons']:
    w=(p.get('weighted') or {}).get('score',0); h=(p.get('h_index') or {}).get('h',0); st=students[p['id']]
    if w<=0 and h<=0 and st<=0: continue
    v=round(100*(0.5*ln(w,maxw)+0.3*ln(h,maxh)+0.2*ln(st,maxs)),1)
    power.append((p['id'],v,f"加权{w} · h={h or '—'} · 学生{st}"))
power.sort(key=lambda x:-x[1])
taoli=sorted(((n,desc.get(n,0),f"学生{students[n]} · 徒孙后代{desc.get(n,0)}") for n in kids),key=lambda x:-x[1])
kaishan=sorted(((n,depth.get(n,0),f"后代{desc.get(n,0)} · 学生{students[n]}") for n in kids),key=lambda x:(-x[1],-desc.get(x[0],0)))
hub=sorted(((n,len(adj[n]),f"合作/师承邻居{len(adj[n])}") for n in nodes),key=lambda x:-x[1])
# 六度榜: exact avg distance for top-60 hub candidates + sample best, pick min
cand=list(dict.fromkeys([x[0] for x in hub[:60]]+sorted(avg_dist,key=avg_dist.get)[:20]))
six=[]
for n in cand:
    if n not in giant: continue
    d=bfs(n); vals=[v for k,v in d.items() if k!=n]
    six.append((n,round(sum(vals)/len(vals),3),f"到全图平均{sum(vals)/len(vals):.2f}步 · 最远{max(vals)}步"))
six.sort(key=lambda x:x[1])
out={'stats':stats,'boards':{'power':board(power,30),'taoli':board(taoli),'kaishan':board(kaishan),'hub':board(hub),'six':board(six)},
 'formula':'战力=100×[0.5·ln(1+加权分)/ln(1+max) + 0.3·ln(1+h)/ln(1+max) + 0.2·ln(1+学生数)/ln(1+max)]，无h记录按0计'}
open(os.path.join(ROOT,'site/fun-data.js'),'w').write('window.FUN='+json.dumps(out,ensure_ascii=False)+';\n')
print(json.dumps(stats,ensure_ascii=False))
for k,v in out['boards'].items(): print(k,[(x['name_zh'] or x['name'],x['value']) for x in v[:3]])
