---
layout: rack
title: "Rack desp01 - Armari de telecomunicacions"
ubicacion: "Despatx - armari de comunicacions"
actualizado: "2026-12-10"
---

## Resumen

| Dato | Valor |
|---|---|
| Racks | 1 x 6U |
| Alimentacion | no registrada (pendiente de anotar PDU / SAI) |
| Uplink | no registrado |
| Gestion | sin datos: modelo de switch por identificar (sin VLAN ni IP anotadas) |
| Patch panels | 2 x 24 puertos: **1 = xarxa (datos)**, **2 = telefonia** |
| Verificado | toma de datos del tecnico, 10-12-2026 |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| - | Patch panel 1 | 24 puertos | - | xarxa / datos |
| - | Patch panel 2 | 24 puertos | - | telefonia |
| - | Switch | 24 puertos (modelo sin registrar) | - | **el puerto 2 no funciona** |
| - | Switch 16P | 16 puertos (en armari) | - | **armari**: recibe el fil nou del puerto 2 del patch panel 1 |

## Patch panel 1 — xarxa (datos)

| Puerto | Nº fil | Etiqueta | Uso |
|---|---|---|---|
| 1 | 1 | LLOC-TREBALL-1 | lloc de treball 1 |
| 2 | 3 | LLOC-TREBALL-2 | lloc de treball 2 · **fil nou fins al switch 16P de l'armari** · fil n3 de reserva dins del canal |
| 3 | 5 | LLOC-TREBALL-3 | lloc de treball 3 |
| 4 | 7 | LLOC-TREBALL-4 | lloc de treball 4 |
| 5 | 9 | LLOC-TREBALL-5 | lloc de treball 5 |
| 6 | 11 | LLOC-TREBALL-6 | lloc de treball 6 |
| 7 | 13 | LLOC-TREBALL-7 | lloc de treball 7 |
| 8 | 15 | LLOC-TREBALL-8 | lloc de treball 8 |
| 9 | 17 | LLOC-TREBALL-9 | lloc de treball 9 |
| 10 | 19 | LLOC-TREBALL-10 | lloc de treball 10 |
| 11 | 21 | LLOC-TREBALL-11 | lloc de treball 11 |
| 12 | 23 | TOMA-PARET-PORTER-DALT | toma de paret, porter, dalt |
| 13 | 24 | TOMA-PARET-PORTER-BAIX | toma de paret, porter, baix |
| 14 | 26 | IMPRESSORA | impresora (torreta metal·lica) |
| 15 | 27 | PLOTTER | plotter |
| 16 | 28 | AP-WIFI | access point WiFi |
| 17 | 29 | SALA-REUNIONS-1 | sala de reunions |
| 18 | 30 | SALA-REUNIONS-2 | sala de reunions |
| 19 | 31 | SALA-REUNIONS-3 | sala de reunions |
| 20 | 32 | SALA-REUNIONS-4 | sala de reunions |
| 21 | 33 | SALA-SERVIDOR | sala de servidor |
| 22 | 35 | SERVIDOR | servidor |
| 23 | 36 | IMPRESSORA-3D | impresora 3D (torreta metal·lica) |
| 24 | 25 | RESERVA | cable de reserva dins del canal |

## Patch panel 2 — telefonia

| Puerto | Nº fil | Etiqueta | Uso |
|---|---|---|---|
| 1 | 2 | TEL-LLOC-TREBALL-1 | telefonia lloc de treball 1 |
| 2 | 4 | TEL-LLOC-TREBALL-2 | telefonia lloc de treball 2 |
| 3 | 6 | TEL-LLOC-TREBALL-3 | telefonia lloc de treball 3 |
| 4 | 8 | TEL-LLOC-TREBALL-4 | telefonia lloc de treball 4 |
| 5 | 10 | TEL-LLOC-TREBALL-5 | telefonia lloc de treball 5 |
| 6 | 12 | TEL-LLOC-TREBALL-6 | telefonia lloc de treball 6 |
| 7 | 14 | TEL-LLOC-TREBALL-7 | telefonia lloc de treball 7 |
| 8 | 16 | TEL-LLOC-TREBALL-8 | telefonia lloc de treball 8 |
| 9 | 18 | TEL-LLOC-TREBALL-9 | telefonia lloc de treball 9 |
| 10 | 20 | TEL-LLOC-TREBALL-10 | telefonia lloc de treball 10 |
| 11 | 22 | TEL-LLOC-TREBALL-11 | telefonia lloc de treball 11 |
| 12 | 34 | TEL-SALA-SERVIDOR | telefonia sala de servidor |
| 13-24 | - | LLIURE | libre / reserva |

## Criterio de numeracion de fils

- Cada puesto de trabajo lleva **dos fils**: el impar va a datos (patch panel 1) y el par va a
  telefonia (patch panel 2) — 1/2, 3/4, 5/6 ... 21/22.
- Los fils **23 y 24** son las tomas de paret del porter (dalt / baix).
- El **25** es reserva dentro del canal; el **26 a 33 y 35-36** son los servicios
  (impresoras, plotter, AP, sala de reuniones, sala de servidor, servidor).
- El **34** es la telefonia de la sala de servidor.

## Notas de mantenimiento

- **Puerto 2 del switch averiado.** El puesto **lloc de treball 2** queda sin datos por ese
  puerto: parchearlo en otro puerto libre del switch o sustituir el switch.
- El **lloc de treball 2** tiene un **fil nou** que llega hasta el **switch 16P del armari**, y
  además el **fil n3** queda de reserva dentro del canal. Antes de repicar, comprobar cuál de
  los dos esta activo.
- La sala de reunions tiene **4 tomas** en obra (puertos 17-20 del panel 1).
- El AP WiFi va en el puerto 16 del panel 1; si el switch no tiene PoE, necesita inyector.
- No anotar contrasenas ni claves de acceso en esta ficha.
