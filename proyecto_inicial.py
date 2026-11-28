
"""
Proyecto: Sistema Respiratorio.

Departamento de Ingeniería Eléctrica y Electrónica, Ingeniería Biomédica
Tecnológico Nacional de México [TecNM - Tijuana]
Blvd. Alberto Limón Padilla s/n, C.P. 22454, Tijuana, B.C., México

Nombre del alumno: Coria Camacho Katherine, Jáuregui Bogarin Ernesto, Pérez García Diego
Número de control: 23212189
Correo institucional: l23212189@tectijuana.edu.mx

Asignatura: Modelado de Sistemas Fisiológicos
Docente: Dr. Paul Antonio Valle Trujillo; paul.valle@tectijuana.edu.mx

"""

import numpy as np
import math as m
import control as ctrl
import matplotlib.pyplot as plt


# Datos generales de la simulación
x0, t0, tend, dt, w, h = 0, 0, 10, 1E-3, 7, 4.5

N = round(tend/dt) + 1
t = np.linspace(t0, tend, N)


# Señal de entrada: pulso de 1 a 2 segundos
u = np.zeros(N)
u[(t >= 1) & (t < 2)] = 1


# Función de transferencia de los sistemas
def sis(Rt, R1, R2, R3, Lb, Cbo, nombre):

    # Resistencias conectadas en paralelo
    Rp = 1 / (1/R1 + 1/R2 + 1/R3)

    # Función de transferencia:
    # G(s) = 1 / [LCs² + (RtC + L/Rp)s + (1 + Rt/Rp)]

    num = [1]

    den = [
        Lb*Cbo,
        Rt*Cbo + Lb/Rp,
        1 + Rt/Rp
    ]

    sys = ctrl.tf(num, den)

    print(f"Resistencia equivalente {nombre}: {Rp:.4f} Ohms")
    print(f"Función de transferencia {nombre}: {sys}\n")

    return sys


# Parámetros del sistema respiratorio

# Control
RtControl = 1E3
R1Control = 2.2E3
R2Control = 2.2E3
R3Control = 2.2E3
LbControl = 100E-3
CboControl = 1E-6

# Caso: Bronquitis
RtCaso = 1E3
R1Caso = 10E3
R2Caso = 10E3
R3Caso = 10E3
LbCaso = 100E-3
CboCaso = 1E-6


# Sistemas
sysControl = sis(
    RtControl,
    R1Control,
    R2Control,
    R3Control,
    LbControl,
    CboControl,
    "Control"
)

sysCaso = sis(
    RtCaso,
    R1Caso,
    R2Caso,
    R3Caso,
    LbCaso,
    CboCaso,
    "Bronquitis"
)


# Componentes del controlador PID
kP, kI, kD, NPID = 3.4892, 1126.051, 0.002615, 342061.651


# Función de transferencia del controlador PID
s = ctrl.tf('s')

PID = (
    kP
    + kI/s
    + kD*NPID*s/(s + NPID)
)

print(f"Función de transferencia PID: {PID}\n")


# Sistema de control en lazo cerrado
sysPID = ctrl.feedback(
    ctrl.series(PID, sysCaso),
    1,
    sign=-1
)

print(f"Función de transferencia en lazo cerrado: {sysPID}\n")


# Colores de las gráficas
clr1 = np.array([(194, 180, 234)])/255
clr2 = np.array([(249, 207, 221)])/255
clr3 = np.array([(177, 223, 243)])/255
clr4 = np.array([(180, 220, 190)])/255


# Funciones del sistema en lazo abierto y lazo cerrado
def openloop(t, sys, u):

    _, Vs = ctrl.forced_response(
        sys, t, u, x0
    )

    return Vs


def closedloop(t, sys, u):

    _, tratamientoPID = ctrl.forced_response(
        sys, t, u, x0
    )

    return tratamientoPID


# Respuestas: Simulaciones numéricas
Control = openloop(t, sysControl, u)

Caso = openloop(t, sysCaso, u)

Tratamiento = closedloop(t, sysPID, Control)


# Configuración de la figura
fg = plt.figure()
fg.set_size_inches(w, h)

plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']


# Gráficas con leyendas
plt.plot(
    t, u, '-',
    linewidth=1.5,
    color=clr1,
    label=r'$V_e(t)$'
)

plt.plot(
    t, Control, '-',
    linewidth=1.5,
    color=clr2,
    label=r'$V_{sx}(t)$'
)

plt.plot(
    t, Caso, '-',
    linewidth=1.5,
    color=clr3,
    label=r'$V_{sy}(t)$'
)

plt.plot(
    t, Tratamiento, ':',
    linewidth=2,
    color=clr4,
    label=r'$PID(t)$'
)


# Límites y divisiones de los ejes
plt.xlim(0, 10)
plt.xticks(np.arange(0, 11, 1))

plt.ylim(0, 1.1)
plt.yticks(np.arange(0, 1.1 + 0.1, 0.1))


# Etiquetas de los ejes
plt.xlabel(r'$t\ [s]$')
plt.ylabel(r'$V(t)\ [V]$')


# Título
plt.title('Control y Caso', fontweight='bold')


# Leyenda en la parte superior
plt.legend(
    loc='upper center',
    bbox_to_anchor=(0.5, 1.18),
    ncol=4,
    frameon=False
)


# Ajustes finales
plt.tight_layout()


# Guardar y mostrar gráfica
fg.savefig(
    'Control_y_Caso_Python.pdf',
    bbox_inches='tight'
)

plt.show()
