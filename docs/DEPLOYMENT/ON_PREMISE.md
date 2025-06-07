## On-Premise (`ON_PREMISE.md`)

```markdown
# 🖥️ Despliegue On-Premise

## 1. Requisitos Hardware
```mermaid
pie
    title Distribución de Recursos
    "Knowledge Base" : 45
    "Analytics Engine" : 30
    "API Services" : 25
```

## 2. Instalación Paso a Paso

1. **Preparar servidores**:
```bash
sudo apt install docker-ce nvidia-docker2
```

2. **Desplegar stack**:
```bash
docker-compose -f on-premise/docker-compose.yml up -d
```

3. **Configurar balanceador**:
```nginx
# Ejemplo configuración NGINX
upstream mmai_nodes {
  server 10.0.0.1:8080;
  server 10.0.0.2:8080;
}

server {
  listen 80;
  location / {
    proxy_pass http://mmai_nodes;
  }
}
```

## 3. Configuración Avanzada
```yaml
# config/on-premise.yaml
cluster:
  nodes:
    - node1.internal
    - node2.internal
storage:
  type: nfs
  endpoint: nas.internal:/mmai-data
```

*[Ver guía completa de red](./tools/kubernetes/NETWORK_SETUP.md)*
```
