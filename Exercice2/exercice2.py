import datetime

class CompteBancaire:
    _compteur_id = 1 

    def __init__(self, solde_initial=0.0):
        self.__id = CompteBancaire._compteur_id
        CompteBancaire._compteur_id += 1
        self.__solde = solde_initial
        self._operations = []

    @property
    def id(self):
        return self.__id

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"{datetime.datetime.now()} - Depot : +{montant} dh")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"{datetime.datetime.now()} - Retrait : -{montant} dh")
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def relevé(self):
        return self._operations.copy()


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []  

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"Client : {self.nom}")
        for compte in self.comptes:
            print(f"  Compte #{compte.id} - Solde : {compte.get_solde()} dh")

if __name__ == "__main__":
    cli = Client("Yassir")

    compte1 = CompteBancaire(100)
    compte2 = CompteBancaire(200)

    cli.ajouter_compte(compte1)
    cli.ajouter_compte(compte2)

    compte1.deposer(150)
    compte1.retirer(50)
    compte2.deposer(300)
    compte2.retirer(100)

    cli.afficher()


