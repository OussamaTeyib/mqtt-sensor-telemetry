import json
import random
import struct
import sys
import time
import paho.mqtt.client as mqtt

NODE_ID = "NODE_001"
TOPIC = "industrie/noeud1/mesures"
TOPIC_ETAT = "industrie/noeud1/etat"
# Période en secondes, passée en argument (2 s par défaut)
PERIODE = float(sys.argv[1]) if len(sys.argv) > 1 else 2


# Appelée à chaque connexion réussie ; l'état est retenu par le courtier
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.publish(TOPIC_ETAT, "CONNECTE", qos=1, retain=True)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
# Last Will : publié par le courtier si le nœud disparaît brutalement
client.will_set(TOPIC_ETAT, "PANNE", qos=1, retain=True)
client.connect("localhost", 1883)
client.loop_start()  # gère le réseau en arrière-plan

try:
    while True:
        # Valeurs simulées (aucun capteur réel)
        temperature = round(random.uniform(20, 35), 2)
        pression = round(random.uniform(1, 5), 2)
        humidite = round(random.uniform(30, 80), 2)

        message = json.dumps({
            "node_id": NODE_ID,
            "temperature": temperature,
            "pression": pression,
            "humidite": humidite,
        })
        client.publish(TOPIC, message, qos=0)

        # Format binaire : sert seulement à comparer les tailles, il n'est pas publié
        binaire = struct.pack("!8sfff", NODE_ID.encode(), temperature, pression, humidite)

        taille_json = len(message.encode())
        print(message)
        print(f"JSON : {taille_json} o, {taille_json / PERIODE:.1f} o/s | "
              f"binaire : {len(binaire)} o, {len(binaire) / PERIODE:.1f} o/s")
        time.sleep(PERIODE)
except KeyboardInterrupt:
    # Arrêt normal (Ctrl+C) : le nœud annonce lui-même son départ
    client.publish(TOPIC_ETAT, "ARRET", qos=1, retain=True).wait_for_publish(3)
    client.disconnect()
    client.loop_stop()
