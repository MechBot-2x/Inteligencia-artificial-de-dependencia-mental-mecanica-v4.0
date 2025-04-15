# CI_INTEGRATION.md - Integración con Sistemas CI/CD

```
docs/use_cases/
├── CI_INTEGRATION.md               # Documento principal
├── ci_examples/                   # Configuraciones de ejemplo
│   ├── github-actions/            # Workflows para GitHub
│   ├── gitlab-ci/                 # Configs para GitLab
│   └── jenkins/                   # Pipelines Jenkins
└── advanced_ci/                   # Flujos avanzados
    ├── MULTI_STAGE.md             # CI/CD en múltiples etapas  
    └── SECURITY_SCANS.md          # Integración con seguridad
```

## Documento Principal (`CI_INTEGRATION.md`)

```markdown
# 🔄 Integración con Sistemas CI/CD - v4.0

```mermaid
graph LR
    A[Commit] --> B[CI Pipeline]
    B --> C[MechanicalMind Analysis]
    C --> D[Auto-Fix/Report]
    D --> E[Deploy]
```

## 1. Configuración Básica

### Variables de Entorno Recomendadas
```bash
# Variables globales para todos los jobs
export MMAI_API_KEY="your_ci_key"
export MMAI_STRICT_MODE="true"  # Falla el build ante errores críticos
export MMAI_PROJECT_DIR="${WORKSPACE}"
```

### Paso Genérico en Pipelines
```yaml
- name: Dependency Analysis
  run: |
    docker run --rm \
      -v "$(pwd):/workspace" \
      mechanicalmind/ai:4.0-ci \
      analyze /workspace --output junit > report.xml
```

## 2. Ejemplos por Plataforma

### GitHub Actions
```yaml
name: Dependency Check
on: [push, pull_request]

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: mechanicalmind/ai-action@v4
        with:
          api-key: ${{ secrets.MMAI_API_KEY }}
          output-format: 'junit'
          strict: true
```

### GitLab CI
```yaml
stages:
  - analysis

dependency_check:
  stage: analysis
  image: mechanicalmind/ai:4.0-ci
  script:
    - mmai analyze . --output gitlab
  artifacts:
    reports:
      junit: report.xml
```

### Jenkins Pipeline
```groovy
pipeline {
    agent any
    stages {
        stage('Dependency Analysis') {
            steps {
                sh '''
                docker run --rm \
                    -v "${WORKSPACE}:/project" \
                    mechanicalmind/ai:4.0-ci \
                    analyze /project --fail-on critical
                '''
            }
        }
    }
}
```

## 3. Configuración Avanzada

### Análisis Multi-Etapa
```yaml
- name: Initial Quick Scan
  run: mmai analyze . --quick
  
- name: Full Analysis (PR Only)  
  if: github.event_name == 'pull_request'
  run: mmai analyze . --deep
```

### Umbrales de Fallo
```bash
# Niveles disponibles: warning|error|critical
mmai analyze . --fail-on error
```

## 4. Salidas y Reportes

| Formato | Uso | Ejemplo |
|---------|-----|---------|
| JUnit | Integración con dashboards | `--output junit` |
| GitLab | Artefactos GitLab | `--output gitlab` |
| SARIF | GitHub Advanced Security | `--output sarif` |

## 5. Optimización para CI

### Cacheo de Dependencias
```yaml
- uses: actions/cache@v3
  with:
    path: |
      ~/.mmai/cache
      ~/.cache/pip
    key: ${{ runner.os }}-deps-${{ hashFiles('**/requirements.txt') }}
```

### Ejecución Paralela
```yaml
jobs:
  analyze_python:
    runs-on: ubuntu-latest
    steps: [...]
    
  analyze_js:
    runs-on: ubuntu-latest
    steps: [...]
```

---

> **Best Practices CI/CD**:  
> 🔹 Ejecutar análisis en etapas tempranas  
> 🔹 Usar `--quick` para pushes frecuentes  
> 🔹 Habilitar auto-fix solo en branches de desarrollo  
> 🔹 Integrar reportes con herramientas de seguridad (SonarQube, Snyk)  

**Equipo de Ingeniería**:  
📌 [Ejemplos Completos](./ci_examples/)  
🛠 [Soporte CI/CD](mailto:ci-support@mechanicalmind.ai)  
🔄 Última actualización: {{LAST_UPDATED}}
```

