# 1. Configuració d'equips i perifèrics: arquitectura d'ordinadors

!!! abstract "Resultat d'aprenentatge"
    **RA1.** Configura equips microinformàtics, components i perifèrics, analitzant-ne les seves característiques i la relació amb el conjunt.

    A la pràctica: Guia del laboratori · [A2](../a2-muntatge.md) i [A3](../a3-firmware-diagnosi.md).

## 1.1 Esquema i estructura d'un ordinador

Gairebé tots els ordinadors segueixen l'**arquitectura de Von Neumann** (1945): les instruccions i les dades són a la **mateixa memòria**, i un processador les va llegint i executant.

```text
             ┌──────────────┐
 Entrada ──► │     CPU      │ ──► Sortida
             └──────┬───────┘
                    │ busos
             ┌──────┴───────┐
             │   Memòria    │
             └──────┬───────┘
                    │
             Emmagatzematge
```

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
