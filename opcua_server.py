from opcua import Server
import time
import random

server = Server()
server.set_endpoint("opc.tcp://localhost:4840")

uri = "http://example.freeopcua.server"
idx = server.register_namespace(uri)

print("Namespace index =", idx)

objects = server.get_objects_node()
dummy = objects.add_object(idx, "DummyTags")

tags = []
for i in range(1, 11):
    var = dummy.add_variable(idx, f"Tag{i}", 0)
    var.set_writable()
    tags.append(var)

server.start()
print("OPC UA Server started at opc.tcp://localhost:4840")

try:
    while True:
        for t in tags:
            t.set_value(random.randint(1, 100))
        time.sleep(1)

except KeyboardInterrupt:
    server.stop()
    print("Server stopped")
