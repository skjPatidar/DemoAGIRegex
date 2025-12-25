import os
import requests
from pathlib import Path

def search_image(topic):
    """
    Search for an image for the given topic.
    
    Steps:
    1. Check local image_db folder first (cached images)
    2. If not found locally, search online (Unsplash/Pixabay)
    3. Save the found/downloaded image to image_db for future use
    
    Returns the file path of the cached/saved image, or None if not found/generated.
    """
    db_folder = "image_db"
    
    # Ensure image_db folder exists
    Path(db_folder).mkdir(exist_ok=True)
    
    # Step 1: Check local cache first
    if os.path.exists(db_folder):
        for file in os.listdir(db_folder):
            if topic.lower() in file.lower():
                local_path = os.path.join(db_folder, file)
                print(f"✓ Found cached image locally: {local_path}")
                return local_path
    
    # Step 2: Not in cache - search online and cache it
    print(f"✗ Image '{topic}' not in local cache. Searching online...")
    
    try:
        # Try Unsplash API first
        url = f"https://api.unsplash.com/search/photos"
        params = {
            "query": topic,
            "per_page": 1,
            "client_id": "demo"
        }
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("results") and len(data["results"]) > 0:
                image_url = data["results"][0].get("urls", {}).get("regular")
                if image_url:
                    # Download and save image to cache
                    cached_path = _download_and_cache_image(image_url, topic, db_folder)
                    if cached_path:
                        return cached_path
    except Exception as e:
        print(f"Warning: Failed to fetch from Unsplash: {e}")
    
    # Step 3: Fallback to Pixabay API
    try:
        url = "https://pixabay.com/api/"
        params = {
            "q": topic,
            "per_page": 1,
            "key": "demo"
        }
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("hits") and len(data["hits"]) > 0:
                image_url = data["hits"][0].get("webformatURL")
                if image_url:
                    cached_path = _download_and_cache_image(image_url, topic, db_folder)
                    if cached_path:
                        return cached_path
    except Exception as e:
        print(f"Warning: Failed to fetch from Pixabay: {e}")
    
    print(f"⚠ No image found for '{topic}'. Consider adding one to {db_folder}/ manually or check your internet connection.")
    return None


def _download_and_cache_image(image_url, topic, db_folder):
    """Download image from URL and save to local cache for future use."""
    try:
        response = requests.get(image_url, timeout=10)
        if response.status_code == 200:
            # Determine file extension from URL or use jpg as default
            extension = image_url.split('.')[-1].split('?')[0]  # Remove query params
            if extension not in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                extension = 'jpg'
            
            # Create filename based on topic
            filename = f"{topic.replace(' ', '_')}.{extension}"
            filepath = os.path.join(db_folder, filename)
            
            # Save image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Image found online and cached for future use: {filepath}")
            return filepath
    except Exception as e:
        print(f"Warning: Failed to download and cache image: {e}")
    
    return None
