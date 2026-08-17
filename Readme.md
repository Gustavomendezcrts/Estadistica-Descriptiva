# Repo Estadistica Descriptiva

## Venv

Un venv es un entorno aislado en el cual puedes instalar librerias de Python
sin que puedan interferir entre proyectos. lo recomiendo al ser aislado y sin ensuciar
la instalacion de Python natural

> [!NOTE]
> Crear un Venv:
>
> EJ:
> ```bash
> python -m venv venv
> ```
> Explicacion:
> se formula de modo que
> py/python -m venv %NOMBRE%
>
> Activar Venv:
>
> dentro de la carpeta que se crea con el nombre del venv aparecera otra carpeta llamada
> Scripts solo tienes que en una terminal ejecutar el Activate que esta dentro de esta
> EJ activacion: 
>
>```bash
> venv\Scripts\activate
> ```
>
> Para salir o desactivar el venv:
>
> ```bash
> deactivate
> ```

> [!TIP]
> si van a usar el venv para trabajar aqui les recomiendo hacerlo en la rais de todo
> para evitar hacer un venv para cada clase

>[!WARNING]
> EN LOS ARCHIVOS .ipynb ES NECESARIO UNA CONFIGURACION EXTRA
> VSCODE OFRECE AUTOMATICAMENTE LAS EXTENCIONES FALTANTES EN EL VENV EN CASO DE REQUERIRLAS
> por lo principal es necesario la libreria 
> ```ipykernel```
> hasta ahora dentro del ```requirements.txt``` estan todas las librerias que e utilizado hasta ahora y que hacen funcionar
> las cosas en este repo

## Requisitos de librerias

`requirements.txt` contiene las librerias necesarias para las tareas.

> [!IMPORTANT]
> Con el Venv activado:
>
> ```bash
> pip install -r requirements.txt
> ```

## Orden

Cada clase donde tenemos tareas o ejemplos que sean necesarios entenderlos o guardarlos
los guardare en este rositorio con este formato de carpeta:

```text
Clase DD-MM-YYYY
```

Ejemplo:

```text
Clase 12-08-2026/
├── BD.xlsx/
├── main.py/
├── Formulario.ipynb/
└── ...
```

## Pandas

**Pandas** es una librería de Python para **manejar y analizar datos**, principalmente mediante `DataFrame`.

```python
import pandas as pd
```

> [!NOTE]
> No siempre es necesario poner el 
> ```python 
> import pandas as pd 
> ```
> podemos simplemente importar pandas solo. el "as pd" permite solo tener un nombre 
> mas corto para luego mandar a buscar la libreria

## Openpyxl

**Openpyxl** permite trabajar directamente con archivos **Excel `.xlsx`**.

```python
import openpyxl
```

Pandas → datos y análisis.
Openpyxl → archivos y funciones de Excel.

> [!IMPORTANT]
> no es necesario importarlo por lo menos hasta hoy 12 de agosto.
> pandas entiende de forma automatica que tiene que usar openpyxl para leer las BD 
> que estan en un Excel
