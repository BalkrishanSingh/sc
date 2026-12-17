# Practical 1: Crisp vs Fuzzy membership for "Warm Room" in Inverter AC Climate Control


def crisp_warm(temp):
    # Conventional thermostat activates high cooling sharply at 26 C
    return 1 if temp >= 26 else 0


def fuzzy_warm(temp):
    # Thermal discomfort rises gradually from 20 C to 30 C
    if temp <= 20:
        return 0.0
    if temp >= 30:
        return 1.0
    return (temp - 20) / 10


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print("Temp (C)   Crisp   Fuzzy")
for temp in [16, 20, 23, 25.9, 26, 27.5, 30, 34]:
    print(f"{temp:<10} {crisp_warm(temp):<7} {fuzzy_warm(temp):.2f}")
