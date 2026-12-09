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

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| 27 | Ventiladores | termostato | - | dispara a +27 ºC |
| 25 | SAI | Phask 1 kVA | - | alimenta la PDU |
| 24 | PDU | 8 enchufes | - | enchufe 1: switch 24P · enchufe 8: ventiladores |

## Puertos

| Puerto | Etiqueta | VLAN | Uso |
|---|---|---|---|
| 1 | DESPATX | - | puesto despacho (switch) |
| Gi1/0/3 | NVR-01 | 30 | grabador de video |
| P01 | DESP-01 | 10 | despacho (patch panel) |

## Notas de mantenimiento

- Ficha **incompleta**: falta el inventario de equipos a partir de U24, la IP de gestion
  (switch/SAI/NVR) y el resto de puertos. Se completa en la siguiente visita.
- Los ventiladores van al enchufe 8 de la PDU y disparan por termostato a +27 ºC.
- No anotar contrasenas ni claves de acceso en esta ficha.
