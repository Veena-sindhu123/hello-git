import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "smart/home/control"

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = mqtt.Client()

client.on_message = on_message

client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)

print("Listening for messages...")

client.loop_forever()