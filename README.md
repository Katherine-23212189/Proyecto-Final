[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=Katherine-23212189/Proyecto-Final)

# Modelado cualitativo del sistema respiratorio y bronquitis mediante analogía eléctrica

Repositorio académico de la asignatura **Modelado de Sistemas Fisiológicos**, correspondiente al programa de **Ingeniería Biomédica** del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. El proyecto integra la descripción de un proceso fisiológico, la representación mediante una analogía eléctrica, el análisis de parámetros y el estudio del comportamiento dinámico de un modelo de segundo orden.

El caso de estudio corresponde al **sistema respiratorio**, considerando la bronquitis como una condición que modifica la resistencia de las vías aéreas. Mediante una analogía eléctrica se propone un circuito equivalente que permite comparar una condición de referencia (**control**) con una condición alterada (**caso**), modificando los valores de las ramas resistivas para estudiar sus efectos sobre la respuesta del sistema.

**Docente:** Dr. Paul Antonio Valle Trujillo  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Programa:** Ingeniería Biomédica  

**Integrantes:**
- Katherine Coria Camacho — 23212189
- Ernesto Jáuregui Bogarín — 23212203
- Diego Pérez García — 23212635

**Repositorio:** [Proyecto Final — GitHub](https://github.com/Katherine-23212189/Proyecto-Final)

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Relación con el temario](#temario)
4. [Sistema fisiológico y enfermedad](#sistema)
5. [Analogía entre el circuito eléctrico y el sistema fisiológico](#analogia)
6. [Diagrama del sistema respiratorio](#diagrama)
7. [Parámetros del control y del caso](#parametros)
8. [Formulación matemática del circuito](#modelo)
9. [Selección y justificación de la señal de entrada](#senales)
10. [Interpretación del comportamiento esperado](#interpretacion)
11. [Limitaciones del modelo](#limitaciones)
12. [Implementación en MATLAB y Simulink](#matlab)
13. [Flujo de trabajo](#flujo)
14. [Actividades del proyecto](#actividades)
15. [Estructura del repositorio](#estructura)
16. [Requisitos](#requisitos)
17. [Reproducibilidad y entregables](#reproducibilidad)
18. [Conclusiones](#conclusiones)
19. [Referencias bibliográficas](#referencias)

---

<a id="resumen"></a>
## Resumen

El proyecto tiene como propósito **representar y analizar cualitativamente el comportamiento del sistema respiratorio mediante una analogía eléctrica**, considerando la bronquitis como una condición que modifica la resistencia al flujo de aire en las vías respiratorias.

Para representar estos procesos se propone un circuito eléctrico equivalente de segundo orden, compuesto por una fuente de voltaje controlada, una resistencia y una inductancia en serie, además de tres ramas resistivas y una capacitancia conectadas en paralelo a tierra. Estos elementos permiten representar de manera simplificada propiedades relacionadas con el gradiente de presión, la resistencia al flujo, la inertancia del gas y la distensibilidad pulmonar.

El modelo contempla dos condiciones de estudio: una condición de referencia denominada **control** y una condición alterada denominada **caso**. Para establecer la diferencia entre ambas, se mantienen constantes la resistencia de entrada, la inductancia y la capacitancia, mientras que se modifican los valores de las tres ramas resistivas.

A partir de esta configuración se analiza cómo los cambios en la resistencia equivalente afectan el voltaje nodal, la respuesta transitoria y la descarga del capacitor. La implementación del modelo permite estudiar las diferencias entre ambas condiciones mediante una representación eléctrica simplificada.

**Palabras clave:** Sistema respiratorio; Bronquitis; Analogía eléctrica; Modelado fisiológico; Resistencia de vías aéreas; Sistema de segundo orden.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## Competencia y objetivos

### Competencia a desarrollar

Modelizar sistemas fisiológicos mediante analogías eléctricas y herramientas matemáticas para representar sus propiedades dinámicas, analizar el efecto de las variaciones paramétricas y comprender el comportamiento de una condición fisiológica alterada respecto a una condición de referencia.

En particular, el proyecto permite interpretar las alteraciones respiratorias asociadas con la bronquitis y representarlas mediante un circuito eléctrico equivalente, identificando la relación entre sus componentes y las propiedades fisiológicas que representan.

### Objetivo general

Desarrollar un modelo cualitativo del sistema respiratorio mediante una analogía eléctrica de segundo orden, considerando la bronquitis como una condición que modifica la resistencia de las vías aéreas, para analizar las diferencias entre una condición de control y una condición alterada.

### Objetivos específicos

- Describir el funcionamiento general del sistema respiratorio.
- Identificar las principales alteraciones funcionales asociadas con la bronquitis.
- Relacionar las propiedades fisiológicas del sistema respiratorio con componentes eléctricos.
- Identificar la función de cada elemento dentro del circuito equivalente.
- Establecer los parámetros correspondientes a las condiciones de control y caso.
- Obtener la resistencia equivalente de las ramas resistivas conectadas en paralelo.
- Analizar el efecto de las variaciones de resistencia sobre la respuesta del circuito.
- Seleccionar una señal de entrada que permita observar el comportamiento transitorio.
- Interpretar las diferencias entre las respuestas esperadas de ambas condiciones.
- Reconocer las limitaciones de la analogía eléctrica propuesta.

[Volver al contenido](#contenido)

---

<a id="temario"></a>
## Relación con el temario

El proyecto integra contenidos correspondientes a la asignatura **Modelado de Sistemas Fisiológicos**, particularmente aquellos relacionados con la representación matemática de sistemas fisiológicos y el análisis de sistemas dinámicos.

| Área | Contenidos aplicados |
|---|---|
| Modelado fisiológico | Descripción del funcionamiento del sistema respiratorio y sus alteraciones |
| Analogías eléctricas | Correspondencia entre presión, flujo, resistencia, capacitancia e inductancia |
| Modelado matemático | Representación de sistemas mediante componentes eléctricos |
| Sistemas dinámicos | Análisis de la respuesta transitoria y del comportamiento en estado estacionario |
| Simulación computacional | Implementación del circuito equivalente mediante MATLAB y Simulink |

El enfoque combina **Ingeniería Biomédica, Electrónica, Modelado Matemático y Fisiología**, mediante el estudio de una condición respiratoria alterada y su representación mediante un circuito eléctrico equivalente.

[Volver al contenido](#contenido)

---

<a id="sistema"></a>
## Sistema fisiológico y enfermedad

### Funcionamiento normal del sistema respiratorio

El sistema respiratorio garantiza el intercambio gaseoso de oxígeno ($O_2$) y dióxido de carbono ($CO_2$) entre la atmósfera y la sangre mediante tres procesos relacionados: ventilación pulmonar, difusión alveolocapilar y perfusión capilar pulmonar.

Durante la inspiración en reposo, la contracción del diafragma y de los músculos intercostales externos expande la caja torácica y reduce la presión intrapleural y alveolar por debajo de la presión atmosférica. Esto genera un gradiente de presión que impulsa el flujo de aire hacia los alvéolos.

Por otra parte, la espiración tranquila es predominantemente pasiva y depende del retroceso elástico del parénquima pulmonar y de la pared torácica.

### Estructura o proceso representado

El modelo utiliza un enfoque de parámetros concentrados (*lumped-parameter*), mediante el cual el circuito eléctrico representa de manera simplificada la mecánica ventilatoria global o regional.

Se considera el transporte convectivo de aire a través de las vías aéreas conductoras hacia compartimentos distensibles y resistivos asociados con el almacenamiento de volumen y la distribución de presión.

### Alteraciones funcionales en la bronquitis

La bronquitis, tanto aguda como crónica, se caracteriza por la inflamación de la mucosa bronquial, edema de la pared, hipersecreción de moco y, en cuadros reactivos o crónicos, broncoconstricción.

Estas alteraciones reducen el área transversal efectiva de las vías aéreas, particularmente en bronquios y bronquiolos. Como consecuencia, aumenta la resistencia al flujo aéreo, se favorece el atrapamiento de aire, se altera la relación ventilación/perfusión ($\dot{V}/\dot{Q}$) y aumenta el trabajo respiratorio.

### Propiedades fisiológicas relacionadas con el modelo

- **Resistencia:** representa la oposición viscosa que presentan las vías aéreas al flujo de aire. Depende de la geometría del conducto y de las propiedades del fluido.
- **Capacitancia o compliancia:** representa la distensibilidad del parénquima pulmonar o del compartimento alveolar, relacionada con la capacidad de almacenar volumen ante cambios de presión.
- **Inductancia o inertancia:** representa la oposición a los cambios rápidos del flujo de aire debido a la masa del gas respiratorio y, en menor medida, de los tejidos acelerados.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## Analogía entre el circuito eléctrico y el sistema fisiológico

En la topología implementada en Simulink, una fuente de voltaje controlada por $F(t)$ alimenta en serie a una resistencia $R_t$ y una inductancia $L_t$.

El nodo posterior conecta en paralelo tres ramas resistivas ($R_1$, $R_2$ y $R_3$) y un capacitor $C_s$, todos referenciados a tierra. El voltaje nodal se registra mediante un sensor de voltaje conectado a través del capacitor.

La analogía permite representar las propiedades principales del sistema respiratorio mediante componentes eléctricos.

### Correspondencia entre los elementos

| Componente eléctrico | Función dentro del circuito | Propiedad o proceso fisiológico asociado |
|---|---|---|
| Fuente controlada $F(t)$ | Impone una diferencia de potencial dependiente del tiempo respecto a tierra. | Gradiente de presión impulsor asociado con el esfuerzo ventilatorio. |
| $R_t$ | Limita la corriente en serie inmediatamente después de la fuente. | Resistencia de vías aéreas proximales o resistencia de interfaz. |
| $L_t$ | Se opone a cambios rápidos de corriente. | Inertancia del gas en las vías aéreas conductoras. |
| $R_1$, $R_2$, $R_3$ | Ramas resistivas en paralelo entre el nodo de salida y tierra. | Vías aéreas paralelas o conductancias de ramificaciones y regiones pulmonares. |
| $C_s$ | Almacena carga eléctrica proporcional al voltaje nodal. | Compliancia pulmonar o distensibilidad del compartimento distal. |
| Sensor $V$ | Mide el voltaje a través de $C_s$ respecto a tierra. | Presión manométrica o grado de distensión del compartimento modelado. |

### Justificación de la analogía

La fuente controlada representa el gradiente de presión que impulsa el flujo respiratorio. La resistencia en serie representa la oposición al flujo en las vías aéreas proximales, mientras que la inductancia representa la inertancia del gas respiratorio.

Las tres resistencias conectadas en paralelo permiten representar de forma simplificada diferentes regiones o ramificaciones de las vías aéreas. Por último, el capacitor representa la distensibilidad del compartimento pulmonar, mientras que el sensor de voltaje permite observar la variable nodal del modelo.

**Alcance de la analogía:** las correspondencias anteriores constituyen una aproximación biofísica y fenomenológica con fines académicos. Los valores eléctricos utilizados no representan directamente magnitudes fisiológicas medidas experimentalmente.

[Volver al contenido](#contenido)

---

<a id="diagrama"></a>
## Diagrama del sistema respiratorio

El circuito eléctrico equivalente se construye a partir de la representación simplificada de la mecánica ventilatoria.

La topología contiene una fuente de voltaje controlada, seguida de una resistencia y una inductancia conectadas en serie. Después de estos componentes se encuentra un nodo donde se conectan las tres ramas resistivas y el capacitor en paralelo hacia tierra.

El diagrama debe permitir identificar:

1. Fuente de entrada $F(t)$.
2. Resistencia en serie $R_t$.
3. Inductancia en serie $L_t$.
4. Resistencias paralelas $R_1$, $R_2$ y $R_3$.
5. Capacitancia $C_s$.
6. Nodo de salida.
7. Sensor de voltaje $V$.
8. Referencia eléctrica o tierra.

Se consideran dos configuraciones del circuito: una correspondiente a la condición de control y otra correspondiente al caso de bronquitis.

![Diagrama del sistema respiratorio](Imagenes/Sistema%20respiratorio.png)

[Volver al contenido](#contenido)

---

<a id="parametros"></a>
## Parámetros del control y del caso

Para analizar las diferencias entre una condición de referencia y una condición alterada, se establecen dos conjuntos de parámetros para el circuito eléctrico equivalente.

### Valores de los componentes

| Componente | Control | Caso |
|---|---:|---:|
| $R_t$ | $1\,k\Omega$ | $1\,k\Omega$ |
| $L_t$ | $100\,mH$ | $100\,mH$ |
| $C_s$ | $1\,\mu F$ | $1\,\mu F$ |
| $R_1$ | $2.2\,k\Omega$ | $10\,k\Omega$ |
| $R_2$ | $2.2\,k\Omega$ | $10\,k\Omega$ |
| $R_3$ | $2.2\,k\Omega$ | $10\,k\Omega$ |

### Parámetros invariantes

Los siguientes componentes mantienen el mismo valor en ambas condiciones:

- Resistencia en serie: $R_t=1\,k\Omega$.
- Inductancia: $L_t=100\,mH$.
- Capacitancia: $C_s=1\,\mu F$.

### Parámetros modificados

Las tres ramas resistivas presentan un incremento de $2.2\,k\Omega$ en la condición de control a $10\,k\Omega$ en la condición de caso.

Este cambio permite estudiar cómo una modificación de la resistencia equivalente afecta la corriente que circula por las ramas y el voltaje medido en el nodo de salida.

### Resistencia equivalente

Debido a que las tres resistencias se encuentran conectadas en paralelo, su resistencia equivalente se calcula mediante:

$$
R_{eq}=
\left(
\frac{1}{R_1}+
\frac{1}{R_2}+
\frac{1}{R_3}
\right)^{-1}
$$

**Condición de control:**

$$
R_{eq,control}=
\left(
\frac{1}{2200}+
\frac{1}{2200}+
\frac{1}{2200}
\right)^{-1}
$$

$$
\boxed{R_{eq,control}\approx733.33\,\Omega}
$$

**Condición de caso:**

$$
R_{eq,caso}=
\left(
\frac{1}{10000}+
\frac{1}{10000}+
\frac{1}{10000}
\right)^{-1}
$$

$$
\boxed{R_{eq,caso}\approx3333.33\,\Omega}
$$

### Efecto eléctrico y relación fisiológica

El incremento de las resistencias paralelas eleva la resistencia equivalente del circuito. Desde el punto de vista fisiológico, un aumento de la resistencia de las vías aéreas es cualitativamente razonable en la bronquitis debido al estrechamiento de la luz bronquial ocasionado por el edema, las secreciones mucosas y la broncoconstricción.

Sin embargo, es importante considerar que la ubicación de las resistencias en paralelo con el capacitor modifica la interpretación del resultado: al incrementar estas resistencias se reduce la corriente que puede derivarse a tierra y tiende a aumentar el voltaje en el capacitor.

Por ello, el cambio de parámetros representa una comparación eléctrica cualitativa y no una reproducción directa de todos los efectos fisiológicos de la bronquitis.

[Volver al contenido](#contenido)

---

<a id="modelo"></a>
## Formulación matemática del circuito

### 1. Resistencia equivalente

Las tres ramas resistivas se encuentran conectadas en paralelo, por lo que su resistencia equivalente se expresa como:

$$
R_{eq}=
\left(
\frac{1}{R_1}+
\frac{1}{R_2}+
\frac{1}{R_3}
\right)^{-1}
$$

Esta resistencia permite simplificar el análisis del circuito, sustituyendo las tres ramas por una sola resistencia equivalente conectada entre el nodo de salida y tierra.

### 2. Impedancia equivalente del capacitor y las resistencias

La impedancia del capacitor es:

$$
Z_C=\frac{1}{sC_s}
$$

La combinación en paralelo entre el capacitor y la resistencia equivalente se expresa como:

$$
Z_p=
\frac{R_{eq}Z_C}{R_{eq}+Z_C}
$$

Sustituyendo la impedancia capacitiva:

$$
Z_p=
\frac{R_{eq}}{1+sR_{eq}C_s}
$$

### 3. Función de transferencia

Considerando que la fuente controlada representa una entrada de voltaje, la resistencia $R_t$ y la inductancia $L_t$ se encuentran en serie con la impedancia equivalente $Z_p$.

Por medio del divisor de tensión:

$$
G(s)=\frac{V_s(s)}{F(s)}
= \frac{Z_p}{R_t+sL_t+Z_p}
$$

Sustituyendo la expresión de $Z_p$:

$$
G(s)=
\frac{R_{eq}}
{(R_t+sL_t)(1+sR_{eq}C_s)+R_{eq}}
$$

Desarrollando el denominador:

$$
G(s)=
\frac{R_{eq}}
{L_tR_{eq}C_s s^2+
(R_tR_{eq}C_s+L_t)s+
(R_t+R_{eq})}
$$

Por lo tanto, la función de transferencia del circuito simplificado es:

$$
\boxed{
G(s)=
\frac{R_{eq}}
{L_tR_{eq}C_s s^2+
(R_tR_{eq}C_s+L_t)s+
(R_t+R_{eq})}
}
$$

### 3.1. Función de transferencia para la condición de control

Para la condición de control se utilizan los siguientes parámetros:

```math
R_t=1000\ \Omega
```

```math
L_t=0.1\ H
```

```math
C_s=1\times10^{-6}\ F
```

```math
R_{eq}=733.33\ \Omega
```

Sustituyendo estos valores en la función de transferencia general:

```math
G_{control}(s)=
\frac{733.33}
{(0.1)(733.33)(10^{-6})s^2+
[(1000)(733.33)(10^{-6})+0.1]s+
(1000+733.33)}
```

Dividiendo el numerador y el denominador entre la resistencia equivalente:

```math
\boxed{
G_{control}(s)=
\frac{1}
{10^{-7}s^2+0.00113636s+2.363636}
}
```

### 3.2. Función de transferencia para el caso de bronquitis

Para representar la condición alterada asociada con la bronquitis, se mantienen constantes la resistencia en serie, la inductancia y la capacitancia, mientras que la resistencia equivalente de las ramas paralelas cambia a:

```math
R_{eq}=3333.33\ \Omega
```

Sustituyendo los parámetros:

```math
G_{caso}(s)=
\frac{3333.33}
{(0.1)(3333.33)(10^{-6})s^2+
[(1000)(3333.33)(10^{-6})+0.1]s+
(1000+3333.33)}
```

Dividiendo el numerador y el denominador entre la resistencia equivalente:

```math
\boxed{
G_{caso}(s)=
\frac{1}
{10^{-7}s^2+0.00103s+1.3}
}
```

### 3.3. Comparación de las funciones de transferencia

Las funciones obtenidas para ambas condiciones se presentan a continuación:

**Control:**

```math
G_{control}(s)=
\frac{1}
{10^{-7}s^2+0.00113636s+2.363636}
```

**Caso de bronquitis:**

```math
G_{caso}(s)=
\frac{1}
{10^{-7}s^2+0.00103s+1.3}
```

Se observa que el cambio en la resistencia equivalente modifica los coeficientes del denominador de las funciones de transferencia, mientras que el coeficiente asociado al término de segundo orden permanece constante debido a que la inductancia y la capacitancia no cambian.

Estas funciones permiten analizar y comparar matemáticamente el comportamiento dinámico del circuito en las condiciones de control y caso, y constituyen la representación que puede utilizarse posteriormente para realizar las simulaciones en MATLAB y Simulink.

### 4. Orden del sistema

La función de transferencia presenta un polinomio de segundo grado en el denominador, debido a la presencia de dos elementos independientes de almacenamiento de energía: la inductancia $L_t$ y la capacitancia $C_s$.

Por lo tanto, el modelo corresponde a un sistema de segundo orden.

[Volver al contenido](#contenido)

---

<a id="senales"></a>
## Selección y justificación de la señal de entrada

Para analizar el comportamiento dinámico del circuito se consideran diferentes señales de entrada, cada una con características que permiten estudiar distintos aspectos de la respuesta del sistema.

| Señal de entrada | Ventajas principales | Limitaciones |
|---|---|---|
| Escalón | Permite observar la respuesta transitoria, el tiempo de establecimiento y la ganancia en estado estacionario. | Representa un cambio instantáneo y mantiene el estímulo indefinidamente. |
| Pulso rectangular | Permite observar la fase de excitación y la recuperación posterior al estímulo. | Presenta flancos discontinuos ideales y requiere seleccionar una duración adecuada. |
| Sinusoidal | Reproduce el carácter cíclico de la respiración y facilita analizar amplitud y desfase. | Una sola frecuencia no permite estudiar todo el comportamiento frecuencial. |
| Rampa | Representa un incremento progresivo del esfuerzo respiratorio. | No permite evaluar ciclos repetidos ni una recuperación posterior a un estímulo limitado. |
| Pseudoaleatoria | Permite excitar múltiples frecuencias y estudiar el comportamiento del sistema. | No presenta una interpretación directa como patrón respiratorio estándar. |

### Señal seleccionada: pulso rectangular de duración finita

Se selecciona un **pulso rectangular de duración finita**, debido a que permite observar en una sola simulación el comportamiento transitorio durante la activación, la respuesta durante el estímulo y la recuperación posterior al finalizar la entrada.

La señal se representa mediante:

$$
u(t)=A\left[
\theta(t-t_0)-
\theta(t-t_0-T_p)
\right]
$$

Donde:

- $A$ representa la amplitud del pulso.
- $t_0$ representa el tiempo de inicio.
- $T_p$ representa la duración del pulso.
- $\theta(\cdot)$ representa la función escalón unitario.

### Parámetros temporales

| Parámetro | Valor |
|---|---:|
| Amplitud | $1\ V$ |
| Tiempo de inicio | $0.2\ s$ |
| Duración | $1.0\ s$ |
| Tiempo final de simulación | $3.0\ s$ |

La amplitud de $1\,V$ corresponde a un valor normalizado con fines académicos, debido a que el circuito no está calibrado en unidades físicas de presión como $\text{cmH}_2\text{O}$ o $\text{Pa}$.

De igual manera, la escala temporal utilizada representa las condiciones establecidas para la simulación y no magnitudes fisiológicas medidas experimentalmente.

[Volver al contenido](#contenido)

---

<a id="interpretacion"></a>
## Interpretación del comportamiento esperado

Considerando el voltaje nodal medido por el sensor $V$ como una variable análoga a la presión o distensión del compartimento representado, el incremento de las resistencias paralelas modifica el comportamiento eléctrico del sistema.

### 1. Amplitud y atenuación

En estado estacionario, el divisor de tensión formado por $R_t$ y $R_{eq}$ determina la proporción de la señal de entrada que aparece en el nodo de salida.

La relación de voltaje en estado estacionario se expresa como:

$$
V_{s,ss}=
V_e\left(
\frac{R_{eq}}{R_t+R_{eq}}
\right)
$$

Para el control:

$$
\frac{R_{eq}}{R_t+R_{eq}}
= \frac{733.33}{1000+733.33}
\approx0.423
$$

Para el caso:

$$
\frac{R_{eq}}{R_t+R_{eq}}
= \frac{3333.33}{1000+3333.33}
\approx0.769
$$

Por lo tanto, el caso presenta una mayor proporción de voltaje en el nodo de salida respecto al control.

### 2. Tiempo de respuesta

El incremento de la resistencia equivalente modifica la dinámica de carga y descarga del capacitor.

La constante de tiempo asociada al nodo capacitivo se aproxima mediante:

$$
\tau=R_{eq}C_s
$$

Para el control:

$$
\tau_{control}=
733.33(1\times10^{-6})
$$

$$
\boxed{\tau_{control}\approx0.733\,ms}
$$

Para el caso:

$$
\tau_{caso}=
3333.33(1\times10^{-6})
$$

$$
\boxed{\tau_{caso}\approx3.333\,ms}
$$

La constante de tiempo aproximada del caso es mayor que la del control, lo que modifica la velocidad de carga y descarga del capacitor.

### 3. Comportamiento transitorio

En el circuito RLC serie-paralelo, la relación entre $L_t$, $C_s$, $R_t$ y $R_{eq}$ determina el amortiguamiento del sistema.

La modificación de la resistencia equivalente altera el comportamiento transitorio y puede modificar la forma de la respuesta durante la activación y recuperación del circuito.

### 4. Desfase

Ante componentes frecuenciales o excitaciones periódicas, el cambio en la impedancia equivalente modifica el ángulo de fase entre la entrada $F(t)$ y la salida nodal.

### 5. Recuperación después del estímulo

Al finalizar el pulso, el capacitor comienza a descargarse a través de las ramas resistivas conectadas en paralelo.

Debido al incremento de $R_{eq}$ en el caso, la descarga capacitiva presenta una constante de tiempo aproximada mayor que la condición de control.

Estas diferencias permiten comparar cualitativamente la respuesta de ambas condiciones sin asumir que el circuito reproduce directamente el comportamiento clínico de la bronquitis.

[Volver al contenido](#contenido)

---

<a id="limitaciones"></a>
## Limitaciones del modelo

El circuito propuesto permite estudiar el efecto de las variaciones paramétricas sobre un sistema eléctrico de segundo orden. Sin embargo, es importante considerar las limitaciones de la analogía utilizada.

### 1. Simplificación estructural

Un circuito lineal de parámetros concentrados con tres resistencias paralelas no reproduce la arquitectura dicotómica de las 23 generaciones bronquiales, la mecánica no lineal de la caja torácica ni la dependencia entre volumen y flujo de las vías aéreas.

### 2. Procesos fisiológicos ausentes

El modelo no contempla directamente:

- El intercambio gaseoso alveolar de oxígeno ($O_2$) y dióxido de carbono ($CO_2$).
- La perfusión capilar pulmonar.
- El control neural y quimiorreceptor de la ventilación.
- Las propiedades reológicas no newtonianas del moco.
- El colapso dinámico de las vías aéreas pequeñas durante la espiración.

### 3. Interpretación de los parámetros

Los parámetros eléctricos fueron seleccionados con fines académicos y no corresponden a mediciones clínicas directas.

Por lo tanto, las diferencias entre las respuestas de control y caso no demuestran que el circuito reproduzca fielmente la fisiopatología de la bronquitis ni constituyen una validación experimental o clínica.

### 4. Homogeneidad del modelo

La bronquitis puede afectar de manera heterogénea distintas regiones bronquiales. Sin embargo, el circuito utiliza una representación simplificada mediante tres resistencias paralelas.

Una alternativa para ampliar el modelo sería asignar valores diferentes a $R_1$, $R_2$ y $R_3$ para representar variaciones regionales, así como estudiar cambios moderados en $C_s$.

[Volver al contenido](#contenido)

---

<a id="matlab"></a>
## Implementación en MATLAB y Simulink

La implementación computacional permite representar el circuito eléctrico equivalente y analizar el comportamiento de las condiciones de control y caso.

### 1. Construcción del circuito

Se debe construir el circuito considerando la siguiente configuración:

- Fuente de voltaje controlada.
- Resistencia $R_t$ conectada en serie.
- Inductancia $L_t$ conectada en serie.
- Tres resistencias $R_1$, $R_2$ y $R_3$ conectadas en paralelo.
- Capacitor $C_s$ conectado en paralelo con las resistencias.
- Sensor de voltaje para medir la respuesta del nodo de salida.
- Referencia eléctrica o tierra.

### 2. Configuración de las condiciones

Se construyen dos modelos con la misma topología, pero con diferentes valores en las ramas resistivas.

**Control:**

- $R_t=1\,k\Omega$
- $L_t=100\,mH$
- $C_s=1\,\mu F$
- $R_1=R_2=R_3=2.2\,k\Omega$

**Caso:**

- $R_t=1\,k\Omega$
- $L_t=100\,mH$
- $C_s=1\,\mu F$
- $R_1=R_2=R_3=10\,k\Omega$

### 3. Señal de entrada

Se utiliza un pulso rectangular con amplitud de $1\,V$, tiempo de inicio de $0.2\ s$ y duración de $1\s$.

El intervalo total de simulación corresponde a $0$ a $3\s$.

### 4. Comparación de las respuestas

Se comparan las respuestas obtenidas para las condiciones de control y caso, considerando:

- Amplitud de la salida.
- Respuesta transitoria.
- Tiempo de establecimiento.
- Comportamiento de carga y descarga del capacitor.
- Diferencias entre las constantes de tiempo aproximadas.

La comparación debe realizarse utilizando la misma señal de entrada y el mismo intervalo de simulación para ambas condiciones.

[Volver al contenido](#contenido)

---

<a id="flujo"></a>
## Flujo de trabajo

```mermaid
flowchart TD
    A[Descripción del sistema respiratorio] --> B[Identificación de la bronquitis]
    B --> C[Identificación de las propiedades fisiológicas]
    C --> D[Propuesta de la analogía eléctrica]
    D --> E[Identificación de los componentes]
    E --> F[Definición de parámetros de control y caso]
    F --> G[Cálculo de la resistencia equivalente]
    G --> H[Formulación matemática]
    H --> I[Selección de la señal de entrada]
    I --> J[Implementación en MATLAB y Simulink]
    J --> K[Simulación de control y caso]
    K --> L[Comparación de respuestas]
    L --> M[Interpretación de resultados]
    M --> N[Documentación del proyecto]
```

El procedimiento integra la descripción fisiológica, el desarrollo de la analogía eléctrica, la definición de parámetros, la formulación matemática, la simulación computacional y la interpretación de las diferencias entre ambas condiciones.

[Volver al contenido](#contenido)

---

<a id="actividades"></a>
## Actividades del proyecto

El desarrollo del proyecto sigue una secuencia de **descripción fisiológica, modelado, análisis, simulación e interpretación**.

### Etapa 1. Descripción fisiológica

- [ ] Describir el funcionamiento normal del sistema respiratorio.
- [ ] Identificar los procesos de ventilación, difusión y perfusión.
- [ ] Investigar las alteraciones funcionales asociadas con la bronquitis.
- [ ] Identificar las propiedades fisiológicas que se representarán mediante componentes eléctricos.

### Etapa 2. Construcción de la analogía eléctrica

- [ ] Identificar la función de la fuente controlada.
- [ ] Relacionar la resistencia con la oposición al flujo aéreo.
- [ ] Relacionar la inductancia con la inertancia del gas.
- [ ] Relacionar la capacitancia con la distensibilidad pulmonar.
- [ ] Establecer la configuración de las tres ramas resistivas.
- [ ] Identificar el nodo de salida y el sensor de voltaje.

### Etapa 3. Definición de parámetros y formulación matemática

- [ ] Establecer los valores de los componentes para el control.
- [ ] Establecer los valores de los componentes para el caso.
- [ ] Calcular la resistencia equivalente de las ramas paralelas.
- [ ] Comparar los valores de resistencia equivalente.
- [ ] Formular la relación de impedancias del circuito.
- [ ] Obtener la función de transferencia del sistema.
- [ ] Identificar el orden del modelo.

### Etapa 4. Selección de la señal de entrada

- [ ] Analizar las características de las señales de entrada posibles.
- [ ] Seleccionar un pulso rectangular de duración finita.
- [ ] Establecer la amplitud de la señal.
- [ ] Establecer el tiempo de inicio y duración del pulso.
- [ ] Definir el intervalo total de simulación.

### Etapa 5. Implementación y simulación

- [ ] Construir el circuito equivalente en Simulink.
- [ ] Configurar los componentes de la condición de control.
- [ ] Configurar los componentes de la condición de caso.
- [ ] Incorporar la señal de entrada.
- [ ] Ejecutar las simulaciones.
- [ ] Registrar las respuestas de ambas condiciones.
- [ ] Comparar las gráficas obtenidas.

### Etapa 6. Interpretación y documentación

- [ ] Analizar las diferencias de amplitud.
- [ ] Comparar las constantes de tiempo aproximadas.
- [ ] Interpretar el comportamiento transitorio.
- [ ] Identificar las limitaciones de la analogía.
- [ ] Organizar las imágenes y evidencias del proyecto.
- [ ] Documentar el procedimiento y las conclusiones.

[Volver al contenido](#contenido)

---

<a id="estructura"></a>
## Estructura del repositorio

La organización de los archivos correspondientes al proyecto se presenta de la siguiente manera:

```text
.
├── README.md
├── Imagenes/
│   └── Sistema respiratorio.png
├── Analisis_Matematico/
│   └── Formulacion_del_modelo.pdf
├── MATLAB/
│   └── Codigo_Practica.m
├── Simulink/
│   ├── Modelo_Control.slx
│   └── Modelo_Caso.slx
├── Resultados/
│   ├── Respuesta_Control.png
│   ├── Respuesta_Caso.png
│   └── Comparacion_Control_Caso.png
├── Documentacion/
│   └── Reporte_del_proyecto.pdf
├── CITATION.cff
└── LICENSE
```

**Criterio de nombres:** la estructura anterior es una propuesta de organización. Los nombres de los archivos y las carpetas deben ajustarse a los modelos, programas y evidencias que se incorporen realmente al repositorio. Las imágenes y resultados deben agregarse conforme se obtengan durante el desarrollo del proyecto.

[Volver al contenido](#contenido)

---

<a id="requisitos"></a>
## Requisitos

### Software

- **MATLAB:** para el desarrollo del análisis matemático y la representación de las respuestas.
- **Simulink:** para la construcción y simulación del circuito equivalente.
- **Simscape Electrical:** en caso de utilizar componentes eléctricos físicos dentro del entorno de simulación.
- **Git y GitHub:** para organizar y presentar los archivos del proyecto.

### Componentes del modelo

- Fuente de voltaje controlada.
- Resistencias eléctricas.
- Inductancia.
- Capacitor.
- Sensor de voltaje.
- Referencia eléctrica o tierra.

### Parámetros utilizados

| Componente | Valor de control | Valor de caso |
|---|---:|---:|
| $R_t$ | $1\,k\Omega$ | $1\,k\Omega$ |
| $L_t$ | $100\,mH$ | $100\,mH$ |
| $C_s$ | $1\,\mu F$ | $1\,\mu F$ |
| $R_1$, $R_2$, $R_3$ | $2.2\,k\Omega$ | $10\,k\Omega$ |

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## Reproducibilidad y entregables

### Secuencia de reproducción

1. Consultar la descripción fisiológica del sistema respiratorio y las alteraciones relacionadas con la bronquitis.
2. Identificar las propiedades fisiológicas que se representarán mediante la analogía eléctrica.
3. Construir el circuito equivalente de acuerdo con la topología establecida.
4. Definir los valores de los componentes para las condiciones de control y caso.
5. Calcular la resistencia equivalente de las tres ramas resistivas.
6. Obtener la representación matemática del circuito.
7. Configurar la señal de entrada.
8. Implementar el circuito en MATLAB y Simulink.
9. Ejecutar las simulaciones de ambas condiciones.
10. Comparar las respuestas obtenidas.
11. Interpretar las diferencias observadas.
12. Documentar los resultados y las limitaciones del modelo.

### Entregables

| Entregable | Descripción |
|---|---|
| Análisis fisiológico | Descripción del sistema respiratorio y de la bronquitis |
| Analogía eléctrica | Correspondencia entre los componentes y las propiedades fisiológicas |
| Diagrama del circuito | Representación de la topología eléctrica |
| Análisis matemático | Desarrollo de las relaciones y ecuaciones del circuito |
| Parámetros | Valores utilizados para las condiciones de control y caso |
| Modelo de Simulink | Implementación del circuito equivalente |
| Gráficas | Respuestas obtenidas durante las simulaciones |
| README | Documentación del procedimiento y del modelo |

[Volver al contenido](#contenido)

---

<a id="conclusiones"></a>
## Conclusiones

El modelo eléctrico propuesto permite estudiar de manera cualitativa cómo las variaciones de los parámetros de un circuito modifican la respuesta dinámica de un sistema. En el contexto del sistema respiratorio, el incremento de las resistencias paralelas representa conceptualmente un aumento de la oposición al flujo, relacionado con las alteraciones que se presentan durante la bronquitis.

La comparación entre las condiciones de control y caso permite observar que el aumento de la resistencia equivalente modifica la proporción de voltaje presente en el nodo de salida y la constante de tiempo aproximada asociada con el capacitor.

Sin embargo, la interpretación de estos resultados requiere considerar la topología del circuito, debido a que las resistencias se encuentran conectadas en paralelo con el capacitor y no representan directamente una obstrucción bronquial en serie con el compartimento alveolar.

Por lo tanto, el circuito constituye una aproximación didáctica para analizar las relaciones entre resistencia, capacitancia, inductancia y respuesta temporal. En Ingeniería Biomédica, este tipo de analogías resulta útil para comprender el comportamiento de sistemas fisiológicos mediante herramientas de modelado, siempre que se reconozcan sus alcances y limitaciones y no se interpreten como modelos clínicos validados.

[Volver al contenido](#contenido)

---

<a id="referencias"></a>
## Referencias bibliográficas

- Bates, J. H. T. (2009). *Lung Mechanics: An Inverse Modeling Approach*. Cambridge University Press. https://doi.org/10.1017/CBO9780511627156
- Hall, J. E., & Hall, M. E. (2020). *Guyton and Hall Textbook of Medical Physiology* (14th ed.). Elsevier.
- Lutchen, K. R., & Gillis, H. (1997). Relationship between heterogeneous changes in airway morphometry and lung resistance and elastance. *Journal of Applied Physiology, 83*(4), 1196–1208. https://doi.org/10.1152/jappl.1997.83.4.1196
- West, J. B., & Luks, A. M. (2021). *West's Respiratory Physiology: The Essentials* (11th ed.). Wolters Kluwer.

---

**Proyecto académico — Ingeniería Biomédica**  
**Tecnológico Nacional de México / Instituto Tecnológico de Tijuana**  
**Modelado de Sistemas Fisiológicos**