## Ejemplos Adicionales (`ci_examples/`)

### GitHub Actions Avanzado
```yaml
name: Advanced Analysis
on:
  pull_request:
    branches: [main]

jobs:
  analyze:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.9", "3.10"]
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      - name: Run MechanicalMind Analysis
        uses: mechanicalmind/ai-action@v4
        with:
          api-key: ${{ secrets.MMAI_API_KEY }}
          output-format: "junit"
          strict: false
          flags: "--language python --version ${{ matrix.python-version }}"
```

### GitLab CI con Artefactos
```yaml
stages:
  - test
  - analyze

dependency_analysis:
  stage: analyze
  image: mechanicalmind/ai:4.0-ci
  variables:
    MMAI_OUTPUT_DIR: "${CI_PROJECT_DIR}/reports"
  script:
    - mkdir -p "${MMAI_OUTPUT_DIR}"
    - mmai analyze . --output html --output junit --out-dir "${MMAI_OUTPUT_DIR}"
  artifacts:
    paths:
      - "${MMAI_OUTPUT_DIR}/"
    expire_in: 1 week
```

## Configuración para Seguridad (`advanced_ci/SECURITY_SCANS.md`)

```markdown
# 🔒 Integración con Herramientas de Seguridad

## 1. SARIF para GitHub Advanced Security
```yaml
- name: Security Analysis
  run: |
    mmai analyze . --output sarif > mmai.sarif
  continue-on-error: true
  
- name: Upload SARIF
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: mmai.sarif
```

## 2. Integración con SonarQube
```bash
mmai analyze . --output sonar > mmai-report.json
sonar-scanner \
  -Dsonar.externalIssues.reportPaths=mmai-report.json
```

## 3. Pipeline de Seguridad Completo
```mermaid
graph TD
    A[Build] --> B[Dependency Scan]
    B --> C[Static Analysis]
    C --> D[Vulnerability Check]
    D --> E[Deploy Approval]
```

## 4. Ejemplo con Snyk
```yaml
- name: Run Snyk and MechanicalMind
  run: |
    snyk test --json > snyk.json
    mmai analyze . --cross-check snyk.json
```

*[Más ejemplos de seguridad](./advanced_ci/SECURITY_SCANS_EXAMPLES.md)*
```

## Troubleshooting CI (`advanced_ci/TROUBLESHOOTING.md`)

```markdown
# 🛠 Solución de Problemas en CI

## Errores Comunes

| Error | Solución | Comando Diagnóstico |
|-------|----------|---------------------|
| Timeout | Aumentar límite | `mmai analyze --timeout 300` |
| Memory Issues | Reducir concurrencia | `mmai analyze --workers 2` |
| Network Problems | Usar cache local | `mmai analyze --offline` |

## Debugging Avanzado
```bash
# Generar reporte detallado
mmai debug ci --generate-report > ci_debug.log

# Ejecutar en modo verboso
ACTIONS_STEP_DEBUG=true mmai analyze -vvv
```

## Plantilla de Issue para CI
```markdown
**Environment**:
- Runner: [e.g. GitHub ubuntu-latest]
- Version: [e.g. 4.0.1]
- Command: [full command]

**Error**:
[complete error output]

**Logs**:
[relevant log snippets]
```

*[Soporte Especializado](mailto:ci-support@mechanicalmind.ai)*
```

## Recomendaciones del Equipo

1. **Versionado**:
   ```bash
   # Siempre fijar versión en CI
   uses: mechanicalmind/ai-action@v4.0.1  # En lugar de @v4
   ```

2. **Monitoreo**:
   ```yaml
   # Ejemplo de stats en Prometheus
   - name: Export Metrics
     run: |
       mmai analyze --export-metrics prometheus > metrics.txt
       curl -X POST -d @metrics.txt $PROMETHEUS_PUSH_GATEWAY
   ```

3. **Optimización**:
   ```yaml
   # Cache para Knowledge Base
   - uses: actions/cache@v3
     with:
       path: ~/.mmai/knowledge
       key: ${{ runner.os }}-kb-${{ hashFiles('.mmai/kb_version') }}
   ```

¿Necesitas configuraciones específicas para otra plataforma CI como CircleCI o Travis? El equipo puede preparar:

1. Ejemplos para Azure DevOps
2. Configuraciones para entornos air-gapped
3. Integración con herramientas internas
4. Plantillas para sistemas legacy
