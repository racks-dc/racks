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
| Uplink | Router Movistar en el **puerto 24 del switch** (fibra/ONT) |
| Gestion | pendiente de anotar |
| Numeracion | **patch panel = switch**: el puerto N del panel va al puerto N del switch (salvo el 24) |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| 27 | Ventiladores | termostato | - | dispara a +27 ºC |
| 25 | SAI | Phask 1 kVA | - | alimenta la PDU |
| 24 | PDU | 8 enchufes | - | enchufe 1: switch 24P · enchufe 8: ventiladores |

## Puertos - patch panel y switch (numeracion 1:1)

Misma numeracion en los dos extremos: el puerto **N** del patch panel es el puerto **N**
del switch 24P (`Gi1/0/N`). La etiqueta del latiguillo lleva el mismo numero arriba y abajo.

**Excepcion: el puerto 24.** En el switch es el **uplink al router Movistar**; en el patch
panel queda **libre y anulado** (no se parchea).

| Puerto    | Etiqueta         | VLAN | Uso                              |
| --------- | ---------------- | ---- | -------------------------------- |
| 1         | SALA-COMITE      | -    | datos sala comite                |
| 2         | OFICINA-1        | -    | datos oficina 1                  |
| 3         | OFICINA-2        | -    | datos oficina 2                  |
| 4         | DESPATX-2.1      | -    | datos despacho 2.1               |
| 5         | DESPATX-2.2      | -    | datos despacho 2.2               |
| 6         | DESPATX-1        | -    | datos despacho 1                 |
| 7         | LOCAL MULTIUS    | -    | datos local multiusos            |
| 8         | AP-WIFI-1        | -    | AP previsto, **no instalado**    |
| 9         | AP-WIFI-2        | -    | AP previsto, **no instalado**    |
| 10        | FICHAR           | -    | maquina de fichar                |
| 11        | 2N-ACCESO        | -    | control de accesos 2N            |
| 12        | LIBRE            | -    | reserva                          |
| 13        | TEL-SALA-COMITE  | -    | telefono IP sala comite          |
| 14        | TEL-OFICINA-1    | -    | telefono IP oficina 1            |
| 15        | TEL-OFICINA-2    | -    | telefono IP oficina 2            |
| 16        | TEL-DESPATX-2.1  | -    | telefono IP despacho 2.1         |
| 17        | TEL-DESPATX-2.2  | -    | telefono IP despacho 2.2         |
| 18        | TEL-DESPATX-1    | -    | telefono IP despacho 1           |
| 19        | TEL-SALA MULTIUS | -    | telefono IP sala multiusos       |
| 20-23     | LIBRE            | -    | reserva                          |
| 24 switch | UPLINK-MOVISTAR  | -    | router Movistar (no va al patch) |
| 24 patch  | ANULADO          | -    | libre, no se usa                 |

## Notas de mantenimiento

- Regla de numeracion: **patch panel N = switch N** (`Gi1/0/N`);
- **Puerto 24**: el switch lleva el uplink al router Movistar; el 24 del patch panel queda
  libre y **anulado**. No parchear el 24 del panel contra el 24 del switch: se cuelga el uplink.
- Los ventiladores van al enchufe 8 de la PDU y disparan por termostato a +27 ºC.
- No anotar contrasenas ni claves de acceso en esta ficha.
