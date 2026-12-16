---
layout: rack
title: "Rack cap01 - Sala de comunicaciones"
ubicacion: "Despatx"
actualizado: "2026-12-10"
---

## Resumen

| Dato | Valor |
|---|---|
| Racks | 1 x 27U |
| Alimentacion | 1 x PDU 16A (SAI) |
| Uplink | Router Movistar en el **puerto 24 del switch** (fibra/ONT) |
| Gestion | **sin gestion**: switch no administrable (no hay VLAN ni IP de switch) |
| Numeracion | **patch panel = switch**: el puerto N del panel va al puerto N del switch (salvo el 24) |
| Verificado | foto del rack, 10-12-2026 |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| 27 | Ventiladores | termostato | - | dispara a +27 ºC |
| 25 | SAI | Phasak 1 kVA | - | alimenta la PDU · display LCD en el frontal |
| 24 | PDU | 8 enchufes | - | enchufe 1: switch 24P · enchufe 8: ventiladores |
| 23 | Switch 24P | **Ruijie Reyee RG-ES124G-L** | - | 24 x GE, **no gestionable**, **sin PoE**, sin ventilador |

## Puertos - patch panel y switch (numeracion 1:1)

Misma numeracion en los dos extremos: el puerto **N** del patch panel es el puerto **N**
del switch (1-24). La etiqueta del latiguillo lleva el mismo numero arriba y abajo.

**Excepcion: el puerto 24.** En el switch es el **uplink al router Movistar**; en el patch
panel queda **libre y anulado** (no se parchea).

| Puerto    | Etiqueta          | Estado  | Uso                              |
| --------- | ----------------- | ------- | -------------------------------- |
| 1         | SALA-COMITE       | parcheado | datos sala comite              |
| 2         | OFICINA-1         | parcheado | datos oficina 1                |
| 3         | OFICINA-1.2       | parcheado | datos oficina 1.2              |
| 4         | DESPATX-2.1       | parcheado | datos despacho 2.1             |
| 5         | DESPATX-2.2       | parcheado | datos despacho 2.2             |
| 6         | DESPATX-1         | parcheado | datos despacho 1               |
| 7         | LOCAL-MULTIUS     | parcheado | datos local multiusos          |
| 8         | AP-WIFI-1         | parcheado | AP Wi-Fi 7 **Reyee RG-RAP72** **instalado** · final de la nave · **inyector PoE+ 30 W intercalado** (15-12-2026) |
| 9         | AP-WIFI-2         | vacio   | AP previsto, **no instalado** · cable a **mitad de la nave** |
| 10        | FICHAR            | parcheado | maquina de fichar              |
| 11        | 2N-ACCESO         | parcheado | control de accesos 2N          |
| 12        | LIBRE             | vacio   | reserva                          |
| 13        | TEL-SALA-COMITE   | parcheado | telefono IP sala comite        |
| 14        | TEL-OFICINA-1     | parcheado | telefono IP oficina 1          |
| 15        | TEL-OFICINA-1.2   | parcheado | telefono IP oficina 1.2        |
| 16        | TEL-DESPATX-2.1   | parcheado | telefono IP despacho 2.1       |
| 17        | TEL-DESPATX-2.2   | parcheado | telefono IP despacho 2.2       |
| 18        | TEL-DESPATX-1     | parcheado | telefono IP despacho 1         |
| 19        | TEL-LOCAL-MULTIUS | parcheado | telefono IP local multiusos    |
| 20-23     | LIBRE             | vacio   | reserva                          |
| 24 switch | UPLINK-MOVISTAR   | parcheado | router Movistar (no va al patch) |
| 24 patch  | ANULADO           | vacio   | libre, no se usa                 |

## Notas de mantenimiento

- Regla de numeracion: **patch panel N = switch N** (puertos 1-24 del switch).
- **Switch no gestionable** (RG-ES124G-L): no admite VLAN, ni IP de gestion, ni trunk. Todo el
  rack es una sola red plana; si mas adelante se necesita segmentar, hay que cambiar el switch.
- El RG-ES124G-L lleva un **conmutador DIP** con 3 modos: por defecto (todos los puertos se
  comunican), control de flujo desactivado y **modo aislamiento** (1-22 aislados entre si, pero
  todos pueden hablar con 23 y 24). El uplink en 23/24 es obligatorio en modo aislamiento.
- **Sin PoE**: los puertos 8-9 (AP) y los telefonos IP necesitan alimentacion propia
  (inyector PoE o fuente). Verificar si los telefonos llevan adaptador.
- AP WiFi: los cables **ya estan tirados**. Puerto 8 -> final de la nave, **AP instalado
  15-12-2026** con inyector PoE+ 30 W. Puerto 9 -> mitad de la nave, **AP pendiente**. El
  RG-ES124G-L no alimenta: hace falta inyector PoE tambien para el 9.
- **AP del final de la nave (instalado 15-12-2026)**: Reyee **RG-RAP72** (Wi-Fi 7 BE3600, techo,
  puerto 2.5G, IP41). Consumo <=14 W -> **inyector PoE+ 30 W (802.3at) intercalado** entre switch y patch:
  switch 8 -> inyector -> patch 8 -> cable al final de la nave.
  El AP tiene puerto 2.5G pero el switch es 1G: el enlace negociara a 1G.
  SSID y clave **no se publican** en esta ficha (anotados en el indice interno).
- **Puerto 24**: el switch lleva el uplink al router Movistar; el 24 del patch panel queda
  libre y **anulado**. No parchear el 24 del panel contra el 24 del switch: se cuelga el uplink.
- Fisicamente, de arriba abajo: SAI Phasak -> switch RG-ES124G-L -> patch panel de 24.
- Los ventiladores van al enchufe 8 de la PDU y disparan por termostato a +27 ºC.
- No anotar contrasenas ni claves de acceso en esta ficha.