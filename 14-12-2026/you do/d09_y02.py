active_ids = {"V01", "V02", "V04"}

for id in active_ids:
    print(id)

active_ids.add("V03")
active_ids.update({"V04", "V05"})
active_ids.remove("V02")
active_ids.discard("V09")

print("Final count:", len(active_ids))

for id in active_ids:
    print(id)