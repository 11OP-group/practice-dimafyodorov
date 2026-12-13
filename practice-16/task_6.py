pool1 = {s for s in input("Ввод 1> ").split()}
pool2 = {s for s in input("Ввод 2> ").split()}
pool3 = {s for s in input("Ввод 3> ").split()}

# все доступные теоретически
all_ids = {str(i) for i in range(11)}
# Все кто пришёл
present_ids = pool1.union(pool2).union(pool3)

ghost = all_ids.difference(present_ids)

print(*sorted(ghost), sep=" ")
