[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=Katherine-23212189/Proyecto-Final)

# Modelado cualitativo del sistema respiratorio y bronquitis mediante analogía eléctrica

Repositorio académico de la asignatura **Modelado de Sistemas Fisiológicos**, correspondiente al programa de **Ingeniería Biomédica** del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. Esta práctica aborda la representación de un sistema fisiológico mediante analogías eléctricas, la formulación de modelos matemáticos y el análisis del comportamiento dinámico de sistemas de segundo orden.

El caso de estudio corresponde al **sistema respiratorio bajo una condición de bronquitis**, utilizando un circuito eléctrico equivalente para representar de manera simplificada las propiedades mecánicas asociadas con la ventilación pulmonar, la resistencia de las vías aéreas, la distensibilidad pulmonar y la inertancia del gas respiratorio.

Mediante una aproximación de parámetros concentrados, se comparan dos condiciones: un modelo de referencia denominado **control** y un modelo alterado denominado **caso**. La modificación de los parámetros eléctricos permite estudiar cómo los cambios en la resistencia equivalente afectan la respuesta dinámica del sistema.

**Docente:** Dr. Paul Antonio Valle Trujillo  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Programa:** Ingeniería Biomédica  

**Integrantes:**

- Katherine Coria Camacho — 23212189
- Ernesto Jáuregui Bogarín — 23212203
- Diego Pérez García — 23212635

