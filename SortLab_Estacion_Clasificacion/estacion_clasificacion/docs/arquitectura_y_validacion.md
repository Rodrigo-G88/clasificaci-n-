# Documento técnico resumido — Estación de clasificación

## 1. Descripción del proceso
La estación transporta piezas sobre una banda. Un sensor fotoeléctrico detecta presencia; un sensor láser mide la distancia a la superficie superior para calcular altura; un sensor inductivo detecta material metálico; un encoder incremental proporciona pulsos para seguimiento de desplazamiento. El PLC procesa las señales y activa uno de tres desviadores neumáticos.

## 2. Secuencia
1. Habilitar la estación y arrancar la banda mediante el variador.
2. Detectar el producto con S01.
3. Leer altura con S03 y calcularla respecto a una referencia mecánica calibrada.
4. Leer material con S02.
5. Seguir posición con S04 mediante HSC.
6. Activar Y01, Y02 o Y03 según la categoría.
7. Registrar el resultado y señalizar el estado.

## 3. Criterio didáctico de clasificación
- Pequeño: altura menor a 35 mm.
- Mediano: altura entre 35 mm y menos de 70 mm.
- Grande: altura igual o superior a 70 mm.
- Metálico/no metálico: característica adicional obtenida por S02.

Los límites deben ajustarse a las dimensiones reales de las piezas y a la geometría de montaje del sensor.

## 4. Arquitectura propuesta
- PLC: Siemens SIMATIC S7-1200 CPU 1214C DC/DC/DC, referencia 6ES7214-1AG40-0XB0.
- AI: SM 1231 AI 4 x 13 bit, referencia 6ES7231-4HD32-0XB0.
- AO: SM 1232 AQ 2 x 14 bit, referencia 6ES7232-4HB32-0XB0.
- Alimentación de control: 24 VDC dimensionada según consumo de sensores, módulos e interfaces.
- Potencia: circuito del motor separado del circuito de control; variador seleccionado según placa del motor.
- Neumática: válvulas 5/2 y cilindros de doble efecto; presión, caudal y dimensiones por determinar con el diseño mecánico.

## 5. Asignación I/O preliminar
Ver `dispositivos.json` y la pestaña “Tabla I/O” de la aplicación. Direcciones propuestas, no validadas en un proyecto TIA Portal. La palabra de entrada `%IW64` y palabra de salida `%QW64` dependen de la configuración y direccionamiento de los módulos. El valor de HSC `%ID1000` es un ejemplo de variable interna, no un canal físico adicional.

## 6. Compatibilidad y acondicionamiento
- SICK WTB4-3P3161: salida PNP 10–30 VDC, apropiada para entrada digital de 24 V si el común y cableado son correctos.
- Pepperl+Fuchs NBB5-18GM50-E2-T-V1: salida PNP NO, 10–30 VDC, distancia nominal 5 mm.
- SICK DT35-B15251: salida analógica configurable; seleccionar 4–20 mA y configurar el canal del SM 1231 en el mismo rango. Alimentación y señal no son lo mismo.
- Omron E6B2-CWZ5B 1000P/R: encoder incremental PNP, 12–24 VDC, canales A/B/Z; verificar frecuencia y parámetros HSC.
- SMC SY5120-5LZD-01: válvula 5 vías, 2 posiciones, bobina 24 VDC; comprobar corriente y supresión. Usar driver o relé de interfaz si corresponde.
- SINAMICS V20: la referencia de velocidad puede recibirse como 0–10 V en AI1; el mando RUN se cablea a una entrada digital configurada. La AO del PLC no entrega potencia al motor.

## 7. Validación pendiente
Antes de presentar como diseño industrial definitivo:
- Descargar y revisar las hojas de datos oficiales de cada referencia y su variante exacta.
- Confirmar la CPU exacta, firmware y módulos disponibles.
- Configurar el orden de módulos y comprobar direcciones en TIA Portal.
- Confirmar el escalado de 4–20 mA y la configuración de 0–10 V.
- Dimensionar la fuente de 24 VDC, interfaces, fusibles, conductores y protección.
- Seleccionar cilindros, motor, variador, piloto y elementos de seguridad exactos.
- Realizar pruebas físicas supervisadas si el docente autoriza.

## 8. Seguridad
Esta web es solo una simulación. No controla equipos reales. La parada de emergencia y las funciones de seguridad deben ser independientes de la aplicación web y diseñadas conforme a las normas aplicables. No utilizar esta representación como plano de cableado para energizar maquinaria.

## 9. Bitácora de uso de IA (plantilla para completar)
| N.º | Prompt / tarea | Resultado | Error o mejora detectada | Acción realizada |
|---|---|---|---|---|
| 01 | Estructura Streamlit | Primera interfaz | Revisar datos | Validar referencias |
| 02 | Diagrama SVG animado | Representación visual | Ajustar posiciones | Corregir SVG |
| 03 | Fichas y tabla I/O | Explorador técnico | Direcciones ilustrativas | Verificar en TIA Portal |

Completar esta bitácora con las acciones que realmente realice el equipo. No declarar pruebas que no se hayan ejecutado.
