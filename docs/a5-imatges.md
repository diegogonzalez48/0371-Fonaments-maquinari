# A5 · Crear, desplegar i restaurar imatges

> **RA3.** Executa procediments per recuperar el programari bàsic d'un equip, analitzant-los i utilitzant
> imatges emmagatzemades a memòria auxiliar.

!!! abstract "A5 · Crear, desplegar i restaurar imatges (12 h, setmanes 16–21)"
    - **Pt5** Particions MBR i GPT, imatge i restauració local amb Clonezilla, maqueta generalitzada de Windows 11
      i d'Ubuntu, servidor FOG amb arrencada per xarxa i desplegament en unicast i multicast.
    - **Q5** Qüestionari d'imatges i desplegament.
    - **Pe2** Prova individual del RA2 i el RA3 (setmana 21).

!!! example "El cas"
    L'empresa ha comprat 10 equips iguals i els vol tenir preparats en una tarda, amb el mateix sistema, les
    mateixes aplicacions i la mateixa configuració. Instal·lar-los un a un trigaria un dia sencer.

## 1. Particions

| | MBR | GPT |
| --- | --- | --- |
| Mida màxima del disc | 2 TiB | Pràcticament il·limitada |
| Particions | 4 primàries (o 3 + extesa amb lògiques) | 128 |
| Firmware | BIOS / CSM | UEFI |
| Redundància | No | Còpia de la taula al final del disc |

Un disc d'arrencada UEFI necessita una **partició ESP** (EFI System Partition, FAT32, uns 100–500 MB) on hi ha
els carregadors `.efi`.

| Eina | Sistema |
| --- | --- |
| GParted | Live USB, gràfica |
| `diskpart` | Windows (WinPE, instal·lador) |
| `fdisk`, `parted`, `gdisk` | Linux |

```text
DISKPART> select disk 0
DISKPART> clean
DISKPART> convert gpt
DISKPART> create partition efi size=260
DISKPART> format quick fs=fat32 label=ESP
DISKPART> create partition primary
DISKPART> format quick fs=ntfs label=Windows
```

## 2. Imatges

Una **imatge** és la còpia d'un disc o d'una partició en un fitxer (o conjunt de fitxers) que es pot restaurar
en el mateix equip o en un altre.

