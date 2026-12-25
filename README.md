# Projet E4 : Télémétrie MQTT d'un capteur embarqué simulé

Ce projet vise à concevoir la télémétrie d'un nœud embarqué à ressources limitées, en simulant un capteur qui publie ses mesures par MQTT et en supervisant son état depuis un tableau de bord Web.

## Fonctionnalités

- Publication de la température, de la pression et de l'humidité (JSON, QoS 0), avec une période configurable (2 s par défaut)
- État du nœud retenu (QoS 1) : `CONNECTE`, `ARRET` ou `PANNE` (Last Will)
- Jauges et historique de 10 minutes
- Alarme après 6 s sans données (réglée pour la période de 2 s)

## Prérequis

- Python 3 et paho-mqtt : `pip install paho-mqtt`
- Eclipse Mosquitto
- Node.js et Node-RED : `npm install -g --unsafe-perm node-red`
- `@flowfuse/node-red-dashboard` (menu Node-RED → Manage palette)
- Wireshark (pour ouvrir la capture)

## Utilisation

1. Vérifier que Mosquitto est lancé (port 1883).
2. Depuis le dossier du projet (invite de commandes Windows) :
   ```
   node-red "%cd%\flows.json"
   ```
3. Dans une autre fenêtre :
   ```
   python capteur.py
   ```
   Pour une autre période, par exemple 5 s : `python capteur.py 5`
4. Ouvrir http://localhost:1880/dashboard

## Fichiers

| Fichier | Contenu |
|---|---|
| `mosquitto.conf` | Configuration du courtier |
| `capteur.py` | Capteur simulé |
| `flows.json` | Flux Node-RED et tableau de bord |
| `capture_e4.pcapng` | Capture Wireshark |
| `mesures_e4.csv` | Trames de mesures exportées |
| `analyse_mesures.py` | Analyse : `python analyse_mesures.py` |

## Résultats

Sur 131 messages : période moyenne de 2,0032 s et débit applicatif de 40,8 octets/s en JSON (10 octets/s calculés en binaire).

## Licence

Ce projet est sous [licence Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).  
Vous êtes libre de partager et d'adapter ce travail, à condition de créditer correctement les auteurs.
