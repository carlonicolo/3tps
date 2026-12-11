# Questo programma data una lista
# di valori interi, individua quanti e quali
# elementi sono i quadrati dell'elemento che li precede
# Esempio lista[10,100,10000,5] 
# -> restituisce lstRisultato[1,3] che sono le posizioni
# degli elementi 100 e 10000 che sono rispettivamente i quadrati
# di 10 e 100

lst = [10,100,10000,5]
print(type(lst))

print(len(lst))
loopNumber = len(lst) - 1

lstRisultato = []
contatore = 0

# contatore per inserimento
# posizioni dei quadrati trovati
i = 0

while(contatore < loopNumber):
    primoValore = lst[contatore]
    secondoValore = lst[contatore+1]
    
    if(secondoValore == (primoValore*primoValore)):
        print(f'Il valore {primoValore} è la radice quadrata di {secondoValore}')
        
        lstRisultato.insert(i, contatore + 1)
        i = contatore + 1
    
    contatore = contatore + 1

print(lstRisultato)
