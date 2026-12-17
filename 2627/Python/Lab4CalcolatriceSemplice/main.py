'''
Calcolatrice da terminale

Scrivere un programma che riesca a gestire semplici calcoli da terminale:
operazioni da gestire:
- addizione tra due numeri
- sottrazione tra due numeri
- prodotto tra due numeri
- divisione tra due numeri
- potenza con base ed esponente

Esempi:
addizione:      	input: '4 + 9'    	->    	output:  '13'
sottrazione:    	input: '5 - 7'    	->    	output:  '-2'
prodotto:       	input: '3 * 4'    	->    	output:  '12'
divisione:      	input: '8 / 5'    	->    	output:  '1.6'
potenza:        	input: '2 ^ 3'    	->    	output:  '8'

Note importanti:
- i numeri in input devono essere tutti interi positivi minori di 10.
- il programma deve gestire i casi corretti sintatticamente ma matematicamente scorretti.
- il programma deve gestire i casi imprevisti di tre termini, es: “5 5 7” o “5 5 +” stampando un messaggio di errore.

'''

num1 = int(input("Inserisci il primo numero: "))
num2 = int(input("Inserisci il secondo numero: "))

operazione = ["+","-","*","/"]
print("Scegli il tipo di operazione che vuoi utilizzare: ")
for i in range(len(operazione)):
    print(f"[{i}] per {operazione[i]}")
op_scelta = int(input())
print(operazione[op_scelta])

if(operazione[op_scelta] == "*"):
    res = num1 * num2

print(f"Il risultato dell'operazione di {num1} {operazione[op_scelta]} {num2} è: {res}")