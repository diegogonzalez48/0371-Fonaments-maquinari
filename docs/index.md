# 0371 · Fonaments de maquinari

Apunts de teoria del mòdul **0371 (MP05) Fonaments de maquinari** del CFGS
**Administració de Sistemes Informàtics en Xarxa (ASIX)**, perfil professional en ciberseguretat, 1r curs. Curs 2026-27.

!!! info "Què és aquest mòdul"
    A 0371 aprens a **conèixer i cuidar el maquinari**: muntar i diagnosticar un equip, configurar-ne el
    firmware amb criteris de seguretat, instal·lar i inventariar programari, preparar i desplegar imatges, i
    treballar amb maquinari de servidor i de CPD. Tot es fa al taller i al laboratori, amb les normes de
    prevenció de riscos com a primera regla. Els apunts s'organitzen per resultats d'aprenentatge (RA), sense
    unitats formatives.

| Camp | Valor |
| --- | --- |
| Durada | 55 h al centre (2 h/setmana, setmanes 1–28) + 33 h d'estada a l'empresa |
| Entorn | Taller amb punts ESD i equips de sobretaula; servidor SuperMicro H8DGT-HF amb IPMI i Proxmox VE 9; FOG Project, Clonezilla, GLPI i emulador Redfish en màquines virtuals |
| Referència | RD 1629/2009 (títol ASIX) i currículum de Catalunya, perfil de ciberseguretat (promocions 2024-2026 i posteriors); CompTIA A+ (220-1201) i Cisco IT Essentials com a nivell tècnic |

## Resultats d'aprenentatge

| RA | Enunciat | Activitats | Pes |
| --- | --- | --- | --- |
| RA1 | Configura equips microinformàtics, components i perifèrics, analitzant-ne les seves característiques i la relació amb el conjunt. | A2, A3 | 30 % |
| RA2 | Instal·la programari de propòsit general avaluant-ne les característiques i els entorns d'aplicació. | A4 | 15 % |
| RA3 | Executa procediments per recuperar el programari bàsic d'un equip, analitzant-los i utilitzant imatges emmagatzemades a memòria auxiliar. | A5 (i 3c a l'A3) | 25 % |
| RA4 | Implanta maquinari específic de centres de processament de dades (CPD), analitzant-ne les característiques i aplicacions. | A6, A7 | 20 % |
| RA5 | Compleix les normes de prevenció de riscos laborals i de protecció ambiental, identificant-ne els riscos associats, les mesures i els equips per prevenir-los. | A1, A7 (i a totes les sessions de taller) | 10 % |

## Activitats i calendari

| Setmanes | Activitat | RA | Hores |
| --- | --- | --- | --- |
| 1–2 | [A1 · Treballar amb seguretat al taller](a1-seguretat.md) | RA5 | 4 |
| 3–7 | [A2 · Analitzar, muntar i connectar un equip](a2-muntatge.md) | RA1 | 10 |
| 8–11 | [A3 · Firmware, diagnosi i avaries](a3-firmware-diagnosi.md) (Pe1) | RA1, RA3 | 8 |
| 12–15 | [A4 · Seleccionar, instal·lar i inventariar programari](a4-programari.md) | RA2 | 8 |
| 16–21 | [A5 · Crear, desplegar i restaurar imatges](a5-imatges.md) (Pe2) | RA3 | 12 |
| 22–26 | [A6 · Maquinari de CPD i gestió fora de banda](a6-cpd.md) | RA4 | 10 |
| 27–28 | [A7 · Inventari, documentació i residus](a7-inventari-residus.md) (Pe3) | RA4, RA5 | 3 |

!!! warning "Requisit per entrar al taller"
    Cal haver superat l'A1 i signat les normes del taller abans de manipular cap equip.

## Com s'avalua

Cada RA es qualifica de 0 a 10 i se supera amb un 5. Amb tots els RA superats:

**QMP = 0,9 · (0,30 · RA1 + 0,15 · RA2 + 0,25 · RA3 + 0,20 · RA4 + 0,10 · RA5) + 0,1 · Estada**

| Instrument | Què és | Quan |
| --- | --- | --- |
| **Pt1–Pt7** · Pràctiques amb informe tècnic | El pes més gran de cada RA (40–55 %) | A cada activitat |
| **Pe1–Pe3** · Proves individuals teoricopràctiques | 20–30 % del RA | Setmanes 11, 21 i 27 |
| **Q1–Q7** · Qüestionaris a Moodle | 5–10 % del RA | Al final de cada activitat |
| **G** · Graella d'observació | 10 % (30 % al RA5) | A totes les sessions de taller |

Manipular un equip connectat o sense protecció ESD obliga a repetir la pràctica. Un pas de l'informe sense la
comprovació que demostra que funciona (captura, sortida d'una ordre o mesura) val, com a màxim, «regular».

## Com fer servir aquests apunts

- **[Teoria del currículum](teoria/index.md)**: els continguts oficials del mòdul, amb els mateixos títols i la mateixa numeració, explicats de manera general. És la referència per estudiar i preparar les proves.
- **Guia del laboratori** (les pàgines A1, A2…): com es fa amb els equips de l'aula, activitat per activitat.

Cada pàgina de la guia segueix la mateixa estructura:

1. **Pràctiques de l'activitat**: què es fa al taller o al laboratori.
2. **Teoria**: conceptes, components, ordres i opcions de configuració reals.
3. **Comprovació**: com demostres que funciona.
4. **Autoavaluació**: preguntes per preparar els qüestionaris.
5. **Criteris d'avaluació**: el text de cada criteri i l'apartat on es treballa. Els criteris marcats amb
   un asterisc (*) estan contextualitzats o afegits a la programació del mòdul.

!!! tip "Convencions"
    - Empresa fictícia `empresa.lab`, la mateixa que trobaràs a 2n.
    - El prompt `$` és un usuari normal, `#` és root i `PS>` és PowerShell (elevat quan cal).
    - Abans de cada canvi en una màquina virtual, fes una instantània.
    - L'ús d'IA generativa es permet per entendre ordres i errors, però s'ha de declarar a l'informe i cal
      verificar cada ordre abans d'executar-la.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Les marques són dels seus propietaris. Els textos oficials del currículum (resultats d'aprenentatge, criteris i títols dels continguts) són de la Generalitat de Catalunya.
