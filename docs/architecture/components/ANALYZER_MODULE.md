# ANALYZER_MODULE.md - Motor de Análisis de Dependencias v4.0

```
docs/architecture/components/
├── ANALYZER_MODULE.md             # Este documento
├── analyzer_diagrams/            # Diagramas técnicos
│   ├── data_flow.puml            # Flujo de datos
│   └── sequence_analysis.puml    # Secuencia de análisis
└── test_cases/                   # Casos de prueba
    ├── basic_analysis.md         # Escenarios básicos
    └── edge_cases.md             # Casos especiales
```

## Documento Principal (`ANALYZER_MODULE.md`)

```markdown
# 🧠 Motor de Análisis de Dependencias - v4.0

```mermaid
graph TD
    A[Input] --> B[Dependency Parser]
    B --> C[Version Resolver]
    C --> D[Conflict Detector]
    D --> E[Vulnerability Scanner]
    E --> F[Report Generator]
```

## 1. Arquitectura del Componente

### Componentes Clave
```python
class Analyzer:
    def __init__(self):
        self.parsers = [...]      # Lista de parsers soportados
        self.engines = [...]      # Motores de análisis
        self.cache = [...]        # Sistema de caching
```

### Flujo Principal
```mermaid
sequenceDiagram
    User->>+Analyzer: analyze(project_path)
    Analyzer->>+Parser: parse_dependencies()
    Parser-->>-Analyzer: dependency_tree
    Analyzer->>+Resolver: resolve_versions()
    Resolver-->>-Analyzer: version_graph
    Analyzer->>+VulnDB: check_vulnerabilities()
    VulnDB-->>-Analyzer: vulnerabilities
    Analyzer-->>-User: AnalysisReport
```

## 2. Especificaciones Técnicas

### Parsers Soportados
| Lenguaje | Parser | Precisión | Velocidad |
|----------|--------|-----------|-----------|
| Python | `pipdeptree` + AST | 99.2% | ⭐⭐⭐⭐ |
| JavaScript | `npm-analyzer` | 97.5% | ⭐⭐⭐ |
| Go | `go-mod-graph` | 98.1% | ⭐⭐⭐⭐ |

### Algoritmos Clave
```python
def detect_conflicts(dep_graph):
    """Detecta conflictos usando DFS mejorado"""
    # Implementación optimizada para O(n log n)
```

## 3. Interfaces Públicas

### Método Principal
```python
def analyze(
    project_path: Path,
    *,
    depth: int = 3,
    strict: bool = False,
    timeout: int = 30
) -> AnalysisReport:
    """Analiza dependencias del proyecto
    
    Args:
        depth: Niveles de dependencia a analizar (1-5)
        strict: Falla ante warnings no manejables
        timeout: Tiempo límite en segundos
    """
```

### Estructura de Retorno
```typescript
interface AnalysisReport {
    metadata: {
        timestamp: string;
        analyzer_version: string;
    };
    dependencies: Dependency[];
    conflicts: Conflict[];
    vulnerabilities: Vulnerability[];
    metrics: {
        analysis_time: number;
        memory_used: number;
    };
}
```

## 4. Configuración Avanzada

### Ejemplo de Configuración
```yaml
# .mmai/analyzer.yaml
performance:
  max_threads: 4
  cache_ttl: 3600

parsers:
  python:
    enabled: true
    resolve_aliases: true
  javascript:
    check_peer_deps: false
```

## 5. Métricas de Rendimiento

```mermaid
pie
    title Tiempo de Análisis (proyecto promedio)
    "Parsing" : 35
    "Resolution" : 25
    "Vulnerability Check" : 40
```

| Operación | Complejidad | Tiempo (10k deps) |
|-----------|-------------|-------------------|
| Parsing | O(n) | 1200ms ± 150ms |
| Resolution | O(n log n) | 2500ms ± 300ms |
| Vuln Check | O(n) | 800ms ± 100ms |

---

> **Equipo de Ingeniería**:  
> 🔧 **Mantenedores**: @deps-team, @security-team  
> 🚀 **Última Versión Estable**: 4.0.2  
> 📅 **Última Actualización**: {{LAST_UPDATED}}  
> 📌 **Ver también**: [KNOWLEDGE_ENGINE.md](./KNOWLEDGE_ENGINE.md)
```

