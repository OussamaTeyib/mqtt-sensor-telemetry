import json
import random
import struct
import sys
import time
import paho.mqtt.client as mqtt

NODE_ID = "NODE_001"
TOPIC = "industrie/noeud1/mesures"
# Période en secondes, passée en argument (2 s par défaut)
PERIODE = float(sys.argv[1]) if len(sys.argv) > 1 else 2

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect("localhost", 1883)
client.loop_start()  # gère le réseau en arrière-plan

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
