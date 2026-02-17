N = int(input("entrer un nombre : "))
somme = 0
for i in range (2 , N+1 , 2):
    somme += i
print("la somme des nombres pairs est :" , somme)