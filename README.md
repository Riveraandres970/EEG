# EEG
Un proyecto de control de silla de ruedas mediante EEG consiste en desarrollar un sistema que permita a personas con movilidad reducida desplazarse utilizando únicamente sus pensamientos. Este tipo de tecnología se basa en interfaces cerebro-computadora (BCI, por sus siglas en inglés)

1. Adquisición de señales EEG
Se utilizan electrodos colocados sobre el cuero cabelludo del usuario para registrar la actividad cerebral. Estos electrodos pueden ser:

Invasivos (implantes cerebrales, menos común).
No invasivos (gorras o diademas EEG con electrodos de superficie, más utilizados).
Los dispositivos más comunes incluyen OpenBCI, Emotiv Epoc+ y Neurosky MindWave.

2. Procesamiento de señales EEG
Las señales EEG son ruidosas y requieren procesamiento para extraer información relevante. Este paso incluye:

Preprocesamiento: filtrado para eliminar ruido y artefactos (interferencias musculares, parpadeos, etc.).
Extracción de características: selección de frecuencias y patrones relevantes en el EEG.
Clasificación de señales: uso de algoritmos de IA, como redes neuronales o SVM, para identificar intenciones de movimiento.
