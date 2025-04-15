# API Reference - MechanicalMind AI v4.0

## Estructura del Documento API

```
docs/
└── api/
    ├── REST_API.md                  # Documentación principal de la API REST
    ├── CLI_API.md                   # Referencia de comandos CLI  
    ├── SDK_PYTHON.md                # Uso del SDK Python
    └── examples/                    # Ejemplos prácticos
        ├── basic_usage.py           # Ejemplo básico
        ├── advanced_integration.py   # Integración avanzada
        └── error_handling.py        # Manejo de errores
```

## Documento Principal de API (`REST_API.md`)

```markdown
# MechanicalMind AI REST API v4.0

## 📌 Endpoints Base
`https://api.mechanicalmind.ai/v4`

## 🔐 Autenticación
```http
POST /auth/token
Content-Type: application/json

{
  "api_key": "your_api_key",
  "secret": "your_secret"
}
```

Respuesta:
```json
{
  "token": "jwt_token",
  "expires_in": 3600
}
```

## 🛠 Endpoints Principales

### 1. Análisis de Proyectos
```http
POST /analysis/project
Authorization: Bearer <token>
Content-Type: multipart/form-data

-- Form Data --
project: <zip_file>
config: {
  "strict_mode": true,
  "auto_fix": false
}
```

Respuesta:
```json
{
  "analysis_id": "uuid",
  "status": "processing",
  "estimated_time": 30
}
```

### 2. Consulta de Resultados
```http
GET /analysis/results/{analysis_id}
Authorization: Bearer <token>
```

Respuesta:
```json
{
  "status": "completed",
  "dependencies": [
    {
      "name": "numpy",
      "version": "1.21.0",
      "status": "outdated",
      "recommended": "1.22.3"
    }
  ],
  "issues": [
    {
      "code": "PY-DEP-404",
      "severity": "high",
      "solutions": ["pip install --upgrade numpy"]
    }
  ]
}
```

## 🗃 Esquemas de Datos

### AnalysisRequest
```typescript
interface AnalysisRequest {
  project: File;          // Zip del proyecto
  config: {
    strict_mode: boolean; // Falla ante warnings
    auto_fix: boolean;    // Intenta correcciones
    timeout?: number;     // Tiempo límite (segundos)
  };
}
```

### Dependency
```typescript
interface Dependency {
  name: string;           // Nombre del paquete
  version: string;        // Versión actual
  status: 'ok' | 'outdated' | 'vulnerable';
  recommended?: string;   // Versión recomendada
  vulnerabilities?: Vulnerability[];
}
```

## 🚨 Códigos de Error

| Código HTTP | Código Error | Descripción |
|-------------|--------------|-------------|
| 400 | API-100 | Formato de solicitud inválido |
| 401 | API-101 | Token inválido o expirado |
| 429 | API-102 | Límite de tasa excedido |
| 500 | API-500 | Error interno del servidor |

## 📚 Ejemplos Prácticos

### Ejemplo cURL
```bash
curl -X POST https://api.mechanicalmind.ai/v4/analysis/project \
  -H "Authorization: Bearer $TOKEN" \
  -F "project=@./my_project.zip" \
  -F "config={\"strict_mode\":true}"
```

### Ejemplo Python
Ver ejemplo completo en: [examples/basic_usage.py](./examples/basic_usage.py)

---

> Documentación generada automáticamente - Última actualización: {{LAST_UPDATED}}  
> Equipo de Ingeniería MechanicalMind © 2023
```

## Documentación CLI (`CLI_API.md`)

```markdown
# MechanicalMind CLI Reference

## Uso Básico
```bash
mmai analyze <project_path> [opciones]
```

## Opciones Principales

| Bandera | Descripción | Valores |
|---------|-------------|---------|
| `-s, --strict` | Modo estricto (falla ante warnings) | boolean |
| `--auto-fix` | Intenta corregir problemas automáticamente | boolean |
| `-o, --output` | Formato de salida | json/text/html |
| `--knowledge-base` | Ruta a base de conocimiento personalizada | path |

## Ejemplos

### Análisis básico
```bash
mmai analyze ./my_project -o json > report.json
```

### Análisis con auto-reparación
```bash
mmai analyze ./legacy_project --auto-fix --strict
```

### Usando base de conocimiento local
```bash
mmai analyze . --knowledge-base ~/custom_knowledge/
```

## Variables de Entorno

| Variable | Equivalente CLI | Descripción |
|----------|-----------------|-------------|
| `MMAI_API_KEY` | `--api-key` | Clave de API |
| `MMAI_STRICT_MODE` | `--strict` | Modo estricto |
| `MMAI_LOG_LEVEL` | `--verbose` | Nivel de logs |
```

## Documentación del SDK (`SDK_PYTHON.md`)

```markdown
# Python SDK Reference

## Inicialización
```python
from mechanicalmind import Analyzer

analyzer = Analyzer(
    api_key="your_key",
    strict_mode=True
)
```

## Métodos Principales

### analyze_project()
```python
def analyze_project(
    project_path: Union[str, Path],
    *,
    auto_fix: bool = False,
    timeout: int = 30
) -> AnalysisReport:
    """Analiza un proyecto y devuelve reporte"""
```

### Ejemplo Completo
```python
report = analyzer.analyze_project(
    "./my_project",
    auto_fix=True
)

print(f"Found {len(report.issues)} issues")
for fix in report.suggested_fixes:
    fix.apply()
```

## Tipos de Datos

### AnalysisReport
```python
class AnalysisReport(TypedDict):
    dependencies: List[Dependency]
    issues: List[AnalysisIssue]
    metrics: AnalysisMetrics
    suggested_fixes: List[FixAction]
```

## Manejo de Errores
```python
try:
    report = analyzer.analyze_project(...)
except APIError as e:
    print(f"Error {e.code}: {e.message}")
except AnalysisTimeout:
    print("El análisis excedió el tiempo límite")
```

---

**Equipo de Ingeniería**:  
[![Workflow](https://img.shields.io/badge/Confluence-Documentación_Completa-blue)](https://mechanicalmind.atlassian.net/wiki)  
[![Swagger](https://img.shields.io/badge/Swagger-API_Docs-green)](https://api.mechanicalmind.ai/docs)  
*Última revisión técnica: 2023-11-20*
```

## Flujo de Trabajo del Equipo de Ingeniería

1. **Generación Automática**:
   ```bash
   # Actualizar documentación desde código
   python scripts/generate_api_docs.py --output docs/api/
   
   # Validar cobertura
   python scripts/validate_docs_coverage.py --check
   ```

2. **Revisión Técnica**:
   - Revisión semanal de documentos
   - Actualización de ejemplos con cada release
   - Integración con Swagger/OpenAPI

3. **Versionado**:
   ```
   docs/
   └── api/
       ├── v3/    # Versión anterior
       └── v4/    # Versión actual
           ├── REST_API.md
           └── CHANGELOG.md
   ```

¿Necesitas que desarrolle más algún aspecto específico de la documentación API? Puedo proporcionar:
- Ejemplos más detallados para casos edge
- Documentación de endpoints administrativos
- Especificación OpenAPI completa
- Guías de migración entre versiones
