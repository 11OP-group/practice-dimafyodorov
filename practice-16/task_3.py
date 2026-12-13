server_a = {s for s in input("Сервер А> ").split()}
server_b = {s for s in input("Сервер Б> ").split()}

print("Общие:", *server_a.intersection(server_b), sep=" ")
print("Потерянные:", *server_a.difference(server_b), sep=" ")
