from lookup import find_all
from save import save_details_json

def main():
    latitude = 54.185778
    longitude = 19.405199
    radius = 1000  # 1km radius
    place_types = [ 'cafe', 'gym', 'bakery']
    
    print(f"Searching for businesses within {radius}m of ({latitude}, {longitude})...")
    
    for business in find_all(latitude, longitude, radius, place_types):
        save_details_json(business, filename="details.json")
    
if __name__ == "__main__":
    businesses = main()
