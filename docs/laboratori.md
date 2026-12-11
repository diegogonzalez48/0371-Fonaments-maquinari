# Taller i laboratori

El mòdul es fa en dos espais: el **taller**, on es desmunten i es diagnostiquen equips, i el **laboratori**,
on hi ha el rack amb el servidor i les màquines virtuals que fan de servidor d'imatges, d'inventari i
d'emulador de gestió remota.

## 1. El taller

| Element | Per a què |
| --- | --- |
| Punt de treball ESD per parella (estora connectada a terra i polsera) | Manipular components sense danyar-los per electricitat estàtica |
| Equip de sobretaula per desmuntar | Muntatge, firmware i diagnosi (A2, A3) |
| Kit d'eines: tornavisos PH1/PH2, pinces, pasta tèrmica, brides | Muntatge |
| Multímetre, comprovador de fonts ATX, targeta POST | Diagnosi |
| Adaptadors USB–SATA i USB–NVMe | Llegir i clonar discos |
| Llapis USB amb Ventoy (Rescuezilla, Memtest86+, GParted, Clonezilla) | Arrencada i eines de rescat |
| Contenidors de RAEE, piles i bateries | Residus (A7) |

!!! danger "Normes bàsiques del taller"
    1. Desconnecta el cable d'alimentació **abans** d'obrir l'equip i prem el botó d'engegada uns segons per
       descarregar els condensadors.
    2. Polsera ESD posada i connectada a l'estora abans de tocar cap component.
    3. Components sempre a la bossa antiestàtica o a l'estora, mai sobre la taula o la roba.
    4. Mai obris una font d'alimentació ni un SAI: hi ha tensions perilloses encara que estiguin desconnectats.
    5. Els servidors i els SAI es mouen entre dues persones.
    6. En acabar, punt de treball net i eines al seu lloc.

## 2. El laboratori

```text
   Xarxa de gestió aïllada 10.0.99.0/24 (sense encaminament cap a l'aula)
        │
   ┌────┴─────────┐
   │ BMC / IPMI   │ 10.0.99.10
   ├──────────────┴──────────────────────────────────────────────┐
   │ SuperMicro H8DGT-HF · Proxmox VE 9 · pve01 192.168.150.10    │
   │   VM fog01     FOG Project (servidor d'imatges, TFTP, PXE)   │
   │   VM glpi01    GLPI (inventari i incidències)                 │
   │   VM redfish   Emulador Redfish de DMTF (contenidor)          │
   └──────────────────────────────┬───────────────────────────────┘
                                  │ vmbr1 / VLAN aïllada de pràctiques de desplegament
                       Equips del taller i VM clients PXE
```

| Servei | On | Ús |
| --- | --- | --- |
| Proxmox VE | `https://192.168.150.10:8006` | Màquines virtuals de servidor i clients PXE |
| FOG Project | VM a la xarxa aïllada de desplegament | A5: captura i desplegament d'imatges |
| GLPI | VM a la xarxa d'aula | A4 i A7: inventari de programari i maquinari |
| Emulador Redfish | Contenidor a la xarxa d'aula | A6: pràctica de l'API Redfish |
| IPMI del SuperMicro | `10.0.99.10`, xarxa de gestió | A6: gestió fora de banda (amb el professorat) |

!!! warning "Xarxa aïllada per al desplegament"
    Un servidor PXE amb DHCP propi en la xarxa de l'aula pot fer que qualsevol equip del centre arrenqui la
    imatge equivocada. Les pràctiques de FOG es fan sempre en una xarxa aïllada (pont `vmbr1` de Proxmox o una
    VLAN de pràctiques del commutador).

## 3. Màquines virtuals de l'alumnat

A cada portàtil o equip de l'aula hi ha VirtualBox amb:

- Windows 11 Pro Education (UEFI, Secure Boot i TPM 2.0 virtual activats).
- Ubuntu 26.04 Desktop.
- Una VM buida configurada per arrencar per xarxa (PXE), per provar el desplegament de l'A5.

## 4. Equips fora de suport

Al laboratori també hi ha servidors HP ProLiant G5 amb iLO 2 i el mateix SuperMicro, amb una BMC antiga.
Serveixen per aprendre components de servidor i gestió remota, però **no reben actualitzacions de seguretat**:
només es connecten a xarxes aïllades.
