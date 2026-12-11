#Fonction de conversions de prix.

TVA = 0.20  #une constante

def ht_vers_ttc(prix_ht):
    """Ajoute la TVA à un prix hors taxes"""
    return round(prix_ht *(1 + TVA),2)

