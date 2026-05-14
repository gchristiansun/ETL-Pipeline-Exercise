import time
import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebkit/537.36"
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}

def fetching_content(url):
    """Mengambil konten HTML dari URL yang diberikan"""
    session = requests.Session()
    response = session.get(url, headers=HEADERS)
    try:
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"Terjadi kesalahan ketika melakukan requests terhadap {url}: {e}")
        return None
    
def extract_fashion_data(root_div):
    """Mengambil data fashion berupa nama produk, harga, rating, warna, ukuran, dan jenis kelamin"""
    product_name = root_div.find('h3').text
    price_element = root_div.find('span', class_='price')
    price = price_element.text.strip() if price_element else None
    rating = root_div.find_all('p')[0].text
    colors = root_div.find_all('p')[1].text
    size = root_div.find_all('p')[2].text
    gender = root_div.find_all('p')[3].text

    products_item = {
        "Product": product_name,
        "Price": price,
        "Rating": rating,
        "Colors": colors,
        "Size": size,
        "Gender": gender,
        "Timestamp": datetime.now().isoformat()
    }

    return products_item
    
def scrape_fashion(base_url, start_page=1, delay=2):
    """Fungsi utama untuk mengambil keseluruhan data, mulai dari requests hingga menyimpan dalam variabel data"""
    data = []
    page_number = start_page

    while True:
        if page_number == 1:
            url = base_url
        else:
            url = f"{base_url}/page{page_number}"
            
        print(f"Scraping halaman: {url}")

        content = fetching_content(url)
        if content:
            soup = BeautifulSoup(content, 'html.parser')
            root_tag = soup.find_all('div', class_='product-details')
            for root in root_tag:
                root_div = extract_fashion_data(root)
                data.append(root_div)

            next_button = soup.find('li', class_='next')
            if next_button:
                page_number += 1
                time.sleep(delay)
            else: 
                break

        else:
            break
    
    return data

    
