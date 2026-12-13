ids_base = {s for s in input("База> ").split()}

for id in input("Входящие> ").split():
    if id in ids_base:
        print("OK")
    else:
        ids_base.add(id)
        print("ADDED")
