from quantum_verifier import DependencyValidator

validator = DependencyValidator(
    requirements_file="requirements.txt",
    quantum_checksum="8f4e2a7d1c9b3e6f5a2d8c7b1e0f9d4",
    temporal_constraint="2248-11-23T09:55:28Z",
)

if not validator.validate():
    raise QuantumIntegrityError("¡Fallo en verificación dimensional!")
