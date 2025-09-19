# VARIABILI DI ISTANZA E VARIABILI DI CLASSE (attirbuti condivisi da tutte le istanze della classe)

class Studente():
    # variabile di classe
    ore_settimanali = 36 
    corpo_studentesco = 0
    
    def __init__(self, nome, cognome, cds):
        self.nome = nome
        self.cognome = cognome 
        self.cds = cds
        Studente.corpo_studentesco += 1
    
    def info(self):
        # funziona anche con Studente(ore_settimanali)
        return f"Ore settimanali: {self.ore_settimanali}"
        
studente1 = Studente("Chiara", "Basso", "Informatica")
studente2 = Studente("Luca", "Alto", "Scienze Politiche")
print(studente1.info())

studente1.ore_settimanali += 4

print(studente1.info())

print(studente1.__dict__)

print(Studente.corpo_studentesco)