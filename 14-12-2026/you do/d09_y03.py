robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}

all_equipment = robotics.union(electronics)
shared_equipment = robotics.intersection(electronics)
robotics_exclusive = robotics.difference(electronics)
electronics_exclusive = electronics.difference(robotics)
symmetric_difference = robotics.symmetric_difference(electronics)

print("All equipment:", all_equipment)
print("Shared equipment:", shared_equipment)
print("Robotics exclusive:", robotics_exclusive)
print("Electronics exclusive:", electronics_exclusive)
print("Symmetric difference:", symmetric_difference)

print("Equality check:", symmetric_difference == robotics_exclusive.union(electronics_exclusive))