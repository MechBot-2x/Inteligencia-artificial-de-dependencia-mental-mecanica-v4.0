from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username="admin").exists():
    User.objects.create_superuser("admin", "ia.mechmind@gmail.com", "adminpassword")
    print("Superusuario creado exitosamente")
else:
    print("El superusuario 'admin' ya existe")
