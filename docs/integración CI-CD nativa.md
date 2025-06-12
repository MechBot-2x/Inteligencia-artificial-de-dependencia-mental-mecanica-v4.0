# Integración CI/CD Nativa para MechanicalMind AI v4.0

## Estructura de Archivos

```
.github/
└── workflows/
    ├── mmai-analysis.yml          # Workflow principal de análisis
    └── mmai-auto-fix.yml          # Workflow de corrección automática
scripts/
├── ci-setup.sh                    # Script de configuración CI
└── report-processor.py            # Procesamiento de reportes
```

## 1. Workflow Principal (`mmai-analysis.yml`)

```yaml
name: MechanicalMind Dependency Analysis
on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ '*' ]

jobs:
  analyze:
    name: Analyze Dependencies
    runs-on: ubuntu-latest
    timeout-minutes: 15
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up MechanicalMind
      uses: mechanicalmind/ai-action@v4
      with:
        api-key: ${{ secrets.MMAI_API_KEY }}
        setup-cache: true
        
    - name: Run Full Analysis
      run: |
        mmai analyze . \
          --output junit \
          --output html \
          --strict-mode
        
    - name: Upload HTML Report
      uses: actions/upload-artifact@v3
      with:
        name: dependency-report
        path: report.html
        
    - name: Publish JUnit Results
      uses: EnricoMi/publish-unit-test-result-action@v2
      if: always()
      with:
        files: report.xml
```

## 2. Workflow de Auto-Corrección (`mmai-auto-fix.yml`)

```yaml
name: Auto-Fix Dependencies
on:
  pull_request:
    branches: [ develop ]

jobs:
  autofix:
    name: Apply Automatic Fixes
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
    
    steps:
    - uses: actions/checkout@v3
      with:
        ref: ${{ github.head_ref }}
        
    - name: Analyze and Fix
      uses: mechanicalmind/ai-action@v4
      with:
        api-key: ${{ secrets.MMAI_API_KEY }}
        auto-fix: true
        create-pr-comment: true
        
    - name: Create Fix Commit
      if: github.event_name == 'pull_request'
      run: |
        git config user.name "MechanicalMind Bot"
        git config user.email "bot@mechanicalmind.ai"
        git commit -am "Automated dependency fixes"
        git push
```

## 3. Script de Configuración (`ci-setup.sh`)

```bash
#!/bin/bash
# CI Setup Script v4.0

# Install dependencies
apt-get update && apt-get install -y \
    python3.10 \
    python3-pip \
    jq

# Configure MechanicalMind
pip install mechanicalmind-ai==4.0.0
mmai config set CI_MODE=true --global
mmai config set API_KEY=$MMAI_API_KEY --global

# Validate setup
mmai doctor --ci-check || exit 1

# Prepare cache
mkdir -p ~/.mmai/cache
```

## 4. Procesador de Reportes (`report-processor.py`)

```python
#!/usr/bin/env python3
# CI Report Processor v4.0

import json
import sys
from typing import Dict, List

def process_report(report_path: str) -> Dict:
    """Process analysis report for CI integration"""
    with open(report_path) as f:
        data = json.load(f)
    
    return {
        "summary": generate_summary(data),
        "annotations": generate_annotations(data)
    }

def generate_summary(data: Dict) -> str:
    """Generate markdown summary"""
    return f"""
    ## Dependency Analysis Results
    
    | Metric | Count |
    |--------|-------|
    | Critical Issues | {data['stats']['critical']} |
    | Warnings | {data['stats']['warnings']} |
    | Dependencies Checked | {data['stats']['dependencies']} |
    """

def generate_annotations(data: Dict) -> List[Dict]:
    """Generate CI annotations for GitHub/GitLab"""
    return [
        {
            "path": issue["file"],
            "start_line": issue["line"],
            "end_line": issue["line"],
            "annotation_level": "warning" if issue["severity"] == "warning" else "failure",
            "message": f"{issue['description']}\nSolution: {issue['solution']}"
        }
        for issue in data["issues"]
    ]

if __name__ == "__main__":
    report = process_report(sys.argv[1])
    print(json.dumps(report, indent=2))
```

## Configuración Recomendada

### Secrets Necesarios
```bash
# GitHub Secrets a configurar:
MMAI_API_KEY="your_api_key_here"
MMAI_CACHE_KEY="ci-cache-v1"
```

### Variables de Entorno
```yaml
env:
  MMAI_CI_MODE: true
  MMAI_FAIL_ON: critical
  MMAI_CACHE_DIR: /tmp/mmai-cache
```

## Workflow de Ejemplo Completo

```mermaid
graph TD
    A[Event: Push/PR] --> B[Checkout Code]
    B --> C[Setup MM AI]
    C --> D[Run Analysis]
    D --> E{Issues?}
    E -->|Yes| F[Generate Report]
    E -->|No| G[Success]
    F --> H[Upload Artifacts]
    H --> I[Create Annotations]
    I --> J{PR?}
    J -->|Yes| K[Post Comment]
    J -->|No| L[Complete]
```

## Mejores Prácticas

1. **Cache Estratégico**:
   ```yaml
   - uses: actions/cache@v3
     with:
       path: |
         ~/.mmai/cache
         ~/.cache/pip
       key: ${{ runner.os }}-mmai-${{ hashFiles('**/requirements.txt') }}
   ```

2. **Matriz de Versiones**:
   ```yaml
   strategy:
     matrix:
       python: ["3.9", "3.10", "3.11"]
       os: [ubuntu-latest, windows-latest]
   ```

3. **Etapas Condicionales**:
   ```yaml
   - name: Auto-Fix (Develop Only)
     if: github.ref == 'refs/heads/develop'
     run: mmai analyze . --auto-fix
   ```

## Troubleshooting CI

### Problemas Comunes y Soluciones

| Síntoma | Solución | Comando Diagnóstico |
|---------|----------|---------------------|
| Tiempo de espera agotado | Aumentar timeout | `mmai analyze --timeout 600` |
| Problemas de memoria | Reducir workers | `mmai analyze --workers 2` |
| Cache inválido | Limpiar cache | `mmai cache clean --force` |

### Comando de Verificación
```bash
mmai doctor --ci-check
# Verifica:
# - Permisos de archivos
# - Conexión API
# - Integridad de cache
```

## Notas de Implementación

1. **Seguridad**:
   ```yaml
   permissions:
     contents: read
     security-events: write
     pull-requests: write  # Solo para auto-fix
   ```

2. **Compatibilidad**:
   - Soporte para GitHub Actions, GitLab CI, CircleCI
   - Imágenes Docker pre-construidas disponibles

3. **Monitoreo**:
   ```bash
   # Exportar métricas a Prometheus
   mmai analyze --export-metrics prometheus > metrics.txt
   ```

¿Necesitas que desarrollemos alguna integración específica adicional? El equipo puede preparar:


1. Configuración para Azure Pipelines
2. Integración con SonarQube/Snyk
3. Ejemplos para monorepos.
4. Workflows multi-idioma.
