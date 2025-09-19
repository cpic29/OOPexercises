# METODO DI CLASSE: funzioni interne alle classi, dove viene sempre passato self come primo parametro
# Non viene passato self come primo parametro ma la classe
# usi comuni: costruttore alterinativo (metodo alternativo a init per instanziare oggetti)

class Persona():
    
    istituto = "Scuola Superiore"
    
    def __init__(self, nome: str, cognome: str, eta: str, residenza: str):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.residenza = residenza
    
    # decoratore che ci permette di creare i metodi di classe (passare come parametro classe invece che istanza)
    @classmethod
    # costruttore alternativo
    # args, ci serve se ci sono parametri aggiuntivi, che magari alcuni sottoclassi hanno altre no 
    def from_string(cls, stringa_persona, *args):
        nome, cognome, eta, residenza = stringa_persona.split("-")
        return cls(nome, cognome, eta, residenza, *args)
    
    @classmethod 
    def occupazione(cls):
        return cls.__name__
    
    def istruzione(self, nuova_istruzione):
        self.istituto = nuova_istruzione
        return f"Nuovo istituto: {self.istituto}"
    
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
        

iron_man = "Tony-Stark-40-Torre Stark"
zuck = "Mark-Zuck-30-USA"
insg1 = Insegnante.from_string(iron_man, ["Ingegneria"])
stud1 = Studente.from_string(zuck, "Informatica")

print(insg1.scheda_personale())
print(stud1.scheda_personale())

print(insg1.occupazione())
print(stud1.occupazione())

print(insg1.istruzione("Università"))
print(insg1.istituto)