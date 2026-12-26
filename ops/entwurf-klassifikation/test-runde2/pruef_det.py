import itertools,random
from math import prod
def det(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(A[i][p[i]] for i in range(n)) for p in itertools.permutations(range(n)))
def minor(A,i,j): return [[A[r][c] for c in range(len(A)) if c!=j] for r in range(len(A)) if r!=i]
random.seed(2); bad={"Sarrus":0,"Laplace":0,"Umformungen":0}; row_claim_false=0; concl_bad=0
for _ in range(500):
    n=random.randint(2,5); A=[[random.randint(-4,4) for _ in range(n)] for _ in range(n)]
    B=[[random.randint(-4,4) for _ in range(3)] for _ in range(3)]; a=B
    s=a[0][0]*a[1][1]*a[2][2]+a[0][1]*a[1][2]*a[2][0]+a[0][2]*a[1][0]*a[2][1]-a[0][2]*a[1][1]*a[2][0]-a[0][0]*a[1][2]*a[2][1]-a[0][1]*a[1][0]*a[2][2]
    bad["Sarrus"]+= s!=det(B)
    for j in range(n):
        bad["Laplace"]+= sum((-1)**(i+j)*A[i][j]*det(minor(A,i,j)) for i in range(n))!=det(A)
    i,j=random.randrange(n),random.randrange(n)
    Ap=[[(1 if r==i else 0) if c==j else A[r][c] for c in range(n)] for r in range(n)]
    rows=[r for r in range(n) if r!=i]+[i]; cols=[c for c in range(n) if c!=j]+[j]
    App=[[Ap[r][c] for c in cols] for r in rows]
    row_claim_false+= App[-1]!=[0]*(n-1)+[1]
    concl_bad+= det(App)!=det(minor(A,i,j)) or [r[-1] for r in App]!=[0]*(n-1)+[1]
    r,q=random.sample(range(n),2); k=random.choice([-3,2,5])
    T=[x[:] for x in A]; T[r],T[q]=T[q],T[r]
    C=[x[:] for x in A]; C[r]=[C[r][c]+k*C[q][c] for c in range(n)]
    D=[x[:] for x in A]; D[r]=[k*v for v in D[r]]
    bad["Umformungen"]+= det(T)!=-det(A) or det(C)!=det(A) or det(D)!=k*det(A)
print("Abweichungen:",bad)
print("Beweisschritt: letzte Zeile ist NICHT (0..0 1) in",row_claim_false,"von 500; letzte Spalte/Schluss verletzt in",concl_bad)
