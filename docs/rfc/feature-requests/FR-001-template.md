# FEATURE_REQUEST.md - Plantilla para Solicitud de Nueva Funcionalidad

```
docs/rfc/
├── feature-request/              # Solicitudes de características
│   ├── FR-001-template.md        # Esta plantilla
│   ├── FR-002-modulo-ai.md       # Ejemplo real
│   └── FR-003-cloud-integration.md # Ejemplo real
└── PROCESS.md                    # Proceso de revisión
```

## Plantilla Completa para Feature Request

```markdown
# FR-00X: [Nombre Descriptivo de la Función]

```mermaid
graph TD
    A[Problema] --> B[Solución Propuesta]
    B --> C[Impacto]
```

## Metadata
| Campo | Valor |
|-------|-------|
| **Autor** | [Nombre] <[email@mechanicalmind.ai]> |
| **Fecha** | {{DATE}} |
| **Estado** | ✍️ Borrador / 📊 En Revisión / ✅ Aprobado |
| **Prioridad** | 🔴 Alta / 🟡 Media / 🟢 Baja |
| **Sprint Objetivo** | [Sprint XX] |

## 1. Resumen Ejecutivo
_Descripción concisa en 3-5 líneas que explique:_
- Qué problema resuelve
- Para quién es útil
- Valor que aporta

## 2. Motivación y Contexto
### Problema Actual
- Descripción detallada del problema
- Impacto medible (ej: "Aumenta un 30% el tiempo de CI")
- Screenshots/logs relevantes

### Datos de Soporte
```python
# Ejemplo de datos cuantitativos
issues = search_issues("label:bug module:dependencies")
print(f"Bugs relacionados: {len(issues)}")
```

## 3. Propuesta de Diseño
### Diagrama de Flujo
```mermaid
sequenceDiagram
    Usuario->>+Sistema: Solicita función
    Sistema->>+Submódulo: Ejecuta nueva lógica
    Submódulo-->>-Sistema: Resultados
    Sistema-->>-Usuario: Respuesta
```

### Especificación Técnica
```typescript
interface NuevaFuncionalidad {
  paramPrincipal: string;
  configOpcional?: number;
  flags: string[];
}
```

### Alternativas Consideradas
| Opción | ✅ Ventajas | ❌ Desventajas |
|--------|------------|---------------|
| Implementación A | Rápida desarrollo | Escalabilidad limitada |
| Implementación B | Alto rendimiento | Complejidad aumentada |

## 4. Impacto Esperado
### Métricas
| Métrica | Impacto Esperado |
|---------|------------------|
| Rendimiento | +15% throughput |
| Estabilidad | Reducción 20% errores |

### Dependencias
1. Módulo X (v2.1+)
2. Servicio Y (requiere actualización)

## 5. Plan de Implementación
### Fases
1. **Fase 1 (Sprint XX)**:
   - Desarrollo core functionality
   - Tests unitarios básicos

2. **Fase 2 (Sprint XY)**:
   - Integración con subsistemas
   - Pruebas de integración

3. **Fase 3 (Sprint XZ)**:
   - Rollout progresivo
   - Monitorización post-lanzamiento

### Estimación
| Área | Esfuerzo (días) |
|------|-----------------|
| Backend | 5 |
| Frontend | 3 |
| QA | 2 |

## 6. Anexos
### Prototipos
![Mockup UI](url_imagen)

### Benchmarkings
```bash
# Resultados prueba concepto
$ benchmark --new-feature
Requests/sec: 1500
Latency: 2.3ms
```

### Preguntas Abiertas
1. ¿Cómo manejar caso edge X?
2. ¿Requerirá cambios en la API pública?

---

**Comité de Revisión**:  
@team-architecture @team-security @team-product  
**Fecha Límite Feedback**: {{FEEDBACK_DATE}}  
**Plantilla Versión**: 2.1.0  
**Histórico**:  
- v1.0 (2023-01): Versión inicial  
- v2.0 (2023-06): Nuevas secciones métricas  
- v2.1 (2023-11): Formato estandarizado
```

## Proceso de Revisión (`PROCESS.md`)

```markdown
# Proceso para Solicitudes de Características

```mermaid
graph LR
    A[Propuesta] --> B[Revisión Técnica]
    B --> C[Priorización]
    C --> D[Planificación]
    D --> E[Implementación]
```

## 1. Flujo de Trabajo
1. Crear FR usando plantilla
2. Agregar label `feature-request`
3. Asignar a comité técnico
4. Discusión durante 5 días hábiles
5. Votación decisoria

## 2. Criterios de Evaluación
| Criterio | Peso |
|----------|------|
| Alineamiento estratégico | 30% |
| ROI estimado | 25% |
| Complejidad técnica | 20% |
| Impacto usuarios | 25% |

## 3. Plantilla de Votación
```markdown
### Voto: [Nombre]

- 📊 **Prioridad**: [1-5]
- ⏱ **Timing**: [Sprint XX / Backlog]
- 💡 **Comentarios**:
[Feedback constructivo]
```

## 4. SLAs del Proceso
| Etapa | Tiempo Máximo |
|-------|---------------|
| Revisión inicial | 3 días |
| Decisión final | 5 días |
| Planificación | 2 días post-aprobación |
```

## Ejemplo Real (`FR-002-modulo-ai.md`)

```markdown
# FR-002: Integración con OpenAI API

## Metadata
| Campo | Valor |
|-------|-------|
| Autor | Jane Doe <jane@mechanicalmind.ai> |
| Fecha | 2023-11-15 |
| Estado | ✅ Aprobado |
| Prioridad | 🔴 Alta |

## 1. Resumen Ejecutivo
Permitir que el módulo de análisis automático utilice modelos de OpenAI para:
- Mejorar sugerencias de fixes
- Generar explicaciones naturales
- Detectar patrones complejos

## 2. Motivación
- 45% de issues requieren análisis manual actualmente
- Feedback usuarios pide explicaciones más claras

## 3. Propuesta
```python
class OpenAIIntegration:
    def analyze_error(self, error: Error) -> Suggestion:
        prompt = build_prompt(error)
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return parse_response(response)
```

[... resto del documento siguiendo plantilla ...]
```

## Checklist para Crear una FR

1. [ ] Usar formato Markdown estándar
2. [ ] Incluir metadata completa
3. [ ] Adjuntar datos de soporte
4. [ ] Proponer diseño técnico
5. [ ] Listar dependencias
6. [ ] Definir plan de rollout

¿Necesitas que desarrolle alguno de estos aspectos con más detalle? El equipo puede:
1. Crear una versión simplificada para features menores
2. Desarrollar plantillas específicas para:
   - Features de UI
   - Mejoras de infraestructura
   - Optimizaciones de rendimiento
3. Proporcionar ejemplos adicionales de FRs completadas
