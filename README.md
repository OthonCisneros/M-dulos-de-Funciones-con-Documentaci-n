# Proyecto Funciones Modularizadas en Python

Proyecto modular en Python que separa la lógica matemática (`matematicas.py`) y la validación de datos (`validaciones.py`), integradas en un programa principal (`main.py`) con pruebas unitarias automatizadas (`test_proyecto.py`).

## Estructura del Proyecto

```text
proyecto_funciones/
│
├── matematicas.py      # Módulo de funciones matemáticas
├── validaciones.py     # Módulo de validaciones
├── main.py             # Programa principal
├── test_proyecto.py    # Pruebas unitarias
└── README.md           # Documentación
```

## Ejecución de Pruebas y Programa

```bash
python -m unittest -v test_proyecto.py
python main.py
```
