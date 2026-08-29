def comremplazo_time (lista,i,n,r, j):
    z=0
    l=[]
    if i<n:
        com_rem (lista, j,n, i, l)
        j=n-(n-i-1)
        comremplazo_time (lista, i+1, n, r, j)
     
    
def com_rem (lista, j, n, i, l):
    lis=[]
    if j<n:
        lis.append(lista[0][i])
        lis.append(lista[0][j])
        l.append(lis)
        com_rem (lista, j+1, n, i,l)