# Comandos para Mejorar la Estructura del Proyecto

## 1. Crear estructura de directorios para diagramas de conocimiento

```bash
mkdir -p docs/architecture/knowledge_diagrams/{sequence,component,data_flow}
```

## 2. Crear archivo principal de diagramas de conocimiento

```bash
cat > docs/architecture/knowledge_diagrams/MAIN_DIAGRAMS.md << 'EOF'
# Diagramas Técnicos del Sistema de Conocimiento

## Diagramas Disponibles
1. [Flujo de Datos](./data_flow/knowledge_data_flow.puml)
2. [Componentes Principales](./component/knowledge_component.puml)
3. [Secuencia de Consultas](./sequence/query_sequence.puml)

## Generación de Diagramas
```bash
# Requiere PlantUML (https://plantuml.com/)
plantuml -o ./rendered/ ./data_flow/knowledge_data_flow.puml
```

## Convenciones
- Usar notación PlantUML para todos los diagramas
- Mantener versiones SVG y PNG en el directorio /rendered
- Actualizar diagramas después de cambios arquitectónicos
EOF
```

## 3. Crear diagrama de flujo de datos

```bash
cat > docs/architecture/knowledge_diagrams/data_flow/knowledge_data_flow.puml << 'EOF'
@startuml Knowledge Data Flow

title Flujo de Datos en el Sistema de Conocimiento

actor "Usuario" as user
participant "API" as api
database "Base de Conocimiento" as kb
queue "Procesador" as processor

user -> api : Consulta (JSON)
api -> processor : Procesar consulta
processor -> kb : Buscar patrones
kb --> processor : Resultados
processor -> processor : Analizar contexto
processor --> api : Respuesta estructurada
api --> user : Resultados

@enduml
EOF
```

## 4. Crear diagrama de componentes

```bash
cat > docs/architecture/knowledge_diagrams/component/knowledge_component.puml << 'EOF'
@startuml Knowledge Components

package "Sistema de Conocimiento" {
  [Knowledge API] as api
  [Query Parser] as parser
  [Pattern Matcher] as matcher
  [Solution Engine] as engine
}

database "Knowledge Graph" as graph
queue "Cache" as cache

api --> parser : Parse queries
parser --> matcher : Tokenized query
matcher --> graph : Search patterns
graph --> engine : Relevant knowledge
engine --> cache : Store frequent
cache --> api : Quick responses

@enduml
EOF
```

## 5. Crear diagrama de secuencia

```bash
cat > docs/architecture/knowledge_diagrams/sequence/query_sequence.puml << 'EOF'
@startuml Query Sequence

actor User
participant "CLI" as cli
participant "API Gateway" as api
participant "Knowledge Service" as service
database "Neo4j" as db

User -> cli : mmai query "Error 404"
cli -> api : POST /query (JSON)
api -> service : process(query)
service -> db : Cypher Query
db --> service : Knowledge Nodes
service -> service : Rank solutions
service --> api : Top 3 solutions
api --> cli : Formatted response
cli --> User : Display results

@enduml
EOF
```

## 6. Crear script de generación de diagramas

```bash
cat > docs/architecture/knowledge_diagrams/generate_diagrams.sh << 'EOF'
#!/bin/bash

# Generar todos los diagramas y guardar en /rendered
echo "Generando diagramas..."
plantuml -o ../rendered/ ./data_flow/knowledge_data_flow.puml
plantuml -o ../rendered/ ./component/knowledge_component.puml
plantuml -o ../rendered/ ./sequence/query_sequence.puml

# Optimizar SVG generados
echo "Optimizando SVG..."
svgo ../rendered/*.svg

echo "Diagramas generados en: docs/architecture/knowledge_diagrams/rendered/"
EOF
```

## 7. Hacer ejecutable el script de generación

```bash
chmod +x docs/architecture/knowledge_diagrams/generate_diagrams.sh
```

## 8. Crear directorio para renders

```bash
mkdir -p docs/architecture/knowledge_diagrams/rendered
```

## 9. Crear documentación de estilo para diagramas

```bash
cat > docs/architecture/knowledge_diagrams/STYLE_GUIDE.md << 'EOF'
# Guía de Estilo para Diagramas

## Convenciones de Diagramación

### 1. Colores Corporativos
- Componentes principales: `#2E86AB` (azul mecánico)
- Bases de datos: `#A23B72` (morado)
- Flujos críticos: `#F18F01` (naranja)
- Flujos normales: `#3B945E` (verde)

### 2. Elementos Visuales
```plantuml
skinparam {
  BackgroundColor #FFFFFF
  ArrowColor #333333
  BorderColor #000000
  ActorBorderColor #2E86AB
  DatabaseBorderColor #A23B72
}
```

### 3. Reglas de Nombrado
- Verbos para flujos: "Consulta", "Procesa", "Almacena"
- Sustantivos para componentes: "KnowledgeAPI", "SolutionCache"
- Prefijos para tipos:
  - API_: Para interfaces
  - DB_: Para bases de datos
  - SVC_: Para servicios

## Ejemplo de Componente
```plantuml
@startuml ExampleComponent
component "API_KnowledgeQuery" as api #2E86AB {
  [SVC_QueryParser] #3B945E
  [SVC_ResultRanker] #3B945E
}
@enduml
```
EOF
```

## 10. Crear README principal del directorio

```bash
cat > docs/architecture/knowledge_diagrams/README.md << 'EOF'
# Diagramas del Sistema de Conocimiento

## Estructura de Directorios
```
knowledge_diagrams/
├── data_flow/         # Diagramas de flujo de datos
├── component/         # Diagramas de componentes
├── sequence/          # Diagramas de secuencia
├── rendered/          # Diagramas renderizados (PNG/SVG)
├── generate_diagrams.sh # Script de generación
├── STYLE_GUIDE.md     # Convenciones de diagramación
└── MAIN_DIAGRAMS.md   # Documentación principal
```

## Requisitos
- PlantUML (versión 1.2022+)
- Java 11+ (para PlantUML)
- SVGO (para optimización SVG)

## Uso
1. Editar archivos .puml
2. Ejecutar script de generación:
```bash
./generate_diagrams.sh
```

## Mantenimiento
- Actualizar diagramas después de cambios arquitectónicos
- Verificar consistencia con `STYLE_GUIDE.md`
- Commitear tanto .puml como renders
EOF
```

## 11. Verificar estructura creada

```bash
tree docs/architecture/knowledge_diagrams
```

Esto creará una estructura profesional y documentada para los diagramas técnicos del sistema de conocimiento, con:
1. Directorios organizados por tipo de diagrama
2. Scripts automatizados para generación
3. Guías de estilo consistentes
4. Documentación clara de uso y mantenimiento

¿Necesitas que desarrolle más algún aspecto específico de la documentación o estructura de diagramas?
