# SortLab — Estación automatizada de clasificación

Aplicación educativa desarrollada con Python y Streamlit. Simula una estación que clasifica productos por altura y registra la presencia de material metálico. Incluye diagrama animado, explorador de dispositivos, fichas técnicas y tabla de asignación I/O.

## Ejecutar localmente

1. Instalar Python 3.10 o superior.
2. Abrir una terminal en la carpeta del proyecto.
3. Crear un entorno virtual (recomendado):

   ```bash
   python -m venv .venv
   ```

4. Activarlo en Windows:

   ```bash
   .venv\Scripts\activate
   ```

5. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

6. Ejecutar:

   ```bash
   streamlit run app.py
   ```

7. Abrir la dirección local que Streamlit muestra (normalmente http://localhost:8501).

## Publicar para que cualquiera pueda entrar

1. Crear una cuenta gratuita en GitHub.
2. Crear un repositorio público, por ejemplo `estacion-clasificacion`.
3. Subir `app.py`, `dispositivos.json`, `requirements.txt`, `README.md` y la carpeta `docs`.
4. Entrar en https://share.streamlit.io/ e iniciar sesión con GitHub.
5. Seleccionar **New app**, elegir el repositorio, la rama `main` y el archivo `app.py`.
6. Pulsar **Deploy**. Streamlit Community Cloud generará una URL pública para compartir.

GitHub almacena el código; Streamlit Community Cloud ejecuta la aplicación web. GitHub por sí solo no aloja la aplicación Streamlit.

## Estructura

```text
estacion_clasificacion/
├── app.py
├── dispositivos.json
├── requirements.txt
├── README.md
└── docs/
    └── arquitectura_y_validacion.md
```

## Alcance y advertencias

- Es una simulación didáctica; no se conecta a un PLC físico.
- Los umbrales de tamaño (35 y 70 mm) son criterios didácticos configurables, no límites de un producto comercial.
- El valor de altura del simulador se ingresa manualmente; no se adquiere desde un sensor real.
- Direcciones IEC/Siemens propuestas: deben comprobarse en TIA Portal con el hardware, firmware y orden real de módulos.
- El encoder Omron PNP se plantea para entradas rápidas compatibles; validar la frecuencia máxima y el esquema de conexión.
- La salida analógica del módulo SM 1232 es una referencia de mando para el variador, nunca alimentación del motor.
- Las válvulas se deben accionar mediante una interfaz dimensionada para la bobina cuando sea necesario.
- No usar la aplicación como sistema de seguridad ni como plano de fabricación.

## Tecnologías

- Python
- Streamlit
- Pandas
- HTML/SVG/CSS para el diagrama animado
- GitHub para control de versiones
- Streamlit Community Cloud para publicación
