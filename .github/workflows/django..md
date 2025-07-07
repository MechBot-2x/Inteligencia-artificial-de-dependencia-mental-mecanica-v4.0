# Solución para el Error de actions/upload-artifact@v3 en CI/CD

El error indica problemas con la acción `actions/upload-artifact@v3`. Esto puede ocurrir por varias razones. Aquí está la solución completa:

## Versión Corregida del Workflow

```yaml
name: 🚀 Django CI/CD Pipeline

on:
  push:
    branches: [ "main" ]
    tags: [ "v*.*.*" ]
  pull_request:
    branches: [ "main" ]

env:
  DJANGO_SETTINGS_MODULE: config.settings.test
  PYTHONUNBUFFERED: 1
  DATABASE_URL: postgres://postgres:postgres@localhost:5432/test_db

jobs:
  test-suite:
    name: 🧪 Test Suite (Python ${{ matrix.python-version }})
    runs-on: ubuntu-22.04
    timeout-minutes: 30
    
    services:
      postgres:
        image: postgres:13
        env:
          POSTGRES_USER: postgres
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: test_db
        ports:
          - 5432:5432
        options: --health-cmd pg_isready --health-interval 10s --health-timeout 5s --health-retries 5

    strategy:
      fail-fast: false
      matrix:
        python-version: ["3.8", "3.9", "3.10", "3.11"]
      max-parallel: 4

    steps:
    - name: 🛒 Checkout code
      uses: actions/checkout@v4

    - name: 🐍 Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
        cache: 'pip'
        cache-dependency-path: '**/requirements.txt'

    - name: ⚙️ Install system dependencies
      run: |
        sudo apt-get update
        sudo apt-get install -y libpq-dev python3-dev

    - name: 📦 Install Python dependencies
      run: |
        python -m pip install --upgrade pip wheel
        pip install -r requirements.txt
        pip install -r requirements-dev.txt

    - name: 🛠️ Run migrations
      run: |
        python manage.py migrate

    - name: ✅ Run tests
      run: |
        python manage.py test --parallel=4 --verbosity=2

    - name: 📊 Generate coverage report
      if: success()
      run: |
        pip install pytest-cov
        pytest --cov=./ --cov-report=xml

    - name: 📤 Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      if: success()
      with:
        token: ${{ secrets.CODECOV_TOKEN }}  # Asegúrate de tener este secreto configurado

    - name: 📦 Upload test artifacts
      uses: actions/upload-artifact@v4  # Versión actualizada a v4
      with:
        name: test-results-${{ matrix.python-version }}
        path: |
          coverage.xml
          junit.xml
        retention-days: 7

  security-scan:
    name: 🔒 Security Scan
    needs: test-suite
    runs-on: ubuntu-22.04
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.11"

    - name: 🛡️ Run Bandit security scan
      uses: py-actions/py-bandit@v2
      with:
        args: -r ./ -x tests

    - name: 🔍 Run Safety checks
      run: |
        pip install safety
        safety check --full-report

    - name: 📦 Upload security report
      uses: actions/upload-artifact@v4
      with:
        name: security-report
        path: safety-report.json
        if-no-files-found: warn

  build-docs:
    name: 📚 Build Documentation
    needs: test-suite
    runs-on: ubuntu-22.04
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.11"

    - name: 📦 Install docs dependencies
      run: |
        pip install -r docs/requirements.txt

    - name: 🏗️ Build documentation
      run: |
        cd docs && make html

    - name: 🚀 Deploy docs
      uses: peaceiris/actions-gh-pages@v3
      if: github.ref == 'refs/heads/main'
      with:
        github_token: ${{ secrets.GITHUB_TOKEN }}
        publish_dir: ./docs/_build/html
        keep_files: true
```

## Cambios Clave para Solucionar el Problema:

1. **Actualización de actions/upload-artifact@v3 a v4**:
   ```yaml
   uses: actions/upload-artifact@v4
   ```

2. **Configuración adicional para upload-artifact**:
   - Especificar `retention-days` para los artefactos
   - Usar `if-no-files-found: warn` para evitar fallos
   - Nombres de artefactos más específicos

3. **Configuración explícita del token de Codecov**:
   ```yaml
   with:
     token: ${{ secrets.CODECOV_TOKEN }}
   ```

4. **Estructura de paths más clara**:
   - Lista explícita de archivos a subir como artefactos
   - Rutas relativas consistentes

## Pasos Adicionales Recomendados:

1. Verifica que tienes los siguientes secrets configurados en tu repositorio:
   - `CODECOV_TOKEN`
   - `GITHUB_TOKEN` (se crea automáticamente)

2. Actualiza todas las acciones a sus versiones más recientes:
   ```bash
   actions/checkout@v4
   actions/setup-python@v4
   actions/upload-artifact@v4
   ```

3. Si persisten los problemas, limpia la caché de GitHub Actions:
   - Ve a "Actions" > "Caches" en tu repositorio
   - Elimina todas las cachés existentes

Esta configuración corregida debería resolver los problemas con `upload-artifact` mientras mantiene toda la funcionalidad original del pipeline.
