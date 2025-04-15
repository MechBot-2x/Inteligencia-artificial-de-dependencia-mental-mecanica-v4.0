# 001-knowledge-graph.md - Arquitectura del Grafo de Conocimiento

```
docs/architecture/decision_records/
├── 001-knowledge-graph.md         # Este documento
├── assets/
│   ├── knowledge_graph.png        # Diagrama visual
│   └── graph_schema.graphml       # Esquema en GraphML
└── test_cases/
    ├── basic_queries.md           # Ejemplos de consultas
    └── performance_tests.md       # Pruebas de rendimiento
```

## Documento Principal (`001-knowledge-graph.md`)

```markdown
# ADR-001: Implementación de Grafo de Conocimiento

## Estado
Aprobado - 2023-11-20

## Contexto
Necesitamos representar relaciones complejas entre:
- Errores conocidos
- Soluciones aplicables
- Dependencias afectadas
- Contexto técnico

## Decisión
Implementar grafo de conocimiento usando **Neo4j** con el siguiente esquema:

```mermaid
erDiagram
    ERROR ||--o{ SOLUTION : "has_fix"
    ERROR ||--o{ DEPENDENCY : "affects"
    SOLUTION ||--o{ DEPENDENCY : "requires"
    ERROR {
        string code
        string description
        string severity
    }
    SOLUTION {
        string id
        string implementation
        float effectiveness
    }
```

## Especificaciones Técnicas

### Esquema Completo
```cypher
CREATE CONSTRAINT error_code IF NOT EXISTS
FOR (e:Error) REQUIRE e.code IS UNIQUE;

CREATE INDEX solution_id IF NOT EXISTS
FOR (s:Solution) ON (s.id);

// Relaciones principales
CREATE
  (e:Error {code: "PY-DEP-404"}),
  (s:Solution {id: "FIX-101"}),
  (d:Dependency {name: "numpy"}),
  (e)-[:HAS_FIX]->(s),
  (e)-[:AFFECTS]->(d),
  (s)-[:REQUIRES]->(d)
```

### Rendimiento Esperado
| Operación | Complejidad | Tiempo (1M nodos) |
|-----------|-------------|-------------------|
| Búsqueda error | O(1) | <10ms |
| Consulta soluciones | O(log n) | 15-50ms |
| Traversal completo | O(n) | 200-500ms |

## Implementación

1. **Inicializar grafo**:
```bash
docker run --name mmai-knowledge \
  -p 7474:7474 -p 7687:7687 \
  -v ./knowledge_data:/data \
  neo4j:5.12
```

2. **Cargar datos iniciales**:
```bash
python -m mmai.knowledge.load \
  --source ./knowledge_base/ \
  --format json-graph \
  --batch-size 1000
```

3. **Verificar estado**:
```bash
curl -X GET http://localhost:7474/db/data/ \
  -H "Authorization: Basic bmVvNGo6cGFzc3dvcmQ="
```

## Migración desde Versión Anterior
```python
# Convertir JSON plano a grafo
from mmai.knowledge import GraphMigrator

migrator = GraphMigrator(source="v3_errors.json")
migrator.to_neo4j("bolt://localhost:7687")
```

---

> **Equipo de Ingeniería**:  
> 🔧 **Responsables**: @knowledge-team  
> 📅 **Última Revisión**: 2023-11-20  
> 🔗 **Documentación Relacionada**:  
> - [ANALYZER_MODULE.md](../components/ANALYZER_MODULE.md)  
> - [KNOWLEDGE_ENGINE.md](../components/KNOWLEDGE_ENGINE.md)
```

## Assets (`assets/`)

### knowledge_graph.png
![Knowledge Graph Diagram](./assets/knowledge_graph.png)

### graph_schema.graphml
```xml
<?xml version="1.0" encoding="UTF-8"?>
<graphml xmlns="http://graphml.graphdrawing.org/xmlns">
    <key id="code" for="node" attr.name="code" attr.type="string"/>
    <key id="description" for="node" attr.name="description" attr.type="string"/>
    <graph id="G" edgedefault="directed">
        <node id="error">
            <data key="code">PY-DEP-404</data>
            <data key="description">Dependency not found</data>
        </node>
        <!-- Esquema completo en archivo -->
    </graph>
</graphml>
```

## Casos de Prueba (`test_cases/`)

### basic_queries.md
```markdown
# Consultas Básicas al Grafo

## 1. Buscar soluciones para error
```cypher
MATCH (e:Error {code: $error_code})-[:HAS_FIX]->(s:Solution)
RETURN s
```

## 2. Obtener dependencias afectadas
```cypher
MATCH (e:Error)-[:AFFECTS]->(d:Dependency)
WHERE e.severity = "HIGH"
RETURN d.name, count(*) as error_count
ORDER BY error_count DESC
```

## 3. Consulta de impacto
```cypher
MATCH (e:Error)-[:AFFECTS]->(d:Dependency)<-[:REQUIRES]-(s:Solution)
RETURN e.code, d.name, s.id
```
```

### performance_tests.md
```markdown
# Pruebas de Rendimiento

## Configuración de Test
```bash
python -m mmai.knowledge.test \
  --nodes 1000000 \
  --edges 5000000 \
  --query-type complex-traversal
```

## Resultados Esperados
| Escala | Tiempo Máximo | Memoria |
|--------|---------------|---------|
| 100k nodos | 150ms | 2GB |
| 1M nodos | 800ms | 4GB |
| 10M nodos | 3s | 8GB |

## Query Crítica
```cypher
PROFILE
MATCH (e:Error)-[r*1..3]->(x)
WHERE e.severity = "CRITICAL"
RETURN x, count(r)
```
```

## Comandos para Implementación

1. **Iniciar contenedor Neo4j**:
```bash
docker run --name mmai-kb \
  -p 7474:7474 -p 7687:7687 \
  -v $(pwd)/data:/data \
  -v $(pwd)/import:/import \
  -e NEO4J_AUTH=neo4j/mmai@1234 \
  -e NEO4JLABS_PLUGINS='["apoc"]' \
  neo4j:5.12
```

2. **Cargar datos iniciales**:
```bash
cypher-shell -u neo4j -p mmai@1234 \
  -f /import/init_graph.cypher
```

3. **Ejecutar migración**:
```bash
python -m mmai.knowledge.migrate \
  --source ./legacy_knowledge/ \
  --target neo4j://localhost:7687 \
  --batch-size 500 \
  --workers 4
```

4. **Verificar estado**:
```bash
curl -X GET http://localhost:7474/db/data/ \
  -H "Accept: application/json" \
  -H "Authorization: Basic $(echo -n "neo4j:mmai@1234" | base64)"
```

5. **Ejecutar pruebas**:
```bash
pytest tests/knowledge/test_graph.py \
  -v \
  --neo4j-uri="bolt://localhost:7687" \
  --neo4j-user="neo4j" \
  --neo4j-password="mmai@1234"
```

## Checklist de Despliegue

1. [ ] Configurar réplicas para alta disponibilidad
2. [ ] Implementar política de backups automáticos
3. [ ] Establecer monitoreo de rendimiento
4. [ ] Configurar autenticación segura
5. [ ] Documentar procedimientos de recuperación

¿Necesitas que desarrolle más algún aspecto específico del grafo de conocimiento? El equipo puede preparar:

1. Documentación detallada de las consultas APOC
2. Estrategias de sharding para grandes volúmenes
3. Integración con sistemas de caching
4. Guía de optimización de queries complejas
