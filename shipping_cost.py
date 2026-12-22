# Student: Muhammad Salman
# Student ID: CU-5267-2024
# Lab Task 08 - Task 3: Shipping Cost
# Legacy Code

def shipping_cost(city):
    if city == "Peshawar":
        return 100
    elif city == "Lahore":
        return 250
    elif city == "Karachi":
        return 300
    else:
        return 400


# Basic checks for the original implementation.
assert shipping_cost("Peshawar") == 100
assert shipping_cost("Lahore") == 250
assert shipping_cost("Karachi") == 300
assert shipping_cost("Quetta") == 400

print("Legacy code tests passed")
print(
    "Example rates:",
    shipping_cost("Peshawar"),
    shipping_cost("Lahore"),
    shipping_cost("Karachi"),
    shipping_cost("Quetta")
)
