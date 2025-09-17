import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extracts filename from URL or generates one using hash if missing"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:
        # If no filename in URL, generate one
        filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"
    return filename

def download_image(url, folder="Fetched_Images"):
    """Download a single image and save it to the folder"""
    try:
        # Create folder if it doesn’t exist
        os.makedirs(folder, exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for bad status codes

        # Extract or generate filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(folder, filename)

        # Prevent duplicates
        if os.path.exists(filepath):
            print(f"↻ Skipped duplicate: {filename}")
            return False

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return True

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
        return False
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")
        return False

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs (comma-separated)
    urls = input("Please enter image URL(s), separated by commas: ").split(",")

    success_count = 0
    for url in [u.strip() for u in urls if u.strip()]:
        if download_image(url):
            success_count += 1

    print(f"\n✅ Finished fetching {success_count} image(s).")
    print("🤝 Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
