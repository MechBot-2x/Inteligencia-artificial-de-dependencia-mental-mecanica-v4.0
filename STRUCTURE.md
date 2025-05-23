## Estructura de Archivos del Proyecto v4.0

```
mechanicalmind-ai/
├── .github/
│   └── workflows/
│       ├── ci.yml                  # Integración continua
│       └── release.yml             # Automatización de releases
│
├── mechanicalmind/                 # Código principal
│   ├── core/                       # Núcleo del sistema
│   │   ├── analyzer.py             # Motor de análisis
│   │   ├── diagnostics.py          # Diagnóstico de errores
│   │   └── compatibility.py        # Gestor de dependencias
│   │
│   ├── knowledge/                  # Base de conocimiento
│   │   ├── errors/                 # Patrones de errores
│   │   └── solutions/              # Soluciones automatizadas
│   │
│   ├── cli/                        # Interfaz de línea de comandos
│   │   └── main.py                 # Punto de entrada CLI
│   │
│   └── utils/                      # Utilidades compartidas
│       ├── file_helpers.py         # Operaciones con archivos
│       └── logging.py              # Configuración de logs
│
├── docs/                           # Documentación
│   ├── ARCHITECTURE.md             # Diseño del sistema
│   ├── API_REFERENCE.md            # Documentación de API
│   ├── GETTING_STARTED.md          # Guía de inicio rápido
│   ├── DEPLOYMENT.md               # Opciones de despliegue
│   └── use_cases/                  # Casos de uso
│       ├── CI_INTEGRATION.md       # Integración con CI/CD
│       └── CLOUD_DEPLOYMENT.md     # Configuración cloud
│
├── tests/                          # Pruebas automatizadas
│   ├── unit/                       # Pruebas unitarias
│   └── integration/                # Pruebas de integración
│
└── examples/                       # Ejemplos prácticos
    ├── basic_usage.py              # Ejemplo básico
    └── advanced_config.py          # Configuración avanzada
```

