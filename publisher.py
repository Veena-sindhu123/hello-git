import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "smart/home/control"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

client.publish(TOPIC, "Turn on bedroom light")

print("Message sent!")