# LEGACY_MIGRATION.md - Guía de Migración desde Versiones Anteriores

```
docs/migration/
├── LEGACY_MIGRATION.md            # Documento principal
├── v3_to_v4/                      # Recursos específicos
│   ├── upgrade_scripts/           # Scripts de migración
│   ├── config_converter/          # Conversor de configuraciones
│   └── breaking_changes.md        # Cambios importantes
└── version_specific/
    ├── v2_to_v4.md                # Migración directa desde v2
    └── custom_adapter.md          # Adaptadores personalizados
```

## Documento Principal (`LEGACY_MIGRATION.md`)

```markdown
# 🛠 Guía de Migración a v4.0

```mermaid
graph LR
    A[v3.0] -->|Migración Automática| B[v4.0]
    C[v2.0] -->|Migración Manual| B
    D[Custom] -->|Adaptador| B
```

## 1. Migración desde v3.x

### Pasos Básicos
1. **Preparación**:
```bash
# Crear backup de configuración
mmai config backup --output v3_backup.tar
```

2. **Ejecutar asistente de migración**:
```bash
pip install mechanicalmind-ai==4.0.0
mmai-upgrade --from v3 --auto
```

3. **Verificar migración**:
```bash
mmai doctor --check-migration
```

### Cambios Importantes
| Área | v3 | v4 | Notas |
|------|----|----|-------|
| Configuración | `.mmai/config` | `.mmai/config.yaml` | [Convertidor disponible](./v3_to_v4/config_converter) |
| API | REST+WS | gRPC | [Guía API](./v3_to_v4/api_migration.md) |
| KB Format | JSON | GraphQL | Requiere transformación |

## 2. Migración desde v2.x

### Enfoque Recomendado
1. **Exportar datos**:
```bash
mmai-legacy export --version 2 --all > v2_export.json
```

2. **Transformar**:
```python
from mmai.migrate import V2ToV4Converter
converter = V2ToV4Converter("v2_export.json")
converter.save("v4_ready_data/")
```

3. **Importar**:
```bash
mmai knowledge import --format v4-legacy ./v4_ready_data
```

*[Ver guía completa](./version_specific/v2_to_v4.md)*

## 3. Herramientas de Migración

### Convertidor Interactivo
```bash
python -m mmai.migrate.interactive
```

### Opciones Avanzadas
```bash
# Migración parcial por componentes
mmai-upgrade --module knowledge --target v4

# Simulación de migración (dry-run)
mmai-upgrade --dry-run --verbose
```

## Checklist Post-Migración
1. [ ] Verificar análisis de proyecto de prueba
2. [ ] Validar integraciones con CI/CD
3. [ ] Actualizar scripts personalizados
4. [ ] Revisar reglas de negocio afectadas

---

> **Equipo de Migración**:  
> 📞 [Soporte Prioritario](mailto:migration-support@mechanicalmind.ai)  
> 🕒 Horario Extendido: 24/7 durante lanzamiento  
> 🔗 [Webinar de Migración](https://mechanicalmind.ai/webinars/v4-migration)  
> 📅 Última Actualización: {{LAST_UPDATED}}
```

## Migración desde v3.x (`v3_to_v4/`)

### Breaking Changes (`breaking_changes.md`)
```markdown
# ⚠️ Cambios Importantes v3 → v4

## 1. Sistema de Configuración
```diff
# Antes (v3)
[analysis]
threads = 4

# Ahora (v4)
analysis:
  threads: 4
  cache: true
```

## 2. API de Plugins
```python
# v3 (obsoleto)
class AnalysisPlugin:
    def run_analysis(self): ...

# v4 (nuevo)
class BasePlugin:
    @abstractmethod
    def execute(self, context): ...
```

## 3. Estructura de Knowledge Base
```mermaid
graph LR
    A[Error] -- v3 --> B[Flat JSON]
    A -- v4 --> C[Graph Node]
```

## Recomendaciones
1. **Pruebas**:
```bash
mmai test-migration --coverage 90%
```

2. **Rollback**:
```bash
mmai-upgrade --rollback --snapshot v3_backup
```
```

