# A6 · Maquinari de CPD i gestió fora de banda

> **RA4.** Implanta maquinari específic de centres de processament de dades (CPD), analitzant-ne les
> característiques i aplicacions.

!!! abstract "A6 · Maquinari de CPD i gestió fora de banda (10 h, setmanes 22–26)"
    - **Pt6** Servidor al rack, components de servidor, discos i fonts en calent, RAID, SAI amb aturada ordenada,
      IPMI del SuperMicro en una xarxa de gestió aïllada i consultes a l'API Redfish amb l'emulador.
      Inclou un resum en anglès de la documentació consultada.
    - **Q6** Qüestionari de CPD.

## 1. Del PC al CPD

| | Ordinador personal | Servidor |
| --- | --- | --- |
| Funcionament | Unes hores al dia | 24 × 7 |
| Memòria | Sense ECC | ECC, molta capacitat |
| Discos | Un | Diversos en RAID, extraïbles en calent |
| Alimentació | Una font | Dues fonts redundants en calent |
| Gestió | Local | Remota fora de banda (BMC) |
| Format | Torre | Torre, rack (1U, 2U…), blade |

Entorns que necessiten maquinari específic: serveis que no poden aturar-se (comerç electrònic, hospitals),
moltes dades (bases de dades, còpies), càlcul intensiu (IA, simulació) i virtualització de molts servidors.

**Grans sistemes**: els *mainframes* (banca, assegurances) i la **supercomputació**. El **MareNostrum 5** del
Barcelona Supercomputing Center és un dels superordinadors de la xarxa europea EuroHPC.

## 2. Estructura i normes d'un CPD

| Zona | Contingut |
| --- | --- |
| Sala de servidors | Racks en fileres amb **passadís fred** (entrada d'aire) i **passadís calent** (sortida) |
| Sala elèctrica | Quadres, SAI, bateries |
| Entrada d'operadors i proveïdors | Telecomunicacions externes |
| Zona d'operació | Monitoratge, personal |

| Norma | Àmbit |
| --- | --- |
| **ANSI/TIA-942-C** (2024) | Infraestructura de telecomunicacions i disseny de CPD, nivells de fiabilitat |
| **EN 50600** (CENELEC; també UNE-EN) | Instal·lacions i infraestructures de CPD a Europa |
| Classificació **Tier I–IV** (Uptime Institute) | Nivell de redundància i disponibilitat |
| **PUE** (ISO/IEC 30134-2) | Eficiència energètica: energia total / energia dels equips TI (1,0 seria l'ideal) |

| Tier | Redundància | Manteniment sense aturada |
| --- | --- | --- |
| I | Cap (N) | No |
| II | Components redundants (N+1) | No |
| III | Diversos camins, un d'actiu | Sí |
| IV | Tolerant a fallades (2N) | Sí, i suporta una fallada |

## 3. Seguretat física i condicions ambientals

- **Control d'accés**: targeta, biometria, registre de visites, càmeres.
- **Incendis**: detecció precoç per aspiració, extinció amb gas (no aigua).
- **Temperatura i humitat**: aire d'entrada aproximadament entre 18 i 27 °C (recomanació ASHRAE); humitat
  controlada per evitar condensació i electricitat estàtica.
- **Monitoratge**: sensors de temperatura, humitat, fums i fuites d'aigua.

## 4. Components empresarials

| Component | Detall |
| --- | --- |
| Rack de 19" | Alçada en **unitats U** (1U = 44,45 mm); rails, safates, guies de cables |
| PDU | Regleta de rack, sovint gestionable per xarxa |
| Fonts redundants | Dues fonts, cadascuna a un circuit elèctric diferent |
| Discos en calent (*hot-swap*) | Calaixos extraïbles amb el servidor engegat; el LED indica quin ha fallat |
| Controladora RAID | Gestiona els discos; amb memòria cau i bateria |
| Memòria ECC | Corregeix errors d'un bit |
| BMC | Microcontrolador de gestió remota (apartat 6) |

### 4.1 RAID

| Nivell | Mínim de discos | Tolera | Capacitat útil |
| --- | --- | --- | --- |
| RAID 0 | 2 | Cap fallada | 100 % |
| RAID 1 | 2 | 1 disc | 50 % |
| RAID 5 | 3 | 1 disc | (n−1)/n |
| RAID 6 | 4 | 2 discos | (n−2)/n |
| RAID 10 | 4 | 1 per mirall | 50 % |

!!! warning "RAID no és una còpia de seguretat"
    El RAID protegeix d'una fallada de disc, no d'un esborrat, d'un ransomware o d'un incendi.

### 4.2 Canviar un disc en calent

1. Identificar el disc avariat (LED de fallada, eina de la controladora o BMC).
2. Comprovar que el RAID tolera treure'l (no treure mai un disc sa d'un RAID degradat).
3. Polsera ESD, desbloquejar el calaix, esperar que el disc s'aturi i treure'l.
4. Posar el disc nou i comprovar que comença la **reconstrucció**.

## 5. Alimentació ininterrompuda (SAI)

| Tipus | Funcionament | Ús |
| --- | --- | --- |
| Fora de línia (*standby*) | Commuta a bateria quan falla la xarxa | Equips personals |
| Interactiu | Regula la tensió (AVR) i commuta | Petits servidors |
| En línia (doble conversió) | L'equip sempre s'alimenta de l'inversor | CPD |

**Dimensionament**: potència en VA i W dels equips connectats + marge, i autonomia necessària per fer una
**aturada ordenada**. El SAI avisa el servidor per USB o xarxa; a Linux, **NUT** (*Network UPS Tools*) apaga
els equips quan la bateria baixa:

```bash
$ upsc sai@localhost              # estat: ups.status OL (xarxa) / OB (bateria), battery.charge
```

Els **estabilitzadors** de tensió corregeixen pujades i baixades, però no donen energia si hi ha un tall.

## 6. Gestió fora de banda: BMC, IPMI i Redfish

El **BMC** (*Baseboard Management Controller*) és un ordinador petit dins del servidor, amb alimentació i port
de xarxa propis. Permet engegar i apagar, veure sensors i registres, obrir la consola remota i muntar ISO,
**encara que el sistema operatiu no funcioni**.

| Fabricant | Nom |
| --- | --- |
| HPE | iLO |
| Dell | iDRAC |
| Lenovo | XClarity Controller |
| SuperMicro | IPMI / BMC |

### 6.1 IPMI

**IPMI 2.0** és el protocol clàssic (623/UDP). És útil però té **vulnerabilitats de disseny** conegudes: per
exemple, el protocol permet obtenir el resum de la contrasenya d'un usuari i atacar-la fora de línia.

```bash
$ ipmitool -I lanplus -H 10.0.99.10 -U ADMIN -P '********' chassis status
$ ipmitool -I lanplus -H 10.0.99.10 -U ADMIN -P '********' sdr list       # sensors
$ ipmitool -I lanplus -H 10.0.99.10 -U ADMIN -P '********' sel list       # registre d'esdeveniments
```

!!! danger "Regles per a qualsevol BMC"
    Canviar les credencials per defecte, posar el BMC en una **xarxa de gestió aïllada** (mai a l'aula ni a
    internet), actualitzar-ne el firmware i desactivar els serveis que no es fan servir. La BMC del SuperMicro
    del laboratori és antiga (per exemple, la consola web pot exigir TLS 1.0 o Java): per això només es fa
    servir en una xarxa aïllada i amb el professorat.

### 6.2 Redfish

**Redfish** (DMTF) és l'estàndard modern: una **API REST** sobre HTTPS amb dades JSON. Les operacions fan
servir els mètodes HTTP com un CRUD:

| Mètode | Operació | Exemple |
| --- | --- | --- |
| GET | Llegir | Estat del servidor, sensors |
| POST | Crear o executar una acció | Reiniciar el servidor |
| PATCH | Modificar | Canviar l'ordre d'arrencada |
| DELETE | Esborrar | Eliminar un usuari |

Com que la BMC del laboratori no té Redfish, es practica amb l'**emulador de DMTF** en un contenidor:

```bash
$ curl -s http://redfish.lab:8000/redfish/v1/ | jq            # arrel del servei
$ curl -s http://redfish.lab:8000/redfish/v1/Systems/ | jq    # servidors gestionats
$ curl -s -X POST -H 'Content-Type: application/json' \
    -d '{"ResetType":"GracefulRestart"}' \
    http://redfish.lab:8000/redfish/v1/Systems/437XR1138R2/Actions/ComputerSystem.Reset
```

L'identificador del sistema (`437XR1138R2` a l'exemple) depèn de les dades de l'emulador: consulta'l amb el GET
de `Systems`. Amb un servidor real, la connexió és per HTTPS i amb usuari i contrasenya.

