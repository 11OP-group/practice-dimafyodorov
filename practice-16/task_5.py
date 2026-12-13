pool1 = {s for s in input("Ввод 1> ").split()}
pool2 = {s for s in input("Ввод 2> ").split()}
pool3 = {s for s in input("Ввод 3> ").split()}

# pool1 = {"1.1.1.1", "8.8.8.8"}
# pool2 = {"8.8.8.8", "2.2.2.2"}
# pool3 = {"1.1.1.1", "8.8.8.8", "3.3.3.3"}

# В любом, хотя бы в 1
any_pool = pool1.union(pool2).union(pool3)
# Во всех сразу
all_poll = pool1.intersection(pool2).intersection(pool3)

hiders = any_pool.difference(all_poll)

print(
    f"{' '.join(sorted(hiders))} ({' '.join(sorted(all_poll))} исключен, так как был везде)"
)
