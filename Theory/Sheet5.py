# METODI STATICI: funzioni che teniamo dentro la classe ma non sono legati direttamente (non prendono in input nè cls nè self)

class Persona():
    
    istituto = "Scuola Superiore"
    
    def __init__(self, nome: str, cognome: str, eta: str, residenza: str):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.residenza = residenza
    
    @classmethod
    def from_string(cls, stringa_persona, *args):
        nome, cognome, eta, residenza = stringa_persona.split("-")
        return cls(nome, cognome, eta, residenza, *args)
    
    @classmethod 
    def occupazione(cls):
        return cls.__name__
    
    @staticmethod
    def info_prog():
        info = """
        Nome: Persona
        Creato da: Chiara
        """
        return info
        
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

print(Persona.info_prog())