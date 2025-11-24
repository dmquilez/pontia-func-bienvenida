# Función Bienvenida Pontia

## Requisitos
- Python 3.10+
- Azure Functions Core Tools v4

## Instalación
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
func start
```

## Uso
Enviar una solicitud:
```
GET http://localhost:7071/api/bienvenida?nombre=TuNombre
```
Respuesta:
```
Te doy la bienvenida a este módulo de Pontia. Tu nombre es TuNombre
```
