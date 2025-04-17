# RFC_TEMPLATE - Plantillas para Solicitudes de Cambio

```
docs/templates/RFC_TEMPLATE/
├── feature-request.md          # Solicitud de nueva funcionalidad
├── architecture-decision.md    # Decisión de arquitectura  
├── breaking-change.md          # Cambio rompedor
└── process-improvement.md      # Mejora de procesos
```

## Plantilla para Nueva Funcionalidad (`feature-request.md`)

```markdown
# RFC-{{NÚMERO}}: [Nombre descriptivo de la funcionalidad]

## Metadata
| Campo | Valor |
|-------|-------|
| Autor | [nombre@mechanicalmind.ai] |
| Fecha | {{FECHA}} |
| Estado | Propuesta/En Revisión/Aprobado |
| Tipo | Feature Request |

## 1. Resumen Ejecutivo
[Descripción concisa en 3-5 líneas que cualquier stakeholder pueda entender]

## 2. Motivación
### Problema Actual
- Descripción detallada del problema
- Impacto cuantificable (ej: "Afecta al 30% de los usuarios")
- Limitaciones técnicas actuales

### Oportunidad
- Beneficios esperados
- Métricas de éxito
- Alineamiento con objetivos estratégicos

## 3. Diseño Propuesto
```mermaid
graph TD
    A[Componente Existente] --> B[Nueva Funcionalidad]
    B --> C[Impacto en Sistema]
```

### Detalles Técnicos
- Arquitectura
- Diagramas de secuencia
- Modelado de datos

```python
# Pseudocódigo de implementación
class NuevaFuncionalidad:
    def __init__(self):
        self.dependencies = [...] 
```

### Alternativas Consideradas
| Opción | Pros | Contras |
|--------|------|---------|
| Solución A | Rendimiento | Complejidad |
| Solución B | Simple | Escalabilidad |

## 4. Impacto Esperado
### Dependencias
- Sistemas afectados
- Requisitos de infraestructura
- Equipos involucrados

### Métricas Clave
| Métrica | Valor Actual | Valor Esperado |
|---------|-------------|----------------|
| Tiempo respuesta | 200ms | 150ms |
| Throughput | 100 TPS | 150 TPS |

## 5. Plan de Implementación
1. **Fase 1**: Investigación (Sprint X)
   - [ ] Tarea 1
   - [ ] Tarea 2

2. **Fase 2**: Desarrollo (Sprint Y-Z)
   - [ ] Integración con Sistema A
   - [ ] Pruebas de carga

3. **Fase 3**: Rollout Gradual
   - [ ] Canary Deployment
   - [ ] Feature Flags

## 6. Anexos
- [Prototipos](#)
- [Benchmarks](#)
- [Documentación Relacionada](#)
```

## Plantilla para Decisiones de Arquitectura (`architecture-decision.md`)

```markdown
# ADR-{{NÚMERO}}: [Título descriptivo]

## Metadata
| Campo | Valor |
|-------|-------|
| Decisor | [equipo/rol] |
| Fecha | {{FECHA}} |
| Estado | Propuesto/Aprobado/Obsoleto |

## 1. Contexto
[Descripción del problema técnico que requiere decisión]

## 2. Opciones Consideradas
### Opción A: [Nombre]
- **Ventajas**:
  - Rendimiento mejorado
  - Compatibilidad con X
- **Desventajas**:
  - Complejidad aumentada
  - Dependencia en Y

### Opción B: [Nombre]
[...]

## 3. Decisión
**Opción seleccionada**: [X]  
**Rationale**: [Explicación detallada de por qué se eligió esta opción]

## 4. Consecuencias
- Impacto en otros componentes
- Requisitos de migración
- Consideraciones de mantenimiento

## 5. Validación
- Criterios de éxito
- Métricas de verificación
- Pruebas de concepto realizadas

## 6. Seguimiento
[Plan para monitorear los resultados de la decisión]
```

## Plantilla para Cambios Rompedores (`breaking-change.md`)

```markdown
# RFC-{{NÚMERO}}: [Descripción del Cambio Rompedor]

## 1. Resumen del Cambio
- APIs afectadas
- Migración requerida
- Tiempo estimado de transición

## 2. Justificación
[Explicación detallada de por qué el cambio es necesario]

## 3. Plan de Migración
```mermaid
gantt
    title Cronograma de Migración
    dateFormat  YYYY-MM-DD
    section Fase 1
    Preparación       :done,    des1, 2023-01-01, 7d
    section Fase 2
    Implementación    :active,  des2, 2023-01-08, 14d
```

### Compatibilidad hacia atrás
- Estrategia de soporte dual
- Período de transición
- Herramientas de migración

## 4. Impacto en Clientes
- Notificación requerida
- Documentación actualizada
- Soporte durante transición
```

## Plantilla para Mejora de Procesos (`process-improvement.md`)

```markdown
# RFC-{{NÚMERO}}: [Nombre del Proceso a Mejorar]

## 1. Estado Actual
- Descripción del proceso existente
- Problemas identificados
- Datos de rendimiento actual

## 2. Propuesta de Mejora
```mermaid
flowchart LR
    A[Paso Actual] --> B[Nuevo Paso Mejorado]
    B --> C[Resultado Esperado]
```

### Beneficios Esperados
- Reducción de tiempo (ej: de 2h a 30min)
- Mejora en calidad
- Automatización alcanzada

## 3. Implementación
- Recursos requeridos
- Entrenamiento necesario
- Período de transición

## 4. Métricas de Éxito
| Métrica | Baseline | Objetivo |
|---------|---------|----------|
| Tiempo ejecución | 2h | 30min |
| Errores humanos | 15% | <5% |
```

## Flujo de Trabajo Recomendado

1. **Creación del RFC**:
   ```bash
   cp docs/templates/RFC_TEMPLATE/feature-request.md docs/rfcs/RFC-999-new-feature.md
   ```

2. **Proceso de Revisión**:
   - Etiquetar con `RFC-Review`
   - Asignar revisores técnicos
   - Discusión en PR por al menos 3 días

3. **Estados del RFC**:
   ```
   Propuesto → En Revisión → Aprobado/Rechazado → Implementado
   ```

4. **Herramientas de Soporte**:
   - Generar diagramas con Mermaid
   - Usar tags `{{VARIABLE}}` para plantillas
   - Adjuntar prototipos en Anexos

## Ejemplo de RFC Aprobado

```markdown
# RFC-042: Implementación de Cache Distribuido

## Metadata
| Campo | Valor |
|-------|-------|
| Autor | infra-team@mechanicalmind.ai |
| Fecha | 2023-11-20 |
| Estado | Aprobado |
| Tipo | Architecture Decision |

## 1. Resumen Ejecutivo
Implementar Redis Cluster para cache distribuido, reduciendo latencia en un 40% para consultas frecuentes.

## 2. Motivación
- Latencia actual: 200ms en pico
- Crecimiento del 300% en tráfico
- Inconsistencias en cache local

[... contenido completo ...]
```

¿Necesitas adaptar alguna plantilla para un caso de uso específico de tu equipo? Podemos:
1. Personalizar campos de metadata
2. Añadir secciones técnicas específicas
3. Crear plantillas para otros tipos de RFCs
4. Desarrollar workflows de aprobación automatizadosprocess-improvement.md