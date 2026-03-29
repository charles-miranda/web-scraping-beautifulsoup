"""
scraper.py
----------
Web scraper con BeautifulSoup para extraer información
de libros desde books.toscrape.com.

Extrae: título, precio, rating y disponibilidad.
Exporta: CSV, Excel y base de datos SQLite.

Uso:
    python scraper.py
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
import logging
import os
import time
from datetime import datetime

# ─── CONFIGURACIÓN ────────────────────────────────────────────────────────────

BASE_URL    = "https://books.toscrape.com/catalogue/"
START_URL   = "https://books.toscrape.com/catalogue/page-1.html"
MAX_PAGINAS = 5  # Número de páginas a scrapear (50 libros por página)

OUTPUT_DIR  = os.path.join(os.path.dirname(__file__), 'data')
LOG_DIR     = os.path.join(os.path.dirname(__file__), 'logs')
FECHA_HOY   = datetime.now().strftime('%Y%m%d')

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# ─── LOGGING ──────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)-8s | %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, f'scraper_{FECHA_HOY}.log'), encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ─── CONVERSIÓN DE RATING ─────────────────────────────────────────────────────

RATING_MAP = {
    'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
}

# ─── FUNCIONES ────────────────────────────────────────────────────────────────

def obtener_pagina(url):
    """Realiza la petición HTTP y retorna el HTML parseado."""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except requests.RequestException as e:
        logger.error(f"Error al obtener {url}: {e}")
        return None


def extraer_libros(soup):
    """Extrae los datos de todos los libros de una página."""
    libros = []
    articulos = soup.find_all('article', class_='product_pod')

    for articulo in articulos:
        try:
            titulo       = articulo.h3.a['title']
            precio       = articulo.find('p', class_='price_color').text.strip().replace('Â', '').replace('£', '')
            rating_texto = articulo.p['class'][1]
            rating       = RATING_MAP.get(rating_texto, 0)
            disponible   = articulo.find('p', class_='instock availability').text.strip()

            libros.append({
                'titulo'      : titulo,
                'precio_gbp'  : float(precio),
                'rating'      : rating,
                'disponible'  : disponible,
                'fecha_extrac': datetime.now().strftime('%Y-%m-%d'),
            })
        except Exception as e:
            logger.warning(f"Error al extraer libro: {e}")
            continue

    return libros


def obtener_siguiente_pagina(soup):
    """Retorna la URL de la siguiente página o None si no existe."""
    siguiente = soup.find('li', class_='next')
    if siguiente:
        return BASE_URL + siguiente.a['href']
    return None


def guardar_csv(df):
    ruta = os.path.join(OUTPUT_DIR, f'libros_{FECHA_HOY}.csv')
    df.to_csv(ruta, index=False, encoding='utf-8-sig')
    logger.info(f"CSV guardado: {ruta}")


def guardar_excel(df):
    ruta = os.path.join(OUTPUT_DIR, f'libros_{FECHA_HOY}.xlsx')
    df.to_excel(ruta, index=False)
    logger.info(f"Excel guardado: {ruta}")


def guardar_sqlite(df):
    ruta = os.path.join(OUTPUT_DIR, 'libros.db')
    conn = sqlite3.connect(ruta)
    df.to_sql('libros', conn, if_exists='replace', index=False)
    conn.close()
    logger.info(f"SQLite guardado: {ruta}")


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    logger.info("=" * 55)
    logger.info("INICIO DEL SCRAPER — books.toscrape.com")
    logger.info("=" * 55)

    todos_los_libros = []
    url_actual = START_URL
    pagina = 1

    while url_actual and pagina <= MAX_PAGINAS:
        logger.info(f"Scrapeando página {pagina}: {url_actual}")
        soup = obtener_pagina(url_actual)

        if not soup:
            break

        libros = extraer_libros(soup)
        todos_los_libros.extend(libros)
        logger.info(f"Libros extraídos en página {pagina}: {len(libros)}")

        url_actual = obtener_siguiente_pagina(soup)
        pagina += 1
        time.sleep(1)  # Pausa entre peticiones para no sobrecargar el servidor

    if not todos_los_libros:
        logger.error("No se extrajeron datos.")
        return

    df = pd.DataFrame(todos_los_libros)

    logger.info("=" * 55)
    logger.info(f"TOTAL LIBROS EXTRAÍDOS: {len(df)}")
    logger.info(f"PÁGINAS PROCESADAS    : {pagina - 1}")
    logger.info(f"PRECIO PROMEDIO       : £{df['precio_gbp'].mean():.2f}")
    logger.info(f"RATING PROMEDIO       : {df['rating'].mean():.1f}/5")
    logger.info("=" * 55)

    guardar_csv(df)
    guardar_excel(df)
    guardar_sqlite(df)

    logger.info("SCRAPER COMPLETADO EXITOSAMENTE")


if __name__ == '__main__':
    main()
