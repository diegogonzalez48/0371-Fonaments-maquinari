# 4. Implantació de maquinari en centres de processament de dades (CPD)

!!! abstract "Resultat d'aprenentatge"
    **RA4.** Implanta maquinari específic de centres de processament de dades (CPD), analitzant-ne les característiques i aplicacions.

    A la pràctica: Guia del laboratori · [A6](../a6-cpd.md) i [A7](../a7-inventari-residus.md).

## 4.1 Arquitectura d'ordinadors personals, sistemes departamentals i grans ordinadors

| | Ordinador personal | Sistema departamental (servidor) | Gran ordinador (*mainframe*) |
| --- | --- | --- | --- |
| Usuaris | Un | Desenes o centenars | Milers |
| Objectiu | Preu i comoditat | Servei continu | Transaccions sense parar |
| Hores al dia | 8 | 24 | 24, durant anys |
| Exemples | Portàtil | Servidor de fitxers | Banca, assegurances |

Els **supercomputadors** són una altra cosa: milers de nodes que resolen **un** càlcul enorme, com el temps o la simulació de proteïnes. El MareNostrum 5, a Barcelona, n'és un.

### Personal i empresarial

| Component | Equip personal | Servidor |
| --- | --- | --- |
| Processador | 1 | 1, 2 o més, amb molts nuclis |
| Memòria | Sense ECC | **ECC**, centenars de GB |
| Discos | Un SSD | Diversos, amb RAID i connexió en calent |
| Fonts | Una | **Dues** redundants |
| Xarxa | 1 port | 2 o més, de 10 Gbit/s o més |
| Gestió remota | No | **BMC** |
| Garantia | 3 anys | Amb temps de resposta d'hores |
| Format | Torre, portàtil | Bastidor |

### Quan cal maquinari específic

Quan una aturada costa diners, hi ha molts usuaris, moltes dades, o s'exigeix una seguretat física que una oficina no té.

## 4.2 Estructura d'un CPD. Organització

Un **centre de processament de dades** és l'espai preparat per allotjar servidors, emmagatzematge i comunicacions amb energia, clima i seguretat.

| Zona | Contingut |
| --- | --- |
| **Sala d'equips** | Bastidors |
| **Sala elèctrica** | SAI, bateries, quadres |
| **Clima** | Refrigeració |
| **Comunicacions** | Entrada d'operadors, distribució |
| **Operació** | Monitoratge i personal |
| **Moll i magatzem** | Recepció i proves d'equips nous |

### Nivells de disponibilitat

L'**Uptime Institute** defineix quatre nivells (*Tier*):

| Tier | Característica | Disponibilitat orientativa |
| --- | --- | --- |
| **I** | Sense redundància | 99,671 % |
| **II** | Components redundants | 99,741 % |
| **III** | Es pot mantenir **sense aturar** | 99,982 % |
| **IV** | **Tolera fallades** | 99,995 % |

La norma **ANSI/TIA-942** fa una classificació semblant (*Rated 1* a *4*), i la **EN 50600** és l'europea.

### Passadís fred i passadís calent

Els bastidors es posen **cara a cara**: l'aire fred entra per davant i el calent surt per darrere, sense barrejar-se.

```text
 passadís FRED      passadís CALENT      passadís FRED
   ▼ ▼ ▼    [rack] ──►  ▲ ▲ ▲  ◄── [rack]    ▼ ▼ ▼
```

Els forats buits es tapen amb **panells cecs** perquè l'aire calent no torni.

### Eficiència

```text
PUE = energia total del CPD / energia dels equips informàtics
```

Un PUE de **1** seria perfecte; un de 2 vol dir que es gasta tant en clima i pèrdues com en els equips. Els CPD nous i grans són per sota d'1,3.

### Propi, allotjat o núvol

| | Propi | Allotjament (*colocation*) | Núvol |
| --- | --- | --- | --- |
| L'edifici és | Teu | D'un altre | D'un altre |
| Els servidors són | Teus | Teus | D'un altre |
| Inversió inicial | Molt alta | Mitjana | Baixa |
| Control | Total | Alt | Menor |

## 4.3 Seguretat física

### Accés

- Capes: edifici, planta, sala i bastidor.
- Identificació personal, millor amb **dos factors**, i registre d'entrades i sortides.
- Visites i proveïdors **acompanyats**.
- Càmeres, amb la informació legal corresponent.
- Baixa immediata dels permisos quan algú marxa.

### Ambient