**Repositorio de la asignatura:** [Modelado de Sistemas Fisiológicos — GitHub](https://github.com/DrPaulValle/MSF-IBF1020)

**Sede:** Blvd. Alberto Limón Padilla s/n, Tijuana, C. P. 22454, B. C., México.

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Sistema fisiológico y enfermedad](#sistema)
4. [Modelo fisiológico y analogía eléctrica](#analogia)
5. [Diagrama del sistema respiratorio](#diagrama)
6. [Parámetros de las condiciones de control y caso](#parametros)
7. [Selección y justificación de la señal de entrada](#senales)
8. [Interpretación del comportamiento esperado](#interpretacion)
9. [Limitaciones del modelo propuesto](#limitaciones)
10. [Implementación en MATLAB y Simulink](#implementacion)
11. [Flujo de trabajo](#flujo)
12. [Actividades del estudiante](#actividades)
13. [Estructura del repositorio](#estructura)
14. [Requisitos](#requisitos)
15. [Reproducibilidad y entregables](#reproducibilidad)
16. [Conclusiones](#conclusiones)
17. [Referencias](#referencias)

---

<a id="resumen"></a>
## Resumen

La práctica tiene como propósito **modelar cualitativamente el comportamiento del sistema respiratorio bajo una condición de bronquitis mediante una analogía eléctrica**, considerando las propiedades mecánicas que intervienen en la ventilación pulmonar.

Para representar estos procesos se propone un circuito eléctrico equivalente que integra una fuente de voltaje controlada, una resistencia en serie, una inductancia, tres resistencias en paralelo y un capacitor. Estos elementos permiten establecer correspondencias fenomenológicas con el gradiente de presión que impulsa el flujo de aire, la resistencia de las vías aéreas, la inertancia del gas respiratorio y la distensibilidad del compartimento pulmonar.

El modelo contempla dos condiciones de estudio: una condición de referencia denominada **control** y una condición alterada denominada **caso**. Para ambas se mantienen constantes los valores de la resistencia en serie, la inductancia y la capacitancia, mientras que las tres resistencias conectadas en paralelo se incrementan para representar cualitativamente el aumento de la resistencia de las vías aéreas asociado con la bronquitis.

Se analiza la resistencia equivalente de las ramas paralelas y su influencia sobre la respuesta del sistema. Asimismo, se selecciona una señal de entrada tipo pulso rectangular de duración finita, con la finalidad de observar las etapas de activación, respuesta y recuperación del modelo.

Finalmente, se consideran las diferencias esperadas entre las condiciones de control y caso, así como las limitaciones de la analogía eléctrica y el alcance académico de los resultados.

**Palabras clave:** Sistema respiratorio; Bronquitis; Analogía eléctrica; Resistencia de vías aéreas; Compliancia pulmonar; Inertancia; Modelado fisiológico.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## Competencia y objetivos

### Competencia a desarrollar

Modelizar sistemas fisiológicos mediante analogías eléctricas, parámetros concentrados y herramientas matemáticas para interpretar el comportamiento dinámico de diferentes condiciones fisiológicas.

En particular, la práctica permite relacionar las propiedades mecánicas del sistema respiratorio con componentes eléctricos, establecer una representación simplificada de la bronquitis y analizar cómo las modificaciones de los parámetros del circuito afectan su respuesta.

### Objetivo general

Desarrollar un modelo eléctrico equivalente del sistema respiratorio para representar cualitativamente las alteraciones asociadas con la bronquitis, mediante la identificación de parámetros fisiológicos y eléctricos, con la finalidad de comparar el comportamiento dinámico de una condición de referencia y una condición alterada.

### Objetivos específicos

- Describir el funcionamiento normal del sistema respiratorio y los procesos involucrados en la ventilación pulmonar.
- Identificar las principales alteraciones funcionales asociadas con la bronquitis.
- Establecer las correspondencias entre las propiedades fisiológicas y los componentes eléctricos.
- Identificar la función de la fuente de entrada, resistencias, inductancia y capacitancia.
- Construir el circuito eléctrico equivalente del sistema respiratorio.
- Definir los parámetros correspondientes a las condiciones de control y caso.
- Calcular la resistencia equivalente de las ramas conectadas en paralelo.
- Analizar la influencia de las modificaciones paramétricas sobre el comportamiento del sistema.
- Seleccionar una señal de entrada que permita observar las etapas transitorias y de recuperación.
- Interpretar las diferencias esperadas en la respuesta de salida.
- Identificar las limitaciones de la analogía eléctrica como representación de un sistema fisiológico real.

[Volver al contenido](#contenido)

---

<a id="sistema"></a>
## Sistema fisiológico y enfermedad

### Funcionamiento normal del sistema respiratorio

El sistema respiratorio garantiza el intercambio gaseoso de oxígeno (\(\text{O}_2\)) y dióxido de carbono (\(\text{CO}_2\)) entre la atmósfera y la sangre mediante tres procesos acoplados:

- **Ventilación pulmonar:** movimiento del aire hacia el interior y exterior de los pulmones.
- **Difusión alveolocapilar:** intercambio de gases entre los alvéolos y la sangre.
- **Perfusión capilar pulmonar:** circulación sanguínea a través de los capilares pulmonares.

Durante la inspiración en reposo, la contracción del diafragma y de los músculos intercostales externos expande la caja torácica y disminuye la presión intrapleural y alveolar por debajo de la presión atmosférica. Este gradiente de presión permite el desplazamiento del aire hacia los alvéolos.

Por otra parte, la espiración tranquila es predominantemente pasiva y depende del retroceso elástico del parénquima pulmonar y de la pared torácica.

### Estructura o proceso representado

El modelo utiliza un enfoque de parámetros concentrados (*lumped-parameter*), mediante el cual el circuito eléctrico representa de forma simplificada la mecánica ventilatoria global o regional.

La representación considera el transporte convectivo del aire a través de las vías aéreas conductoras hacia compartimentos distensibles y resistivos, asociados con el almacenamiento de volumen y la distribución de presión.

### Alteraciones funcionales en la bronquitis

La bronquitis es una condición caracterizada por la inflamación de la mucosa bronquial, edema de la pared, hipersecreción de moco y, en cuadros reactivos o crónicos, broncoconstricción.

Estas alteraciones pueden provocar:

- Reducción del área transversal efectiva de las vías aéreas.
- Incremento de la resistencia al flujo de aire.
- Dificultad para el desplazamiento del aire a través de los bronquios y bronquiolos.
- Favorecimiento del atrapamiento aéreo.
- Alteraciones en la relación ventilación/perfusión (\(\dot V/\dot Q\)).
- Incremento del trabajo respiratorio.

En el modelo propuesto, la bronquitis se representa mediante el incremento de los valores de las resistencias conectadas en paralelo, manteniendo constantes los demás componentes eléctricos.

### Propiedades fisiológicas y elementos eléctricos

| Propiedad fisiológica | Elemento eléctrico | Interpretación |
|---|---|---|
| Resistencia de las vías aéreas | Resistencia \(R\) | Oposición al flujo de aire por fricción viscosa |
| Compliancia pulmonar | Capacitancia \(C\) | Capacidad de distensión y almacenamiento de volumen |
| Inertancia del gas | Inductancia \(L\) | Oposición a los cambios rápidos del flujo respiratorio |

La relación entre compliancia, volumen y presión se expresa mediante:

\[
C=\frac{\Delta V}{\Delta P}
\]

Esta expresión establece la correspondencia conceptual entre la distensibilidad pulmonar y la capacidad de almacenamiento de carga de un capacitor.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## Modelo fisiológico y analogía eléctrica

El circuito eléctrico utilizado permite representar de manera fenomenológica algunas propiedades mecánicas del sistema respiratorio mediante componentes eléctricos equivalentes.

La topología implementada consiste en una fuente de voltaje controlada por \(F(t)\), conectada en serie con una resistencia \(R_t\) y una inductancia \(L_t\).

Después de estos componentes se encuentra un nodo de salida del cual se derivan cuatro ramas conectadas en paralelo: tres resistencias (\(R_1\), \(R_2\) y \(R_3\)) y un capacitor \(C_s\), todos referenciados a tierra.

El voltaje nodal se registra mediante un sensor de voltaje identificado como \(V\), conectado a través del capacitor \(C_s\).

### Correspondencia entre los componentes eléctricos y el sistema fisiológico

| Componente eléctrico | Función dentro del circuito | Propiedad o proceso fisiológico asociado |
|---|---|---|
| Fuente controlada \(F(t)\) | Impone una diferencia de potencial dependiente del tiempo. | Gradiente de presión impulsor del flujo respiratorio. |
| \(R_t\) | Limita la corriente en serie después de la fuente. | Resistencia de las vías aéreas proximales o resistencia de interfaz. |
| \(L_t\) | Se opone a cambios rápidos de corriente. | Inertancia del gas respiratorio. |
| \(R_1\), \(R_2\), \(R_3\) | Forman ramas resistivas conectadas en paralelo. | Vías aéreas paralelas o conductancias de ramificaciones pulmonares. |
| \(C_s\) | Almacena carga eléctrica proporcional al voltaje aplicado. | Compliancia pulmonar o distensibilidad del compartimento distal. |
| Sensor \(V\) | Registra el voltaje nodal respecto a tierra. | Presión manométrica o grado de distensión del compartimento modelado. |

### Variables principales del modelo

| Variable | Descripción |
|---|---|
| \(F(t)\) | Señal de excitación aplicada mediante la fuente controlada. |
| \(R_t\) | Resistencia eléctrica en serie. |
| \(L_t\) | Inductancia eléctrica en serie. |
| \(R_1\), \(R_2\), \(R_3\) | Resistencias conectadas en paralelo. |
| \(C_s\) | Capacitancia del circuito. |
| \(V\) | Voltaje nodal registrado mediante el sensor. |

> **Alcance de la analogía:** las correspondencias representan aproximaciones biofísicas y fenomenológicas con fines académicos. Los parámetros eléctricos no equivalen directamente a magnitudes fisiológicas medidas experimentalmente.

[Volver al contenido](#contenido)

---

<a id="diagrama"></a>
## Diagrama del sistema respiratorio

La representación gráfica del modelo permite identificar los elementos eléctricos y su correspondencia con los procesos fisiológicos involucrados en la ventilación pulmonar.

El diagrama debe mostrar la relación entre el sistema respiratorio, las propiedades fisiológicas representadas y los componentes del circuito eléctrico equivalente.

### Elementos que conforman la representación

1. Fuente controlada \(F(t)\), asociada con el gradiente de presión impulsor.
2. Resistencia \(R_t\), relacionada con la resistencia de las vías aéreas proximales.
3. Inductancia \(L_t\), asociada con la inertancia del gas respiratorio.
4. Resistencias \(R_1\), \(R_2\) y \(R_3\), relacionadas con las vías aéreas paralelas.
5. Capacitancia \(C_s\), asociada con la compliancia pulmonar.
6. Sensor de voltaje \(V\), utilizado para registrar la variable de salida.
7. Referencia eléctrica o tierra.

Se deben considerar las dos condiciones de estudio: control y caso, conservando la misma topología y modificando únicamente los parámetros establecidos.

### Representación fisiológica

La interpretación visual debe permitir reconocer cómo el flujo de aire se relaciona con las resistencias de las vías aéreas, la inertancia del gas y la distensibilidad del compartimento pulmonar.

**Evidencia gráfica:**

![Diagrama del sistema respiratorio](Imagenes/Sistema%20respiratorio.png)

*Nota: agregar en la carpeta `Imagenes` el diagrama correspondiente al sistema respiratorio y su analogía eléctrica.*

[Volver al contenido](#contenido)

---

<a id="parametros"></a>
## Parámetros de las condiciones de control y caso

Para comparar el comportamiento del sistema respiratorio se establecen dos condiciones: una condición de referencia denominada **control** y una condición alterada denominada **caso**.

Al contrastar los parámetros suministrados para ambos modelos se identifican componentes que permanecen constantes y componentes que presentan modificaciones.

### Valores de los componentes eléctricos

| Componente | Control | Caso |
|---|---:|---:|
| \(R_t\) | \(1\,k\Omega\) | \(1\,k\Omega\) |
| \(L_t\) | \(100\,mH\) | \(100\,mH\) |
| \(C_s\) | \(1\,\mu F\) | \(1\,\mu F\) |
| \(R_1\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |
| \(R_2\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |
| \(R_3\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |

### Parámetros invariantes

Los siguientes componentes conservan sus valores en ambas condiciones:

- Resistencia en serie: \(R_t=1\,k\Omega\).
- Inductancia: \(L_t=100\,mH\).
- Capacitancia: \(C_s=1\,\mu F\).

### Parámetros modificados

Las tres resistencias conectadas en paralelo presentan un incremento de \(2.2\,k\Omega\) en la condición de control a \(10\,k\Omega\) en la condición de caso.

Este cambio permite representar cualitativamente el incremento de la resistencia de las vías aéreas asociado con el estrechamiento de los conductos respiratorios por inflamación, edema y acumulación de secreciones.

### Cálculo de la resistencia equivalente

Debido a que las tres resistencias se encuentran conectadas en paralelo, la resistencia equivalente se obtiene mediante:

\[
R_{\text{eq}}=
\left(
\frac{1}{R_1}+
\frac{1}{R_2}+
\frac{1}{R_3}
\right)^{-1}
\]

**Condición de control:**

\[
R_{\text{eq,control}}=
\left(
\frac{1}{2200}+
\frac{1}{2200}+
\frac{1}{2200}
\right)^{-1}
\]

\[
\boxed{R_{\text{eq,control}}\approx733.33\,\Omega}
\]

**Condición de caso:**

\[
R_{\text{eq,caso}}=
\left(
\frac{1}{10000}+
\frac{1}{10000}+
\frac{1}{10000}
\right)^{-1}
\]

\[
\boxed{R_{\text{eq,caso}}\approx3333.33\,\Omega}
\]

### Comparación de las resistencias equivalentes

| Característica | Control | Caso |
|---|---:|---:|
| Resistencia individual | \(2.2\,k\Omega\) | \(10\,k\Omega\) |
| Número de ramas | 3 | 3 |
| Resistencia equivalente | \(0.733\,k\Omega\) | \(3.333\,k\Omega\) |

El incremento de la resistencia equivalente modifica la distribución de corriente y las características dinámicas del circuito, permitiendo estudiar las diferencias entre las dos condiciones.

[Volver al contenido](#contenido)

---

<a id="senales"></a>
## Selección y justificación de la señal de entrada

La señal de entrada constituye un elemento importante para estudiar el comportamiento dinámico del modelo, ya que determina la forma en que el sistema es excitado y permite observar sus respuestas transitorias y de recuperación.

Para el desarrollo de la práctica se consideran diferentes tipos de señales:

| Señal de entrada | Ventajas principales | Limitaciones |
|---|---|---|
| Escalón | Permite observar la respuesta transitoria y el valor en estado estacionario. | Representa un cambio instantáneo y mantiene el estímulo indefinidamente. |
| Pulso rectangular | Permite analizar la activación y recuperación posterior al estímulo. | Presenta cambios instantáneos de amplitud. |
| Sinusoidal | Representa el carácter cíclico de la respiración. | Una sola frecuencia no permite explorar todo el comportamiento dinámico. |
| Rampa | Representa un incremento progresivo del esfuerzo respiratorio. | No permite observar ciclos repetidos ni una recuperación posterior a un estímulo acotado. |
| Pseudoaleatoria | Permite excitar diferentes frecuencias simultáneamente. | No representa directamente un patrón respiratorio fisiológico estándar. |

### Señal seleccionada: pulso rectangular de duración finita

Se selecciona un **pulso rectangular de duración finita** porque permite observar en una misma simulación tres etapas importantes:

1. La activación del sistema al comenzar el estímulo.
2. La respuesta durante el periodo de aplicación de la señal.
3. La recuperación pasiva al finalizar el estímulo.

La expresión matemática de la señal es:

\[
u(t)=A\left[\theta(t-t_0)-\theta(t-t_0-T_p)\right]
\]

Donde:

- \(A\): amplitud del pulso.
- \(t_0\): tiempo de inicio.
- \(T_p\): duración del pulso.
- \(\theta(\cdot)\): función escalón unitario.

### Parámetros de la señal

| Parámetro | Valor |
|---|---:|
| Amplitud \(A\) | \(1\,V\) |
| Tiempo de inicio \(t_0\) | \(0.2\,s\) |
| Duración \(T_p\) | \(1.0\,s\) |
| Tiempo inicial | \(0\,s\) |
| Tiempo final | \(3.0\,s\) |

La amplitud de \(1\,V\) se utiliza como un valor normalizado académico, debido a que el circuito no se encuentra calibrado en unidades físicas de presión como \(\text{cmH}_2\text{O}\) o \(\text{Pa}\).

Asimismo, la escala temporal establecida tiene fines académicos y no representa directamente un patrón respiratorio medido experimentalmente.

### Justificación fisiológica

La aplicación de un pulso rectangular permite representar una perturbación o esfuerzo ventilatorio transitorio de duración limitada. Al finalizar la entrada, es posible observar la respuesta de recuperación del sistema y analizar las diferencias entre las condiciones de control y caso.

[Volver al contenido](#contenido)

---

<a id="interpretacion"></a>
## Interpretación del comportamiento esperado de la salida

El voltaje nodal registrado mediante el sensor \(V\) se considera una variable análoga a la presión o al grado de distensión del compartimento representado.

Al incrementar los valores de \(R_1\), \(R_2\) y \(R_3\), la resistencia equivalente del bloque paralelo aumenta, modificando la respuesta del sistema.

A partir del análisis circuital se esperan las siguientes diferencias cualitativas:

### 1. Amplitud y atenuación

Durante el régimen permanente del pulso, el divisor de tensión formado por \(R_t\) y \(R_{\text{eq}}\) permite obtener una fracción de la señal de entrada diferente para cada condición.

La relación se expresa mediante:

\[
V_s=V_e
\left(
\frac{R_{\text{eq}}}{R_t+R_{\text{eq}}}
\right)
\]

Para el control:

\[
\frac{R_{\text{eq}}}{R_t+R_{\text{eq}}}
\approx0.423
\]

Para el caso:

\[
\frac{R_{\text{eq}}}{R_t+R_{\text{eq}}}
\approx0.769
\]

Por lo tanto, el incremento de la resistencia equivalente produce una mayor amplitud de voltaje en el nodo de salida.

### 2. Tiempo de respuesta y establecimiento

Al aumentar \(R_{\text{eq}}\), también aumenta la constante de tiempo asociada con el nodo capacitivo:

\[
\tau=R_{\text{eq}}C_s
\]

Para el control:

\[
\tau_{\text{control}}\approx0.733\,ms
\]

Para el caso:

\[
\tau_{\text{caso}}\approx3.333\,ms
\]

Esto representa un incremento aproximado de 4.5 veces en la constante de tiempo, modificando la dinámica de carga y descarga del capacitor.

### 3. Comportamiento transitorio y oscilaciones

La relación entre \(L_t\), \(C_s\), \(R_t\) y \(R_{\text{eq}}\) determina el amortiguamiento del circuito RLC serie-paralelo.

La modificación de la resistencia equivalente puede alterar la forma de la respuesta transitoria, incluyendo el sobreimpulso y el amortiguamiento.

### 4. Desfase

Ante componentes frecuenciales o excitaciones periódicas, los cambios en la impedancia equivalente modifican el ángulo de fase entre la señal de entrada \(F(t)\) y la salida nodal.

### 5. Recuperación después del estímulo

Al finalizar el pulso, el capacitor comienza a descargarse a través de las resistencias conectadas en paralelo.

Debido al incremento de la resistencia equivalente en el caso, se espera una constante de tiempo mayor y una recuperación más lenta del voltaje nodal.

### Comparación general

| Característica | Control | Caso |
|---|---|---|
| Resistencia equivalente | Menor | Mayor |
| Atenuación resistiva | Mayor | Menor |
| Amplitud nodal esperada | Menor | Mayor |
| Constante de tiempo | Menor | Mayor |
| Recuperación capacitiva | Más rápida | Más lenta |

**Nota:** las características anteriores corresponden a predicciones obtenidas mediante el análisis circuital. No deben interpretarse como resultados experimentales ni como una validación clínica de la bronquitis.

[Volver al contenido](#contenido)

---

<a id="limitaciones"></a>
## Limitaciones del modelo propuesto

El modelo eléctrico permite estudiar de manera simplificada las modificaciones paramétricas de un sistema de segundo orden. Sin embargo, presenta limitaciones importantes respecto a la representación de la fisiología respiratoria real.

### 1. Simplificación estructural

Un circuito lineal de parámetros concentrados con tres resistencias conectadas en paralelo no reproduce completamente la arquitectura de las vías respiratorias, la ramificación bronquial ni la mecánica no lineal de la caja torácica.

### 2. Procesos fisiológicos ausentes

El modelo no contempla directamente:

- El intercambio gaseoso alveolar de oxígeno y dióxido de carbono.
- La perfusión capilar pulmonar.
- El control neural y quimiorreceptor de la ventilación.
- Las propiedades reológicas no newtonianas del moco.
- El colapso dinámico de las vías aéreas pequeñas durante la espiración.
- La dependencia entre el volumen pulmonar y el flujo de aire.

### 3. Consideraciones sobre la topología

En una analogía clásica, donde el capacitor alveolar recibe flujo a través de una resistencia bronquial en serie, el incremento de dicha resistencia reduce la amplitud del llenado alveolar.

Sin embargo, en el circuito utilizado, las resistencias \(R_1\), \(R_2\) y \(R_3\) se encuentran conectadas en paralelo con \(C_s\). Por esta razón, incrementar sus valores reduce la corriente derivada a tierra y tiende a aumentar el voltaje en el capacitor.

Esta diferencia debe considerarse al interpretar los resultados, ya que la disposición de los componentes determina el comportamiento eléctrico del modelo.

### 4. Homogeneidad de los parámetros

La bronquitis puede afectar de manera heterogénea diferentes regiones bronquiales. Por ello, asignar el mismo valor a las tres resistencias representa una simplificación.

Una alternativa para estudios posteriores sería utilizar valores desiguales en \(R_1\), \(R_2\) y \(R_3\), así como evaluar modificaciones moderadas en la capacitancia.

### 5. Alcance del modelo

Los parámetros eléctricos fueron seleccionados de manera heurística. Por lo tanto, obtener respuestas diferentes entre control y caso no demuestra que el circuito reproduzca fielmente la fisiopatología de la bronquitis ni constituye una validación experimental o clínica.

[Volver al contenido](#contenido)

---

<a id="implementacion"></a>
## Implementación en MATLAB y Simulink

La implementación en Simulink permite representar el circuito eléctrico equivalente mediante sus componentes y analizar el comportamiento del sistema ante la señal de entrada seleccionada.

La topología debe conservarse para las condiciones de control y caso, modificando únicamente los valores correspondientes a las tres resistencias conectadas en paralelo.

### 1. Construcción del circuito

Se consideran los siguientes elementos:

- Fuente de voltaje controlada.
- Resistencia \(R_t\).
- Inductancia \(L_t\).
- Tres resistencias paralelas \(R_1\), \(R_2\) y \(R_3\).
- Capacitor \(C_s\).
- Sensor de voltaje.
- Referencia eléctrica.

### 2. Configuración de las condiciones

Se construyen dos modelos:

**Control:**

\[
R_1=R_2=R_3=2.2\,k\Omega
\]

**Caso:**

\[
R_1=R_2=R_3=10\,k\Omega
\]

En ambos modelos se conservan:

\[
R_t=1\,k\Omega
\]

\[
L_t=100\,mH
\]

\[
C_s=1\,\mu F
\]

### 3. Aplicación de la señal de entrada

Se configura un pulso rectangular de amplitud \(1\,V\), con inicio en \(0.2\,s\) y duración de \(1\,s\).

El intervalo total de simulación corresponde a:

\[
t\in[0,3]\,s
\]

### 4. Registro de la salida

Se utiliza un sensor de voltaje para registrar la respuesta nodal del capacitor \(C_s\).

La salida permite observar:

- La respuesta durante la aplicación del pulso.
- La amplitud alcanzada por cada condición.
- Las diferencias en el comportamiento transitorio.
- La recuperación después de retirar el estímulo.

### 5. Comparación de las condiciones

Las simulaciones de control y caso deben utilizar la misma señal de entrada, topología y configuración temporal para facilitar la comparación de sus respuestas.

[Volver al contenido](#contenido)

---

<a id="flujo"></a>
## Flujo de trabajo

El desarrollo de la práctica sigue una secuencia que integra la interpretación fisiológica, la construcción del modelo eléctrico y el análisis de su comportamiento dinámico.

```mermaid
flowchart TD
    A[Descripción del sistema respiratorio] --> B[Identificación de la bronquitis]
    B --> C[Identificación de propiedades fisiológicas]
    C --> D[Propuesta de analogía eléctrica]
    D --> E[Construcción del circuito equivalente]
    E --> F[Definición de parámetros]
    F --> G[Condición de control y caso]
    G --> H[Cálculo de resistencia equivalente]
    H --> I[Selección de señal de entrada]
    I --> J[Implementación en Simulink]
    J --> K[Simulación de ambas condiciones]
    K --> L[Registro de la salida]
    L --> M[Comparación de respuestas]
    M --> N[Interpretación fisiológica]
    N --> O[Identificación de limitaciones]
    O --> P[Documentación en GitHub]
```

El procedimiento permite relacionar las propiedades fisiológicas del sistema respiratorio con los parámetros del circuito y analizar las diferencias que se producen al modificar las resistencias.

[Volver al contenido](#contenido)

---

<a id="actividades"></a>
## Actividades del estudiante

La práctica se organiza en diferentes etapas para facilitar el desarrollo del modelo y la interpretación de los resultados.

### Etapa 1. Análisis fisiológico

- [ ] Describir el funcionamiento normal del sistema respiratorio.
- [ ] Identificar los procesos de ventilación, difusión y perfusión.
- [ ] Investigar las alteraciones funcionales asociadas con la bronquitis.
- [ ] Identificar los cambios en la resistencia de las vías aéreas.
- [ ] Relacionar las propiedades fisiológicas con los componentes eléctricos.

### Etapa 2. Construcción de la analogía eléctrica

- [ ] Identificar la fuente de entrada.
- [ ] Identificar las resistencias, inductancia y capacitancia.
- [ ] Establecer la función fisiológica de cada componente.
- [ ] Representar la topología del circuito eléctrico.
- [ ] Identificar el nodo de salida y el sensor de voltaje.
- [ ] Diferenciar las condiciones de control y caso.

### Etapa 3. Definición y análisis de parámetros

- [ ] Establecer los valores de los componentes eléctricos.
- [ ] Identificar los parámetros que permanecen constantes.
- [ ] Identificar los parámetros que se modifican.
- [ ] Calcular la resistencia equivalente del bloque paralelo.
- [ ] Comparar los valores obtenidos para control y caso.
- [ ] Analizar la influencia de las resistencias sobre el circuito.

### Etapa 4. Selección de la señal de entrada

- [ ] Analizar las diferentes señales de entrada.
- [ ] Seleccionar el pulso rectangular de duración finita.
- [ ] Definir la amplitud de la señal.
- [ ] Establecer el tiempo de inicio y duración.
- [ ] Definir el intervalo total de simulación.

### Etapa 5. Implementación y simulación

- [ ] Construir el circuito equivalente en Simulink.
- [ ] Configurar los valores de la condición de control.
- [ ] Configurar los valores de la condición de caso.
- [ ] Aplicar la misma señal de entrada a ambos modelos.
- [ ] Ejecutar las simulaciones.
- [ ] Registrar el voltaje nodal mediante el sensor.
- [ ] Obtener las respuestas de ambas condiciones.
- [ ] Comparar las respuestas obtenidas.

### Etapa 6. Interpretación y documentación

- [ ] Analizar las diferencias de amplitud.
- [ ] Comparar las constantes de tiempo.
- [ ] Interpretar el comportamiento transitorio.
- [ ] Analizar la recuperación después del estímulo.
- [ ] Identificar las limitaciones de la analogía.
- [ ] Documentar el procedimiento y los resultados.
- [ ] Organizar las evidencias en GitHub.

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## Estructura del repositorio

La organización de los archivos correspondientes a la práctica se propone de la siguiente manera:

```text
.
├── README.md
├── Imagenes/
│   ├── Sistema respiratorio.png
│   ├── Analogía eléctrica.png
│   └── Resultados/
│       └── Comparacion_Control_Caso.png
├── Analisis_Matematico.pdf
├── MATLAB/
│   └── Modelado_Respiratorio.mlx
├── Simulink/
│   ├── Modelo_Control.slx
│   └── Modelo_Caso.slx
├── Resultados/
│   ├── Comparacion_Control_Caso.pdf
│   └── Analisis_Resultados.pdf
├── CITATION.cff
└── LICENSE
```

**Criterio de nombres:** la estructura anterior es una propuesta de organización. Los nombres de archivos y carpetas deben ajustarse a los documentos, modelos y evidencias que realmente se incorporen al repositorio.

Las imágenes y los resultados de simulación deberán agregarse conforme se obtengan durante el desarrollo de la práctica.

[Volver al contenido](#contenido)

---

<a id="requisitos"></a>
## Requisitos

### Software

- **MATLAB:** para el desarrollo de cálculos y análisis matemático.
- **Simulink:** para la implementación y simulación del circuito equivalente.
- **Simscape Electrical:** para la representación de componentes eléctricos, si se utiliza esta herramienta.
- **Git y GitHub:** para organizar y documentar los archivos de la práctica.

### Componentes del modelo

| Componente | Valor de control | Valor de caso |
|---|---:|---:|
| \(R_t\) | \(1\,k\Omega\) | \(1\,k\Omega\) |
| \(L_t\) | \(100\,mH\) | \(100\,mH\) |
| \(C_s\) | \(1\,\mu F\) | \(1\,\mu F\) |
| \(R_1\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |
| \(R_2\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |
| \(R_3\) | \(2.2\,k\Omega\) | \(10\,k\Omega\) |

### Señal de entrada

| Parámetro | Valor |
|---|---:|
| Tipo de señal | Pulso rectangular |
| Amplitud | \(1\,V\) |
| Inicio | \(0.2\,s\) |
| Duración | \(1\,s\) |
| Tiempo de simulación | \(3\,s\) |

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## Reproducibilidad y entregables

### Secuencia de reproducción

1. Consultar la descripción fisiológica del sistema respiratorio.
2. Identificar las alteraciones asociadas con la bronquitis.
3. Establecer la correspondencia entre las propiedades fisiológicas y los componentes eléctricos.
4. Construir el circuito equivalente.
5. Definir los parámetros de las condiciones de control y caso.
6. Calcular la resistencia equivalente de las ramas paralelas.
7. Seleccionar la señal de entrada tipo pulso rectangular.
8. Configurar los parámetros temporales de la simulación.
9. Implementar el circuito en Simulink.
10. Ejecutar las simulaciones correspondientes a control y caso.
11. Registrar las respuestas mediante el sensor de voltaje.
12. Comparar las respuestas obtenidas.
13. Analizar las diferencias de amplitud, tiempo de respuesta y recuperación.
14. Identificar las limitaciones del modelo.
15. Organizar los archivos, resultados y evidencias en GitHub.

### Resultados y entregables

| Entregable | Evidencia solicitada |
|---|---|
| Análisis fisiológico | Descripción del sistema respiratorio y de la bronquitis |
| Analogía eléctrica | Correspondencia entre propiedades fisiológicas y componentes eléctricos |
| Diagrama del circuito | Representación de la topología del modelo |
| Parámetros eléctricos | Tabla de valores de control y caso |
| Análisis matemático | Cálculo de la resistencia equivalente |
| Señal de entrada | Expresión matemática y parámetros del pulso |
| Modelo de Simulink | Implementación del circuito equivalente |
| Resultados de control | Respuesta obtenida para la condición de referencia |
| Resultados de caso | Respuesta obtenida para la condición alterada |
| Comparación | Gráficas de ambas condiciones |
| Interpretación | Análisis de las diferencias observadas |
| Documentación | README y archivos organizados en GitHub |

### Criterios de presentación académica

La documentación debe distinguir entre las propiedades fisiológicas del sistema respiratorio, las correspondencias establecidas mediante la analogía eléctrica y el comportamiento obtenido mediante las simulaciones.

Las gráficas deben acompañarse de una explicación que permita identificar las diferencias entre las condiciones de control y caso, considerando la influencia de los parámetros eléctricos sobre la respuesta dinámica.

Asimismo, debe reconocerse que el modelo representa una aproximación cualitativa y que sus resultados no constituyen una validación clínica de la bronquitis.

[Volver al contenido](#contenido)

---

<a id="conclusiones"></a>
## Conclusiones

El modelo eléctrico implementado permite estudiar de manera didáctica cómo la modificación de los parámetros de un circuito de segundo orden afecta el comportamiento dinámico de un sistema.

En el contexto del sistema respiratorio, el incremento de las resistencias conectadas en paralelo representa conceptualmente el aumento de la resistencia de las vías aéreas asociado con la bronquitis. Sin embargo, debido a la disposición de los componentes en el circuito, es necesario considerar cuidadosamente la interpretación de la variable de salida.

El análisis permite identificar que el aumento de la resistencia equivalente modifica la distribución de corriente, la amplitud del voltaje nodal y la constante de tiempo asociada con el capacitor.

Por lo tanto, la analogía eléctrica constituye una herramienta útil para comprender las relaciones entre parámetros físicos y comportamiento dinámico, siempre que se reconozcan sus simplificaciones y limitaciones.

[Volver al contenido](#contenido)

---

<a id="referencias"></a>
## Referencias

[1] Bates, J. H. T. (2009). *Lung Mechanics: An Inverse Modeling Approach*. Cambridge University Press. https://doi.org/10.1017/CBO9780511627156

[2] Hall, J. E., & Hall, M. E. (2020). *Guyton and Hall Textbook of Medical Physiology* (14th ed.). Elsevier.

[3] Lutchen, K. R., & Gillis, H. (1997). Relationship between heterogeneous changes in airway morphometry and lung resistance and elastance. *Journal of Applied Physiology*, 83(4), 1196–1208. https://doi.org/10.1152/jappl.1997.83.4.1196

[4] West, J. B., & Luks, A. M. (2021). *West's Respiratory Physiology: The Essentials* (11th ed.). Wolters Kluwer.

---

## Uso académico

Este repositorio se utiliza como evidencia de la práctica **Modelado cualitativo del sistema respiratorio y bronquitis mediante analogía eléctrica**, correspondiente a la asignatura Modelado de Sistemas Fisiológicos.

Su finalidad es desarrollar habilidades de interpretación fisiológica, modelado matemático, aplicación de analogías eléctricas y análisis del comportamiento dinámico de sistemas de segundo orden.

El modelo representa de manera simplificada las propiedades mecánicas asociadas con la ventilación pulmonar y las modificaciones paramétricas relacionadas con la bronquitis. Por lo tanto, los resultados obtenidos permiten estudiar el comportamiento del circuito equivalente con fines académicos, sin establecer una equivalencia directa con mediciones fisiológicas reales.
