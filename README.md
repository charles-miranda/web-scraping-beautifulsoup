# 🕷️ Web Scraper — BeautifulSoup

Scraper desarrollado en Python con BeautifulSoup para extraer información de libros desde [books.toscrape.com](https://books.toscrape.com), un sitio público diseñado para practicar web scraping. Exporta los datos en 3 formatos: CSV, Excel y base de datos SQLite.

---

## 📋 ¿Qué extrae?

Por cada libro extrae los siguientes campos:

| Campo | Descripción | Ejemplo |
|---|---|---|
| `titulo` | Nombre del libro | A Light in the Attic |
| `precio_gbp` | Precio en libras esterlinas | 51.77 |
| `rating` | Calificación del 1 al 5 | 3 |
| `disponible` | Disponibilidad en stock | In stock |
| `fecha_extrac` | Fecha de extracción | 2026-03-29 |

---

## 🛠️ Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Requests | Peticiones HTTP al sitio web |
| BeautifulSoup4 | Parseo y extracción del HTML |
| Pandas | Estructuración y exportación de datos |
| OpenPyXL | Exportación a Excel |
| SQLite | Base de datos local para almacenamiento |
| Logging | Trazabilidad completa del proceso |

---

## 📁 Estructura del Proyecto

```
web-scraping-beautifulsoup/
│
├── scraper.py        # Script principal del scraper
├── requirements.txt  # Dependencias del proyecto
├── .gitignore
├── README.md
│
├── data/             # Archivos generados (no versionados)
│   ├── libros_YYYYMMDD.csv
│   ├── libros_YYYYMMDD.xlsx
│   └── libros.db
│
└── logs/             # Logs de ejecución (no versionados)
    └── scraper_YYYYMMDD.log
```

---

## ⚙️ Instalación y Uso

### 1. Clonar el repositorio
```bash
git clone https://github.com/charles-miranda/web-scraping-beautifulsoup.git
cd web-scraping-beautifulsoup
```

### 2. Crear entorno virtual e instalar dependencias
```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

### 3. Ejecutar el scraper
```bash
python scraper.py
```

### 4. Revisar los resultados
Los archivos se generan automáticamente en la carpeta `data/`:

```
data/
├── libros_20260329.csv    ← Abrir con Excel o Power BI
├── libros_20260329.xlsx   ← Abrir directamente en Excel
└── libros.db              ← Consultar con SQLite o DB Browser
```

---

## 📤 Outputs generados

| Archivo | Formato | Uso sugerido |
|---|---|---|
| `libros_YYYYMMDD.csv` | CSV | Power BI, Looker Studio, análisis en Python |
| `libros_YYYYMMDD.xlsx` | Excel | Análisis directo, reportes |
| `libros.db` | SQLite | Consultas SQL, integración con pipelines ETL |

---

## ⚙️ Configuración

Puedes ajustar estos parámetros al inicio de `scraper.py`:

```python
MAX_PAGINAS = 5   # Número de páginas a scrapear (50 libros por página)
                  # Cambia a 50 para extraer el catálogo completo (1000 libros)
```

---

## 📊 Ejemplo de salida en consola

```
INICIO DEL SCRAPER — books.toscrape.com
Scrapeando página 1...   Libros extraídos: 50
Scrapeando página 2...   Libros extraídos: 50
Scrapeando página 3...   Libros extraídos: 50
Scrapeando página 4...   Libros extraídos: 50
Scrapeando página 5...   Libros extraídos: 50

TOTAL LIBROS EXTRAÍDOS : 250
PÁGINAS PROCESADAS     : 5
PRECIO PROMEDIO        : £35.24
RATING PROMEDIO        : 3.0/5
CSV guardado   : data/libros_20260329.csv
Excel guardado : data/libros_20260329.xlsx
SQLite guardado: data/libros.db
SCRAPER COMPLETADO EXITOSAMENTE
```

---

## 🔍 ¿Cómo funciona?

El scraper sigue este flujo:

```
1. Petición HTTP a la página
        │
        ▼
2. BeautifulSoup parsea el HTML
        │
        ▼
3. Extrae título, precio, rating y disponibilidad
        │
        ▼
4. Pasa a la siguiente página (paginación automática)
        │
        ▼
5. Exporta todo a CSV, Excel y SQLite
```

**Buenas prácticas implementadas:**
- `time.sleep(1)` entre peticiones para no sobrecargar el servidor
- `User-Agent` en los headers para identificar correctamente el cliente
- Manejo de errores con `try/except` por cada libro
- Logging completo para trazabilidad

---

## ⚠️ Consideraciones éticas

- Este scraper está diseñado para usarse en **books.toscrape.com**, un sitio creado específicamente para practicar web scraping.
- Siempre revisa el archivo `robots.txt` del sitio antes de scrapear: `https://sitio.com/robots.txt`
- Respeta los términos de uso de cada sitio web.
- Usa pausas entre peticiones para no sobrecargar los servidores.

---

## 👤 Autor

**Charles Miranda Vilca**  
Analista de Datos | Business Intelligence | Automatización

[![LinkedIn](https://img.shields.io/badge/LinkedIn-charles--mirandavilca-blue)](https://linkedin.com/in/charles-mirandavilca)
[![GitHub](https://img.shields.io/badge/GitHub-charles--miranda-black)](https://github.com/charles-miranda)
