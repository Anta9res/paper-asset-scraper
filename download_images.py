import os
import requests
import re

# Create a directory to save images if it doesn't exist
if not os.path.exists('images'):
    os.makedirs('images')

# Read URLs from the file
with open('image_urls.txt', 'r') as f:
    urls = f.read().splitlines()

for i, url in enumerate(urls):
    try:
        # Determine file extension
        if 'wx_fmt=jpeg' in url or '.jpg' in url:
            ext = '.jpg'
        elif 'wx_fmt=png' in url or '.png' in url or 'mmbiz_png' in url:
            ext = '.png'
        elif 'wx_fmt=gif' in url or '.gif' in url:
            ext = '.gif'
        elif 'tp=webp' in url:
            ext = '.webp'
        else:
            # try to get from url path
            match = re.search(r'\.(jpg|jpeg|png|gif|webp)', url, re.IGNORECASE)
            if match:
                ext = '.' + match.group(1).lower()
            else:
                ext = '.jpg' # default to jpg

        # Download the image
        print(f'Downloading {url}')
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Save the image
        filename = f'images/image_{i+1}{ext}'
        with open(filename, 'wb') as out_file:
            out_file.write(response.content)
        print(f'Successfully downloaded {filename}')

    except requests.exceptions.RequestException as e:
        print(f"Error downloading {url}: {e}")
    except Exception as e:
        print(f"An error occurred for {url}: {e}")

print("Image download process finished.") 