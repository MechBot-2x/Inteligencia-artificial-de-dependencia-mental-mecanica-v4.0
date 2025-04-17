# AZURE_PIPELINES.md - Integración con Azure DevOps

```
docs/use_cases/ci_examples/
├── azure-pipelines/                # Configuración para Azure
│   ├── basic-analyze.yml           # Pipeline básico
│   ├── multi-stage.yml             # Pipeline avanzado  
│   └── templates/                  # Plantillas reusables
│       ├── analyze-step.yml        # Paso de análisis
│       └── security-check.yml      # Verificación de seguridad
```

## Documento Principal (`AZURE_PIPELINES.md`)

```markdown
# 🚀 Integración con Azure Pipelines - v4.0

```mermaid
graph LR
    A[Azure Repos] --> B[Pipeline]
    B --> C[MechanicalMind Analysis]
    C --> D[Quality Gate]
    D --> E[Deployment]
```

## 1. Configuración Básica

### Variables Requeridas
```yaml
variables:
  MMAI_API_KEY: $(mmaiApiKey)  # Definir en Library Groups
  MMAI_PROJECT_DIR: $(Build.SourcesDirectory)
```

### Paso Esencial
```yaml
- task: Docker@2
  displayName: 'Run Dependency Analysis'
  inputs:
    containerRegistry: 'dockerHubServiceConnection'
    repository: 'mechanicalmind/ai'
    command: 'run'
    arguments: '--rm -v $(Build.SourcesDirectory):/workspace mechanicalmind/ai:4.0-ci analyze /workspace --output azure'
```

## 2. Ejemplo Completo

### Pipeline Básico (`basic-analyze.yml`)
```yaml
trigger:
- main

pool:
  vmImage: 'ubuntu-latest'

stages:
- stage: Analyze
  jobs:
  - job: DependencyCheck
    steps:
    - checkout: self
    - template: templates/analyze-step.yml
      parameters:
        strictMode: true
```

### Plantilla de Análisis (`templates/analyze-step.yml`)
```yaml
parameters:
  strictMode: false
  
steps:
- task: Docker@2
  displayName: 'Dependency Analysis'
  inputs:
    containerRegistry: 'dockerHub'
    repository: 'mechanicalmind/ai'
    command: 'run'
    arguments: '--rm -v $(Build.SourcesDirectory):/workspace mechanicalmind/ai:4.0-ci analyze /workspace --output junit --fail-on ${{ parameters.strictMode ? 'error' : 'warning' }}'
    
- task: PublishTestResults@2
  condition: succeededOrFailed()
  inputs:
    testResultsFiles: '**/mmai-report.xml'
    testRunTitle: 'Dependency Analysis'
```

## 3. Configuraciones Avanzadas

### Pipeline Multi-Etapa
```yaml
stages:
- stage: InitialScan
  jobs:
  - job: QuickAnalysis
    steps:
    - template: templates/analyze-step.yml
      parameters:
        quick: true

- stage: DeepAnalysis
  dependsOn: InitialScan
  condition: eq(variables['Build.Reason'], 'PullRequest')
  jobs:
  - job: FullScan
    steps:
    - template: templates/analyze-step.yml
      parameters:
        deep: true
        timeout: 600
```

### Integración con SonarQube
```yaml
- task: SonarQubeAnalyze@4
  inputs:
    scannerMode: 'CLI'
    
- task: SonarQubePublish@4
  inputs:
    pollingTimeoutSec: '300'

- script: |
    mmai analyze . --cross-check sonar-report.json
  displayName: 'Cross-Check with MechanicalMind'
