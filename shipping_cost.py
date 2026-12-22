# Student: Muhammad Salman
# Student ID: CU-5267-2024
# Lab Task 08 - Task 3: Shipping Cost
# Refactored Code
# Refactoring: Replace Conditional with a Lookup Table.

# Store city rates as data instead of using a long if/elif chain.
DEFAULT_RATE = 400
SHIPPING_RATES = {
    "Peshawar": 100,
    "Lahore": 250,
    "Karachi": 300
}


def shipping_cost(city):
    """Return the shipping cost for a city."""
    return SHIPPING_RATES.get(city, DEFAULT_RATE)


# Run the same tests used for the legacy implementation.
assert shipping_cost("Peshawar") == 100
assert shipping_cost("Lahore") == 250
assert shipping_cost("Karachi") == 300
assert shipping_cost("Quetta") == 400

print("Refactored code tests passed")
print(
    "Example rates:",
    shipping_cost("Peshawar"),
    shipping_cost("Lahore"),
    shipping_cost("Karachi"),
    shipping_cost("Quetta")
)