## 7. Comprovació

**Pt6:** fitxa del CPD analitzat (zones, Tier, PUE, seguretat física), fotos del servidor al rack i dels
components, procediment del canvi de disc amb la reconstrucció del RAID, càlcul del SAI i prova d'aturada
ordenada amb NUT, configuració de l'IPMI (IP de gestió, credencials canviades, `chassis status`, sensors) i
consultes Redfish amb les respostes. Resum en anglès d'una secció de l'especificació Redfish o del manual del
servidor (4j*).

## Autoavaluació

??? question "Què vol dir que un servidor ocupa 2U?"
    Que ocupa dues unitats de rack, és a dir, 2 × 44,45 mm d'alçada.

??? question "Per què un RAID 5 de quatre discos d'1 TB dona 3 TB útils?"
    Perquè l'equivalent a un disc es fa servir per a la paritat, repartida entre tots: (4 − 1) × 1 TB.

??? question "Per què el BMC ha d'estar en una xarxa separada?"
    Perquè dona control total del servidor sense passar pel sistema operatiu i el protocol IPMI té
    vulnerabilitats conegudes.

??? question "Quina diferència hi ha entre un SAI interactiu i un en línia?"
    L'interactiu commuta a bateria quan detecta un problema; l'en línia alimenta sempre l'equip des de l'inversor,
    sense temps de commutació.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 4a Reconeix les diferències entre les configuracions de maquinari de tipus personal i empresarial. | 1 |
| 4b Analitza entorns que requereixen implantar solucions de maquinari específiques. | 1 |
| 4c* Detalla components de maquinari específics per a solucions empresarials, incloent-hi el BMC. | 4, 6 |
| 4d* Analitza els requeriments bàsics de seguretat física, organització i condicions ambientals d'un CPD segons TIA-942-C, EN 50600 i la classificació Tier. | 2, 3 |
| 4e Implanta sistemes d'alimentació ininterrompuda i estabilitzadors de tensió. | 5 |
| 4f Manipula correctament dispositius de maquinari per emmagatzematge i alimentació amb connexió en calent. | 4.2 |
| 4j* Interpreta documentació professional en llengua anglesa. | 6.2, 7 |
| 4k* Configura la gestió remota fora de banda d'un servidor (IPMI, Redfish) en una xarxa de gestió aïllada. | 6 |
| 5b, 5e Manipulació de servidors i SAI amb les mesures de seguretat. | 4.2, 5 |