| Factor | Valor recomanat | Si se'n surt |
| --- | --- | --- |
| **Temperatura** d'entrada | 18–27 °C (ASHRAE) | Avaries, aturades |
| **Humitat** | Ni molt alta ni molt baixa | Condensació o electricitat estàtica |
| **Pols** | Mínima | Ventiladors i filtres bruts |
| **Vibració** | Mínima | Discos durs |

### Foc i aigua

- **Detecció precoç** per aspiració.
- Extinció amb **gas** (inert o químic): l'aigua i la pols malmeten els equips.
- Alarma i temps per **evacuar** abans de la descàrrega.
- Sensors d'aigua sota el terra tècnic. No s'ha de posar un CPD en un soterrani inundable.

### Energia

```text
xarxa elèctrica ──► SAI ──► PDU ──► font A
                     ▲
   grup electrogen ──┘
```

El **SAI** cobreix uns minuts; el **grup electrogen**, hores o dies.

| Tipus de SAI | Com treballa | Ús |
| --- | --- | --- |
| **Fora de línia** (*standby*) | Commuta quan falla la xarxa | Equip personal |
| **Interactiu** | També corregeix la tensió | Petits servidors |
| **En línia** (doble conversió) | Els equips sempre s'alimenten de l'inversor: **sense tall** | CPD |

#### Dimensionar un SAI

1. Sumar els **watts** dels equips.
2. Convertir a **voltampers**: VA = W / factor de potència.
3. Afegir marge, un 25 %.
4. Comprovar l'**autonomia** a aquella càrrega.

*Exemple: 900 W amb factor 0,9 són 1 000 VA; amb marge, 1 250 VA. Es tria un de 1 500 VA.*

El SAI ha d'**avisar** els servidors perquè s'apaguin ordenadament abans d'esgotar-se. Les bateries es canvien cada pocs anys i s'han de provar.

Un **estabilitzador** corregeix variacions de tensió però no té bateria. Un **protector de sobretensió** només atura pics.

## 4.4 Components específics en solucions empresarials

El currículum hi inclou bastidors o racks, dispositius de connexió en calent, discos, fonts d'alimentació i control remot.

### Bastidors

| Dada | Valor |
| --- | --- |
| Amplada estàndard | 19 polzades |
| Unitat d'alçada (**U**) | 44,45 mm |
| Alçada habitual | 42 U |

- Els equips **pesants, a baix**.
- Primer s'ancora el bastidor o es treuen les potes antibolcada.
- No s'estira més d'un equip alhora.
- Cables etiquetats als **dos extrems**, i dades separades de corrent.

### Servidors

| Format | Característica |
| --- | --- |
| **Torre** | Per a una oficina |
| **Bastidor** (1U, 2U) | El més habitual |
| **Blade** | Targetes en un xassís que comparteix fonts i xarxa |

### Connexió en calent

Els dispositius ***hot swap*** es treuen i es posen amb l'equip engegat: discos, fonts i ventiladors.

Procediment per a un disc:

1. Identificar **quin** ha fallat amb el programari i el llum.
2. Fer que parpellegi el llum de localització i comprovar-ne el número de sèrie.
3. Treure'l, esperar uns segons i posar el nou.
4. Vigilar la **reconstrucció**.

!!! danger "El disc equivocat"
    En un RAID 5 degradat, treure un disc bo ho atura tot. Es comprova dues vegades.

### Discos i emmagatzematge

| Interfície | Ús |
| --- | --- |
| **SATA** | Capacitat |
| **SAS** | Empresarial, dos camins |
| **NVMe** | Rendiment |

| | DAS | NAS | SAN |
| --- | --- | --- | --- |
| Connexió | Directa al servidor | Xarxa | Xarxa dedicada |
| Ofereix | Disc | **Fitxers** (SMB, NFS) | **Blocs** (iSCSI, Fibre Channel) |
| Cost | Baix | Mitjà | Alt |

Una **controladora RAID** gestiona els discos per maquinari, amb memòria cau protegida per bateria. Alternativa: RAID per programari (mdadm, ZFS).

### Fonts d'alimentació

Dues fonts, cada una a una **línia diferent**. Una sola ha de poder amb tota la càrrega. Connectar-les a la mateixa regleta anul·la la redundància.

### Control remot

La **BMC** és un petit ordinador dins del servidor que funciona encara que estigui apagat. Permet engegar-lo, veure la pantalla, muntar una ISO i llegir sensors.

| Estàndard | Característica |
| --- | --- |
| **IPMI** | Antic, molt estès, insegur |
| **Redfish** | Actual: API web amb HTTPS i JSON |

