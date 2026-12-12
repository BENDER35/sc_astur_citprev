# Mirror Status
- GitHub: https://github.com/BENDER35/sc_astur_citprev
- GitLab: https://gitlab.com/BENDER_5000/sc_astur_citprev

This project is mirrored between GitHub and GitLab for backup and accessibility.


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


## Uso en Windows

- **WSL2 (recomendado):** `wsl --install`, después abre Ubuntu y ejecuta los scripts `.sh` como en Linux.
- **PowerShell nativo:** los scripts de espejo tienen versión `.ps1` en `scripts/`:

```powershell
$env:GITLAB_TOKEN = "tu-token-de-gitlab"
.\scripts\mirror-to-gitlab.ps1
$env:GH_TOKEN = "tu-token-de-github"
.\scripts\mirror-to-github.ps1
```

- Si el script principal solo existe en Bash, ejecútalo desde WSL o Git Bash.


## Uso en Android

- **Termux (recomendado):** instala Termux desde F-Droid y ejecuta `pkg update && pkg install git openssh`; después clona el repositorio con `git clone <url>`.
- **Scripts de espejo para Termux:** están en `scripts/` con el sufijo `.termux.sh`:

```bash
export GITLAB_TOKEN="tu-token-de-gitlab"
./scripts/mirror-to-gitlab.termux.sh
export GH_TOKEN="tu-token-de-github"
./scripts/mirror-to-github.termux.sh
```

- Los scripts `.sh` originales también funcionan en Termux. Si alguna herramienta requiere escritorio, usa `proot-distro install ubuntu`.


## Versión Windows (.NET)

El espejo también está implementado en C#/.NET 10 en `dotnet/MirrorNet`:

```powershell
cd dotnet\MirrorNet
dotnet publish -c Release -r win-x64 --self-contained false
$env:GITLAB_TOKEN = "tu-token-de-gitlab"
.\bin\Release\net10.0\win-x64\publish\MirrorNet.exe --to=gitlab
$env:GH_TOKEN = "tu-token-de-github"
.\bin\Release\net10.0\win-x64\publish\MirrorNet.exe --to=github
```

Los repositorios de destino ya vienen configurados en `mirror.json`; también puedes indicarlos con `--repo=owner/name.git`.

<!-- PLATAFORMAS:INICIO -->
## Plataformas: Windows · Android (APK) · Termux y espejo GitHub <-> GitLab

| Plataforma | Versión en este repo | Uso |
|---|---|---|
| Linux | Programa principal del repo (`ver README`) | Ejecuta el programa como indica el README principal |
| Windows | `windows/sc-astur-citprev.cmd` / `windows/sc-astur-citprev.ps1` | `powershell -ExecutionPolicy Bypass -File windows\sc-astur-citprev.ps1 --list` · `windows\sc-astur-citprev.cmd` |
| Android (APK) | `android/sc-astur-citprev.apk` (WebView + puente a Termux) | Instala el APK y pulsa «Ejecutar en Termux» (requiere Termux de F-Droid) |
| Termux | `termux/sc-astur-citprev.sh` | `bash termux/sc-astur-citprev.sh --install` · `bash termux/sc-astur-citprev.sh --list` · `bash termux/sc-astur-citprev.sh --run 1` |

- **Espejo bidireccional automático:** GitHub: https://github.com/BENDER35/sc_astur_citprev · GitLab: https://gitlab.com/BENDER_5000/sc_astur_citprev
- GitLab → GitHub: *push mirror* nativo de GitLab (Settings → Repository → Mirroring) + respaldo `mirror-pull-gitlab.yml`.
- GitHub → GitLab: workflow `mirror-to-gitlab.yml` + `scripts/mirror.sh --to gitlab` (sin `--force`; si diverge, avisa).
- Verificar sin escribir: `bash scripts/mirror.sh --to gitlab --verify` y `bash scripts/mirror.sh --to github --verify`.
- Detalle completo y comandos de compilación: [`PLATAFORMAS.md`](PLATAFORMAS.md).
<!-- PLATAFORMAS:FIN -->
