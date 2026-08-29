def permutacionremplazo_time (lista,i,n,r, j):
    l=[]
    if i<n:
        per_rem(lista, j,n, i, l)
        j=0
        permutacionremplazo_time (lista, i+1, n, r, j)
  
    
def per_rem (lista, j, n, i, l):
    lis=[]
    if j<n:
        lis.append(lista[0][j])
        lis.append(lista[0][i])
        l.append(lis)
        per_rem(lista, j+1, n, i,l)
        