def permutacionsinremplazo_time (lista,i,n,r, j):
    l=[]
    if i<n:
        per_sinrem(lista, j,n, i, l)
        j=0
        permutacionsinremplazo_time (lista, i+1, n, r, j)
      

        
def per_sinrem (lista, j, n, i, l):
    lis=[]
    if j<n:
        if j!=i:
            lis.append(lista[0][j])
            lis.append(lista[0][i])
            l.append(lis)
            per_sinrem(lista, j+1, n, i,l)
        elif j==i:
               per_sinrem(lista, j+1, n, i,l)
            