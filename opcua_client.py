from opcua import Client
import pandas as pd
import time
from datetime import datetime, timezone
import os

URL = "opc.tcp://localhost:4840"

def get_csv_file():
    now = datetime.now()
    filename = f"OPC_Log_{now.strftime('%Y-%m-%d_%H')}.csv"
    os.makedirs("logs", exist_ok=True)
    path = os.path.join("logs", filename)

    if not os.path.exists(path):
        df = pd.DataFrame(columns=[
            "Timestamp", "Epoch",
            "Tag1","Tag2","Tag3","Tag4","Tag5",
            "Tag6","Tag7","Tag8","Tag9","Tag10"
        ])
        df.to_csv(path, index=False)

    return path


client = Client(URL)
client.connect()
print("Connected to OPC UA Server")

# 🔥 CORRECT WAY: browse Objects children
objects = client.get_objects_node()
children = objects.get_children()

dummy = None
for child in children:
    if child.get_browse_name().Name == "DummyTags":
        dummy = child
        break

if dummy is None:
    raise Exception("DummyTags object not found")

# Get tag nodes
tag_nodes = []
for child in dummy.get_children():
    tag_nodes.append(child)

if len(tag_nodes) < 10:
    raise Exception("Less than 10 tags found")

print("DummyTags and Tag nodes discovered")

current_hour = datetime.now().hour
csv_file = get_csv_file()

try:
    while True:
        now = datetime.now()

        if now.hour != current_hour:
            current_hour = now.hour
            csv_file = get_csv_file()

        values = [node.get_value() for node in tag_nodes[:10]]

        row = {
            "Timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
            "Epoch": int(now.replace(tzinfo=timezone.utc).timestamp()),
            "Tag1": values[0], "Tag2": values[1], "Tag3": values[2],
            "Tag4": values[3], "Tag5": values[4],
            "Tag6": values[5], "Tag7": values[6],
            "Tag8": values[7], "Tag9": values[8], "Tag10": values[9],
        }

        pd.DataFrame([row]).to_csv(csv_file, mode="a", header=False, index=False)
        print("Logged:", row)

        time.sleep(60)

except KeyboardInterrupt:
    client.disconnect()
    print("Client stopped")