| Tipus | Què copia |
| --- | --- |
| Sector a sector | Tots els sectors, també els buits (lenta, ocupa tot el disc) |
| Intel·ligent | Només els blocs ocupats del sistema de fitxers (Clonezilla amb Partclone) |
| De fitxers (WIM) | Fitxers, independent de la mida de la partició (format d'instal·lació de Windows) |
| De disc virtual | qcow2, VDI, VHDX (màquines virtuals) |

| Suport | Ús |
| --- | --- |
| Disc USB extern | Còpia i restauració local |
| Carpeta compartida (SMB, NFS, SSH) | Imatges centralitzades |
| Servidor d'imatges (FOG) | Desplegament massiu per xarxa |
| Llapis USB arrencable | Eines (Clonezilla, Rescuezilla, Ventoy) |

!!! tip "Integritat de les imatges"
    Una imatge corrompuda o manipulada es restaura igual de ràpid que una de bona. Calcula el resum SHA-256 en
    crear-la i comprova'l abans de restaurar-la (Clonezilla ho pot fer automàticament).

## 3. Instal·lació estàndard, preinstal·lació i maqueta

- **Instal·lació estàndard**: s'instal·la el sistema des del suport original a cada equip.
- **Preinstal·lació (OEM)**: el fabricant deixa el sistema instal·lat i l'usuari en fa la configuració inicial (OOBE) en engegar-lo.
- **Maqueta**: un equip de referència instal·lat i configurat, **generalitzat** (sense identificadors únics) i
  capturat com a imatge per desplegar-lo a molts equips.

### 3.1 Maqueta de Windows 11 amb Sysprep

1. Instal·la Windows i, a la pantalla de configuració inicial (OOBE), prem **Ctrl+Maj+F3**: l'equip entra en
   **mode auditoria** amb l'administrador integrat.
2. Instal·la aplicacions, actualitzacions i configuracions.
3. Generalitza i apaga:

```text
C:\Windows\System32\Sysprep\sysprep.exe /generalize /oobe /shutdown
```

`/generalize` elimina el SID de màquina i altres dades úniques; `/oobe` fa que el proper arrencada mostri la
configuració inicial. Un fitxer de respostes `unattend.xml` pot automatitzar l'OOBE.

!!! note "Eines de desplegament de Microsoft"
    El **Windows ADK** i **WinPE** continuen sent les eines bàsiques. El Microsoft Deployment Toolkit (MDT) està
    retirat des del gener de 2026; a l'empresa es fa servir Configuration Manager, Windows Autopilot o eines de
    tercers com FOG.

### 3.2 Ubuntu amb autoinstall

L'instal·lador d'Ubuntu Server i Desktop accepta un fitxer **autoinstall** (format cloud-init) que respon totes
les preguntes:

```yaml
#cloud-config
autoinstall:
  version: 1
  locale: ca_ES.UTF-8
  keyboard: {layout: es, variant: cat}
  identity:
    hostname: equip01
    username: tecnic
    password: "$6$...hash generat amb mkpasswd..."
  packages: [libreoffice, vlc]
  late-commands:
    - curtin in-target -- systemctl enable ssh
```

Per clonar Linux, buida l'identificador de màquina abans de capturar (`truncate -s0 /etc/machine-id`).

## 4. Opcions d'arrencada per desplegar

| Mètode | Com funciona |
| --- | --- |
| USB | Llapis amb Ventoy (diverses ISO al mateix llapis) |
| **PXE** | La targeta de xarxa demana una IP per DHCP; el DHCP li diu quin servidor (*next-server*, opció 66) i quin fitxer d'arrencada (*filename*, opció 67) ha de baixar per TFTP |
| **iPXE** | Carregador de xarxa més potent: arrenca per HTTP, té menús i scripts |
| Arrencada HTTP UEFI | El firmware baixa directament el carregador per HTTP(S) |
| netboot.xyz | Menú iPXE amb instal·ladors i eines de moltes distribucions |

!!! tip "Per aprofundir: Arrencada per xarxa segura"
    Què hi ha a sota de FOG, pas a pas: [el mapa de totes les variants](https://diegogonzalez48.github.io/NetBoot-Segur/l00-mapa/) i [com s'instal·la per xarxa](https://diegogonzalez48.github.io/NetBoot-Segur/l10-installar/) sense esborrar cap disc per error. És opcional. El seu servidor fa servir la mateixa xarxa que `fog01`: no poden repartir adreces tots dos alhora.

## 5. FOG Project

**FOG** és un servidor lliure de clonatge per xarxa: registra equips, captura imatges i les desplega en unicast
(un equip) o multicast (molts alhora amb un sol flux). Fa servir PXE/iPXE, TFTP, NFS i una interfície web.

```text
 Equip client ── DHCP (IP + next-server + filename) ──▶ servidor DHCP
      │
      ├── TFTP: ipxe.efi (UEFI) o undionly.kpxe (BIOS) ──▶ servidor FOG
      ├── Menú iPXE de FOG: registrar, capturar, desplegar
      └── NFS/HTTP: imatge ◀──────────────────────────────▶ /images del servidor FOG
```

Configuració del DHCP perquè els clients arrenquin FOG (ISC DHCP, en una xarxa aïllada):

```text
subnet 10.20.0.0 netmask 255.255.255.0 {
  range 10.20.0.100 10.20.0.200;
  option routers 10.20.0.1;
  next-server 10.20.0.10;                 # servidor FOG
  if option arch = 00:07 { filename "ipxe.efi"; }       # client UEFI x64
  else { filename "undionly.kpxe"; }                     # client BIOS
}
```

Flux de treball a FOG:

1. Instal·lar FOG en una VM Linux (Debian, Ubuntu o AlmaLinux) amb IP fixa.
2. Crear la definició d'imatge a la web (`http://IP/fog/`): sistema operatiu, tipus (disc sencer o particions).
3. Registrar l'equip de referència des del menú iPXE i assignar-li la imatge.
4. Crear una tasca de **captura** i reiniciar la maqueta per xarxa.
5. Registrar els equips destinació i crear una tasca de **desplegament** (unicast) o una sessió **multicast**.

!!! warning "Contrasenya per defecte"
    La interfície web de FOG s'instal·la amb un usuari i una contrasenya per defecte coneguts. Canvia-la el
    primer dia, encara que sigui un laboratori.

## 6. Restaurar des de diferents ubicacions

| Origen | Eina | Quan |
| --- | --- | --- |
| Disc USB local | Clonezilla / Rescuezilla | Un equip, sense xarxa |
| Carpeta de xarxa | Clonezilla (SMB, NFS, SSH) | Pocs equips |
| Servidor FOG, unicast | FOG | Equips concrets |
| Servidor FOG, multicast | FOG | Molts equips alhora |
| Partició de recuperació | Eina del fabricant | Tornar a l'estat de fàbrica |

## 7. Comprovació

**Pt5:** taules de particions (`lsblk -f`, `diskpart list partition`), imatge Clonezilla creada i restaurada
amb el resum SHA-256 comprovat, maqueta generalitzada (captura de Sysprep i de l'OOBE en arrencar un clon),
configuració del DHCP i de FOG, captura de la maqueta i desplegament a dues VM en unicast i en multicast, amb
el temps de cada desplegament.

## Autoavaluació

??? question "Per què cal generalitzar una maqueta de Windows abans de capturar-la?"
    Perquè cada equip ha de tenir el seu SID i identificadors únics; sense generalitzar, els clons serien
    idèntics i tindrien conflictes, per exemple en unir-se a un domini.

??? question "Què indiquen les opcions next-server i filename del DHCP?"
    L'adreça del servidor TFTP i el nom del fitxer d'arrencada que el client ha de baixar per arrencar per xarxa.

??? question "Quan és millor el multicast que l'unicast?"
    Quan es despleguen molts equips alhora: el servidor envia un sol flux que reben tots, en lloc d'una còpia per equip.

??? question "Per què les pràctiques de PXE es fan en una xarxa aïllada?"
    Perquè un segon servidor DHCP a la xarxa de l'aula podria donar adreces errònies o fer arrencar per xarxa
    equips que no toca.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 3a Identifica els suports de memòria auxiliar adequats per l'emmagatzematge i la restauració d'imatges de programari. | 2 |
| 3b* Reconeix la diferència entre una instal·lació estàndard i una preinstal·lació o imatge, i prepara una maqueta generalitzada. | 3 |
| 3c* Identifica i prova les diferents seqüències d'arrencada configurables en un equip (UEFI, USB, PXE, HTTP). | 4 |
| 3d* Utilitza eines per la partició del disc amb esquemes MBR i GPT. | 1 |
| 3e Empra diferents utilitats i suports per realitzar imatges. | 2, 5 |
| 3f* Restaura imatges des de diferents ubicacions: local, xarxa en unicast i en multicast. | 5, 6 |
| 3g* Verifica la integritat de les imatges abans de restaurar-les. | 2 |
