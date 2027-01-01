# 1. Configuració d'equips i perifèrics: arquitectura d'ordinadors

!!! abstract "Resultat d'aprenentatge"
    **RA1.** Configura equips microinformàtics, components i perifèrics, analitzant-ne les seves característiques i la relació amb el conjunt.

    A la pràctica: Guia del laboratori · [A2](../a2-muntatge.md) i [A3](../a3-firmware-diagnosi.md).

## 1.1 Esquema i estructura d'un ordinador

Gairebé tots els ordinadors segueixen l'**arquitectura de Von Neumann** (1945): les instruccions i les dades són a la **mateixa memòria**, i un processador les va llegint i executant.

[![La CPU al centre, amb la memòria, la gràfica i l'NVMe directes, i la resta a través del xipset](../assets/images/blocs-ordinador.svg){ width="800" loading=lazy }](../assets/images/blocs-ordinador.svg)

L'**arquitectura Harvard** separa la memòria d'instruccions i la de dades. Els processadors actuals combinen totes dues idees: memòria principal comuna, però memòria cau L1 separada.

### Unitats de mesura

| Unitat | Mesura | Compte amb |
| --- | --- | --- |
| **bit / byte** | 1 byte = 8 bits | b i B no són el mateix |
| **kB, MB, GB, TB** | Potències de 10 | Els fabricants de discos |
| **KiB, MiB, GiB, TiB** | Potències de 2 | La memòria i alguns sistemes operatius |
| **GHz** | Milers de milions de cicles per segon | No serveix per comparar models diferents |
| **MB/s i Mbit/s** | Velocitat | 100 Mbit/s són 12,5 MB/s |

Per això un disc d'1 TB surt com a 931 GiB: són els mateixos bytes.

## 1.2 Elements funcionals i subsistemes

| Subsistema | Funció | Components |
| --- | --- | --- |
| **Procés** | Executar instruccions | CPU, GPU |
| **Memòria** | Guardar el que s'està fent servir | Cau, RAM |
| **Emmagatzematge** | Guardar de manera permanent | SSD, HDD |
| **Entrada i sortida** | Comunicar amb l'exterior | Teclat, pantalla, xarxa |
| **Interconnexió** | Unir-ho tot | Placa base, busos |
| **Alimentació i refrigeració** | Donar energia i treure calor | Font, dissipador, ventiladors |

### La jerarquia de memòria

[![Si la memòria cau trigués un segon, la RAM trigaria gairebé dos minuts i un disc dur, quatre mesos](../assets/images/jerarquia-memoria.svg){ width="800" loading=lazy }](../assets/images/jerarquia-memoria.svg)

Com més ràpida, més cara i més petita:

| Nivell | Temps aproximat | Mida habitual |
| --- | --- | --- |
| Registres | Menys d'1 ns | Bytes |
| Cau L1, L2 i L3 | 1–40 ns | De KB a desenes de MB |
| **RAM** | Prop de 100 ns | 8–64 GB |
| SSD NVMe | Desenes de µs | Centenars de GB a TB |
| Disc dur | Uns 10 ms | Diversos TB |

Quan falta RAM, el sistema fa servir el disc (**intercanvi** o *swap*), i tot va molt més lent.

## 1.3 Composició d'un sistema informàtic: la unitat central de procés, la memòria, el subsistema d'E/S, tipus d'arquitectura de bus, interfícies

### La unitat central de procés

| Part | Funció |
| --- | --- |
| **Unitat de control** | Llegeix i coordina |
| **Unitat aritmeticològica** (ALU) | Calcula i compara |
| **Registres** | Desen el que s'està operant |
| **Memòria cau** | Evita anar a la RAM |

Cada instrucció passa per un **cicle**: cercar, descodificar, executar i desar. La **segmentació** (*pipeline*) comença una instrucció abans d'acabar l'anterior.

| Característica | Què vol dir |
| --- | --- |
| **Nuclis** | Processadors complets dins del xip |
| **Fils** | Tasques que cada nucli pot alternar (SMT) |
| **Freqüència** | Cicles per segon |
| **TDP** | Calor que cal dissipar, en watts |
| **Joc d'instruccions** | x86-64 (Intel, AMD) o ARM |
| **Extensions** | Virtualització (VT-x, AMD-V), vectorials (AVX) |

Alguns processadors barregen nuclis de **rendiment** i d'**eficiència**.

### La memòria

| | RAM | ROM / flaix |
| --- | --- | --- |
| Sense corrent | S'esborra | Es manté |
| Ús | Programes en marxa | Microprogramari |

- **DRAM**: la memòria principal. S'ha de refrescar contínuament.
- **SRAM**: més ràpida i cara, per a la cau.
- **DDR4 i DDR5** no són compatibles entre elles: la ranura és diferent.
- **Doble canal**: dos mòduls iguals doblen l'amplada de banda.
- **ECC**: detecta i corregeix errors; és habitual en servidors.

### El subsistema d'entrada i sortida

Maneres de comunicar un dispositiu amb la CPU:

| Mètode | Com | Cost per a la CPU |
| --- | --- | --- |
| **Sondeig** | La CPU pregunta contínuament | Alt |
| **Interrupcions** (IRQ) | El dispositiu avisa | Baix |
| **DMA** | El dispositiu escriu directament a la memòria | Molt baix |

### Busos i interfícies

Un **bus** és un camí de comunicació. Porta **dades**, **adreces** i **control**. Els antics eren **paral·lels**; els actuals són **sèrie**, amb diversos carrils.

**PCI Express** fa servir carrils (x1, x4, x16) i cada versió dobla la velocitat de l'anterior:

| Versió | Per carril, aproximadament |
| --- | --- |
| 3.0 | 1 GB/s |
| 4.0 | 2 GB/s |
| 5.0 | 4 GB/s |

Les versions són compatibles: es treballa a la velocitat del més lent.

| Interfície | Ús |
| --- | --- |
| **SATA** | Discos, fins a 600 MB/s |
| **M.2** | Format de ranura: pot ser SATA o **NVMe** |
| **USB** | Perifèrics |
| **HDMI, DisplayPort** | Vídeo |
| **Ethernet (RJ45)** | Xarxa |

## 1.4 Components d'integració per assemblar equips informàtics

El currículum hi inclou xassís, alimentació i refrigeració, placa base, processadors i memòries, emmagatzematge, controladores, perifèrics, adaptadors, interconnexió, seqüència d'arrencada, instal·lació de dispositius i normes de seguretat.

### Xassís, alimentació i refrigeració

| Format de placa | Mida |
| --- | --- |
| **ATX** | 305 × 244 mm |
| **Micro-ATX** | 244 × 244 mm |
| **Mini-ITX** | 170 × 170 mm |

La **font** transforma el corrent altern en continu (12, 5 i 3,3 V). Es tria per:

- **Potència**: suma dels components i un marge del 20 al 30 %.
- **Eficiència**: certificació 80 PLUS.
- **Proteccions**: sobretensió, sobrecàrrega i curtcircuit.

La **refrigeració** pot ser per aire o líquida. Entre el processador i el dissipador hi va **pasta tèrmica**. El flux d'aire ha d'entrar per davant i sortir per darrere i per dalt.

### Placa base

Uneix tots els components. Té **sòcol**, **ranures de memòria**, **ranures PCIe**, connectors i **xipset**, que gestiona les connexions que la CPU no porta integrades. La placa decideix quins processadors i quina memòria es poden posar.

### Dispositius d'emmagatzematge

| | HDD | SSD SATA | SSD NVMe |
| --- | --- | --- | --- |
| Funciona amb | Plats i capçals | Memòria flaix | Memòria flaix per PCIe |
| Velocitat seqüencial | 150–250 MB/s | Uns 550 MB/s | 3 000 MB/s o més |
| Cops | Sensible | Resistent | Resistent |
| Preu per TB | El més baix | Mitjà | Mitjà |

Els SSD es desgasten en **escriure**; la seva durada s'indica en **TBW**. L'ordre **TRIM** els ajuda a mantenir el rendiment.

### Controladores i adaptadors

Una **controladora** tradueix entre el dispositiu i el bus. Pot ser integrada o en una targeta: gràfica, xarxa, so o RAID.

### Mecanismes i tècniques d'interconnexió

- Els connectors tenen **una sola posició**: si no entra, no es força.
- El processador es col·loca sense pressió (ZIF).
- La memòria encaixa amb un clic a cada extrem.
- Els cables del panell frontal segueixen el manual de la placa.

### Ordre de muntatge

1. Placa sobre una superfície aïllant: processador, dissipador, memòria i M.2.
2. **Prova** fora de la caixa.
3. Font i placa a la caixa, amb els separadors al seu lloc.
4. Discos i targetes.
5. Cables d'alimentació i del panell.
6. Revisió i primera arrencada.

### Seqüència d'arrencada d'un equip

```text
corrent ──► microprogramari ──► POST ──► dispositiu d'arrencada ──► carregador ──► nucli
```

1. La font confirma que les tensions són correctes.
2. La CPU executa el **microprogramari** (UEFI).
3. El **POST** comprova memòria, gràfica i dispositius.
4. Se segueix l'**ordre d'arrencada** configurat.
5. S'executa el **carregador** i aquest carrega el sistema.

### Instal·lació i configuració de dispositius

El sistema reconeix el dispositiu pels identificadors de fabricant i de producte, i hi associa un **controlador** (*driver*). Primer es prova el del sistema; si no funciona bé, el del **fabricant**.

### Normes de seguretat

- Equip **desconnectat** de la xarxa elèctrica.
- Descàrrega electrostàtica: polsera connectada a massa.
- Agafar les plaques per les vores.
- La font **no s'obre**: els condensadors conserven càrrega.

## 1.5 Configuració i verificació d'equips

### Triar segons l'ús

| Ús | Prioritat |
| --- | --- |
| Oficina | SSD, 16 GB de RAM, silenci |
| Virtualització | Nuclis i molta RAM |
| Edició de vídeo | GPU, RAM i disc ràpid |
| Servidor | ECC, redundància, gestió remota |

Un equip va a la velocitat del seu **coll d'ampolla**. Canviar el processador no ajuda si el problema és el disc.

### Avaluar prestacions

| Tipus de prova | Exemple |
| --- | --- |
| **Sintètica** | Càlcul de CPU, velocitat del disc |
| **Real** | Temps d'exportar un vídeo |
| **D'estrès** | Una hora al màxim, mirant temperatures |

Es canvia **una sola cosa** cada vegada, es repeteix la mesura i s'apunten les condicions.

## 1.6 Programari encastat de configuració d'un equip

El **microprogramari** és el programa gravat a la placa que inicia l'equip.

| | BIOS | **UEFI** |
| --- | --- | --- |
| Particions | MBR | GPT |
| Disc d'arrencada | Fins a 2 TiB | Molt més |
| Interfície | Text | Gràfica, ratolí, xarxa |
| Seguretat | — | **Secure Boot** |

| Opció | Funció |
| --- | --- |
| Ordre d'arrencada | Des d'on s'inicia |
| **Secure Boot** | Només executa carregadors signats |
| **TPM** | Xip que desa claus; el fa servir BitLocker |
| Virtualització | Activa VT-x o AMD-V |
| XMP o EXPO | Memòria a la velocitat anunciada |
| Contrasenya | Impedeix canviar la configuració |
| Gestió d'energia | Encesa per xarxa (*Wake on LAN*) |

**Actualitzar-lo** corregeix errors i vulnerabilitats, però és delicat: cal el fitxer exacte del model, corrent estable i no interrompre'l.

## 1.7 Revisió i diagnòstic

### Mètode

1. **Escoltar**: què passa, des de quan, què s'ha canviat?
2. **Reproduir** la fallada.
3. Començar pel més **senzill i probable**: cables, corrent.
4. Fer **una hipòtesi** i provar-la.
5. Canviar **una cosa** cada vegada.
6. **Verificar** i **documentar**.

### Avaries habituals

| Símptoma | Causes probables |
| --- | --- |
| No fa res | Font, interruptor, cable |
| Engega però no hi ha imatge | Memòria mal posada, gràfica |
| Xiulets o codis | Els descriu el manual de la placa |
| S'apaga sola | Temperatura, font |
| Pantalla blava o bloquejos | Memòria, controlador, disc |
| Molt lent | Disc que falla, poca memòria |
| Perd la data | Pila CMOS |
| Sorolls del disc | Avaria imminent: **copiar les dades ara** |

### Eines

| Eina | Comprova |
| --- | --- |
| MemTest86+ | Memòria |
| SMART (`smartctl`) | Salut del disc |
| Monitor de temperatures | Refrigeració |
| Multímetre o provador de fonts | Tensions |
| Registres del sistema | Errors anteriors |

La prova de **substitució** és la més fiable: posar un component que se sap que funciona.

## 1.8 Tècniques de connexió i comunicació

| | Sèrie | Paral·lela |
| --- | --- | --- |
| Envia | Un bit darrere l'altre | Diversos alhora |
| Distància | Més llarga | Curta |
| Avui | Gairebé tot: USB, SATA, PCIe | En desús |

| Sentit | Exemple |
| --- | --- |
| **Símplex** | Un sol sentit: un sensor que només envia |
| **Semidúplex** | Tots dos, per torns: Wi-Fi, ràdio |
| **Dúplex** | Tots dos alhora: Ethernet actual |

La comunicació pot ser **síncrona**, amb un rellotge comú, o **asíncrona**, amb marques d'inici i final.

### USB

| Nom comercial | Velocitat |
| --- | --- |
| USB 2.0 | 480 Mbit/s |
| USB 5 Gbps (3.0) | 5 Gbit/s |
| USB 10 Gbps | 10 Gbit/s |
| USB4 | 20, 40 o 80 Gbit/s |

**USB-C** és la **forma** del connector, no la velocitat: un cable amb USB-C pot ser només USB 2.0.

## 1.9 Comunicacions entre sistemes informàtics

| Mitjà | Abast | Ús |
| --- | --- | --- |
| **Ethernet** (coure) | 100 m | Xarxa local |
| **Fibra òptica** | Quilòmetres | Entre edificis, CPD |
| **Wi-Fi** | Desenes de metres | Mòbils i portàtils |
| **Bluetooth** | Uns 10 m | Perifèrics |
| **NFC** | Centímetres | Pagaments, identificació |
| **4G i 5G** | Quilòmetres | Mobilitat |

### Protocols sense fils entre dispositius

| | Wi-Fi | Bluetooth |
| --- | --- | --- |
| Pensat per a | Xarxa i Internet | Substituir cables curts |
| Consum | Alt | Baix, i molt baix a BLE |
| Bandes | 2,4, 5 i 6 GHz | 2,4 GHz |
| Connexió | Autenticació a la xarxa | **Aparellament** |

La banda de **2,4 GHz** arriba més lluny i travessa millor les parets, però és plena d'interferències. La de **5 GHz** i la de **6 GHz** són més ràpides i de menys abast.

## 1.10 Connexió a xarxes

Per connectar un equip cal una **targeta de xarxa** amb una adreça física (**MAC**, 48 bits) i una configuració IP:

| Paràmetre | Funció |
| --- | --- |
| Adreça IP | Identifica l'equip |
| Màscara | Diu quina part és la xarxa |
| Passarel·la | Per sortir a altres xarxes |
| DNS | Tradueix noms a adreces |

Normalment ho dona un servidor **DHCP**. Una adreça que comença per **169.254** indica que no l'ha trobat.

Comprovació per passos: llum de l'enllaç → adreça → passarel·la → Internet → noms.

```bash title="Linux"
ip address
ping -c 3 192.168.1.1
```

```powershell title="Windows"
ipconfig /all
Test-NetConnection example.com
```

El detall de les xarxes es fa a 2n, a 0370.

## Complements

### Perifèrics

| Tipus | Exemples |
| --- | --- |
| **Entrada** | Teclat, ratolí, escàner, micròfon |
| **Sortida** | Monitor, impressora, altaveus |
| **Entrada i sortida** | Pantalla tàctil, multifunció, targeta de xarxa |
| **Emmagatzematge** | Disc extern, memòria USB |

| Impressora | A favor | En contra |
| --- | --- | --- |
| **Làser** | Ràpida, cost per pàgina baix | Pitjor en fotografia |
| **Injecció de tinta** | Color i fotografia | La tinta s'asseca |
| **Tèrmica** | Sense tinta: tiquets i etiquetes | S'esborra amb el temps |

En un monitor importen la **resolució**, la **mida**, la **freqüència** (Hz), el **tipus de panell** (IPS, VA, OLED) i l'ergonomia.

## Aprofundiment

### La jerarquia de memòria, cronometrada

Un petit programa llegeix dades en ordre aleatori dins de blocs cada cop més grans. Temps per lectura (mesures reals en un servidor):

| Mida del bloc | On cap | Temps per lectura |
| --- | --- | --- |
| 16 KB | Cau L1 | **1,9 ns** |
| 256 KB | Cau L2 | 5,2 ns |
| 4 MB | Entre L2 i L3 | 33 ns |
| 32 MB | L3 | 118 ns |
| 256 MB | L3 i RAM | 133 ns |

Entre la primera fila i l'última hi ha un factor de **70**. El processador és el mateix: el que canvia és d'on treu les dades.

I es nota en programes normals. Sumar una taula de 6 000 × 6 000 nombres:

| Manera de recórrer-la | Temps |
| --- | --- |
| Per files (dades seguides) | 0,025 s |
| Per columnes (saltant) | 0,310 s |

El mateix càlcul, **12 vegades** més lent. En llegir una dada, la CPU porta també les veïnes: si les fem servir, ja són a la cau.

### Més nuclis, més velocitat?

La mateixa prova de càlcul en un equip de **dos** nuclis:

| Processos alhora | Operacions per segon |
| --- | --- |
| 1 | 2 267 |
| 2 | 4 484 |
| 4 | 4 483 |

Amb dos processos va el doble de ràpid. Amb quatre, **igual**: s'han de repartir els mateixos dos nuclis.

A més, no tota la feina es pot repartir. Si el 20 % d'una tasca només es pot fer en ordre, el màxim guany és (**llei d'Amdahl**):

| Nuclis | 2 | 4 | 8 | 16 | Infinits |
| --- | --- | --- | --- | --- | --- |
| Velocitat | ×1,7 | ×2,5 | ×3,3 | ×4 | **×5** |

Per això, per a feina d'oficina, sis nuclis ràpids van millor que setze de lents.

### Seqüencial i aleatori: per què un SSD es nota tant

Prova amb `fio` en un disc virtual d'un servidor:

| Prova | Velocitat | Operacions per segon (IOPS) |
| --- | --- | --- |
| Lectura seqüencial, blocs d'1 MB | 4 530 MB/s | 4 300 |
| Lectura aleatòria de 4 KB, d'una en una | **114 MB/s** | 28 000 |
| Lectura aleatòria de 4 KB, 32 alhora | 893 MB/s | 218 000 |

El mateix disc fa 4 530 o 114 MB/s segons **com** se li demana. La publicitat sempre posa la primera xifra; engegar el sistema i obrir programes s'assembla a la segona.

Un disc dur, amb uns 10 ms per moviment, fa unes **100** operacions aleatòries per segon. Per això, canviar-lo per un SSD és la millora que més es nota en un equip vell.

### Triar la font

| Component | Consum màxim aproximat |
| --- | --- |
| Processador | 150 W |
| Gràfica | 220 W |
| Placa, memòria, discos i ventiladors | 85 W |
| **Total** | **455 W** |

455 × 1,25 = 569 W → es tria una de **600 o 650 W**. Una de 1 000 W no farà anar millor l'equip.

L'eficiència també compta si l'equip no s'apaga mai. Per donar 300 W als components:

- amb un 85 % d'eficiència, agafa 353 W de l'endoll;
- amb un 92 %, 326 W.

Són 27 W de diferència: 235 kWh a l'any, uns **42 €** a 0,18 €/kWh.

### Llegir una fitxa tècnica

> *Portàtil 14", 16 GB DDR5-5600 (1×16), SSD 512 GB NVMe PCIe 4.0 x4, USB-C 10 Gbps amb DP i PD 65 W*

| Dada | Què vol dir de debò |
| --- | --- |
| 16 GB **1×16** | Un sol mòdul: **un canal**. 5 600 × 8 = 44,8 GB/s; amb dos mòduls, 89,6. Hi ha lloc per ampliar? |
| PCIe 4.0 **x4** | Fins a uns 8 GB/s. En una ranura 3.0, la meitat |
| USB-C **10 Gbps** | 1,25 GB/s com a màxim |
| **DP** | Es pot connectar un monitor |
| **PD** 65 W | Es carrega per aquest port |
| *(No ho diu)* | Pantalla, bateria, RAM soldada? Cal preguntar-ho |

Des del 28 d'abril de 2026, els portàtils nous que es venen a la UE han de poder carregar-se per **USB-C**, com ja passava amb els mòbils.

### Diagnosticar com un arbre

```text
Prems el botó
├─ No passa res ──► endoll, interruptor de la font, cable del botó, font
└─ Giren els ventiladors
   ├─ No hi ha imatge ──► cable i monitor → memòria (un mòdul) → gràfica
   └─ Hi ha imatge
      ├─ No troba el sistema ──► surt el disc a la UEFI? ordre d'arrencada
      └─ Arrenca
         ├─ Es penja calent ──► temperatures, ventilador, pasta
         └─ Es penja a l'atzar ──► memòria, disc (SMART), controladors
```

Cada pregunta **descarta la meitat** de les causes. Canviar peces a l'atzar surt car i no ensenya res.

### Interpretar SMART

Exemple de sortida de `smartctl -A`:

```text
  5 Reallocated_Sector_Ct    …   48
197 Current_Pending_Sector   …   16
199 UDMA_CRC_Error_Count     …  210
```

| Atribut | Significat | Què fer |
| --- | --- | --- |
| **5** Reassignats | Sectors dolents ja substituïts | Vigilar; si **creix**, canviar el disc |
| **197** Pendents | Sectors que no es poden llegir | **Copiar les dades avui** |
| **199** Errors CRC | Falla la comunicació | Sovint és el **cable**, no el disc |

Un disc pot morir sense cap avís SMART. SMART correcte no substitueix la còpia.

## Exercicis resolts

??? example "1. Bits i bytes"
    Una connexió de 600 Mbit/s baixa un joc de 90 GB. Quant triga, com a mínim?

    600 / 8 = 75 MB/s. 90 000 MB / 75 = 1 200 s: **20 minuts**. L'error habitual és dividir 90 GB entre 600 i dir que són dos minuts i mig.

??? example "2. Compatibilitat"
    Vols posar en una placa Micro-ATX amb sòcol AM5: un processador AM4, dos mòduls DDR4 i un SSD M.2 SATA. Què falla?

    El **processador** (sòcol diferent) i la **memòria** (AM5 només admet DDR5). L'SSD depèn: moltes ranures M.2 modernes només són NVMe, i cal mirar el manual. Una caixa ATX, en canvi, sí que admet una placa Micro-ATX.

??? example "3. On és el coll d'ampolla?"
    Un PC per editar vídeo exporta a 40 % de CPU, 98 % de GPU i 20 % de disc. Una altra persona, amb el mateix PC, té la CPU al 15 %, 7,8 de 8 GB de RAM ocupats i el disc al 100 %. Què canviaries a cada un?

    Al primer, la **gràfica**. Al segon, **més RAM**: el disc va al màxim perquè s'hi fa intercanvi. El disc és el símptoma, no la causa. Mateix equip, solucions diferents.

??? example "4. El pressupost de l'oficina"
    Per a un PC d'administració, amb 600 €, un comercial ofereix: gràfica dedicada i disc dur de 2 TB, o gràfica integrada i SSD de 512 GB amb 16 GB de RAM. Quin tries?

    El segon. Ofimàtica i web no fan servir la gràfica dedicada, i l'SSD i la memòria es noten cada minut. Si calen 2 TB, els fitxers han d'anar al **servidor**, on hi ha còpia.

## Preguntes de repàs

??? question "Per què un disc d'1 TB surt com a 931 GiB?"
    El fabricant compta en potències de 10 i el sistema en potències de 2. Són els mateixos bytes.

??? question "Pots posar un mòdul DDR5 en una placa DDR4?"
    No. La ranura i les tensions són diferents.

??? question "Una ranura M.2 és sempre NVMe?"
    No. M.2 és el format; pot ser SATA, NVMe o totes dues coses. Ho diu el manual.

??? question "L'equip engega, giren els ventiladors i no hi ha imatge. Què proves primer?"
    Cable i entrada del monitor; després, treure i tornar a posar la memòria i provar amb un sol mòdul.

??? question "Per què el DMA descarrega la CPU?"
    Perquè el dispositiu escriu directament a la memòria i només avisa en acabar.

??? question "Un equip amb 4 GB de RAM va lent i el disc treballa sempre. Què hi passa?"
    Falta memòria i es fa servir l'intercanvi. Ampliar la RAM serà més útil que canviar la CPU.

??? question "Un equip té l'adreça 169.254.10.7. Què vol dir?"
    Que no ha rebut configuració del servidor DHCP.
