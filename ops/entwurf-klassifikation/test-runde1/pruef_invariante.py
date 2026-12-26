import random
def T(j,n):
    st=[j]
    while st:
        k=st.pop()
        if k<=n:
            yield k
            st+= [2*k,2*k+1]
def heap(vals):
    import heapq
    h=list(vals); heapq.heapify(h); return h
def folie(A,i,n):      # Folie 17 woertlich; leere Menge gilt als erfuellt (wohlwollend)
    for j in range(1,n+1):
        s=[A[k] for k in T(j,n) if k!=i]
        if s and A[j]!=min(s): return False
    return True
def korrigiert(A,i,n): # j!=i wie Folie; fuer i selbst: A[i] ist hoechstens so gross wie alles im Teilbaum
    for j in range(1,n+1):
        if j==i: continue
        s=[A[k] for k in T(j,n) if k!=i]
        if A[j]!=min(s): return False
    return A[i]==min(A[k] for k in T(i,n))
bad_f=bad_k=checks=0; first=None
random.seed(1)
for _ in range(5000):
    m=random.randint(1,14)
    vals=random.sample(range(100),m+1)
    H=heap(vals[:-1]); e=vals[-1]
    A=[None]+H+[e]; n=len(A)-1; i=n
    while True:
        checks+=1
        if not folie(A,i,n):
            bad_f+=1
            if first is None: first=(H,e,A[1:],i)
        # korrigierte Fassung
        if not korrigiert(A,i,n): bad_k+=1
        if not (i>1 and A[i//2]>A[i]): break
        A[i],A[i//2]=A[i//2],A[i]; i//=2
print("Pruefpunkte",checks,"| Folie verletzt",bad_f,"| korrigiert verletzt",bad_k)
print("erstes Gegenbeispiel (Heap, e, Array, i):",first)
A=[None,5,3]; print("Mini [5], insert 3: vor Tausch",folie(A,2,2),"| nach Tausch",folie([None,3,5],1,2))
