
from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not self.verifier_luhn(numero):
            raise ValueError("Numéro de carte invalide.")
        self.numero = numero
        self.cvv = cvv

    @staticmethod
    def verifier_luhn(numero):
        numero = str(numero)
        if not numero.isdigit():
            return False

        chiffres = [int(c) for c in numero]
        somme = 0

        for i, chiffre in enumerate(chiffres[::-1]):
            if i % 2 == 1:
                chiffre *= 2
                if chiffre > 9:
                    chiffre -= 9
            somme += chiffre

        return somme % 10 == 0

    def payer(self):
        return f"Paiement de {self._montant}€ par Carte Bancaire confirmé."


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self.email = email
        self.token = token

    def payer(self):
        return f"Paiement de {self._montant}€ via PayPal confirmé."


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self.wallet_id = wallet_id
        self.reseau = reseau

    def payer(self):
        return f"Paiement de {self._montant}€ en Crypto ({self.reseau}) confirmé."


def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(100, "4111111111111111", "123"),
        CarteBancaire(250, "5555555555554444", "456"),
        PayPal(50, "ali@example.com", "token123"),
        PayPal(75, "sara@example.com", "token456"),
        Crypto(30, "wallet001", "BTC"),
        Crypto(80, "wallet002", "ETH")
    ]

    traiter_paiements(paiements)
