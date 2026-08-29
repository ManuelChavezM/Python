def comsinremplazo_time (lista,i,n,r, j):
    z=0
    l=[]
    if i<n:
        com_sinrem(lista, j,n, i, l)
        j=n-(n-i-1)
        comsinremplazo_time (lista, i+1, n, r, j)
      
        
    
def com_sinrem (lista, j, n, i, l):
    lis=[]
    if j<n:
        if j!=i:
            lis.append(lista[0][i])
            lis.append(lista[0][j])
            l.append(lis)
            com_sinrem(lista, j+1, n, i,l)
        elif j==i:
            com_sinrem (lista, j+1, n, i,l)

            