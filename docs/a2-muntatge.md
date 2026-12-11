# A2 · Analitzar, muntar i connectar un equip

> **RA1.** Configura equips microinformàtics, components i perifèrics, analitzant-ne les seves
> característiques i la relació amb el conjunt.

!!! abstract "A2 · Analitzar, muntar i connectar un equip (10 h, setmanes 3–7)"
    - **Pt2** Desmuntatge i muntatge complet d'un equip de sobretaula, fitxa tècnica i connexió de perifèrics i
      dispositius sense fils. Inclou un resum en anglès del manual de la placa.
    - **Q2** Qüestionari d'arquitectura i components.

## 1. Arquitectura de l'ordinador

L'ordinador segueix el **model de Von Neumann**: una CPU que executa instruccions, una memòria que guarda
programes i dades, i un sistema d'entrada/sortida, units per busos.

| Bloc funcional | Component actual | Funció |
| --- | --- | --- |
| Processament | CPU (i GPU, NPU) | Executa instruccions; la NPU accelera tasques d'IA |
| Memòria principal | RAM DDR5 / LPDDR5X | Dades i programes en ús; volàtil |
| Emmagatzematge | SSD NVMe, SSD SATA, HDD | Dades permanents |
| Interconnexió | Xipset, PCIe, DMI | Comunica la CPU amb la resta |
| Entrada/sortida | USB, xarxa, vídeo, àudio | Perifèrics |
| Firmware | UEFI a la memòria flaix de la placa | Inicialitza el maquinari i arrenca el sistema |

### 1.1 Processador

- **Nuclis i fils**: les CPU actuals d'Intel combinen nuclis de rendiment (P) i d'eficiència (E); les d'AMD
  fan servir nuclis iguals agrupats en *chiplets*.
- **Memòria cau** L1, L2 i L3: memòria ràpida dins de la CPU.
- **Arquitectures**: x86-64 (Intel, AMD) i ARM (Apple M, Qualcomm Snapdragon X, servidors Ampere). Un sistema
  operatiu o un programa compilat per a una arquitectura no funciona directament a l'altra.
- **TDP**: potència tèrmica que ha de dissipar la refrigeració.
- **Sòcol**: LGA (contactes a la placa, Intel i AMD AM5) o PGA (pins a la CPU, plataformes antigues).

### 1.2 Memòria

| Característica | Què vol dir |
| --- | --- |
| Tipus | DDR4, DDR5 (no són intercanviables: la ranura és diferent) |
| Format | DIMM (sobretaula), SO-DIMM (portàtil), soldada (LPDDR) |
| Velocitat | MT/s (milions de transferències per segon), p. ex. DDR5-5600 |
| Canals | Dos mòduls en ranures de canal diferent doblen l'amplada de banda |
| ECC | Detecta i corregeix errors; habitual en servidors |

### 1.3 Emmagatzematge

| Tipus | Connexió | Ús |
| --- | --- | --- |
| SSD NVMe M.2 | PCIe (4 línies) | Disc del sistema; el més ràpid |
| SSD SATA 2,5" | SATA III (6 Gb/s) | Ampliacions, equips antics |
| HDD 3,5" | SATA | Capacitat gran i barata (còpies, arxiu) |

Un connector M.2 pot ser SATA o NVMe: cal mirar el manual de la placa i la clau del connector.

## 2. Placa base, busos i connectors

| Bus o connector | Ús | Notes |
| --- | --- | --- |
| PCIe x16 / x4 / x1 | Targeta gràfica, NVMe, xarxa | Cada generació dobla la velocitat per línia (4.0, 5.0…) |
| M.2 | SSD, targetes Wi-Fi | Formats 2280, 2242… (amplada × llargada en mm) |
| SATA | Discos | Un dispositiu per cable |
| USB 2.0 / 3.x / USB4 | Perifèrics | Connector USB-C en els nous; USB4 i Thunderbolt fins a 40–80 Gb/s |
| Capçals del frontal | Botons, LED, USB i àudio de la caixa | Mirar el diagrama del manual |

**Factors de forma**: ATX (305 × 244 mm), micro-ATX i mini-ITX. La caixa i la placa han de ser compatibles.

## 3. Alimentació i refrigeració

- **Font ATX**: converteix 230 V alterns en 12 V, 5 V i 3,3 V continus. Les fonts **ATX 3.x** incorporen el
  connector **12V-2x6** per a gràfiques potents. Eficiència certificada (80 PLUS).
