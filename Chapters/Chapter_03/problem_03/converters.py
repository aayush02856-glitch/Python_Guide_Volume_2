# Write converters.py with functions for kilometres to miles and kilograms to pounds.
# Add a __main__ guard that runs a few quick checks when the file is executed directly.`

def kg_to_pounds(kg_unit) -> float :
    return round(kg_unit * 2.20462, 3)

def km_to_miles(km_unit) -> float :
    return round(km_unit * 0.621371, 3)

def main():
    # Suppose the data is : 
    kg_unit = 16.58
    km_unit = 8514

    print(f"{kg_unit} kg is equal to {kg_to_pounds(kg_unit)} pounds.")
    print(f"{km_unit} km is equal to {km_to_miles(km_unit)} miles.")

if __name__ == "__main__" :
    main()