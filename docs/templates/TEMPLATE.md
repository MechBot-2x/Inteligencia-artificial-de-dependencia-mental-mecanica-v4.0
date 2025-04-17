# TEMPLATE.md - Plantilla para Documentación Técnica

```
docs/templates/
├── TEMPLATE.md                     # Plantilla base
├── RFC_TEMPLATE/                   # Plantillas para RFCs
│   ├── feature-request.md          # Solicitud de características
│   └── architecture-decision.md    # Decisiones de arquitectura  
└── technical-docs/                 # Documentos técnicos
    ├── api-reference.md            # Referencia de API
    ├── user-guide.md               # Guía de usuario
    └── design-spec.md              # Especificación de diseño
```

## Plantilla Base (`TEMPLATE.md`)

```markdown
# [Título del Documento]

```mermaid
graph TD
    A[Sección 1] --> B[Sección 2]
    B --> C[Sección 3]
```

## 1. Propósito
_Describir el objetivo y alcance del documento_

## 2. Contexto
- Antecedentes relevantes
- Problema que aborda
- Relación con otros componentes

## 3. Especificaciones Técnicas
```python
# Ejemplo de código relevante
def main():
    print("Implementación de ejemplo")
```

### 3.1. Requisitos Funcionales
| ID | Descripción | Prioridad |
|----|-------------|-----------|
| FR-1 | Funcionalidad X | Alta |
| FR-2 | Integración con Y | Media |

### 3.2. Requisitos No Funcionales
- Rendimiento: ≤200ms por operación
- Seguridad: Autenticación OAuth2.0
- Disponibilidad: 99.95% SLA

## 4. Diagramas Clave
```plantuml
@startuml
component "Componente A" as A
component "Componente B" as B
A --> B : Interacción
@enduml
```

## 5. Consideraciones
- Dependencias externas
- Limitaciones conocidas
- Supuestos importantes

## 6. Referencias
1. [Documentación relacionada](#)
2. [Estándares aplicables](#)
3. [Tecnologías utilizadas](#)

---

**Equipo Responsable**:  
[Nombre del Equipo]  
**Fecha de Revisión**: {{FECHA}}  
**Estado del Documento**: [Borrador/Revisado/Aprobado]  
**Versión**: 1.0.0
```

## Plantilla para RFCs (`RFC_TEMPLATE/feature-request.md`)

```markdown
# RFC-001: [Nombre de la Característica]

## Metadata
| Campo | Valor |
|-------|-------|
| Autor | [nombre@mechanicalmind.ai] |
| Fecha | {{FECHA}} |
| Estado | Propuesta |

## 1. Resumen Ejecutivo
_Descripción concisa en 3-5 líneas_

## 2. Motivación
- Problemas actuales
- Oportunidades de mejora
- Datos de soporte

## 3. Diseño Propuesto
```mermaid
sequenceDiagram
    Participante->>Sistema: Flujo propuesto
    Sistema-->>Participante: Respuesta
```

### Alternativas Consideradas
1. **Opción A**: 
   - ✅ Ventajas
   - ❌ Desventajas

2. **Opción B**: 
   - ✅ Ventajas
   - ❌ Desventajas

## 4. Impacto Esperado
- Métricas afectadas
- Dependencias
- Esfuerzo estimado (story points)

## 5. Plan de Implementación
1. Fase 1: Preparación (Sprint X)
2. Fase 2: Desarrollo (Sprint Y)
3. Fase 3: Rollout (Sprint Z)

## 6. Anexos
- Prototipos
- Benchmarkings
- Documentación adicional
```

## Plantilla para Guías de Usuario (`technical-docs/user-guide.md`)

```markdown
# Guía de Usuario: [Nombre de la Función]

## 1. Prerrequisitos
- Versión mínima del software
- Dependencias requeridas
- Permisos necesarios

## 2. Configuración Inicial
```bash
# Comandos de configuración
mmai config init --profile production
```

## 3. Uso Básico
```python
from mechanicalmind import Feature

# Ejemplo mínimo
f = Feature()
f.execute()
```

## 4. Casos de Uso Comunes
### Escenario A: Operación Estándar
1. Paso 1: Iniciar sesión
2. Paso 2: Configurar parámetros
3. Paso 3: Ejecutar función

### Escenario B: Configuración Avanzada
```yaml
# config/advanced.yaml
feature:
  param1: value1
  param2: 
    - item1
    - item2
```

## 5. Solución de Problemas
| Síntoma | Causa Probable | Solución |
|---------|---------------|----------|
| Error X | Configuración inválida | Verificar Y |
| Fallo Y | Timeout | Aumentar Z |

## 6. Preguntas Frecuentes
**Q: ¿Cómo hacer X?**  
R: Descripción detallada...

**Q: ¿Se soporta Y?**  
R: Explicación técnica...
```

## Plantilla para Especificaciones de Diseño (`technical-docs/design-spec.md`)

```markdown
# Especificación de Diseño: [Componente]

## 1. Diagrama de Arquitectura
```plantuml
@startuml
class Componente {
  +métodoPrincipal()
  -helperMethod()
}
@enduml
```

## 2. Interfaces Clave
### API REST
```http
GET /api/v1/component
Headers:
  Authorization: Bearer <token>
```

### Eventos
| Tipo | Payload | Descripción |
|------|---------|-------------|
| component.start | {config} | Inicio del proceso |
| component.error | {error} | Error crítico |

## 3. Algoritmos Principales
**Algoritmo X**:
```python
def algoritmo_principal(input):
    # Pseudocódigo
    paso1 = transform(input)
    paso2 = validate(paso1)
    return paso2
```

## 4. Consideraciones de Implementación
- Patrones de diseño utilizados
- Optimizaciones clave
- Trade-offs realizados

## 5. Plan de Pruebas
| Tipo | Cobertura | Herramientas |
|------|----------|-------------|
| Unitarias | 80%+ | pytest |
| Integración | API | Postman |
| Carga | 1000 TPS | Locust |

## 6. Evolución Futura
- Roadmap técnico
- Extensiones planeadas
- Mejoras potenciales
```

## Flujo de Trabajo Recomendado

1. **Selección de Plantilla**:
   ```bash
   # Crear nuevo documento desde plantilla
   cp docs/templates/TEMPLATE.md docs/new_feature.md
   ```

2. **Personalización**:
   - Usar tags `{{VARIABLE}}` para valores dinámicos
   - Mantener estructura estándar
   - Actualizar metadata

3. **Revisión Técnica**:
   ```bash
   # Validar estructura
   python scripts/validate_template.py --file docs/new_feature.md
   ```

4. **Versionado**:
   ```
   docs/
   └── features/
       ├── v1.0/
       │   └── feature.md  # Versión inicial
       └── v1.1/
           └── feature.md  # Actualización
   ```

¿Necesitas plantillas adicionales para algún tipo específico de documentación? El equipo puede preparar:

1. Plantillas para documentación de incidentes
2. Formatos para reportes de benchmarking
3. Templates para decisiones de infraestructura
4. Documentación para APIs internas