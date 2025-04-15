# Diagramas de Componentes - MechanicalMind AI v4.0

## Estructura de archivos para diagramas de componentes

```
docs/architecture/diagrams/component-diagrams/
├── CORE_COMPONENTS.puml          # Diagrama principal del sistema
├── DEPENDENCY_ANALYSIS.puml      # Componentes de análisis
├── KNOWLEDGE_MANAGEMENT.puml     # Componentes de conocimiento
├── API_GATEWAY.puml              # Diagrama de la API
└── IMAGES/                       # Renderizados automáticos
    ├── CORE_COMPONENTS.png
    ├── DEPENDENCY_ANALYSIS.png
    ├── KNOWLEDGE_MANAGEMENT.png
    └── API_GATEWAY.png
```

## 1. Diagrama Principal (`CORE_COMPONENTS.puml`)

```plantuml
@startuml CORE_COMPONENTS
title Diagrama de Componentes Principales - v4.0

package "Core Services" {
  [Dependency Analyzer] as Analyzer
  [Knowledge Engine] as Knowledge
  [AutoFix Manager] as AutoFix
}

package "Interfaces" {
  [REST API] as API
  [CLI Tool] as CLI
  [Web Dashboard] as Web
}

package "Data Stores" {
  [Dependency Graph DB] as GraphDB
  [Knowledge Base] as KB
  [Cache Layer] as Cache
}

Analyzer --> Knowledge : Query patterns
Knowledge --> AutoFix : Solution recipes
CLI --> Analyzer : Trigger analysis
API --> Analyzer : JSON API
Web --> API : HTTP Requests
Analyzer --> GraphDB : Store/Read
Knowledge --> KB : Query data
Cache --> Analyzer : Temporary data

@enduml
```

**Comando para generar imagen:**
```bash
plantuml -o ../IMAGES/ -png docs/architecture/diagrams/component-diagrams/CORE_COMPONENTS.puml
```

## 2. Subsistema de Análisis (`DEPENDENCY_ANALYSIS.puml`)

```plantuml
@startuml DEPENDENCY_ANALYSIS
title Subsistema de Análisis de Dependencias

component "Dependency Parser" as Parser {
  [Python Parser]
  [NPM Parser]
  [Go Modules Parser]
}

component "Version Resolver" as Resolver {
  [Constraint Solver]
  [Conflict Detector]
}

component "Vulnerability Scanner" as VulnScanner {
  [CVE Matcher]
  [Custom Rules Engine]
}

[Project Files] --> Parser
Parser --> Resolver : Dependency Tree
Resolver --> VulnScanner : Version Graph
VulnScanner --> [Analysis Report]

@enduml
```

**Comando para generar imagen:**
```bash
plantuml -o ../IMAGES/ -png docs/architecture/diagrams/component-diagrams/DEPENDENCY_ANALYSIS.puml
```

## 3. Gestión de Conocimiento (`KNOWLEDGE_MANAGEMENT.puml`)

```plantuml
@startuml KNOWLEDGE_MANAGEMENT
title Subsistema de Gestión de Conocimiento

database "Knowledge Graph" as KG {
  [Error Patterns]
  [Solutions]
  [Dependency Rules]
}

component "Knowledge Importer" as Importer {
  [JSON Loader]
  [CSV Adapter]
}

component "Query Engine" as Query {
  [Pattern Matcher]
  [Solution Recommender]
}

[External Sources] --> Importer
Importer --> KG : Import Data
KG --> Query : Knowledge Query
Query --> [Diagnosis Engine]

@enduml
```

**Comando para generar imagen:**
```bash
plantuml -o ../IMAGES/ -png docs/architecture/diagrams/component-diagrams/KNOWLEDGE_MANAGEMENT.puml
```

## 4. API Gateway (`API_GATEWAY.puml`)

```plantuml
@startuml API_GATEWAY
title Componentes de API Gateway

node "API Gateway" as Gateway {
  [Auth Middleware]
  [Rate Limiter]
  [Request Router]
}

cloud "Clients" {
  [Web App]
  [Mobile App]
  [CI/CD Tools]
}

component "Microservices" {
  [Analysis Service]
  [Knowledge Service]
  [AutoFix Service]
}

Web App --> Gateway
Mobile App --> Gateway
CI/CD Tools --> Gateway
Gateway --> Analysis Service : /api/v1/analyze
Gateway --> Knowledge Service : /api/v1/knowledge
Gateway --> AutoFix Service : /api/v1/fix

@enduml
```

**Comando para generar imagen:**
```bash
plantuml -o ../IMAGES/ -png docs/architecture/diagrams/component-diagrams/API_GATEWAY.puml
```

## Workflow del Equipo

1. **Actualizar diagramas**:
```bash
# Actualizar todos los diagramas
make diagrams
```

2. **Verificar cambios**:
```bash
# Verificar consistencia
python scripts/validate_diagrams.py --path docs/architecture/diagrams/
```

3. **Exportar para documentación**:
```bash
# Generar todos los PNG
plantuml -o ../IMAGES/ -png docs/architecture/diagrams/component-diagrams/*.puml
```

## Dependencias Requeridas

1. Instalar PlantUML:
```bash
sudo apt install plantuml  # Debian/Ubuntu
brew install plantuml      # macOS
```

2. Configurar pre-commit:
```bash
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: plantuml
        name: Update diagrams
        entry: bash scripts/generate_diagrams.sh
        files: \.puml$
```

## Convenciones del Equipo

1. **Estilo de Diagramas**:
   - Rectángulos para componentes
   - Círculos para entidades externas
   - Color azul para servicios internos
   - Color verde para interfaces

2. **Versionado**:
```bash
# Al actualizar diagramas
git add docs/architecture/diagrams/
git commit -m "docs: update component diagrams for v4.2"
```

3. **Documentación Asociada**:
   Cada diagrama debe tener su archivo Markdown explicativo en:
   ```
   docs/architecture/components/
   ├── CORE_COMPONENTS.md
   ├── DEPENDENCY_ANALYSIS.md
   └── KNOWLEDGE_MANAGEMENT.md
   ```

¿Necesitas que desarrolle algún diagrama adicional o más detalle en los componentes existentes? El equipo puede preparar:

1. Diagramas específicos por lenguaje
2. Vista detallada de los data stores
3. Flujos de error y recuperación
4. Diagramas de secuencia complementarios
