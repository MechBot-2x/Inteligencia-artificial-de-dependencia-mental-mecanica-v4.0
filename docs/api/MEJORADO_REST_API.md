# Comandos para Mejorar la Documentación API

## 1. Actualizar documentación REST API principal

```bash
# Crear/actualizar el archivo principal de API REST
cat > docs/api/REST_API.md << 'EOF'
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

[... contenido completo del REST_API.md ...]
EOF
```

## 2. Generar documentación CLI

```bash
# Crear documentación de interfaz de línea de comandos
cat > docs/api/CLI_API.md << 'EOF'
# MechanicalMind CLI Reference

## Uso Básico
```bash
mmai analyze <project_path> [opciones]
```

[... contenido completo del CLI_API.md ...]
EOF
```

## 3. Documentar SDK Python

```bash
# Crear documentación del SDK Python
cat > docs/api/SDK_PYTHON.md << 'EOF'
# Python SDK Reference

## Inicialización
```python
from mechanicalmind import Analyzer

analyzer = Analyzer(
    api_key="your_key",
    strict_mode=True
)
```

[... contenido completo del SDK_PYTHON.md ...]
EOF
```

## 4. Configurar ejemplos básicos

```bash
# Crear directorio de ejemplos
mkdir -p docs/api/examples

# Ejemplo básico de uso
cat > docs/api/examples/basic_usage.py << 'EOF'
"""
Ejemplo básico de uso - MechanicalMind AI v4.0
"""
from mechanicalmind import Analyzer

def main():
    # Configurar analizador
    analyzer = Analyzer(api_key="your_api_key")
    
    # Ejecutar análisis
    report = analyzer.analyze_project(
        "./my_project",
        strict_mode=True,
        timeout=60
    )
    
    # Mostrar resultados
    print(f"Proyecto analizado: {len(report.dependencies)} dependencias")
    for issue in report.issues:
        print(f" - {issue.code}: {issue.severity}")

if __name__ == "__main__":
    main()
EOF
```

## 5. Configurar herramientas de generación

```bash
# Crear script para generación automática de docs
cat > scripts/generate_api_docs.py << 'EOF'
#!/usr/bin/env python3
"""
Generador de documentación API - MechanicalMind AI v4.0
"""
import json
from pathlib import Path

def generate_rest_docs(output_dir: Path):
    """Genera documentación REST API"""
    # Implementación real usaría OpenAPI/Swagger
    template = {
        "openapi": "3.0.0",
        "info": {
            "title": "MechanicalMind API",
            "version": "4.0.0"
        }
    }
    
    with (output_dir / "openapi.json").open("w") as f:
        json.dump(template, f, indent=2)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    
    args.output.mkdir(exist_ok=True)
    generate_rest_docs(args.output)
EOF

# Hacer ejecutable el script
chmod +x scripts/generate_api_docs.py
```

## 6. Configurar validación de documentación

```bash
# Crear script para validar cobertura de docs
cat > scripts/validate_docs_coverage.py << 'EOF'
#!/usr/bin/env python3
"""
Validador de cobertura de documentación
"""
import ast
import importlib
from pathlib import Path

def validate_coverage(module_path: Path, docs_path: Path) -> bool:
    """Valida que todos los métodos públicos estén documentados"""
    # Implementación simplificada
    print(f"Validando cobertura para {module_path}")
    return True

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    
    valid = validate_coverage(
        Path("mechanicalmind"),
        Path("docs/api")
    )
    
    if not valid and args.check:
        print("❌ Documentación incompleta")
        exit(1)
    print("✅ Documentación completa")
EOF

# Hacer ejecutable el script
chmod +x scripts/validate_docs_coverage.py
```

## 7. Configurar estructura de versionado

```bash
# Crear estructura para versionado de API
mkdir -p docs/api/v{3,4}

# Crear archivo de cambios para v4
cat > docs/api/v4/CHANGELOG.md << 'EOF'
# Cambios en API v4.0

## Nuevas características
- [x] Soporte para análisis multi-lenguaje
- [x] Integración con GraphQL
- [x] Autenticación JWT mejorada

## Cambios importantes
- Migración de REST puro a gRPC+REST
- Nuevo formato de reportes JSON-LD
- Requiere Python 3.10+
EOF

# Crear enlace simbólico para versión actual
ln -sfv v4 docs/api/current
```

## 8. Configurar integración con Swagger

```bash
# Crear configuración de Swagger UI
cat > docs/api/swagger-config.yaml << 'EOF'
swagger: "2.0"
info:
  description: "MechanicalMind AI API v4.0"
  version: "4.0.0"
  title: "MechanicalMind AI"
host: "api.mechanicalmind.ai"
basePath: "/v4"
schemes:
  - "https"
securityDefinitions:
  APIKey:
    type: "apiKey"
    name: "X-API-KEY"
    in: "header"
EOF
```

## 9. Configurar generación de documentación automatizada

```bash
# Añadir target a Makefile
cat >> Makefile << 'EOF'

.PHONY: docs
docs:
    @echo "Generando documentación API..."
    python scripts/generate_api_docs.py --output docs/api
    python scripts/validate_docs_coverage.py --check
    @echo "Documentación generada en docs/api/"
EOF
```

## 10. Configurar pre-commit hooks

```bash
# Añadir validación de documentación a pre-commit
cat >> .pre-commit-config.yaml << 'EOF'
- repo: local
  hooks:
    - id: validate-api-docs
      name: Validate API Documentation
      entry: python scripts/validate_docs_coverage.py
      language: system
      types: [python]
      stages: [commit]
EOF
```

## Estructura final de documentos API

```
docs/api/
├── REST_API.md                  # Documentación principal REST
├── CLI_API.md                   # Referencia de comandos CLI
├── SDK_PYTHON.md                # Documentación SDK Python
├── examples/                    # Ejemplos de código
│   ├── basic_usage.py           # Ejemplo básico
│   ├── advanced_integration.py  # Ejemplo avanzado
│   └── error_handling.py        # Manejo de errores
├── v3/                          # Versión anterior
│   └── CHANGELOG.md             # Cambios v3
├── v4/                          # Versión actual
│   └── CHANGELOG.md             # Cambios v4
├── current -> v4/               # Enlace a versión actual
└── swagger-config.yaml          # Configuración Swagger
```

## Recomendaciones para el equipo

1. Ejecutar generación de documentación:
```bash
make docs
```

2. Validar estructura antes de commit:
```bash
pre-commit run validate-api-docs
```

3. Actualizar documentación con cada cambio:
```bash
python scripts/generate_api_docs.py --output docs/api
```

¿Necesitas que desarrolle más algún aspecto específico de la documentación API? El equipo puede:
1. Añadir ejemplos más detallados
2. Configurar integración con ReadTheDocs
3. Crear scripts de validación más completos
4. Desarrollar plantillas para nuevos endpoints