import requests
import time
from typing import List, Optional
from dotenv import dotenv_values

api_key = dotenv_values(".env").get("YOUR_GOOGLE_MAPS_API_KEY")

def find_business_ids(latitude: float, longitude: float, radius: int, 
                     place_type: str = "business", max_results: int = 60) -> List[str]:
    ids = []
    base_url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
    
    # Initial search
    params = {
        'location': f'{latitude},{longitude}',
        'radius': min(radius, 50000),
        'type': place_type,
        'key': api_key
    }
    
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        
        if data.get('status') == 'OK':
            results = data.get('results', [])
            
            for place in results[:max_results]:
                ids.append(place.get('place_id', ''))
            
            while 'next_page_token' in data and len(ids) < max_results:
                time.sleep(2)
                
                params['pagetoken'] = data['next_page_token']
                response = requests.get(base_url, params=params)
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get('status') == 'OK':
                        for place in data.get('results', [])[:max_results - len(ids)]:
                            ids.append(place.get('place_id', ''))
                else:
                    break
        else:
            print(f"Error: {data.get('status')} - {data.get('error_message', 'Unknown error')}")
    else:
        print(f"HTTP Error: {response.status_code}")
    
    return ids

def get_business_details(place_id: str) -> Optional[dict]:
    details_url = "https://maps.googleapis.com/maps/api/place/details/json"
    params = {
        'place_id': place_id,
        'fields': 'name,formatted_address,formatted_phone_number,website,rating,user_ratings_total,types,geometry/location',
        'key': api_key
    }
    
    response = requests.get(details_url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        if data.get('status') == 'OK':
            result = data.get('result', {})
            location = result.get('geometry', {}).get('location', {})
            if location:
                result['geometry'] = {
                    'lat': location.get('lat'),
                    'lng': location.get('lng')
                }
            return result
    
    return None

def find_all(latitude: float, longitude: float, radius: int, place_types: List[str] = ['establishment']) -> List[str]:
    seen_place_ids = set()
    details = []

    for place_type in place_types:
        print(f"Searching for: {place_type}")
        ids = find_business_ids(latitude, longitude, radius, place_type)
        
        for place_id in ids:
            if place_id not in seen_place_ids:
                business_details = get_business_details(place_id)
                details.append(business_details)
                seen_place_ids.add(place_id)
        
        # delay between different type searches to avoid rate limiting
        if place_type != place_types[-1]:
            time.sleep(1)

    return details
