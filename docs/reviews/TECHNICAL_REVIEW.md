# TECHNICAL_REVIEW.md - Revisión Técnica de Features

```
docs/reviews/
├── TECHNICAL_REVIEW.md            # Documento principal
├── templates/
│   ├── review-template.md         # Plantilla estandarizada
│   └── scoring-rubric.md          # Rúbrica de evaluación
└── archived/
    ├── REV-2023-11-01.md          # Ejemplo de revisión
    └── REV-2023-10-15.md          # Revisión anterior
```

## Documento Principal (`TECHNICAL_REVIEW.md`)

```markdown
# 🛠️ Revisión Técnica - MechanicalMind AI v4.0

```mermaid
graph TD
    A[Feature Request] --> B[Análisis Técnico]
    B --> C[Evaluación de Riesgos]
    C --> D[Recomendación]
```

## 1. Proceso de Revisión

### Ubicación del Flujo
```
workflows/
└── technical-review.yml           # Automatización del proceso

docs/
└── features/
    ├── pending/                   # Features por revisar
    └── reviewed/                  # Features evaluadas
```

### Pasos Clave
1. **Análisis Inicial** (Owner: Tech Lead)
   - Verificar completitud de la FR
   - Asignar revisores

2. **Deep Dive** (Owner: Senior Devs)
   - Evaluar arquitectura
   - Identificar dependencias

3. **Sesión de Revisión** (Owner: CTO)
   - Discusión presencial/virtual
   - Votación formal

## 2. Checklist de Revisión

### Criterios Técnicos
| Área | Preguntas Clave | Peso |
|------|----------------|------|
| **Arquitectura** | ¿Alineada con ADRs? | 30% |
| **Seguridad** | ¿Cumple políticas? | 25% |
| **Rendimiento** | ¿Impacto en SLA? | 20% |
| **Mantenibilidad** | ¿Deuda técnica? | 15% |
| **Documentación** | ¿Suficiente? | 10% |

### Plantilla de Revisión (`templates/review-template.md`)
```markdown
# REV-{{ID}}: [Nombre Feature]

## 1. Resumen Ejecutivo
[Versión condensada de la FR]

## 2. Análisis Profundo
### Puntos Fuertes
- [ ] Arquitectura limpia
- [ ] Buen test coverage

### Riesgos Identificados
1. [ ] Dependencia con [X]
2. [ ] Complejidad en [Y]

## 3. Recomendación
[ ] ✅ Aprobar 
[ ] ⚠️ Aprobar con condiciones 
[ ] ❌ Rechazar

## 4. Comentarios Adicionales
[Notas importantes para el equipo]
```

## 3. Herramientas de Soporte

### Dashboard de Monitoreo
```
monitoring/
└── review-dashboard.json          # Config Grafana
```

### Scripts de Automatización
```bash
scripts/
├── validate-feature.sh            # Validación básica
└── generate-review.py             # Genera doc inicial
```

## 4. Ejemplo Real (`archived/REV-2023-11-01.md`)

```markdown
# REV-142: Integración con Kubernetes

## Metadatos
| Campo | Valor |
|-------|-------|
| Revisor Principal | @alice-eng |
| Fecha Revisión | 2023-11-01 |
| Estado | ✅ Aprobado con condiciones |

## Hallazgos Clave
✅ Ventajas:
- Usa operator pattern correctamente
- Buen diseño para extensiones

⚠️ Condiciones:
- Añadir tests e2e
- Documentar RBAC requirements

## Scorecard
| Categoría | Puntaje (1-5) |
|-----------|--------------|
| Seguridad | 4 |
| Performance | 5 |
| Mantenibilidad | 3 |
```

## 5. Flujo de Trabajo Recomendado

1. Crear branch de revisión:
```bash
git checkout -b review/FR-00X
```

2. Ejecutar análisis automático:
```bash
./scripts/generate-review.py -f docs/features/pending/FR-00X.md
```

3. Subir revisión:
```bash
git add docs/reviews/REV-{{DATE}}.md
git commit -m "Technical review for FR-00X"
```

---

**Responsables**:  
🔹 @tech-lead - Revisión inicial  
🔹 @security-team - Validación seguridad  
🔹 @principal-eng - Approve final  

**Referencias**:  
📌 [ADR-005](docs/architecture/decisions/005-review-process.md)  
📌 [Feature Request Template](docs/templates/feature-request.md)  
🔄 Última actualización: {{LAST_UPDATED}}
``` 

## Estructura Detallada del Proceso

```
.mechanicalmind/
├── .github/
│   └── workflows/
│       └── technical-review.yml    # CI para revisiones
├── config/
│   └── review-standards.yaml      # Estándares técnicos
└── tests/
    └── review-validation/         # Tests para revisiones
        ├── test_completeness.py
        └── test_risk_analysis.py
```

¿Necesitas que desarrolle algún aspecto específico como:
1. La rúbrica de scoring detallada?
2. El workflow de GitHub Actions completo?
3. Los templates para diferentes tipos de features (API, UI, Core)?
4. La integración con sistemas de tracking (Jira, Linear)?