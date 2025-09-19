# EREDITARIETA': le classi figlie ereditano proprietà da i genitori

class Persona():
    
    def __init__(self, nome: str, cognome: str, eta: str, residenza: str):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.residenza = residenza
    
    def scheda_personale(self) -> str:
        scheda = f"""
Nome: {self.nome}
Cognome: {self.cognome}
Età: {self.eta}
Residenza: {self.residenza}
"""
        return scheda
    
    def modifica_scheda(self):
        scelta = input("Cosa desideri modificare?")
        if scelta == "1":
            self.nome = input("Nuovo nome ")
        elif scelta == "2":
            self.cognome = input("Nuovo congome ")
        elif scelta == "3":
            self.eta = input("Nuova età ")
        elif scelta == "4":
            self.residenza = input("Nuova residenza ")

# cerca metodo costruttore init in studente e insegnante, non lo trova, quindi lo prende da Persona
class Studente(Persona):
    profilo = "Studente"
    
    def __init__(self, nome: str, cognome:str, eta:str, residenza:str, cds:str):
        # super() prende quegli attributi dalla classe genitore
        super().__init__(nome, cognome, eta, residenza)
        self.cds = cds
    
    def scheda_personale(self):
        scheda = f"""
Profilo: {Studente.profilo}
Corso di studi: {self.cds}
"""
        return super().scheda_personale() + scheda
    
    def cambio_cds(self, corso):
        self.cds = corso
        print("Corso Aggiornato")
        
class Insegnante(Persona):
    profilo = "Insegnante"
    
    def __init__(self, nome: str, cognome: str, eta:str, residenza: str, materia: list):
        super().__init__(nome, cognome, eta, residenza)
        if materia is None:
            self.materia = []
        else:
            self.materia = materia
        
    def scheda_personale(self):
        scheda = f"""
Profilo: {Insegnante.profilo}
Corso di studi: {self.materia}
"""
        return super().scheda_personale() + scheda
    
    def aggiungi_materia(self, nuova_materia):
        if nuova_materia not in self.materia:
            self.materia.append(nuova_materia)
        print("Materia Aggiornata")
        
# anche se non scrivi niente in studente e insegnante già ereditano tutto da persona 
studente1 = Studente("Py", "Mai", "24", "Calcinaia", "Informatica")
insegnante1 = Insegnante("Mario", "Rossi", "33", "Roma", ["Giurisprudenza"])

print(studente1.scheda_personale())
print(insegnante1.scheda_personale())

# la funzione help ci permette di capire chi eredita cosa da chi 
#print(help(Studente))

#studente1.modifica_scheda()
print(studente1.nome)

studente1.cambio_cds("Lettere")
print(studente1.cds)

insegnante1.aggiungi_materia("Matematica")
print(insegnante1.materia)