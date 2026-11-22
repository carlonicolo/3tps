# GESTIONALE AUTO NOLEGGIO - progetto didattico TPS
# Usa solo: variabili, liste, cicli, condizioni (nessuna funzione definita da noi)
# Libreria grafica: FreeSimpleGUI  ->  pip install FreeSimpleGUI

import FreeSimpleGUI as sg

# ---------------------------------------------------------
# DATI: liste parallele (la posizione i indica sempre la stessa auto)
# ---------------------------------------------------------
targhe = ["AB123CD", "EF456GH", "IL789MN", "OP012QR"]
modelli = ["Fiat Panda", "Ford Fiesta", "Audi A3", "BMW Serie 1"]
prezzi = [35.0, 40.0, 80.0, 90.0]      # prezzo al giorno in euro
clienti = ["", "", "", ""]             # "" significa auto libera
giorni = [0, 0, 0, 0]                  # giorni di noleggio
incasso = 0.0                          # soldi guadagnati dalle auto restituite

# ---------------------------------------------------------
# INTERFACCIA GRAFICA
# ---------------------------------------------------------
intestazioni = ["Targa", "Modello", "Euro/giorno", "Stato", "Giorni"]

colonna_noleggio = [
    [sg.Text("NOLEGGIO", font=("Arial", 12, "bold"))],
    [sg.Text("Nome cliente:", size=(14, 1)), sg.Input(key="-NOME-", size=(18, 1))],
    [sg.Text("Giorni:", size=(14, 1)), sg.Input(key="-GIORNI-", size=(18, 1))],
    [sg.Button("Noleggia"), sg.Button("Restituisci")],
]

colonna_nuova_auto = [
    [sg.Text("NUOVA AUTO", font=("Arial", 12, "bold"))],
    [sg.Text("Targa:", size=(14, 1)), sg.Input(key="-TARGA-", size=(18, 1))],
    [sg.Text("Modello:", size=(14, 1)), sg.Input(key="-MODELLO-", size=(18, 1))],
    [sg.Text("Euro al giorno:", size=(14, 1)), sg.Input(key="-PREZZO-", size=(18, 1))],
    [sg.Button("Aggiungi auto")],
]

layout = [
    [sg.Text("GESTIONALE AUTO NOLEGGIO", font=("Arial", 16, "bold"))],
    [sg.Table(values=[], headings=intestazioni, key="-TAB-",
              auto_size_columns=False, col_widths=[10, 16, 11, 24, 7],
              num_rows=8, select_mode=sg.TABLE_SELECT_MODE_BROWSE,
              justification="left")],
    [sg.Column(colonna_noleggio), sg.VSeparator(), sg.Column(colonna_nuova_auto)],
    [sg.Text("", key="-INCASSO-", font=("Arial", 12, "bold"))],
    [sg.Button("Esci")],
]

finestra = sg.Window("Auto Noleggio", layout, finalize=True)

# ---------------------------------------------------------
# CICLO PRINCIPALE
# ---------------------------------------------------------
while True:

    # 1) Ricostruisco la tabella da mostrare partendo dalle liste
    righe = []
    for i in range(len(targhe)):
        if clienti[i] == "":
            stato = "Libera"
        else:
            stato = "Noleggiata a " + clienti[i]
        righe.append([targhe[i], modelli[i], prezzi[i], stato, giorni[i]])

    finestra["-TAB-"].update(values=righe)
    finestra["-INCASSO-"].update("Incasso totale: " + str(incasso) + " euro")

    # 2) Aspetto che l'utente faccia qualcosa
    evento, valori = finestra.read()

    # 3) Controllo cosa ha fatto
    if evento == sg.WIN_CLOSED or evento == "Esci":
        break

    elif evento == "Noleggia":
        selezionata = valori["-TAB-"]          # lista con l'indice della riga scelta
        nome = valori["-NOME-"].strip()
        gg = valori["-GIORNI-"].strip()

        if len(selezionata) == 0:
            sg.popup("Seleziona prima un'auto dalla tabella!")
        elif clienti[selezionata[0]] != "":
            sg.popup("Questa auto e' gia' noleggiata!")
        elif nome == "":
            sg.popup("Inserisci il nome del cliente!")
        elif not gg.isdigit() or int(gg) == 0:
            sg.popup("Inserisci un numero di giorni valido!")
        else:
            posizione = selezionata[0]
            clienti[posizione] = nome
            giorni[posizione] = int(gg)
            costo = prezzi[posizione] * int(gg)
            sg.popup("Noleggio registrato!\nCosto previsto: " + str(costo) + " euro")
            finestra["-NOME-"].update("")
            finestra["-GIORNI-"].update("")

    elif evento == "Restituisci":
        selezionata = valori["-TAB-"]

        if len(selezionata) == 0:
            sg.popup("Seleziona prima un'auto dalla tabella!")
        elif clienti[selezionata[0]] == "":
            sg.popup("Questa auto e' gia' libera!")
        else:
            posizione = selezionata[0]
            costo = prezzi[posizione] * giorni[posizione]
            incasso = incasso + costo
            sg.popup("Auto restituita da " + clienti[posizione] +
                     "\nTotale da pagare: " + str(costo) + " euro")
            clienti[posizione] = ""
            giorni[posizione] = 0

    elif evento == "Aggiungi auto":
        nuova_targa = valori["-TARGA-"].strip().upper()
        nuovo_modello = valori["-MODELLO-"].strip()
        testo_prezzo = valori["-PREZZO-"].strip().replace(",", ".")

        if nuova_targa == "" or nuovo_modello == "":
            sg.popup("Compila targa e modello!")
        elif nuova_targa in targhe:
            sg.popup("Esiste gia' un'auto con questa targa!")
        elif not testo_prezzo.replace(".", "", 1).isdigit():
            sg.popup("Il prezzo deve essere un numero!")
        else:
            targhe.append(nuova_targa)
            modelli.append(nuovo_modello)
            prezzi.append(float(testo_prezzo))
            clienti.append("")
            giorni.append(0)
            finestra["-TARGA-"].update("")
            finestra["-MODELLO-"].update("")
            finestra["-PREZZO-"].update("")

finestra.close()
