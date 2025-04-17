# Estructura de Documentación para Proceso de Revisión

```
docs/
└── rfc/
    ├── PROCESS.md                  # Documento principal del proceso
    ├── review_workflow/            # Flujos detallados
    │   ├── TECHNICAL_REVIEW.md     # Revisión técnica
    │   ├── SECURITY_REVIEW.md      # Revisión de seguridad  
    │   └── PRODUCT_REVIEW.md       # Revisión de producto
    ├── templates/                  # Plantillas relacionadas
    │   ├── VOTING_TEMPLATE.md      # Plantilla para votaciones
    │   └── DECISION_RECORD.md      # Registro de decisiones
    └── examples/                   # Ejemplos reales
        ├── approved_process/       # Casos aprobados
        └── rejected_process/       # Casos rechazados
```

## Documento Principal (`PROCESS.md`)

```markdown
# Proceso de Revisión de Features - MechanicalMind AI

**Ubicación**: `/docs/rfc/PROCESS.md`

```mermaid
graph TD
    A[Solicitud] --> B[Triaje Inicial]
    B --> C[Revisión Técnica]
    C --> D[Revisión Seguridad]
    D --> E[Revisión Producto]
    E --> F[Decisión Final]
```

## 1. Flujo del Proceso

### 1.1. Presentación
- **Ubicación**: `docs/rfc/feature-request/FR-XXX.md`
- **Requisitos**:
  - Usar plantilla estándar
  - Incluir metadata completa
  - Adjuntar datos de soporte

### 1.2. Revisión Técnica
- **Documento guía**: `docs/rfc/review_workflow/TECHNICAL_REVIEW.md`
- **Responsables**: 
  - Arquitecto Líder (@dev-arch)
  - Ingeniero Senior (@dev-senior)

### 1.3. Revisión de Seguridad
- **Checklist**: `docs/rfc/review_workflow/SECURITY_REVIEW.md`
- **SLAs**:
  - 3 días hábiles para revisión
  - Reporte de vulnerabilidades potenciales

## 2. Miembros del Comité

| Rol | Responsabilidades | Miembros Actuales |
|-----|-------------------|-------------------|
| Líder Técnico | Aprobación final | @alice-arch |
| Security Lead | Validación seguridad | @bob-sec |
| Product Owner | Alineamiento producto | @carol-po |

## 3. Plantillas Relacionadas

| Documento | Ubicación | Uso |
|-----------|-----------|-----|
| Votación | `docs/rfc/templates/VOTING_TEMPLATE.md` | Registro formal de decisiones |
| Acta | `docs/rfc/templates/DECISION_RECORD.md` | Histórico de revisiones |

## 4. Ejecución del Proceso

```bash
# Comando para iniciar revisión
./scripts/start_review.py --feature FR-XXX

# Verificar estado
./scripts/review_status.py FR-XXX
```

## 5. SLAs y Políticas

| Etapa | Tiempo Máximo | Escalación |
|-------|---------------|------------|
| Triaje | 24 horas | @eng-manager |
| Revisión Técnica | 5 días | @cto |
| Decisión Final | 3 días | @vp-eng |

---

**Última Actualización**: {{LAST_UPDATED}}  
**Responsable Proceso**: Engineering Operations Team  
**Documentación Relacionada**: 
- [RFC Template](/docs/rfc/feature-request/FR-001-template.md)
- [Security Guidelines](/docs/security/SECURITY_REVIEWS.md)
```

## Estructura Detallada

1. **Documentos de Flujo** (`review_workflow/`):
   - `TECHNICAL_REVIEW.md`: Criterios técnicos detallados
   - `SECURITY_REVIEW.md`: Checklist de seguridad
   - `PRODUCT_REVIEW.md`: Alineamiento con roadmap

2. **Plantillas** (`templates/`):
   ```markdown
   ### VOTING_TEMPLATE.md
   **Ubicación**: `/docs/rfc/templates/VOTING_TEMPLATE.md`
   ```markdown
   ## Voto: [Nombre]

   - 🗳 **Decisión**: [✅ Aprobado / ❌ Rechazado]
   - 📊 **Prioridad**: [1-5]
   - 💡 **Comentarios**:
   [Feedback técnico detallado]
   ```

3. **Ejemplos** (`examples/`):
   - Casos reales con anotaciones
   - Lecciones aprendidas

## Integración con Repositorio

```
.github/
└── workflows/
    ├── feature-review.yml          # Automatización del proceso
    └── notify-teams.yml            # Notificaciones
```

¿Necesitas que desarrolle más algún componente específico del proceso? El equipo puede:
1. Crear checklists ejecutables
2. Desarrollar templates para diferentes tipos de features
3. Automatizar flujos con GitHub Actions
4. Integrar con sistemas de tracking (Jira, Linear)