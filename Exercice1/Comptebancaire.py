
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire         
        self.__solde = solde_initial        
        self._operations = []               

    def deposer(self, montant):
        """Depose un montant valide sur le compte."""
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Depott : +{montant} dh")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        """Retire un montant valide si les fonds sont suffisants."""
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} dh")
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        """Propriete en lecture seule pour acceder au solde."""
        return self.__solde

    @property
    def operations(self):
        """Acces a l historique des operations."""
        return self._operations.copy()  

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} dh"

class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_interet=0.03):
        super().__init__(titulaire, solde_initial)
        self.__taux_interet = taux_interet  

    def calculer_interet(self):
        """Calcule et ajoute l interet au solde."""
        interet = self.solde * self.__taux_interet
        self.deposer(interet)
        return interet

    @property
    def taux_interet(self):
        return self.__taux_interet

    def __str__(self):
        return f"{super().__str__()}, Taux interet : {self.__taux_interet*100} %"

if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)
    print(compte)
    print("Solde accessible (lecture) :", compte.solde)
    print("Historique :", compte.operations)

    epargne = CompteEpargne("Sara", 2000, 0.05)
    interet = epargne.calculer_interet()
    print(epargne)
    print(f"Interet ajoute : {interet} dh")
    print("Historique :", epargne.operations)

    try:
        compte.solde = 500
    except AttributeError as e:
        print("Erreur :", e)