Noms comercials: iLO, iDRAC, XClarity.

!!! warning "Xarxa de gestió"
    Qui controla la BMC controla el servidor. Va en una xarxa separada, amb la contrasenya canviada i mai accessible des d'Internet.

## 4.5 Arquitectures d'alta disponibilitat

| Capa | Redundància |
| --- | --- |
| Corrent | Dues línies, SAI, grup |
| Clima | Una màquina més de les necessàries |
| Xarxa | Dos commutadors, dos operadors |
| Servidor | Fonts, discos i targetes dobles |
| Servei | Clúster |
| Edifici | Segon CPD |

| Notació | Significat |
| --- | --- |
| **N** | Just el que cal |
| **N+1** | Un de recanvi |
| **2N** | Tot duplicat i independent |
| **2N+1** | Duplicat i un més |

### RAID

| Nivell | Discos mínims | Suporta | Capacitat amb 4 discos de 4 TB |
| --- | --- | --- | --- |
| **0** | 2 | Cap fallada | 16 TB |
| **1** | 2 | 1 disc | 4 TB amb 2 discos |
| **5** | 3 | 1 disc | 12 TB |
| **6** | 4 | 2 discos | 8 TB |
| **10** | 4 | 1 per parella | 8 TB |

Un disc de **recanvi en calent** (*hot spare*) entra tot sol quan en falla un.

RAID manté el servei, però **no és una còpia de seguretat**.

## 4.6 Inventariat de maquinari

No es pot mantenir el que no se sap que es té.

| Camp | Per a què |
| --- | --- |
| Identificador i etiqueta | Trobar-lo |
| Tipus, marca, model i **número de sèrie** | Garantia i recanvis |
| Ubicació: sala, bastidor, U | Arribar-hi |
| Característiques | Planificar |
| Data de compra i **garantia** | Renovar |
| Responsable | A qui preguntar |
| Adreces de xarxa i de gestió | Administrar-lo |
| Historial | Avaries i canvis |
| Baixa | Data i gestor de residus |

### Com es fa

| Mètode | Característica |
| --- | --- |
| **Manual** | Full de càlcul; envelleix de pressa |
| **Agent** | Un programa a cada equip envia les dades (GLPI) |
| **Descobriment per xarxa** | SNMP, Redfish |
| **Etiqueta** amb codi QR o RFID | Relaciona l'objecte amb la fitxa |

Un inventari només és útil si **s'actualitza** a cada canvi. Es comprova periòdicament amb una revisió física.

### Documentació tècnica

Manuals, controladors, microprogramari, claus de llicència i accessoris es classifiquen per **model**, amb versió i data. La documentació inclou esquema del bastidor, plànol elèctric, mapa de xarxa, procediments i registre d'incidències.

## Complements

### Cicle de vida

```text
planificar ──► comprar ──► instal·lar ──► mantenir ──► retirar
```

Un servidor sol durar de cinc a set anys. En la retirada: **esborrat segur** dels discos amb certificat, baixa a l'inventari i lliurament a un gestor autoritzat.

### Llista per a un equip nou

1. Comprovar l'embalatge i el número de sèrie.
2. Etiquetar i donar d'alta.
3. Muntar entre dues persones si pesa.
4. Dues fonts a dues línies.
5. Actualitzar microprogramari i BMC, i canviar-ne la contrasenya.
6. Configurar RAID i comprovar una fallada.
7. Afegir-lo al monitoratge i a les còpies.

## Preguntes de repàs

??? question "Quina diferència pràctica hi ha entre un Tier III i un Tier IV?"
    El III es pot mantenir sense aturar el servei; el IV, a més, tolera una fallada inesperada.

??? question "Per què s'extingeix el foc amb gas en un CPD?"
    Perquè l'aigua i la pols malmeten els equips. Cal evacuar abans de la descàrrega.

??? question "Un servidor consumeix 600 W amb factor de potència 0,8. Quants VA són?"
    750 VA, sense marge.

??? question "Un servidor té dues fonts a la mateixa regleta. Què hi falla?"
    La regleta és un punt únic de fallada. Han d'anar a línies diferents.

??? question "Per què la BMC va en una xarxa a part?"
    Perquè dona control total del servidor, fins i tot apagat.

??? question "NAS o SAN per compartir carpetes amb usuaris?"
    NAS: ofereix fitxers. La SAN ofereix blocs als servidors.

??? question "Què indica un PUE de 1,8?"
    Que per cada 1 kWh dels equips se'n gasten 0,8 més en clima, pèrdues i altres.
