# Student: Muhammad Salman
# Student ID: CU-5267-2024
# Task 3: Shipping Cost
# Refactoring: Replace Conditional with a Lookup Table.

# Original conditional version, kept to record the old behaviour.
def old_shipping_cost(city):
    if city == "Peshawar":
        return 100
    elif city == "Lahore":
        return 250
    elif city == "Karachi":
        return 300
    else:
        return 400


# Safety-net tests before refactoring.
assert old_shipping_cost("Peshawar") == 100
assert old_shipping_cost("Lahore") == 250
assert old_shipping_cost("Karachi") == 300
assert old_shipping_cost("Quetta") == 400
print("Safety-net tests passed")

# Store city rates as data.
DEFAULT_RATE = 400
SHIPPING_RATES = {
    "Peshawar": 100,
    "Lahore": 250,
    "Karachi": 300
}


def shipping_cost(city):
    return SHIPPING_RATES.get(city, DEFAULT_RATE)


# Repeat the same tests after refactoring.
assert shipping_cost("Peshawar") == 100
assert shipping_cost("Lahore") == 250
assert shipping_cost("Karachi") == 300
assert shipping_cost("Quetta") == 400
print("Tests still pass after refactoring")
print(
    "Example rates:",
    shipping_cost("Peshawar"),
    shipping_cost("Lahore"),
    shipping_cost("Karachi"),
    shipping_cost("Quetta")
)
