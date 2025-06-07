# Cloud Setup (`CLOUD_SETUP.md`)

```markdown
# ☁️ Configuración en Entornos Cloud

## 1. AWS
```terraform
# main.tf
module "mmai_aws" {
  source = "github.com/mechanicalmind/terraform-aws-mmai"
  version = "4.0.0"
  
  instance_type = "c6i.xlarge"
  kb_nodes = 3
  region = "us-east-1"
}
```

## 2. Azure
```bash
# Despliegue con Azure CLI
az deployment group create \
  --template-file azure/mmai-template.json \
  --parameters @azure/mmai-params.json
```

## 3. Google Cloud
```yaml
# gcloud deployment
gcloud deployment-manager deployments create mmai-v4 \
  --config gcp/mmai-config.yaml
```

## Configuración Automática
```bash
# Usar herramienta unificada
mmai-deploy cloud --provider aws \
  --nodes 5 \
  --tier production
```

## Mejores Prácticas Cloud
- **Autoescalado**: Configurar entre 3-10 nodos
- **Almacenamiento**: Usar EBS/SSD para knowledge base
- **Red**: Habilitar aceleración TCP
```
