# 🛠️ Herramientas de Despliegue

## 1. Terraform
```bash
cd tools/terraform
terraform init
terraform apply -var="nodes=5"
```

## 2. Kubernetes
```bash
helm install mmai ./tools/kubernetes/chart \
  --set replicaCount=3
```

## 3. Docker Compose
```bash
docker-compose -f tools/docker/prod-stack.yml up
```

## Scripts Útiles
| Script | Descripción | Uso |
|--------|-------------|-----|
| `deploy-monitor.sh` | Monitoriza despliegue | `./deploy-monitor.sh --env prod` |
| `resource-check.py` | Verifica recursos | `python resource-check.py --min-cpu 4` |
```

## Flujo de CI/CD Recomendado

```mermaid
graph LR
    A[Git Commit] --> B[Build Image]
    B --> C[Test Staging]
    C --> D[Deploy Prod]
    D --> E[Health Check]
```

## Checklist Pre-Producción

1. [ ] Verificar conectividad entre nodos
2. [ ] Configurar backups automáticos
3. [ ] Establecer política de actualizaciones
4. [ ] Documentar topología de red

---

**Equipo de Ingeniería**:  
📌 [Procedimientos Operativos Estándar](https://confluence.mechanicalmind.ai/ops)  
🔧 [Soporte 24/7](mailto:ops-support@mechanicalmind.ai)  
🔄 Última revisión técnica: {{LAST_UPDATED}}  
