# AUTO_FIXER.md - Módulo de Auto-Reparación v4.0

```
docs/architecture/components/
├── AUTO_FIXER.md                  # Este documento principal
├── autofix_diagrams/              # Diagramas técnicos
│   ├── fix_sequence.puml          # Secuencia de reparación
│   └── decision_flow.puml         # Flujo de decisiones
└── fix_strategies/                # Estrategias de reparación
    ├── python_fixes.md            # Reparaciones para Python
    ├── js_fixes.md                # Reparaciones para JavaScript
    └── generic_fixes.md           # Reparaciones genéricas
```

## Documento Principal (`AUTO_FIXER.md`)

```markdown
# 🛠 Módulo de Auto-Reparación - v4.0

```mermaid
graph TD
    A[Análisis] --> B[Identificación Problemas]
    B --> C[Selección Solución]
    C --> D[Ejecución Reparación]
    D --> E[Validación]
```

## 1. Uso Básico desde CLI

```bash
# Ejecutar análisis con auto-reparación básica
mmai analyze /ruta/proyecto --auto-fix
```

## 2. Opciones Avanzadas

```bash
# Reparar solo problemas de seguridad
mmai fix --only security

# Simular reparaciones sin aplicar cambios
mmai fix --dry-run

# Usar estrategias específicas para Python
mmai fix --strategy python-upgrade,pip-clean
```

## 3. Comandos de Mantenimiento

```bash
# Listar estrategias disponibles
mmai fix --list-strategies

# Ver detalles de una estrategia específica
mmai fix --describe-strategy pip-upgrade

# Forzar reaparición de un problema
mmai fix --reapply PY-DEP-404
```

## 4. Configuración Global

```bash
# Habilitar auto-fix por defecto
mmai config set auto_fix.enabled=true

# Establecer nivel de confirmación
mmai config set auto_fix.confirmation_level=high

# Excluir categorías específicas
mmai config set auto_fix.excluded_categories="style,formatting"
```

## 5. Integración con CI/CD

```bash
# Ejemplo para GitHub Actions
- name: Auto-fix Dependencies
  run: |
    mmai fix \
      --input report.json \
      --output fixes.patch \
      --format git-diff
```

## Estructura de Directorios Clave

```
.mechanicalmind/
├── autofix/
│   ├── strategies/       # Estrategias personalizadas
│   ├── history/          # Historial de reparaciones
│   └── backups/          # Copias pre-reparación
```

## Diagramas Técnicos (`autofix_diagrams/`)

### Fix Sequence (`fix_sequence.puml`)
```plantuml
@startuml FixSequence

actor User
participant "CLI" as cli
participant "AutoFix" as fixer
participant "KnowledgeBase" as kb
participant "VCS" as vcs

User -> cli: mmai fix --security
cli -> fixer: find_issues()
fixer -> kb: get_fix_strategies()
kb --> fixer: strategies
fixer -> fixer: select_best_strategy()
fixer -> vcs: create_backup()
fixer -> fixer: apply_fix()
fixer -> cli: generate_report()
cli --> User: show report

@enduml
```

### Decision Flow (`decision_flow.puml`)
```plantuml
@startuml DecisionFlow

start
:Identificar problema;
repeat
  :Seleccionar estrategia;
  :Aplicar reparación;
  :Validar resultado;
repeat while (¿Resultado válido?) is (No)
-> Sí;
:Registrar reparación;
stop

@enduml
```

## Estrategias de Reparación (`fix_strategies/`)

### Python Fixes (`python_fixes.md`)
```markdown
# 🐍 Estrategias para Python

## 1. Actualización de Dependencias
```bash
# Estrategia: python-upgrade
pip install --upgrade <paquete>==<versión>
```

## 2. Limpieza de Entorno
```bash
# Estrategia: pip-clean
pip uninstall -y <paquete> && pip cache purge
```

## 3. Resolución de Conflictos
```bash
# Estrategia: pip-resolve
pip install --use-deprecated=legacy-resolver
```

## 4. Reparación de Entornos Rotos
```bash
# Estrategia: pip-bootstrap
python -m pip install --force-reinstall pip setuptools wheel
```

## Registro en Knowledge Base
```json
{
  "strategy_id": "python-upgrade",
  "language": "python",
  "risk": "low",
  "timeout": 30
}
```

### JavaScript Fixes (`js_fixes.md`)
```markdown
# 📦 Estrategias para JavaScript

## 1. Actualización Segura
```bash
# Estrategia: npm-safe-upgrade
npm update <paquete> --save-exact
```

## 2. Resolución de Peer Deps
```bash
# Estrategia: npm-install-peers
npx install-peerdeps <paquete>
```

## 3. Limpieza de Cache
```bash
# Estrategia: npm-clean
npm cache clean --force && rm -rf node_modules
```

## 4. Auditoría y Fix
```bash
# Estrategia: npm-audit-fix
npm audit fix --force
```

## Variables de Entorno
```bash
export MMAI_NPM_STRATEGY_TIMEOUT=60
```

### Generic Fixes (`generic_fixes.md`)
```markdown
# 🔧 Estrategias Genéricas

## 1. Reemplazo de Archivos
```bash
# Estrategia: file-replace
mmai-util replace-file \
  --target config.py \
  --pattern "old_version = .*" \
  --replacement "old_version = 'new'"
```

## 2. Ejecución de Scripts
```bash
# Estrategia: custom-script
mmai-util run-script \
  --script ./fixes/custom_fix.sh \
  --timeout 120
```

## 3. Modificación de Configuración
```bash
# Estrategia: config-update
mmai-util update-config \
  --file .env \
  --key "DEP_VERSION" \
  --value "2.0.1"
```

## 4. Reparación Multi-Paso
```json
{
  "strategy_id": "complex-fix",
  "steps": [
    {"type": "command", "cmd": "pip install A"},
    {"type": "file-change", "file": "reqs.txt"}
  ]
}
```

## Implementación de Ejemplo

```python
class AutoFixEngine:
    def __init__(self, knowledge_base):
        self.strategies = self._load_strategies()
        
    def apply_fix(self, issue):
        strategy = self._select_strategy(issue)
        strategy.validate()
        backup = self._create_backup()
        try:
            return strategy.execute()
        except FixError:
            self._restore_backup(backup)
```

## Checklist de Seguridad

1. [ ] Verificar checksums pre/post reparación
2. [ ] Validar permisos de archivos modificados
3. [ ] Asegurar compatibilidad con versiones
4. [ ] Registrar cambios en log de auditoría

---

> **Equipo de Ingeniería**:  
> 🔧 **Mantenedores**: @auto-fix-team  
> 🛡 **Políticas de Seguridad**: [SECURITY.md](./SECURITY.md)  
> 📅 **Última Actualización**: {{LAST_UPDATED}}  
> 📌 **Ver también**: [ANALYZER_MODULE.md](./ANALYZER_MODULE.md)  

¿Necesitas que desarrolle más algún aspecto específico del módulo de auto-reparación? El equipo puede preparar:
1. Guías para crear estrategias personalizadas
2. Documentación de la API interna
3. Casos de estudio de reparaciones complejas
4. Integración con sistemas de monitoreo
