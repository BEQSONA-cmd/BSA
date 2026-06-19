from find import find_all
from save import save_details_json


def main():
    
    latitude = 54.156511
    longitude = 19.404774
    radius = 1000  # 1km radius
    place_types = ['restaurant', 'cafe', 'store', 'gym', 'bakery']
    
    print(f"Searching for businesses within {radius}m of ({latitude}, {longitude})...")
    
    details = find_all(latitude, longitude, radius, place_types)
    save_details_json(details, "details.json")
    


if __name__ == "__main__":
    businesses = main()