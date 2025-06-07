# 🌐 Configuración Híbrida

## Diagrama de Arquitectura
```mermaid
graph LR
    A[On-Premise] --> C[Load Balancer]
    B[Cloud] --> C
    C --> D[API Gateway]
```

## 1. Configuración Básica
```bash
mmai-deploy hybrid \
  --on-premise-servers server1,server2 \
  --cloud-provider aws \
  --cloud-nodes 3
```

## 2. Patrones Comunes

### Escenario A: Procesamiento en Cloud
```yaml
# hybrid-config.yaml
workload_distribution:
  analysis: cloud
  knowledge_base: on-premise
  caching: both
```

### Escenario B: Failover Automático
```bash
mmai-deploy failover \
  --primary on-premise \
  --secondary aws-europe
```

## 3. Consideraciones Clave
- **Latencia**: <200ms entre componentes
- **Sincronización**: Configurar rsync cada 5min
- **Seguridad**: TLS 1.3 obligatorio
```
