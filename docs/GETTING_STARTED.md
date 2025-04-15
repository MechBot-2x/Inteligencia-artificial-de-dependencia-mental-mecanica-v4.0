# GETTING_STARTED.md - Guía de Inicio Rápido v4.0

```
docs/
├── GETTING_STARTED.md              # Este documento principal
└── getting_started/
    ├── INSTALLATION.md             # Instalación detallada
    ├── QUICKSTART.md               # Tutorial rápido
    ├── SAMPLES/                    # Proyectos de ejemplo
    │   ├── basic_project/          # Ejemplo básico
    │   └── advanced_project/       # Ejemplo avanzado
    └── TROUBLESHOOTING.md         # Solución de problemas iniciales
```

## Documento Principal (`GETTING_STARTED.md`)

```markdown
# 🚀 Guía de Inicio Rápido - MechanicalMind AI v4.0

```mermaid
graph TD
    A[Instalación] --> B[Configuración]
    B --> C[Primer Análisis]
    C --> D[Integración Avanzada]
```

## 1. Instalación Rápida
```bash
# Opción 1: Instalación global
pip install mechanicalmind-ai

# Opción 2: Entorno virtual (recomendado)
python -m venv .mmai_env
source .mmai_env/bin/activate
pip install mechanicalmind-ai
```
*[Ver instalación avanzada](./getting_started/INSTALLATION.md)*

## 2. Configuración Inicial
```bash
# Configurar API key (opcional para versión Cloud)
mmai config set API_KEY=tu_key_123

# Verificar instalación
mmai doctor
```
✅ Salida esperada:
```
System check:
✓ Python 3.10+
✓ Dependencies OK
✓ Knowledge Base v4.0.2
```

## 3. Primer Análisis
```bash
# Analizar proyecto actual
mmai analyze . --output html

# Abrir reporte generado
open ./mmai_report.html
```
*[Ejemplo de reporte](./getting_started/SAMPLES/basic_project/report_sample.png)*

## 4. Pasos Siguientes
- [Tutorial completo](./getting_started/QUICKSTART.md)
- [Proyectos de ejemplo](./getting_started/SAMPLES/)
- [Solución de problemas](./getting_started/TROUBLESHOOTING.md)

## 📋 Requisitos Mínimos
| Componente | Versión |
|------------|---------|
| Python | 3.10+ |
| pip | 22.3+ |
| Sistema Operativo | Linux/macOS/Windows WSL2 |

---

> ⏱ **Tiempo estimado**: 5-7 minutos para primer análisis  
> 👨‍💻 **Equipo de Ingeniería**: [Soporte Técnico](mailto:eng-support@mechanicalmind.ai)  
> 🔄 **Última Actualización**: {{LAST_UPDATED}}
```

## Subdocumento de Instalación (`INSTALLATION.md`)

```markdown
# 🔧 Instalación Detallada

## 1. Instalación Básica
### Windows (PowerShell)
```powershell
winget install MechanicalMind.AI.CLI
```

### Linux/macOS
```bash
curl -sSL https://install.mechanicalmind.ai | bash
```

## 2. Instalación para Desarrollo
```bash
git clone https://github.com/mechanicalmind/ai-core-v4.git
cd ai-core-v4
pip install -e .[dev]
```

## 3. Contenedores Docker
```bash
docker run -v $(pwd):/project mechanicalmind/ai:4.0 analyze /project
```

## 4. Verificación
```bash
# Ver versión instalada
mmai --version

# Verificar integridad
mmai doctor --full
```

## Requisitos Avanzados
| Escenario | Requisitos Adicionales |
|-----------|------------------------|
| Análisis GPU | CUDA 11.7+ |
| Entorno Cloud | AWS CLI / Azure CLI |
| Plugins IDE | VSCode 1.80+ |
```

## Tutorial Rápido (`QUICKSTART.md`)

```markdown
# 🏁 Tutorial Rápido en 5 Pasos

```mermaid
sequenceDiagram
    Usuario->>+CLI: mmai init
    CLI->>+Sistema: Crea configuración
    Usuario->>+CLI: mmai analyze
    CLI->>+Servicio: Envía proyecto
    Servicio-->>-CLI: Devuelve reporte
    CLI->>+Usuario: Muestra resultados
```

## Paso 1: Inicializar Proyecto
```bash
mmai init --preset python
```
*Crea `.mmai/config.yaml` con:*
```yaml
analysis:
  python:
    enabled: true
    version: 3.10+
```

## Paso 2: Primer Análisis
```bash
mmai analyze --quick
```

## Paso 3: Interpretar Resultados
```bash
mmai report --interactive
```
*Atajos útiles:*
- `Tab`: Navegar entre problemas
- `Enter`: Ver detalles
- `F`: Aplicar solución

## Paso 4: Corregir Problemas
```bash
mmai fix --all
```

## Paso 5: Integrar con CI
```bash
# Ejemplo para GitHub Actions
mmai gen-ci github -o .github/workflows/mmai.yml
```

*[Ver tutorial extendido con ejemplos](./SAMPLES/basic_project/)*
```

## Estructura de Ejemplos (`SAMPLES/`)

```
getting_started/SAMPLES/
├── basic_project/
│   ├── README.md
│   ├── src/
│   │   └── main.py
│   ├── requirements.txt
│   └── mmai_report_sample.html
└── advanced_project/
    ├── docker-compose.yml
    ├── multi_lang/
    │   ├── python/
    │   └── javascript/
    └── custom_config.yaml
```

## Solución de Problemas (`TROUBLESHOOTING.md`)

```markdown
# 🛠 Solución de Problemas Iniciales

## Síntomas Comunes
| Síntoma | Solución | Comando Verificación |
|---------|----------|----------------------|
| No se detectan dependencias | Verificar estructura de proyecto | `mmai debug dependencies` |
| Conexión API fallida | Verificar configuración | `mmai config check` |
| Análisis muy lento | Usar modo rápido | `mmai analyze --quick` |

## Comandos de Diagnóstico
```bash
# Ver logs detallados
mmai --verbose analyze .

# Generar reporte de diagnóstico
mmai debug --report > debug_report.txt

# Resetear configuración
mmai config reset
```

## Problemas Conocidos
1. **Proyectos muy grandes** (>10k archivos):
   ```bash
   mmai analyze . --max-files=5000
   ```
2. **Conflictos de dependencias**:
   ```bash
   mmai analyze --dependency-depth=2
   ```

## Soporte Técnico
```bash
# Generar información para soporte
mmai support --generate-ticket
```
*[Ver canales de soporte](../SUPPORT.md)*
```

## Flujo de Trabajo del Equipo

1. **Actualización de Documentación**:
   ```bash
   # Script de actualización semiautomática
   python scripts/docs_sync.py --version 4.0
   ```

2. **Validación de Ejemplos**:
   ```bash
   # Ejecutar tests en proyectos de ejemplo
   pytest docs/getting_started/SAMPLES/test_samples.py
   ```

3. **Control de Calidad**:
   - Revisión por pares de documentos
   - Actualización con cada release menor
   - Integración con sistema de feedback

¿Necesitas que desarrolle más alguna sección específica o prefieres continuar con otro documento? El equipo está listo para:

1. Ampliar la sección de troubleshooting
2. Desarrollar tutoriales específicos por lenguaje
3. Crear vídeos demostrativos embebidos
4. Preparar material para workshops
