cia = {s for s in input("ЦРУ> ").split()}
mi6 = {s for s in input("МИ-6> ").split()}
kgb = {s for s in input("КГБ> ").split()}

# cia = {"Bond", "Smith", "Hunt"}
# mi6 = {"Bond", "Power", "Hunt"}
# kgb = {"Petrov", "Hunt", "Ivanov"}

cia_and_mi6 = sorted(cia.intersection(mi6).difference(kgb))
cia_or_mi6 = sorted(cia.symmetric_difference(mi6).difference(kgb))
in_all = sorted(cia.intersection(mi6).intersection(kgb))

print(cia_and_mi6)
print(cia_or_mi6)
print(in_all)

print(
    f"{' и '.join(cia_and_mi6)} {' и '.join(cia_or_mi6)} не пересекаются, {' и '.join(in_all)} есть в КГБ"
)
