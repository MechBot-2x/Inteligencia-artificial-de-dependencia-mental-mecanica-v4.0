te### Rendimiento Esperado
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
