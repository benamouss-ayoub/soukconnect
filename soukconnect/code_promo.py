
"""Gestion des codes promotionnels."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self):
        object.__setattr__(self, "code", self.code.strip().upper())

        if not 1 <= self.pourcentage <= 50:
            raise ValueError(
                "Le pourcentage doit être compris entre 1 et 50."
            )

        if (
            not 4 <= len(self.code) <= 20
            or not self.code.isascii()
            or not self.code.isalnum()
        ):
            raise ValueError(
                "Le code doit contenir entre 4 et 20 lettres ou chiffres."
            )

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré")

        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Montant minimum d'achat non atteint")

        taux = Decimal(self.pourcentage) / Decimal("100")
        return arrondir(sous_total * taux)

@dataclass(frozen=True)
class RemiseCodePromo:
    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        montant_reduction = self.code.remise(montant, self.aujourd_hui)
        return montant - montant_reduction
