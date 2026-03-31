"""Modeles de donnees pour les textes juridiques."""

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class Article:
    """Un article de code juridique."""

    code: str
    numero: str
    contenu: str
    date_version: Optional[date] = None
    etat: str = "VIGUEUR"


@dataclass
class Decision:
    """Une decision de justice."""

    juridiction: str
    date_decision: date
    numero: str
    texte: str
    formation: Optional[str] = None
    solution: Optional[str] = None
    mots_cles: list[str] = field(default_factory=list)


@dataclass
class TexteJORF:
    """Un texte publie au Journal Officiel."""

    titre: str
    date_publication: date
    emetteur: str
    nature: str
    contenu: str
    numero_texte: Optional[str] = None
