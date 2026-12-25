"""Analyse des trames de mesures exportées de Wireshark (mesures_e4.csv)."""
import csv
import math
import statistics

# Octets ajoutés à la charge utile : boucle locale 4, IPv6 40, TCP 20,
# en-tête MQTT 2, longueur du sujet 2, nom du sujet 24
ENVELOPPES = 4 + 40 + 20 + 2 + 2 + 24

with open("mesures_e4.csv", encoding="utf-8-sig", newline="") as fichier:
    lignes = list(csv.DictReader(fichier))

temps = [float(ligne["Time"]) for ligne in lignes]
trames = [int(ligne["Length"]) for ligne in lignes]
charges = [taille - ENVELOPPES for taille in trames]
periodes = [apres - avant for avant, apres in zip(temps, temps[1:])]


def afficher(nom, valeurs, unite):
    moyenne = statistics.mean(valeurs)
    # Incertitude à 95 % sur la moyenne
    incertitude = 1.96 * statistics.stdev(valeurs) / math.sqrt(len(valeurs))
    print(f"{nom} : {moyenne:.4f} ± {incertitude:.4f} {unite} "
          f"(min {min(valeurs):.4f}, max {max(valeurs):.4f}, n = {len(valeurs)})")


duree = temps[-1] - temps[0]
print(f"Messages : {len(lignes)}, durée : {duree:.1f} s")
afficher("Période", periodes, "s")
afficher("Charge utile", charges, "octets")
afficher("Trame", trames, "octets")
# Le dernier message n'est suivi d'aucun intervalle : il est exclu du débit
print(f"Débit applicatif : {sum(charges[:-1]) / duree:.1f} octets/s")
print(f"Débit des trames : {sum(trames[:-1]) / duree:.1f} octets/s")
