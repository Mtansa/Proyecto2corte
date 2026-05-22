# Sistema de Gestión de Incidentes - Django MVP

## Requisitos
- Python 3.10
- pip
- Git
- Django 5.2

## Instalación
```bash
mkdir incidentes_mvp
cd incidentes_mvp
python -m venv venv
venv\Scripts\activate
pip install Django==5.2
```

## Migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

## Crear superusuario
```bash
python manage.py createsuperuser
name: Miguelcurvelo
pw: 123456
```

## Ejecutar servidor
```bash
python manage.py runserver
```

## Acceso a admin
- URL: http://127.0.0.1:8000/admin/

## Relaciones implementadas
- OneToOneField: PerfilUsuario -> Usuario
- ForeignKey: Incidente -> Categoria, Incidente -> Usuario, Seguimiento -> Incidente, Seguimiento -> Usuario, Evidencia -> Seguimiento
- ManyToManyField: Incidente <-> Etiqueta