## Documento Principal (`DEPLOYMENT.md`)
# 🚀 Opciones de Despliegue - MechanicalMind AI v4.0

```mermaid
graph TD
    A[Local] --> B[On-Premise]
    A --> C[Cloud]
    B --> D[Hybrid]
    C --> D
```

## 1. Despliegue Rápido (Local)
**Perfecto para desarrollo y pruebas**:
```bash
docker run -p 8080:8080 mechanicalmind/ai:4.0-minimal
```

Verifique la instalación:
```bash
curl http://localhost:8080/healthcheck
```

## 2. Opciones de Despliegue

| Entorno | Guía | Complejidad | Escalabilidad |
|---------|------|------------|---------------|
| **Local** | [Ver comandos](#1-despliegue-rápido-local) | ⭐ | ❌ |
| **On-Premise** | [Guía detallada](./ON_PREMISE.md) | ⭐⭐⭐ | ⭐⭐ |
| **Cloud** | [Configuración cloud](./CLOUD_SETUP.md) | ⭐⭐ | ⭐⭐⭐ |
| **Híbrido** | [Configuración híbrida](./HYBRID.md) | ⭐⭐⭐⭐ | ⭐⭐⭐ |

## 3. Requisitos de Infraestructura

### Configuración Mínima
```yaml
resources:
  cpu: 2 cores
  memory: 4GB RAM
  storage: 20GB SSD
  network: 1Gbps
```

### Configuración Recomendada (Producción)
```yaml
resources:
  cpu: 8 cores (16 threads)
  memory: 32GB RAM
  storage: 100GB NVMe
  network: 10Gbps
```

## 4. Pasos Comunes a Todos los Entornos

1. **Descargar artefactos**:
```bash
wget https://downloads.mechanicalmind.ai/v4.0/latest.tar.gz
```

2. **Verificar integridad**:
```bash
sha256sum -c checksums.txt
```

3. **Inicializar configuración**:
```bash
mmai-deploy init --env=production
```

*[Ver guía completa de inicialización](./tools/terraform/README.md)*

---

> **Equipo de Ingeniería**:  
> 📅 Última revisión: {{LAST_UPDATED}}  
> 🔗 [Documentación Técnica Avanzada](./ARCHITECTURE.md)
```
