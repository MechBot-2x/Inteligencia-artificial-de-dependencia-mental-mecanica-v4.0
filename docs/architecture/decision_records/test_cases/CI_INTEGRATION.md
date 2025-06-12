
## Plantilla para Casos de Uso (`use_cases/CI_INTEGRATION.md`)

```markdown
# Integración con CI/CD

## Ejemplo para GitHub Actions

```yaml
name: Dependency Analysis
on: [push, pull_request]

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run MechanicalMind AI
        uses: mechanicalmind/ai-action@v4
        with:
          project_dir: ${{ github.workspace }}
          strict_mode: true
