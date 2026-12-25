# Projet E4 : Télémétrie MQTT d'un capteur embarqué simulé

Ce projet vise à concevoir la télémétrie d'un nœud embarqué à ressources limitées, en simulant un capteur qui publie ses mesures par MQTT et en supervisant son état depuis un tableau de bord Web.

```
capteur.py  →  Mosquitto (localhost:1883)  →  Node-RED (tableau de bord)
```

## Fonctionnalités

- Publication de la température, de la pression et de l'humidité (JSON, QoS 0), avec une période configurable (2 s par défaut)
- État du nœud retenu (QoS 1) : `CONNECTE`, `ARRET` ou `PANNE` (Last Will)
- Jauges et historique de 10 minutes
- Alarme après 6 s sans données (réglée pour la période de 2 s)

## Prérequis

- Python 3
- paho-mqtt : `pip install paho-mqtt`
- Eclipse Mosquitto
- Node.js
- Node-RED : `npm install -g --unsafe-perm node-red`
- `@flowfuse/node-red-dashboard` : `npm install @flowfuse/node-red-dashboard@1.41.0`
- Wireshark avec Npcap (pour la capture)

## Utilisation
 
Lancer les commandes depuis le dossier du projet, chacune dans une fenêtre séparée.
 
1. Courtier :
   ```
   mosquitto -c mosquitto.conf -v
   ```
   Si le port 1883 est déjà utilisé, arrêter le service Windows : `net stop mosquitto` (en administrateur).
 
2. Supervision :
   ```
   node-red flows.json
   ```
 
3. Capteur :
   ```
   python capteur.py
   ```
   Pour une autre période, par exemple 5 s : `python capteur.py 5`
 
4. Ouvrir le tableau de bord : http://localhost:1880/dashboard
 
### Observer les messages (facultatif)
 
```
mosquitto_sub -h localhost -t industrie/noeud1/mesures -v
mosquitto_sub -h localhost -t industrie/noeud1/etat -v
```

## Fichiers

| Fichier | Contenu |
|---|---|
| `mosquitto.conf` | Configuration du courtier |
| `capteur.py` | Capteur simulé |
| `flows.json` | Flux Node-RED et tableau de bord |
| `capture_e4.pcapng` | Capture Wireshark |
| `mesures_e4.csv` | Trames de mesures exportées |
| `analyse_mesures.py` | Analyse des mesures |

## Résultats

Sur 131 messages : période moyenne de 2,0032 s et débit applicatif de 40,8 octets/s en JSON (10 octets/s calculés en binaire).

## Licence

Ce projet est sous [licence Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).  
Vous êtes libre de partager et d'adapter ce travail, à condition de créditer correctement les auteurs.
