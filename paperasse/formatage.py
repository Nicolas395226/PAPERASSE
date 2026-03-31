"""Mise en forme des resultats de recherche juridique."""

from .models import Article, Decision, TexteJORF


def formater_article(article: Article) -> str:
    """Formate un article de code pour affichage."""
    lignes = [
        f"=== {article.code} - Article {article.numero} ===",
        f"Etat : {article.etat}",
    ]
    if article.date_version:
        lignes.append(f"Version du : {article.date_version}")
    lignes.append("")
    lignes.append(article.contenu)
    return "\n".join(lignes)


def formater_decision(decision: Decision) -> str:
    """Formate une decision de justice pour affichage."""
    lignes = [
        f"=== {decision.juridiction} - {decision.date_decision} ===",
        f"N. {decision.numero}",
    ]
    if decision.formation:
        lignes.append(f"Formation : {decision.formation}")
    if decision.solution:
        lignes.append(f"Solution : {decision.solution}")
    if decision.mots_cles:
        lignes.append(f"Mots-cles : {', '.join(decision.mots_cles)}")
    lignes.append("")
    lignes.append(decision.texte)
    return "\n".join(lignes)


def formater_texte_jorf(texte: TexteJORF) -> str:
    """Formate un texte du Journal Officiel pour affichage."""
    lignes = [
        f"=== {texte.nature} - {texte.date_publication} ===",
        f"Emetteur : {texte.emetteur}",
        f"Titre : {texte.titre}",
    ]
    if texte.numero_texte:
        lignes.append(f"N. {texte.numero_texte}")
    lignes.append("")
    lignes.append(texte.contenu)
    return "\n".join(lignes)
