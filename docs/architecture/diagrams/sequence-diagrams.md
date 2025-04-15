# Comandos para Mejorar el Proyecto - MechanicalMind AI v4.0

## 1. Estructura de Directorios para Diagramas de Secuencia

```bash
# Crear estructura de directorios para diagramas
mkdir -p docs/architecture/diagrams/sequence-diagrams
```

## 2. Diagrama de Secuencia - Análisis Básico (`analysis_sequence.puml`)

```bash
cat > docs/architecture/diagrams/sequence-diagrams/analysis_sequence.puml << 'EOF'
@startuml Analysis Basic Sequence

actor User
participant "CLI" as cli
participant "Analyzer" as analyzer
participant "KnowledgeBase" as kb
participant "DependencyDB" as db

User -> cli: mmai analyze ./project
cli -> analyzer: analyze(project_path)
analyzer -> db: get_dependencies()
db --> analyzer: dependency_tree
analyzer -> kb: check_vulnerabilities()
kb --> analyzer: vulnerabilities[]
analyzer -> analyzer: generate_report()
analyzer --> cli: AnalysisReport
cli --> User: Show results

@enduml
EOF
```

## 3. Diagrama de Secuencia - Auto Reparación (`autofix_sequence.puml`)

```bash
cat > docs/architecture/diagrams/sequence-diagrams/autofix_sequence.puml << 'EOF'
@startumpl AutoFix Sequence

actor User
participant "API" as api
participant "AutoFix" as fixer
participant "ProjectRepo" as repo
participant "CI/CD" as ci

User -> api: POST /fixes {project_id}
api -> fixer: create_fix_plan()
fixer -> repo: checkout_branch()
fixer -> fixer: analyze_dependencies()
fixer -> fixer: generate_fixes()
fixer -> repo: apply_changes()
fixer -> ci: trigger_validation()
ci --> api: validation_result
api --> User: fix_report

@enduml
EOF
```

## 4. Generar Imágenes desde Diagramas

```bash
# Instalar PlantUML (requiere Java)
sudo apt-get install plantuml

# Generar imágenes PNG desde los diagramas
plantuml docs/architecture/diagrams/sequence-diagrams/analysis_sequence.puml
plantuml docs/architecture/diagrams/sequence-diagrams/autofix_sequence.puml
```

## 5. Integrar Diagramas en Documentación

```bash
# Actualizar ARCHITECTURE.md para referenciar diagramas
echo -e "\n## Diagramas de Secuencia\n" >> docs/ARCHITECTURE.md
echo "![Análisis Básico](./diagrams/sequence-diagrams/analysis_sequence.png)" >> docs/ARCHITECTURE.md
echo "![Auto Reparación](./diagrams/sequence-diagrams/autofix_sequence.png)" >> docs/ARCHITECTURE.md
```

## 6. Configuración de Git para Diagramas

```bash
# Agregar patrones de archivos de diagramas al .gitignore
echo "# PlantUML temporary files" >> .gitignore
echo "*.puml~" >> .gitignore
echo "*.puml.bak" >> .gitignore

# Agregar solo los archivos fuente y las imágenes renderizadas
git add docs/architecture/diagrams/sequence-diagrams/*.puml
git add docs/architecture/diagrams/sequence-diagrams/*.png
```

## 7. Script de Generación Automática (`generate_diagrams.sh`)

```bash
cat > scripts/generate_diagrams.sh << 'EOF'
#!/bin/bash

# Generar todos los diagramas de secuencia
echo "Generando diagramas de secuencia..."
plantuml docs/architecture/diagrams/sequence-diagrams/*.puml

# Optimizar imágenes generadas
if command -v optipng &> /dev/null; then
    echo "Optimizando imágenes..."
    optipng docs/architecture/diagrams/sequence-diagrams/*.png
fi

echo "Proceso completado"
EOF

# Hacer ejecutable el script
chmod +x scripts/generate_diagrams.sh
```

## 8. Documentación de Diagramas (`sequence_docs.md`)

```bash
cat > docs/architecture/diagrams/sequence-diagrams/README.md << 'EOF'
# Diagramas de Secuencia - MechanicalMind AI v4.0

## Lista de Diagramas

1. **Análisis Básico** ([Fuente](./analysis_sequence.puml))  
   ![Preview](./analysis_sequence.png)  
   *Flujo principal de análisis de dependencias*

2. **Auto Reparación** ([Fuente](./autofix_sequence.puml))  
   ![Preview](./autofix_sequence.png)  
   *Secuencia de auto-corrección de problemas*

## Convenciones

- **Actores**: Rectángulos con línea vertical
- **Componentes**: Rectángulos con doble línea vertical
- **Mensajes**: Flechas sólidas para llamadas síncronas
- **Retornos**: Flechas discontinuas

## Cómo Contribuir

1. Editar archivos `.puml`
2. Ejecutar script de generación:
   ```bash
   ./scripts/generate_diagrams.sh
   ```
3. Verificar cambios con:
   ```bash
   git diff --word-diff *.png
   ```
EOF
```

## 9. Configuración de Pre-commit

```bash
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: local
    hooks:
      - id: update-sequence-diagrams
        name: Update sequence diagrams
        entry: ./scripts/generate_diagrams.sh
        language: system
        files: ^docs/architecture/diagrams/sequence-diagrams/.*\.puml$
EOF
```

## 10. Actualizar Dependencias del Proyecto

```bash
# Agregar PlantUML como dependencia de desarrollo
echo "plantuml>=1.2023.8" >> requirements-dev.txt

# Para usuarios de Homebrew (macOS)
echo "brew install plantuml" >> docs/development_setup.md
```

## Estructura Final de Archivos

```
docs/
└── architecture/
    └── diagrams/
        └── sequence-diagrams/
            ├── analysis_sequence.puml    # Fuente del diagrama básico
            ├── analysis_sequence.png     # Imagen generada
            ├── autofix_sequence.puml     # Fuente del diagrama de auto-fix
            ├── autofix_sequence.png      # Imagen generada
            └── README.md                 # Documentación de diagramas
scripts/
└── generate_diagrams.sh                  # Script de generación
```

¿Necesitas que desarrolle más diagramas específicos o ajuste algún aspecto de la configuración? El equipo puede preparar:

1. Diagramas para el flujo de errores
2. Secuencia de integración con CI/CD
3. Diagramas de componentes técnicos
4. Versiones interactivas (MermaidJS)
