# CLASSI (fabbrica di oggetti) E ISTANZE (oggetto prodotto dalla classe del modello da cui prende gli attirbuti e i metodi associati)

class Studente:
    # __init__(): costruttore, costruire oggetti, inizializza e attiva le proprietà di ciascun oggetto/istanza
    # self: quando creiamo metodi (TUTTI) (rappresenta l'istanza, ciascun singolo oggetto creato dalla classe, a cui vengono associate le successive proprietà), referenza a ciascun oggetto creato dalla classe
    def __init__(self, nome, cognome, cds):
        # variabili di istanza (impostati tramite self)
        self.nome = nome
        self.cognome = cognome
        self.cds = cds
    
    def scheda_personale(self):
        return f"Scheda Studente: \a Nome: {self.nome}, \a Cognome: {self.cognome}, \a Corso di Studi: {self.cds}"

# due oggetti creati dal modello generici della classe presenti in due allocazioni di memoria diverse
studente1 = Studente("Py", "Mike", "programmazione")
studente2 = Studente("Marta", "Stannis", "scienze politiche")

print(studente1, studente2)

# gli output sono gli stessi, ma se si chiama il metodo, dobbiamo mettere l'istanza
print(studente1.scheda_personale())
print(studente2.scheda_personale())

print(Studente.scheda_personale(studente1))