---
layout: rack
title: "Rack cap01 - Sala de comunicaciones"
ubicacion: "Despatx"
actualizado: "2026-12-09"
---

## Resumen

| Dato | Valor |
|---|---|
| Racks | 1 x 27U |
| Alimentacion | 1 x PDU 16A (SAI) |
| Uplink | Router Movistar |
| Gestion | pendiente de anotar |
| Numeracion | **patch panel = switch**: el puerto N del panel va al puerto N del switch |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| 27 | Ventiladores | termostato | - | dispara a +27 ºC |
| 25 | SAI | Phask 1 kVA | - | alimenta la PDU |
| 24 | PDU | 8 enchufes | - | enchufe 1: switch 24P · enchufe 8: ventiladores |

## Puertos - patch panel y switch (numeracion 1:1)

Misma numeracion en los dos extremos: el puerto **N** del patch panel es el puerto **N**
del switch 24P (`Gi1/0/N`). La etiqueta del latiguillo lleva el mismo numero arriba y abajo.

| Puerto | Etiqueta | VLAN | Uso |
|---|---|---|---|
| 1 | OFICINA-1 | - | datos oficina 1 |
| 2 | OFICINA-2 | - | datos oficina 2 |
| 3 | OFICINA-3 | - | datos oficina 3 — **ver aviso NVR** |
| 4 | OFICINA-4 | - | datos oficina 4 |
| 5 | OFICINA-5 | - | datos oficina 5 |
| 6 | OFICINA-6 | - | datos oficina 6 |
| 7 | SALA-P1 | - | datos sala P1 |
| 8 | AP-WIFI-1 | - | AP previsto, **no instalado** |
| 9 | AP-WIFI-2 | - | AP previsto, **no instalado** |
| 10 | FICHAR | - | maquina de fichar |
| 11 | 2N-ACCESO | - | control de accesos 2N |
| 12 | LIBRE | - | reserva |
| 13 | TEL-OFICINA-1 | - | telefono IP oficina 1 |
| 14 | TEL-OFICINA-2 | - | telefono IP oficina 2 |
| 15 | TEL-OFICINA-3 | - | telefono IP oficina 3 |
| 16 | TEL-OFICINA-4 | - | telefono IP oficina 4 |
| 17 | TEL-OFICINA-5 | - | telefono IP oficina 5 |
| 18 | TEL-OFICINA-6 | - | telefono IP oficina 6 |
| 19 | TEL-SALA-P1 | - | telefono IP sala P1 |
| 20-24 | LIBRE | - | reserva |

## Notas de mantenimiento

- Regla de numeracion: **patch panel N = switch N** (`Gi1/0/N`); si se reparcha un puerto,
  las dos puntas del latiguillo se etiquetan con el mismo numero.
- **Aviso NVR**: en la toma de datos inicial el grabador figuraba en `Gi1/0/3` (VLAN 30) y ese
  puerto esta asignado a OFICINA-3. Confirmar en campo si el NVR se ha movido de puerto.
- Ficha **incompleta**: falta el inventario de equipos hasta U24, la IP de gestion
  (switch/SAI/NVR), la VLAN de cada puerto y la numeracion U del patch panel.
- Patch panel de 24 puertos: 1-6 datos oficinas · 7 sala P1 · 8-9 reservados a dos AP WiFi
  (sin instalar) · 10 reloj de fichar · 11 control de accesos 2N · 12 libre ·
  13-18 telefonos IP oficinas 1-6 · 19 telefono IP sala P1 · 20-24 libres.
- Los ventiladores van al enchufe 8 de la PDU y disparan por termostato a +27 ºC.
- No anotar contrasenas ni claves de acceso en esta ficha.
