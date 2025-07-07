## 📦 Instalación Rápida

```bash
# Instalación via pip
pip install mechanicalmind-ai

# Verificar instalación
mmai --version
```

## 🖥️ Uso Básico

```python
from mechanicalmind import Analyzer

analyzer = Analyzer()
report = analyzer.scan_project("./")
analyzer.apply_fixes(report)
```