- **Dimensionament**: suma el consum de CPU, GPU i la resta, i afegeix marge (30–40 %).
- **Refrigeració**: dissipador i ventilador, refrigeració líquida AIO, flux d'aire de la caixa (entrada davant,
  sortida darrere i dalt). La **pasta tèrmica** omple els buits entre la CPU i el dissipador.

## 4. Procediment de muntatge

1. Preparar el punt ESD i el manual de la placa (en PDF, en anglès).
2. CPU al sòcol (marca del triangle), sense forçar. Pasta tèrmica i dissipador.
3. Mòduls de RAM a les ranures que indica el manual per a doble canal.
4. SSD M.2 amb el seu cargol o clip.
5. Placa a la caixa sobre els separadors; placa d'E/S posada abans.
6. Font: connector ATX de 24 pins, EPS de 8 pins de la CPU i, si cal, PCIe de la gràfica.
7. Capçals del frontal (POWER SW, RESET SW, HDD LED, POWER LED), USB i àudio.
8. Ordenar cables amb brides per no obstaculitzar el flux d'aire.
9. Primera arrencada amb el mínim (CPU, una RAM, vídeo): si arriba a l'UEFI, afegir la resta.

## 5. Perifèrics i connexions

| Perifèric | Connexió habitual |
| --- | --- |
| Monitor | DisplayPort, HDMI, USB-C (DP Alt Mode) |
| Teclat i ratolí | USB, Bluetooth, receptor de 2,4 GHz |
| Impressora | USB, Ethernet, Wi-Fi |
| Dock | USB-C / Thunderbolt: vídeo, xarxa, càrrega i USB per un sol cable |

## 6. Comunicacions sense fils

| Tecnologia | Abast | Ús | Riscos |
| --- | --- | --- | --- |
| Wi-Fi 6/6E/7 (802.11ax/be) | Desenes de metres | Xarxa local | Xarxes obertes, punts d'accés falsos |
| Bluetooth 5.x / 6 | Fins a uns 10 m (més en LE) | Perifèrics, àudio | Aparellament sense autenticació, rastreig del dispositiu |
| NFC | Pocs centímetres | Pagaments, aparellament ràpid | Lectures no autoritzades a molt poca distància |

Bones pràctiques: aparellar amb codi de comparació numèrica, desactivar el Bluetooth quan no es fa servir i no
acceptar sol·licituds d'aparellament desconegudes.

## 7. Comprovació

```bash
$ sudo lshw -short                  # resum del maquinari
$ sudo dmidecode -t baseboard       # placa base (taules SMBIOS)
$ lsblk -o NAME,MODEL,SIZE,TRAN     # discos i tipus de connexió (nvme, sata, usb)
$ lsusb; lspci                      # dispositius USB i PCIe
PS> Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores
PS> Get-PhysicalDisk | Select-Object FriendlyName,MediaType,BusType,Size
```

**Pt2 (fitxa tècnica):** model i característiques de cada component, captura de la primera arrencada a l'UEFI,
fotos del muntatge, perifèrics connectats i resum en anglès del manual (1j*).

## Autoavaluació

??? question "Es pot posar un mòdul DDR4 en una placa DDR5?"
    No. La posició de la osca és diferent i els voltatges també: no hi entra físicament.

??? question "Com saps si una ranura M.2 accepta NVMe o només SATA?"
    Mirant el manual de la placa: indica per a cada ranura si és PCIe (NVMe), SATA o totes dues.

??? question "Què és el TDP?"
    La potència tèrmica que el sistema de refrigeració ha de dissipar per a un funcionament sostingut de la CPU.

??? question "Per què es fa la primera arrencada amb el mínim de components?"
    Per aïllar errors: si no arrenca amb CPU, una RAM i vídeo, el problema és en aquests elements o en la placa.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1a* Identifica i caracteritza els dispositius que constitueixen els blocs funcionals d'un equip microinformàtic, incloent-hi plataformes x86-64 i ARM actuals. | 1 |
| 1b Descriu la funció dels elements físics i lògics que intervenen en el procés de posada en marxa d'un equip. | 3, 4 |
| 1c* Analitza l'arquitectura general d'un equip i els mecanismes de connexió entre dispositius (PCIe, M.2/NVMe, USB4/Thunderbolt, SATA). | 2 |
| 1h Classifica els dispositius perifèrics i els seus mecanismes de comunicació. | 5 |
| 1i* Utilitza protocols estàndard de comunicació sense fils entre dispositius i en valora els riscos de seguretat. | 6 |
| 1j* Interpreta documentació professional en llengua anglesa. | 4, 7 |
