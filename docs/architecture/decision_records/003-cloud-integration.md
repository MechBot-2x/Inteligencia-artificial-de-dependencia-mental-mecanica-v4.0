# 003-cloud-integration.md - Decisiones de Arquitectura Cloud

```
docs/architecture/decision_records/
├── 003-cloud-integration.md       # Este documento
├── diagrams/                      
│   └── cloud-integration.puml     # Diagrama de la decisión
└── references/
    ├── aws-best-practices.md      # Referencias externas
    └── cost-analysis.xlsx         # Análisis de costos
```

## Documento de Decisión Arquitectónica

```markdown
# ADR-003: Implementación de Integración Cloud

## Estado
Aprobado - 2023-11-20

## Decisión
Implementar integración multi-cloud usando el patrón **Sidecar** con los siguientes componentes:

```mermaid
graph LR
    A[Core Service] --> B[Cloud Sidecar]
    B --> C[AWS Adapter]
    B --> D[Azure Adapter]
    B --> E[GCP Adapter]
```

## Comandos de Implementación

1. **Desplegar Sidecar en AWS**:
```bash
# En el directorio: deployment/aws/
terraform init -backend-config="bucket=mmai-tfstate" \
  -backend-config="key=sidecar/terraform.tfstate"

terraform apply -var="cluster_size=3" \
  -var="instance_type=t3.xlarge"
```

2. **Configurar adaptador Azure**:
```bash
# En el directorio: components/cloud/azure/
az ad sp create-for-rbac \
  --name mmai-sidecar \
  --role contributor \
  --scopes /subscriptions/{subscription-id}
```

3. **Desplegar en GCP**:
```bash
# En el directorio: deployment/gcp/
gcloud deployment-manager deployments create mmai-sidecar \
  --config cloud_config.yaml \
  --properties=zone:us-central1-a
```

## Estructura de Código Requerida
```
cloud/
├── sidecar/
│   ├── main.go                  # Lógica principal
│   └── cloud/
│       ├── aws/                 # Implementación AWS
│       ├── azure/               # Implementación Azure
│       └── gcp/                 # Implementación GCP
└── interfaces/
    └── cloud.go                # Interface común
```

## Migración desde Versión Anterior

1. **Exportar estado actual**:
```bash
# En el directorio raíz
python -m tools.cloud_migration export-legacy \
  --output legacy_state.json \
  --components all
```

2. **Ejecutar migración**:
```bash
# Requiere AWS CLI v2 y Terraform 1.4+
./scripts/migrate-to-sidecar.sh \
  --input legacy_state.json \
  --cloud aws \
  --region us-east-1
```

## Configuración Post-Implementación

1. **Verificar conectividad**:
```bash
curl -X POST https://sidecar.mmai.cloud/healthcheck \
  -H "Authorization: Bearer $DEPLOY_KEY" \
  -d '{"full_check": true}'
```

2. **Configurar monitoreo**:
```bash
# En el directorio: monitoring/
prometheus --config.file=cloud_monitoring.yml \
  --storage.tsdb.path=/data/prometheus
```

## Rollback Plan

1. **Revertir despliegue**:
```bash
# En el directorio de cada proveedor:
terraform destroy -auto-approve \
  -var="rollback=true" \
  -state=terraform.tfstate.backup
```

2. **Restaurar servicios legacy**:
```bash
python -m tools.cloud_migration restore-legacy \
  --backup-file legacy_backup.tar.gz \
  --target-component api
```

---

> **Equipo Cloud**:  
> 📌 Mantenedores: @cloud-team @infra-team  
> 🔗 Referencias:  
> - [AWS Best Practices](./references/aws-best-practices.md)  
> - [Cost Analysis](./references/cost-analysis.xlsx)  
> 🚀 Última revisión: 2023-11-20
```

## Diagrama Técnico (`diagrams/cloud-integration.puml`)

```plantuml
@startuml Cloud Integration Architecture

component "Core Service" as core {
    [Business Logic]
}

component "Cloud Sidecar" as sidecar {
    [API Gateway]
    [Service Mesh]
}

cloud AWS {
    [Lambda Functions]
    [RDS]
}

cloud Azure {
    [Functions]
    [CosmosDB]
}

cloud GCP {
    [Cloud Run]
    [Firestore]
}

core --> sidecar : gRPC
sidecar --> AWS : AWS SDK
sidecar --> Azure : Azure SDK
sidecar --> GCP : GCP SDK

@enduml
```

## Referencias Técnicas (`references/aws-best-practices.md`)

```markdown
# AWS Best Practices Implementation

## Security Configuration
```bash
# En el directorio: security/aws/
aws iam create-policy \
  --policy-name MMAISidecarPolicy \
  --policy-document file://sidecar_policy.json
```

## Network Setup
```terraform
# En deployment/aws/network.tf
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "3.14.0"

  cidr = "10.0.0.0/16"
  enable_nat_gateway = true
}
```

## Cost Optimization
```bash
# Configurar budgets
aws budgets create-budget \
  --account-id $ACCOUNT_ID \
  --budget file://budget.json \
  --notifications-with-subscribers file://alerts.json
```

## Comandos de Monitoreo
```bash
# Configurar CloudWatch alarms
aws cloudwatch put-metric-alarm \
  --alarm-name "MMAI-HighCPU" \
  --metric-name CPUUtilization \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold
```
```

## Checklist de Implementación

1. [ ] Configurar credenciales multi-cloud
2. [ ] Implementar mecanismo de failover
3. [ ] Establecer políticas de seguridad
4. [ ] Configurar monitoreo unificado
5. [ ] Documentar procedimientos operativos

¿Necesitas que desarrolle más algún aspecto específico de la integración cloud? El equipo puede preparar:

1. Scripts detallados para cada proveedor
2. Plantillas de Terraform completas
3. Pruebas de carga para la solución
4. Documentación de seguridad específica
