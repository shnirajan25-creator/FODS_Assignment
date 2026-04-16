def search_country(countries_list, country):
    """
    Accepts a list of countries and a country to search.
    Returns the index if found, otherwise a 'Not Found in List' message.
    """
    if country in countries_list:
        return countries_list.index(country)
    else:
        return "Not Found in List"


# Test cases
countries1 = ["Nepal", "India", "China", "USA"]
countries2 = ["Germany", "France", "Italy"]
countries3 = ["Japan", "South Korea", "Thailand"]

# Function calls and output
print("Search in List 1: India →", search_country(countries1, "India"))
print("Search in List 1: Brazil →", search_country(countries1, "Brazil"))

print("\nSearch in List 2: Italy →", search_country(countries2, "Italy"))
print("Search in List 2: Spain →", search_country(countries2, "Spain"))

print("\nSearch in List 3: Japan →", search_country(countries3, "Japan"))
print("Search in List 3: China →", search_country(countries3, "China"))