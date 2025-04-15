# Comandos para Mejorar el Proyecto - Despliegue

## 1. Crear estructura de diagramas de despliegue
```bash
mkdir -p docs/architecture/diagrams/deployment-diagrams
```

## 2. Crear diagrama principal de despliegue (PlantUML)
```bash
cat > docs/architecture/diagrams/deployment-diagrams/main_deployment.puml << 'EOF'
@startuml MechanicalMind Deployment v4.0

skinparam monochrome true
skinparam shadowing false

node "Load Balancer" as lb {
  component "API Gateway" as gateway
}

node "Cluster AWS" as aws {
  database "Knowledge Graph" as kg
  [Analytics Engine] as ae
}

node "On-Premise" as onprem {
  [Legacy System Adapter] as lsa
}

cloud "CDN" as cdn {
  [Static Assets] as assets
}

lb --> kg : gRPC
lb --> ae : REST
ae --> kg : GraphQL
onprem --> kg : VPN
cdn --> lb : Cache

@enduml
EOF
```

## 3. Generar imagen del diagrama (requiere Docker)
```bash
docker run -v $(pwd)/docs/architecture/diagrams/deployment-diagrams:/data plantuml/plantuml main_deployment.puml
```

## 4. Crear documento de soporte para diagramas
```bash
cat > docs/architecture/diagrams/deployment-diagrams/README.md << 'EOF'
# Diagramas de Despliegue v4.0

## Estructura de Archivos
```
deployment-diagrams/
├── main_deployment.puml      # Diagrama principal
├── main_deployment.png       # Renderizado
├── aws_architecture.puml     # Detalle AWS
└── hybrid_cloud.puml         # Esquema híbrido
```

## Convenciones
- **Rectángulos azules**: Componentes principales
- **Elipses verdes**: Servicios externos
- **Líneas negras**: Flujos principales
- **Líneas grises**: Flujos secundarios

## Generación de Diagramas
```bash
# Requisito: Docker instalado
./scripts/generate_diagrams.sh deployment-diagrams/
```

## Leyenda
| Símbolo | Significado |
|---------|-------------|
| 🟦 | Componente interno |
| 🟢 | Servicio externo |
| ⬛ | Flujo de datos |
| ⬜ | Flujo de control |
EOF
```

## 5. Crear script de generación automática
```bash
cat > scripts/generate_diagrams.sh << 'EOF'
#!/bin/bash
# Genera todos los diagramas PlantUML
set -e

DIR="$1"
if [ ! -d "$DIR" ]; then
  echo "Usage: $0 <diagrams_dir>"
  exit 1
fi

docker run --rm -v "$(realpath $DIR)":/data plantuml/plantuml *.puml

echo "Diagramas generados en $DIR:"
ls -lh "$DIR"/*.png
EOF

chmod +x scripts/generate_diagrams.sh
```

## 6. Documentar dependencias para diagramas
```bash
cat > docs/architecture/diagrams/DEVELOPER_GUIDE.md << 'EOF'
# Guía para Diagramas de Despliegue

## Requisitos
- Docker instalado
- PlantUML (opcional para edición local)

## Estándares
1. Usar notación UML 2.5
2. Mantener consistencia de colores
3. Incluir leyenda en cada diagrama
4. Versión los archivos .puml

## Flujo de Trabajo
1. Editar archivos .puml
2. Generar imágenes:
   ```bash
   ./scripts/generate_diagrams.sh docs/architecture/diagrams/deployment-diagrams
   ```
3. Actualizar documentación relacionada

## Convenciones de Nombrado
- `[component]_[vX.Y].puml` para versionado
- Usar snake_case para nombres de archivos
EOF
```

## 7. Añadir diagrama específico de AWS
```bash
cat > docs/architecture/diagrams/deployment-diagrams/aws_architecture.puml << 'EOF'
@startuml AWS Deployment v4.0

title MechanicalMind on AWS

component "EC2" as ec2 {
  [API Service] as api
  [Analysis Engine] as engine
}

component "RDS" as rds {
  database "PostgreSQL" as pg
}

component "ElastiCache" as cache {
  [Redis] as redis
}

api --> pg : Primary
api --> redis : Cache
engine --> pg : Read Replica
engine --> S3 : Storage

@enduml
EOF
```

## 8. Verificar estructura generada
```bash
tree docs/architecture/diagrams
```

## 9. Actualizar documentación principal
```bash
echo "\n\n## Diagramas de Despliegue\nVer [deployment-diagrams/README.md](diagrams/deployment-diagrams/README.md)" >> docs/ARCHITECTURE.md
```

## 10. Crear ejemplo de integración
```bash
cat > docs/architecture/diagrams/deployment-diagrams/integration_example.md << 'EOF'
# Ejemplo: Integración con CI/CD

```mermaid
graph LR
    A[GitHub Actions] --> B[Build Image]
    B --> C[Push to ECR]
    C --> D[Deploy to ECS]
    D --> E[Update CloudFront]
```

## Comandos Relacionados
```bash
# Despliegue en AWS ECS
aws ecs update-service \
  --cluster mmai-cluster \
  --service api-service \
  --force-new-deployment
```
EOF
```

Cada comando está diseñado para:
1. Ser ejecutado individualmente
2. Mantener coherencia con la arquitectura existente
3. Documentar explícitamente su propósito
4. Seguir estándares profesionales

¿Necesitas que desarrolle más algún aspecto específico de los diagramas de despliegue?
