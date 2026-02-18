# -*- coding: utf-8 -*-
"""
Created on Wed Feb 18 10:01:58 2026

@author: Axel Méndez
"""
import tkinter as tk
from tkinter import ttk
import math

def calcular():
    # Entradas
    focal = float(entry_focal.get())
    ancho_img = int(entry_ancho_img.get())
    alto_img = int(entry_alto_img.get())
    ancho_sensor = float(entry_ancho_sensor.get())
    alto_sensor = float(entry_alto_sensor.get())
    altura = float(entry_altura.get())
    solape_long = float(entry_solape_long.get()) / 100
    solape_trans = float(entry_solape_trans.get()) / 100
    largo_parcela = float(entry_largo.get())
    ancho_parcela = float(entry_ancho.get())
    velocidad = float(entry_velocidad.get())

    # Tamaño de píxel en X y Y
    tam_pixel_x = ancho_sensor / ancho_img   # mm/px
    tam_pixel_y = alto_sensor / alto_img     # mm/px

    # GSD promedio (cm/pixel)
    gsd_x = (altura * tam_pixel_x) / focal * 100
    gsd_y = (altura * tam_pixel_y) / focal * 100
    gsd = (gsd_x + gsd_y) / 2

    # Escala de vuelo
    escala = (altura * 1000) / focal

    # Cobertura en terreno
    cobertura_x = (ancho_sensor * altura) / focal
    cobertura_y = (alto_sensor * altura) / focal

    # Base aérea y distancia entre pasadas
    base_aerea = cobertura_y * (1 - solape_long)
    distancia_pasadas = cobertura_x * (1 - solape_trans)

    # Número de fotos y pasadas
    fotos_por_pasada = math.ceil(largo_parcela / base_aerea)
    num_pasadas = math.ceil(ancho_parcela / distancia_pasadas)
    total_fotos = fotos_por_pasada * num_pasadas

    # Tiempo entre fotos y duración de vuelo
    tiempo_foto = base_aerea / velocidad
    distancia_total = largo_parcela * num_pasadas
    tiempo_vuelo = distancia_total / velocidad / 60  # minutos

    # Mostrar resultados
    resultado.set(
        f"GSD promedio: {gsd:.2f} cm/pixel\n"
        f"Escala de vuelo: 1:{escala:.0f}\n"
        f"Ancho imagen sobre terreno: {cobertura_x:.2f} m\n"
        f"Alto imagen sobre terreno: {cobertura_y:.2f} m\n"
        f"Base aérea: {base_aerea:.2f} m\n"
        f"Distancia entre pasadas: {distancia_pasadas:.2f} m\n"
        f"Velocidad de vuelo: {velocidad:.2f} m/s\n"
        f"Tiempo entre fotos: {tiempo_foto:.2f} s\n"
        f"Número de pasadas: {num_pasadas}\n"
        f"Número de fotos por pasada: {fotos_por_pasada}\n"
        f"Total de fotos: {total_fotos}\n"
        f"Distancia de vuelo: {distancia_total:.2f} m\n"
        f"Duración de vuelo: {tiempo_vuelo:.2f} min"
    )

root = tk.Tk()
root.title("Planificación de Vuelo Fotogramétrico")

# Campos de entrada
labels = [
    "Focal (mm)", "Ancho imagen (px)", "Alto imagen (px)",
    "Ancho sensor (mm)", "Alto sensor (mm)", "Altura vuelo (m)",
    "Solape longitudinal (%)", "Solape transversal (%)",
    "Largo parcela (m)", "Ancho parcela (m)", "Velocidad (m/s)"
]

entries = []
for i, label in enumerate(labels):
    ttk.Label(root, text=label).grid(row=i, column=0, sticky="w")
    e = ttk.Entry(root)
    e.grid(row=i, column=1)
    entries.append(e)

(entry_focal, entry_ancho_img, entry_alto_img,
 entry_ancho_sensor, entry_alto_sensor, entry_altura,
 entry_solape_long, entry_solape_trans,
 entry_largo, entry_ancho, entry_velocidad) = entries

ttk.Button(root, text="Calcular", command=calcular).grid(row=len(labels), column=0, columnspan=2, pady=10)

resultado = tk.StringVar()
ttk.Label(root, textvariable=resultado, justify="left").grid(row=len(labels)+1, column=0, columnspan=2)

root.mainloop()