### Scripts de Migración (`upgrade_scripts/README.md`)
```markdown
# 📜 Scripts de Migración Automatizada

## 1. Migración Básica
```bash
./migrate.sh --source v3 --target v4 --config /path/to/config
```

## 2. Opciones Avanzadas
| Script | Descripción | Parámetros Clave |
|--------|-------------|------------------|
| `kb_convert.py` | Conversor KB | `--validate --batch-size 500` |
| `plugin_adapter.sh` | Adapta plugins | `--plugin-dir ./plugins` |
| `config_migrate.py` | Configuración | `--backup --interactive` |

## Ejemplo Completo
```bash
python kb_convert.py \
  --input v3_kb/ \
  --output v4_kb/ \
  --format graphql \
  --workers 8
```

*[Ver logs de ejemplo](./upgrade_scripts/SAMPLE_OUTPUT.log)*
```

## Migración desde v2.x (`version_specific/v2_to_v4.md`)
```markdown
# 🕰 Migración Directa desde v2.x

## Flujo Recomendado
```mermaid
sequenceDiagram
    v2 System->>+Migration Tool: Export Data
    Migration Tool->>+v4 System: Transform & Import
    v4 System-->>-v2 System: Validation Report
```

## 1. Convertir Configuración
```python
from mmai.legacy import V2ConfigConverter

converter = V2ConfigConverter("v2_config.ini")
converter.to_v4("v4_config.yaml")
```

## 2. Migrar Base de Conocimiento
```bash
docker run --rm \
  -v ./v2_kb:/input \
  -v ./v4_kb:/output \
  mechanicalmind/migrate:v2tov4 \
  --format=json
```

## Problemas Conocidos
1. **Reglas de matching**:
   - v2: Regex simple
   - v4: AST-based matching
   ```bash
   mmai migrate --fix-matching --approximate
   ```

2. **Soporte descontinuado**:
   - Plugins en PHP
   - Integración con JIRA < 8.0
```

## Soporte para Implementaciones Personalizadas (`version_specific/custom_adapter.md`)
```markdown
# 🧩 Adaptadores para Implementaciones Custom

## Plantilla de Adaptador
```python
class CustomAdapter:
    def __init__(self, legacy_system):
        self.legacy = legacy_system
    
    def convert_analysis(self):
        """Implementar lógica de conversión"""
        return V4AnalysisFormat(...)

# Registro automático
register_adapter("custom_system", CustomAdapter)
```

## Ejemplo: SAP Integration
```python
class SAPToMMAIAdapter:
    def __init__(self, sap_conn):
        self.sap = sap_conn
        
    def get_dependencies(self):
        sap_data = self.sap.execute("BAPI_DEPS_GET")
        return [
            Dependency(name=d.name, version=d.version)
            for d in sap_data
        ]
```

## Pruebas de Adaptadores
```bash
pytest tests/adapters/ \
  --cov=custom_adapters \
  --legacy-version=2.5
```

*[Ver más ejemplos](./version_specific/ADAPTER_EXAMPLES.md)*
```

## Herramientas Adicionales

### Docker Migration Helper
```bash
docker run --rm \
  -v /path/to/v3/config:/input \
  -v /path/to/v4/config:/output \
  mechanicalmind/migration-helper:latest \
  --auto-fix
```

### Validación Post-Migración
```bash
mmai migration-validate \
  --before v3_report.json \
  --after v4_report.json \
  --threshold 95%
```

## Soporte del Equipo

1. **Canales Prioritarios**:
   ```markdown
   - 💬 [Slack de Migración](https://mechanicalmind.slack.com/migration-v4)
   - 🎥 [Sesiones en Vivo](https://mechanicalmind.ai/live/migration)
   ```

2. **Recursos Adicionales**:
   ```mermaid
   graph TD
       A[Documentación] --> B[Webinars]
       A --> C[Tools]
       A --> D[Soporte 1:1]
       C --> E[Migration CLI]
       C --> F[Validation Suite]
   ```

3. **Horarios de Soporte**:
   | Región | Horario | Contacto |
   |--------|---------|----------|
   | América | 24/7 | +1 800-MMAI-400 |
   | Europa | 08:00-20:00 CET | +49 89 MM AI 400 |
   | APAC | 09:00-18:00 SGT | +65 MM AI 400 |

¿Necesitas ayuda con algún escenario de migración específico? El equipo puede preparar:
1. Guías para migraciones masivas
2. Soporte para sistemas legacy muy antiguos
3. Talleres personalizados
4. Análisis de impacto detallado
