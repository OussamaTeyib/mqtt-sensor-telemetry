# Projet E4 : Télémétrie MQTT d'un capteur embarqué simulé

Ce projet vise à concevoir la télémétrie d'un nœud embarqué à ressources limitées, en simulant un capteur qui publie ses mesures par MQTT et en supervisant son état depuis un tableau de bord Web.

## Description

Il intègre trois composants principaux :
1. **Nœud capteur simulé** : un programme Python (paho-mqtt) génère trois grandeurs (par exemple température, humidité et niveau de batterie) et les publie à des périodes configurables. Il utilise les messages retenus et le Last Will pour signaler son état en ligne ou hors ligne.
2. **Courtier MQTT** : Eclipse Mosquitto reçoit les publications et les distribue aux abonnés. Les échanges sont capturés avec Wireshark afin d'analyser la qualité de service, le message retenu et la charge utile.
3. **Tableau de bord Node-RED** : il affiche les valeurs en temps réel, l'historique des 10 dernières minutes et l'état du nœud, et déclenche une alarme si aucune donnée n'est reçue depuis plus de trois périodes.

Le débit applicatif est estimé pour deux formats de charge utile afin d'évaluer le coût réseau de chaque choix.

## Prérequis

Les outils suivants sont nécessaires :

- Python 3
- paho-mqtt :
  ```
  pip install paho-mqtt
  ```
- Eclipse Mosquitto
- Node.js
- Node-RED :
  ```
  npm install -g --unsafe-perm node-red
  ```
- `node-red-dashboard`
- Wireshark

## Auteurs

- **[Teyib Oussama](https://orcid.org/0009-0008-0248-1545)**
- **Jules Wesny**
- **Abdi Souhaib**

Supervision par :
- **Dr. Abdelhadi Assir**

## Licence

Ce projet est sous [licence Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).  
Vous êtes libre de partager et d'adapter ce travail, à condition de créditer correctement les auteurs.
