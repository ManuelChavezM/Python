def recursividad (lista,i,n,r, j):
    l=[]
    if i<n:
        recur(lista, j,n, i, l)
        j=0
        recursividad (lista, i+1, n, r, j)
        print(l)
    
def recur(lista, j, n, i, l):
    lis=[]
    if j<n:
        lis.append(lista[0][j])
        lis.append(lista[0][i])
        l.append(lis)
        recur(lista, j+1, n, i,l)


print("ingrese una frase")
lista=[]
x=input()
lista.append(x)
n=len(lista[0])
r=2
i=0
j=0
recursividad (lista, i, n, r, j)
