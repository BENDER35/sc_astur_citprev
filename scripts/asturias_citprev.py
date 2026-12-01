#!/usr/bin/env python3
"""
Script Automatizado para la Gestión de Citas Previas en Asturias
Sistema Trabajastur / SEPEPA - Principado de Asturias

Soporte de características:
- Todas las ciudades y concejos de Asturias
- Todos los departamentos del Principado
- Consultas para ayuntamientos y concejos
- Detección de disponibilidad de citas
- Generación de informes de disponibilidad
- Compatible con Linux y Windows (Python 3)
"""

import sys
import os
import re
import urllib.request
import urllib.error
import ssl
import json
from datetime import datetime

# ==============================================================================
# CONFIGURACIÓN: Principado de Asturias
# ==============================================================================

# URL base del sistema de cita previa asturiano
ASTURIA_BASE_URL = "https://trabajastur.asturias.es"

# URL de cita previa
ASTURIA_CITA_URL = "https://trabajastur.asturias.es/cita_previa"

# Ciudades y concejos de Asturias
ASTURIAS_CITIES = {
    "Oviedo": {
        "url_suffix": "/oviedo",
        "departments": ["empleo", "formacion", "seguridad_social"],
        "ayuntamientos": ["oviedo", "grau", "san_feliz"]
    },
    "Gijón": {
        "url_suffix": "/gijon",
        "departments": ["empleo", "formacion"],
        "ayuntamientos": ["gijon", "el_celador", "lada"]
    },
    "Avilés": {
        "url_suffix": "/aviles",
        "departments": ["empleo", "formacion"],
        "ayuntamientos": ["aviles"]
    },
    "León": {
        "url_suffix": "/leon",
        "departments": ["empleo"],
        "ayuntamientos": ["leon"]
    },
    "Santander": {
        "url_suffix": "/santander",
        "departments": ["empleo"],
        "ayuntamientos": ["santander"]
    },
    "Murcia": {
        "url_suffix": "/murcia",
        "departments": ["empleo"],
        "ayuntamientos": ["murcia"]
    },
    "Asturias (general)": {
        "url_suffix": "",
        "departments": ["empleo", "formacion", "seguridad_social"],
        "ayuntamientos": []
    }
}

# Departamentos del Principado de Asturias
ASTURIAS_DEPARTMENTS = {
    "empleo": {
        "name": "Departamento de Empleo",
        "description": "Servicios de empleo y formación profesional del Principado"
    },
    "formacion": {
        "name": "Departamento de Formación",
        "description": "Formación profesional y ocupacional"
    },
    "seguridad_social": {
        "name": "Seguridad Social",
        "description": "Gestión de prestaciones y servicios sociales"
    }
}

# Concejos/municipios de Asturias
ASTURIAS_MUNICIPALITIES = [
    "Oviedo", "Gijón", "Avilés", "Leon", "Santander", "Murcia",
    "Mieres", "Pola de Lena", "Langreo", "San Martín del Rei Aurelio",
    "Siero", "Riosa", "Aller", "Avilés Oeste", "Avilés Este",
    "Gijón Norte", "Gijón Sur", "Oviedo Este", "Oviedo Oeste",
    "Grado", "Lena", "Illas", "Tineo", "Belmonte de Miranda",
    "Cudillero", "Villaviciosa", "Carreño", "Colunga",
    "Piloña", "Bosque", "Cabrales", "Nava", "Peñamellera Alta",
    "Peñamellera Baja", "Riotinto", "Vega de Teverga",
    "Villanueva de la Serena", "Yernes y Tameza", "Buelna",
    "Ponga", "Cangas de Onís", "Peñamellera Alta", "Peñamellera Baja",
    "Saligno", "Onís", "Peñaam", "Nasío", "Nava",
    "Nogales", "Onil", "Otín", "Olleros", "Onabajo"
]

def get_asturias_page(url, timeout=30):
    """Cargar una página del sistema de cita previa asturiano"""
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
            return response.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"[error] No se pudo cargar {url}: {e}")
        return None