```

## 4. Mejores Prácticas para Azure

1. **Administración de Secretos**:
   ```yaml
   # Usar Azure Key Vault
   - task: AzureKeyVault@1
     inputs:
       azureSubscription: 'AzureServiceConnection'
       KeyVaultName: 'mmai-secrets'
       SecretsFilter: 'mmai-api-key'
   ```

2. **Optimización de Tiempos**:
   ```yaml
   # Cache de dependencias
   - task: Cache@2
     inputs:
       key: 'pip | "$(Agent.OS)" | requirements.txt'
       path: $(Pipeline.Workspace)/.mmai/cache
   ```

3. **Reportes Personalizados**:
   ```yaml
   # Publicar reporte HTML
   - task: PublishBuildArtifacts@1
     inputs:
       PathtoPublish: '$(System.DefaultWorkingDirectory)/mmai-report.html'
       ArtifactName: 'DependencyReport'
   ```

## 5. Solución de Problemas

### Errores Comunes
| Error | Solución |
|-------|----------|
| `403 Forbidden` | Verificar permisos del service connection |
| `Timeout` | Aumentar `timeout` en parámetros |
| `Missing dependencies` | Configurar cache adecuadamente |

### Comandos de Diagnóstico
```yaml
- script: |
    mmai debug azure --generate-report
    cat mmai-debug.log
  displayName: 'Generate Debug Report'
  condition: failed()
```

---

> **Equipo de Ingeniería**:  
> 🔗 [Ejemplos Completos](./azure-pipelines/)  
> 🛠 [Soporte Azure DevOps](mailto:azure-support@mechanicalmind.ai)  
> 📅 Última actualización: {{LAST_UPDATED}}  
> 🔄 Compatible con Azure DevOps Server 2020+
```

## Ejemplo Avanzado (`multi-stage.yml`)

```yaml
# Pipeline de producción con gates
name: $(Date:yyyyMMdd)$(Rev:.r)

resources:
  repositories:
  - repository: templates
    type: git
    name: MechanicalMind/azure-templates

stages:
- stage: Analysis
  jobs:
  - job: AnalyzeDependencies
    steps:
    - template: analyze-step.yml@templates
      parameters:
        scanType: 'deep'
        outputFormat: 'html+junit'

- stage: SecurityCheck
  dependsOn: Analysis
  jobs:
  - job: VulnerabilityScan
    steps:
    - template: security-check.yml@templates
      parameters:
        level: 'high'

- stage: Deploy
  dependsOn: SecurityCheck
  condition: succeeded()
  jobs:
  - deployment: ProductionDeploy
    environment: 'Production'
    strategy:
      runOnce:
        deploy:
          steps:
          - checkout: none
          - download: current
          - script: echo "Deploying verified artifacts..."
```

## Plantilla de Seguridad (`security-check.yml`)

```yaml
parameters:
  level: 'medium'  # low|medium|high
  
steps:
- task: Docker@2
  displayName: 'Run Security Analysis'
  inputs:
    image: 'mechanicalmind/ai-security:4.0'
    commands: |
      analyze --level ${{ parameters.level }} 
              --output azure 
              --fail-on critical

- task: PublishSecurityAnalysisLogs@1
  inputs:
    toolName: 'MechanicalMind'
    logsFolder: '$(System.DefaultWorkingDirectory)/security-reports'
```

## Recomendaciones del Equipo

1. **Variables Recomendadas**:
   ```yaml
   variables:
     MMAI_CACHE_DIR: $(Pipeline.Workspace)/.mmai_cache
     MMAI_TIMEOUT: 600  # segundos
     MMAI_FAIL_LEVEL: error
   ```

2. **Integración con Dashboards**:
   ```yaml
   - task: PowerShell@2
     inputs:
       script: |
         $report = Get-Content -Raw -Path 'mmai-report.json' | ConvertFrom-Json
         Write-Host "##vso[task.setvariable variable=criticalIssues]$($report.metrics.critical)"
   ```

3. **Ejecución Paralela**:
   ```yaml
   jobs:
   - job: PythonAnalysis
     steps: [...]
     
   - job: JSAnalysis
     dependsOn: PythonAnalysis
     steps: [...]
   ```

¿Necesitas configuraciones adicionales para estos escenarios?

1. **Despliegue en Azure Container Instances**
2. **Integración con Azure Monitor**
3. **Pipelines para AKS**
4. **Configuraciones multi-región**