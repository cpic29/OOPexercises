# METODI SPECIALI: dunder method (come __init__), la chiamta avviene "dietro le quinte", da aprte di python

class Studente:
    def __init__(self, nome, cognome, cds):
        self.nome = nome
        self.cognome = cognome
        self.cds = cds
    
    def scheda_personale(self):
        return f"Scheda Studente: \a Nome: {self.nome}, \a Cognome: {self.cognome}, \a Corso di Studi: {self.cds}"
    
    def __add__(self, other):
        return self.nome + " " + other.cognome
    
    # restituire rappresentazione in stringa dell'oggetto che si ha
    def __str__(self):
        return f"Lo studente {self.nome}, {self.cognome}"
    
    # essere esaustivo e non ambiguo, ricreare oggetto a partire dalla stringa
    def __repr__(self):
        return f"Studente('{self.nome}', '{self.cognome}', {self.cds})"
    
stud1 = Studente("Lisa", "Tonelli", "Economia")
stud2 = Studente("Emma", "Rossi", "Ecologia")

print(stud1 + stud2)

print(str(stud1))
print(repr(stud2))

print(Studente.__str__(stud1))

# la rappresentazione in stringa andrebbe integrata in tutte le classi
print(Studente.__repr__(stud2))