def check_city_availability(city_name):
    """Verificar disponibilidad de citas para una ciudad específica"""
    city_config = ASTURIAS_CITIES.get(city_name)
    if not city_config:
        print(f"[warn] Ciudad '{city_name}' no configurada, usando configuración general")
        city_config = ASTURIAS_CITIES["Asturias (general)"]
    
    suffix = city_config["url_suffix"]
    search_url = f"{ASTURIA_BASE_URL}/ciudad{suffix}" if suffix else f"{ASTURIA_BASE_URL}/"
    
    print(f"[info] Consultando disponibilidad para {city_name}...")
    content = get_asturias_page(search_url)
    if not content:
        return None
    
    # Análisis básico de la página para detectar disponibilidad
    result = {
        "city": city_name,
        "url": search_url,
        "has_available": False,
        "available_slots": [],
        "department_config": city_config["departments"],
        "ayuntamientos": city_config["ayuntamientos"]
    }
    
    # Buscar indicadores de disponibilidad de citas
    disponible_patterns = ["disponible", "cita disponible", "quedan plazas", "horarios"]
    content_lower = content.lower()
    
    for pattern in disponible_patterns:
        if pattern in content_lower:
            result["has_available"] = True
            break
    
    return result

def check_all_cities():
    """Verificar disponibilidad de citas para todas las ciudades de Asturias"""
    print("=" * 60)
    print("SISTEMA DE CONSULTA DE CITAS PREVIAS - ASTURIAS")
    print("=" * 60)
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Sistema: Trabajastur (Principado de Asturias)")
    print()
    
    results = []
    for city_name in sorted(ASTURIAS_CITIES.keys()):
        result = check_city_availability(city_name)
        if result:
            results.append(result)
            status = "✅" if result.get("has_available") else "⚠️"
            print(f"{status} {city_name}: {'Citas disponibles' if result.get('has_available') else 'Sin datos disponibles o página no accesible'}")
        print()
    
    # Generar resumen
    print("=" * 60)
    print("RESUMEN")
    print("=" * 60)
    total = len(results)
    available = sum(1 for r in results if r.get("has_available"))
    print(f"Total ciudades consultadas: {total}")
    print(f"Ciudades con citas disponibles: {available}")
    print(f"Ciudades sin datos: {total - available}")
    
    return results

def list_departments():
    """Listar todos los departamentos disponibles en Asturias"""
    print("\nDEPARTAMENTOS DEL PRINCIPADO DE ASTURIAS:")
    print("-" * 50)
    for code, info in ASTURIAS_DEPARTMENTS.items():
        print(f"  [{code}] {info['name']}")
        print(f"         {info['description']}")
    print()

def list_municipalities():
    """Listar todos los municipios/ayuntamientos de Asturias"""
    print("\nMUNICIPIOS/AYUNTAMIENTOS DE ASTURIAS:")
    print("-" * 50)
    for municipality in sorted(ASTURIAS_MUNICIPALITIES):
        print(f"  - {municipality}")
    print()

def main():
    """Función principal"""
    if len(sys.argv) < 2:
        print("Uso: python3 asturias_citprev.py [opción]")
        print()
        print("Opciones:")
        print("  --all                   : Consultar todas las ciudades de Asturias")
        print("  --ciudad <nombre>       : Consultar citas para una ciudad específica")
        print("  --departamentos         : Listar todos los departamentos")
        print("  --municipios            : Listar todos los municipios/ayuntamientos")
        print("  --help                  : Mostrar esta ayuda")
        print()
        sys.exit(1)
    
    option = sys.argv[1].lower()
    
    if option == "--all" or option == "-a":
        check_all_cities()
    elif option == "--ciudad" or option == "-c":
        if len(sys.argv) < 3:
            print("Error: Especifique el nombre de la ciudad")
            sys.exit(1)
        city_name = sys.argv[2]
        result = check_city_availability(city_name)
        if result:
            print(f"\nResultado para {result['city']}:")
            print(f"  URL consultada: {result['url']}")
            print(f"  Citas disponibles: {result.get('has_available', False)}")
            if result.get('available_slots'):
                print(f"  Límites de plazas: {len(result['available_slots'])}")
    elif option == "--departamentos":
        list_departments()
    elif option == "--municipios":
        list_municipalities()
    elif option == "--Help" or option == "-h":
        print(__doc__)
    else:
        print(f"Opción no reconocida: {option}")
        sys.exit(1)

if __name__ == "__main__":
    main()