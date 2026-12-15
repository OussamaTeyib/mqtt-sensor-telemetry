
import random
import time
import json
import paho.mqtt.client as mqtt

# Configuration du noeud
NODE_ID = "NODE_001"
BROKER = "localhost"
PORT = 1883
TOPIC = "industrie/noeud1/mesures"

# Création du client MQTT
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=NODE_ID
)

# Connexion au broker
client.connect(BROKER, PORT, 60)
client.loop_start()

print("Connexion au broker MQTT...")
print("Noeud de telemetrie actif !")

try:
    while True:

        # Simulation des mesures
        data = {
            "node_id": NODE_ID,
            "temperature": round(random.uniform(20, 35), 2),
            "pression": round(random.uniform(1, 5), 2),
            "humidite": round(random.uniform(30, 80), 2)
        }

        # Conversion en JSON
        message = json.dumps(data)

        # Publication MQTT
        client.publish(TOPIC, message)

        print("Donnees envoyees :", message)

        time.sleep(1)

except KeyboardInterrupt:
    print("Arret du noeud.")

finally:
    client.loop_stop()
    client.disconnect()
