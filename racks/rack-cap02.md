---
layout: rack
title: "Rack cap02 - Armari de telecomunicacions"
ubicacion: "Habitatge unifamiliar - armari de comunicacions"
actualizado: "2026-12-10"
---

## Resumen

| Dato | Valor |
|---|---|
| Racks | 1 x **tamano no registrado** (pendiente de medir) |
| Alimentacion | no registrada (pendiente de anotar PDU / SAI) |
| Uplink | no registrado |
| Gestion | sin datos: modelo de switch por identificar (sin VLAN ni IP anotadas) |
| Patch panels | 2 de 24 puertos: **1 = xarxa general**, **2 = domotica, audiovisuals i CCTV** |
| Verificado | **solo la tabla del tecnico**: no hay foto del rack, sin comprobar parcheado real |

## Equipos

| U | Equipo | Modelo | IP gestion | Notas |
|---|---|---|---|---|
| - | Patch panel 1 | 24 puertos | - | xarxa general (habitacions i estances) |
| - | Patch panel 2 | 24 puertos | - | cine, pantalles domotiques, videoporter, cameres |
| - | Switch | no registrado | - | pendiente de identificar modelo y nº de puertos |

## Patch panel 1 — xarxa general

| Puerto | Etiqueta | Uso |
|---|---|---|
| 1 | HABITACIO-PB | habitacio planta baixa |
| 2 | ESTUDI | estudi |
| 3 | SALA-TV | sala de TV |
| 4 | HABITACIO-2 | habitacio (planta primera) |
| 5 | HABITACIO-3 | habitacio (planta primera) |
| 6 | SALA-ESTAR-P2-TV | sala d'estar planta segona - TV |
| 7 | SALA-ESTAR-P2 | sala d'estar planta segona |
| 8 | SUITE | suite |
| 9 | SUITE-CAPCAL | suite - capcal (punt de TV) |
| 10 | SALA-ESTAR-P2-ESTANTERIA | sala d'estar planta segona - estanteria |
| 11 | ANEXE | annexe |
| 12 | TALLER | taller |
| 13 | CARRECADOR | carregador (punt de carrega) |
| 14 | WIFI-PB | AP WiFi planta baixa |
| 15 | WIFI-P1 | AP WiFi planta primera |
| 16 | WIFI-P2 | AP WiFi planta segona |
| 17 | ESTUDI-2 | estudi 2 |
| 18 | ASCENSOR | ascensor |
| 19-24 | LLIURE | libre |

## Patch panel 2 — domotica, audiovisuals i CCTV

| Puerto | Etiqueta | Uso |
|---|---|---|
| 1 | CINE-1 | cine, punto 1 |
| 2 | CINE-2 | cine, punto 2 |
| 3 | CINE-3 | cine, punto 3 |
| 4 | CINE-4 | cine, punto 4 |
| 5 | PANTALLA-DOMOTICA-PB | pantalla domotica planta baixa |
| 6 | PANTALLA-DOMOTICA-P1 | pantalla domotica planta primera |
| 7 | PANTALLA-DOMOTICA-P2 | pantalla domotica planta segona |
| 8 | VIDEOPORTER | videoporter |
| 9 | CAMARA-1 | camara 1 |
| 10 | CAMARA-2 | camara 2 |
| 11 | LLIURE | libre |
| 12 | CAMARA-3 | camara 3 |
| 13 | CAMARA-4 | camara 4 |
| 14-24 | LLIURE | libre (no visible en la captura a partir del 18) |

## Planta de la vivienda

| Planta | Que hay |
|---|---|
| **PB** (planta baixa) | habitacio, estudi, sala de TV, WiFi PB, pantalla domotica PB |
| **P1** (planta primera) | dues habitacions, WiFi P1, pantalla domotica P1 |
| **P2** (planta segona) | sala d'estar (3 preses: general, TV i estanteria), WiFi P2, pantalla domotica P2 |
| Exterior / servei | anexe, taller, carregador, ascensor |

## Notas de mantenimiento

- **4 cameres** (ports 9, 10, 12 i 13 del patch panel 2), amb el **11 lliure enmig**: si es canvia el
  gravador o s'hi afegeix una camera mes, mirar primer el 11 abans de repicar.
- **Videoporter** al port 8 del patch panel 2, al mateix panel que les cameres: tot el CCTV i el
  porter comparteixen tirada, no barrejar amb la xarxa general (panel 1).
- Les **pantalles domotiques** van una per planta (PB, P1, P2) als ports 5-7 del panel 2.
- **Port 13 «Carregador» pendent de confirmar**: si es un punt de carrega de vehicle, no s'ha de
  desendollar per alliberar boca.
- **3 AP WiFi** (ports 14-16 del panel 1), un per planta. Si el switch no te PoE, cada AP necessita
  injector.
- **Ascensor** al port 18 del panel 1: la seva tirada no s'ha de tocar sense avisar el mantenidor.
- Etiquetes de les dues habitacions de la P1 pendents de confirmar amb el client (a la ficha van
  numerades, **HABITACIO-2 i HABITACIO-3**).
- No anotar contrasenes ni claus d'accés en aquesta ficha.