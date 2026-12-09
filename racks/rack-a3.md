---
layout: rack
title: "Rack A3 - Sala de comunicaciones"
ubicacion: "Planta 2 - sala tecnica, armario A3 (lado derecho)"
actualizado: "2026-12-08"
---

## Resumen

| Dato | Valor |
|---|---|
| Racks | 1 x 42U (600x800) |
| Alimentacion | 2 x PDU 16A (A: SAI, B: red) |
| Uplink | Fibra monomodo desde rack principal (R0) |
| Gestion | VLAN 99 - 10.20.99.0/24 |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| 42 | Switch acceso | Cisco C1000-24T | 10.20.99.11 | core del rack |
| 40 | Patch panel fibra | 12x LC duplex | - | Uplink a R0 |
| 38 | Switch PoE | C1000-24P | 10.20.99.12 | camaras + AP |
| 36 | Router/Firewall | Fortigate 60F | 10.20.99.1 | salida a internet |
| 34 | Servidor de ficheros | NAS 4 bahias | 10.20.99.40 | datos del despacho |
| 20 | Panel de parcheo | 24p Cat6 | - | ver tabla de puertos |

## Puertos - switch acceso (U42)

| Puerto | Etiqueta | VLAN | Uso |
|---|---|---|---|
| Gi1/0/1 | R0-UP | trunk | uplink al rack R0 |
| Gi1/0/2 | FW-WAN | 99 | Fortigate WAN |
| Gi1/0/3 | SRV-01 | 10 | servidor de ficheros |
| Gi1/0/4 | AP-2F-A | 20 | access point zona A |
| Gi1/0/5 | PC-ADM | 10 | puesto administracion |
| Gi1/0/6 | IMP-01 | 40 | impresora planta 2 |
| Gi1/0/22 | RACK-A3-P24 | 10 | enlace a patch panel P24 |
| Gi1/0/24 | SPARE | - | reserva |

## Puertos - patch panel (U20)

| Puerto | Etiqueta | Destino |
|---|---|---|
| P01 | DESP-01 | despacho direccion |
| P02 | DESP-02 | despacho compras |
| P03 | SALA-REU | sala de reuniones |
| P04 | RECEP | recepcion |
| P05 | ALM-01 | almacen |
| P06 | TALLER | taller |
| P07-P24 | SPARE | reserva |

## Notas de mantenimiento

- Documento generado a partir de `racks/rack-a3.md` en el repositorio.
- Cambios: editar el `.md`, hacer commit, GitHub Pages publica en ~1 min.
- No anotar contrasenas ni claves de acceso en esta ficha.