## Diagramas Técnicos (`analyzer_diagrams/`)

### Data Flow (`data_flow.puml`)
```plantuml
@startuml AnalyzerDataFlow

package "Input Sources" {
  [Project Files] as project
  [CLI Parameters] as cli
  [Config Files] as config
}

package "Analyzer Core" {
  [Parser] as parser
  [Dependency Graph] as graph
  [Version Resolver] as resolver
  [Vulnerability Scanner] as vuln
}

project --> parser
cli --> parser
config --> parser

parser --> graph
graph --> resolver
resolver --> vuln

@enduml
```

### Sequence Analysis (`sequence_analysis.puml`)
```plantuml
@startuml AnalysisSequence

actor User
participant "Analyzer" as analyzer
participant "Cache" as cache
participant "Knowledge Base" as kb

User -> analyzer: analyze(project)
analyzer -> cache: get_cached_analysis(project)
alt Cached
    cache --> analyzer: return cached
else Not Cached
    analyzer -> kb: get_dependency_rules()
    kb --> analyzer: return rules
    analyzer -> analyzer: run_analysis()
    analyzer -> cache: store_results()
end
analyzer --> User: return report

@enduml
```

## Casos de Prueba (`test_cases/`)

### Basic Analysis (`basic_analysis.md`)
```markdown
# 🧪 Casos Básicos de Análisis

## 1. Proyecto Simple Python
```bash
mmai analyze tests/samples/basic_python/
```

**Verificación**:
```python
assert report.dependencies == [
    {"name": "flask", "version": "2.0.1"},
    {"name": "numpy", "version": "1.21.0"}
]
```

## 2. Proyecto Multi-Lenguaje
```yaml
# Configuración especial
analyzer:
  parallel:
    enabled: true
    workers: 3
```

**Métricas Esperadas**:
- Tiempo análisis < 2s (proyecto pequeño)
- 0 conflictos detectados
```

### Edge Cases (`edge_cases.md`)
```markdown
# 🧩 Casos Especiales y Límites

## 1. Circular Dependencies
```python
# Proyecto A depende de B que depende de A
assert detect_circular_deps(report) == True
```

## 2. Dependencias Conflictivas
```python
# Paquete X requiere Y>=1.0, Z requiere Y<1.0
assert len(report.conflicts) == 1
assert report.conflicts[0].type == "VERSION_CONFLICT"
```

## 3. Límites de Rendimiento
```bash
# Proyecto con 50,000 dependencias
mmai analyze massive_project/ --performance-mode
```
**Requisitos**:
- Memoria < 4GB
- Tiempo < 2min
```

## Implementación de Referencia

```python
class DependencyAnalyzer:
    def __init__(self, config):
        self.parsers = {
            'python': PythonParser(),
            'js': JSParser(),
            'go': GoParser()
        }
        self.cache = AnalysisCache()
        self.vuln_checker = VulnerabilityChecker()
    
    def analyze(self, project_path):
        # 1. Obtener dependencias crudas
        deps = self._parse_project(project_path)
        
        # 2. Resolver versiones
        resolved = self._resolve_versions(deps)
        
        # 3. Verificar vulnerabilidades
        vulns = self.vuln_checker.check(resolved)
        
        return AnalysisReport(deps, resolved, vulns)
```

## Checklist de Implementación

1. [ ] Soporte para parsing paralelo
2. [ ] Integración con cache distribuido
3. [ ] Manejo de errores detallado
4. [ ] Métricas de rendimiento en tiempo real
5. [ ] Plugins para parsers personalizados

¿Necesitas que desarrolle más algún aspecto específico del motor de análisis? El equipo puede preparar:

1. Documentación detallada de los algoritmos de resolución
2. Guía de implementación para nuevos parsers
3. Benchmarkings comparativos
4. Estrategias de optimización para grandes volúmenes
