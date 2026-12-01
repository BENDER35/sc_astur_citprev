# sc_astur_citprev - Scripts de Cita Previa para Asturias

## Descripción
Este repositorio contiene scripts automatizados para la gestión de citas previas en el **Principado de Asturias**, cubriendo todas las ciudades, concejos y departamentos de la región.

### Nombre de la convención
- `ciud` = Ciudad (Oviedo, Gijón, Avilés, etc.)
- `comu` = Comunidad autónoma (Asturias)
- `citprev` = Cita previa

## Estructura del repositorio
```
sc_astur_citprev/
├── scripts/              # Scripts Python y automatización
│   ├── asturias_citprev.py     # Script principal para Trabajastur
│   └── ...
├── src/                  # Código fuente y módulos
│   └── ...
├── dotnet/               # Aplicación .NET para Windows
│   └── MirrorNet/              # Aplicación .NET para mirroring
│       ├── MirrorNet.csproj
│       ├── Program.cs
│       └── mirror.json
├── docs/                 # Documentación
│   └── ...
├── tests/                # Pruebas y validación
│   └── ...
└── README.md             # Este archivo
## Scripts Disponibles

### asturias_citprev.py
Script principal para consultar y gestionar citas previas en Asturias.

**Comandos disponibles:**
- `python3 asturias_citprev.py --all` - Consultar disponibilidad en todas las ciudades
- `python3 asturias_citprev.py --ciudad Gijón` - Consultar para una ciudad específica
- `python3 asturias_citprev.py --departamentos` - Listar departamentos del Principado
- `python3 asturias_citprev.py --municipios` - Listar todos los municipios
- `python3 asturias_citprev.py --help` - Mostrar ayuda

### Características
- ✅ Todas las ciudades y concejos de Asturias: Oviedo, Gijón, Avilés, y demás localidades
- ✅ Todos los departamentos: Empleo, Formación, Seguridad Social
- ✅ Consulta de ayuntamientos y concejos
- ✅ Detección de disponibilidad de citas
- ✅ Informes de estado en Markdown
- ✅ Compatible con Linux y Windows

## Sistema Trabajastur
Los scripts están diseñados para interactuar con el sistema **Trabajastur** del Principado de Asturias:
- URL base: https://trabajastur.asturias.es
- Portal de cita previa: https://trabajastur.asturias.es/cita_previa

## Configuración
Para personalizar el script para ciudades específicas, edite el diccionario `ASTURIAS_CITIES` en el archivo `scripts/asturias_citprev.py` añadiendo o modificando:
- `url_suffix`: Sufijo de URL para la ciudad
- `departments`: Departamentos relevantes para esa ciudad
- `ayuntamientos`: Lista de concejos/municipios