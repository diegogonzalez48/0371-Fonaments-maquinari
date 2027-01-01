# 3. Creació d'imatges de programari. Suport del programari bàsic d'un sistema

!!! abstract "Resultat d'aprenentatge"
    **RA3.** Executa procediments per recuperar el programari bàsic d'un equip, analitzant-los i utilitzant imatges emmagatzemades a memòria auxiliar.

    A la pràctica: [Guia del laboratori · A5](../a5-imatges.md).

## 3.1 Partició de disc

Una **partició** és una part del disc que el sistema tracta com una unitat independent. Un disc nou, per fer-lo servir, passa per tres passos:

```text
taula de particions ──► particions ──► sistema de fitxers (formatar)
```

### MBR i GPT

[![MBR té una sola taula i quatre primàries; GPT té una còpia de la taula al final del disc](../assets/images/mbr-gpt.svg){ width="800" loading=lazy }](../assets/images/mbr-gpt.svg)

| | **MBR** | **GPT** |
| --- | --- | --- |
| Mida màxima | 2 TiB (sectors de 512 bytes) | Pràcticament il·limitada |
| Particions | 4 primàries, o 3 i una d'estesa amb lògiques | 128 a Windows |
| Còpia de seguretat de la taula | No | Sí, al final del disc |
| Arrencada | BIOS | **UEFI** |

Avui es fa servir **GPT**, tret d'equips molt antics.

### Particions habituals

| Windows (UEFI) | Linux (UEFI) |
| --- | --- |
| **EFI** (ESP), FAT32: carregador | **EFI** (ESP), FAT32 |
| **MSR**, reservada | `/boot` |
| Sistema (C:), NTFS | `/`, ext4 o XFS |
| **Recuperació** | `/home`, intercanvi |

Separar **sistema i dades** permet reinstal·lar sense tocar els fitxers. **No** és una còpia de seguretat: si el disc falla, es perden totes dues.

### Sistemes de fitxers

| Sistema | Ús | Límit que s'ha de conèixer |
| --- | --- | --- |
| **FAT32** | USB, partició EFI | Fitxers de menys de 4 GiB |
| **exFAT** | USB i targetes entre sistemes | Sense permisos |
| **NTFS** | Windows | Permisos, xifratge |
| **ext4** | Linux | Registre de canvis (*journaling*) |
| **XFS** | Linux, AlmaLinux | Es pot ampliar, no reduir |

### Eines

| Eina | Sistema |
| --- | --- |
| Administració de discos, `diskpart` | Windows |
| `parted`, `fdisk`, `gdisk`, `lsblk` | Linux |
| GParted | Gràfica, també des d'USB |

!!! danger "Comprova el disc tres vegades"
    `diskpart clean` o escriure a `/dev/sda` equivocat ho esborra tot sense preguntar. Mira la mida i el model abans.

## 3.2 Imatges de suport

Una **imatge** és un fitxer amb el contingut complet d'un disc o partició, a punt per restaurar-lo.

### Tres maneres de tenir un equip a punt

| | Instal·lació estàndard | Preinstal·lació desatesa | Imatge |
| --- | --- | --- | --- |
| Com | Seguint l'assistent | Un fitxer de respostes contesta | Es bolca tot de cop |
| Temps per equip | Llarg | Mitjà | Curt |
| Resultats iguals | No sempre | Sí | Sí |
| Aplicacions | Després | Amb guions | Incloses |
| Canviar alguna cosa | — | Editar el fitxer | Refer la imatge |

### Tipus

| Tipus | Què copia | Notes |
| --- | --- | --- |
| **Per sectors** (en brut) | Tot, també l'espai buit | Gran; serveix per a anàlisi forense |
| **Per blocs usats** | Només els que tenen dades | La més habitual en desplegament |
| **Per fitxers** (WIM) | Els fitxers, sense repetir | Independent de la mida del disc |
| **Suport d'instal·lació** (ISO) | Un disc òptic | Per instal·lar |

### Suports

| Suport | A favor | En contra |
| --- | --- | --- |
| **USB o SSD extern** | Ràpid i portàtil | Un equip cada vegada |
| **Partició de recuperació** | Sempre a mà | Si falla el disc, es perd |
| **Servidor de xarxa** | Molts equips alhora | Depèn de la xarxa |
| **Núvol** | Des de qualsevol lloc | Lent amb imatges grans |
| **DVD** | No es pot modificar | Petit i lent |

En triar-lo es mira capacitat, velocitat, quants equips, seguretat i durada.

## 3.3 Opcions d'arrencada d'un sistema

El microprogramari prova els dispositius en l'**ordre configurat**, i s'atura al primer que pot arrencar.

| Opció | Quan |
| --- | --- |
| **Disc intern** | Ús normal |
| **USB** | Instal·lar o reparar |
| **Xarxa (PXE)** | Desplegar molts equips |
| **Xarxa HTTP** (UEFI) | Com PXE, amb HTTP |
| **DVD** | Equips antics |

Sense canviar l'ordre permanent, una tecla obre el **menú d'arrencada** (**F12**, **F8**, **F9** o **Esc**, segons el fabricant).

### Arrencada per xarxa (PXE)

```text
client ──DHCP──► adreça + on és el servidor d'arrencada
client ──TFTP──► baixa el carregador
client ──HTTP o NFS──► baixa el sistema de desplegament
```

Cal un servidor DHCP que ho indiqui, un servidor TFTP i que la targeta ho admeti. Es fa en una **xarxa aïllada**: un segon servidor DHCP a la xarxa del centre deixaria equips sense connexió.

### Secure Boot

Només deixa executar carregadors **signats**. Si una eina de clonació no arrenca, pot ser per això. Desactivar-lo és una solució **temporal**; després s'ha de tornar a activar. Amb **BitLocker**, cal tenir la **clau de recuperació** abans de tocar res.

### Diversos sistemes

Amb **arrencada dual**, un carregador com GRUB pregunta quin sistema es vol. Avui, sovint és més pràctica una màquina virtual.

### Modes de recuperació

| Mode | Fa |
| --- | --- |
| **Mode segur** (Windows) | Controladors mínims |
| **Entorn de recuperació** (WinRE) | Reparar, restaurar, consola |
| **Mode de rescat** (Linux) | Consola amb pocs serveis |
| **Sistema autònom** (*live USB*) | Tot un sistema sense tocar el disc |

## 3.4 Creació d'imatges

### L'equip de referència

1. Instal·lar el sistema i **actualitzar-lo**.
2. Posar-hi les aplicacions comunes i configurar-les.
3. **Treure** el que no ha d'anar a tots: usuaris, historials, claus, llicències individuals.
4. **Generalitzar**.
5. **Capturar** des d'un altre sistema: el disc no pot estar en ús.
6. Calcular el **resum** i anotar la versió.
7. **Provar-la** en un equip diferent.

### Generalitzar

Una instal·lació té dades **úniques**: nom, identificador de seguretat, claus. Clonar-la tal qual fa equips «repetits» que donen problemes al domini i amb les actualitzacions.

| Sistema | Com |
| --- | --- |
| **Windows** | `sysprep /generalize /oobe /shutdown` |
| **Linux** | Buidar `/etc/machine-id`, esborrar les claus d'SSH del servidor i el nom |

### Imatge gruixuda o prima

| | Gruixuda | Prima |
| --- | --- | --- |
| Conté | Sistema i totes les aplicacions | Només el sistema |
| Desplegar | Ràpid | Cal instal·lar després |
| Mantenir | Refer-la per cada canvi | Fàcil |

### Eines

| Eina | Ús |
| --- | --- |
| **Clonezilla** | Un equip o uns quants |
| **FOG Project** | Aula sencera, per xarxa |
| **DISM** | Imatges WIM de Windows |
| **`dd`** | Còpia per sectors a Linux |

```bash title="Imatge d'una partició i el seu resum"
sudo partclone.ext4 -c -s /dev/sdb2 -o /imatges/aula3.img
sha256sum /imatges/aula3.img > /imatges/aula3.img.sha256
```

### Comprimir

La compressió estalvia espai i temps de xarxa, a canvi de CPU. **zstd** sol ser el millor equilibri.

## 3.5 Recuperació d'imatges

### Abans de restaurar

!!! danger "Restaurar esborra el disc"
    Salva primer les dades de l'usuari i **comprova** que la còpia s'obre.

1. Comprovar el resum de la imatge.
2. Mirar que el disc de destinació sigui **igual o més gran** (o que l'eina pugui reduir).
3. Mateix mode d'arrencada: UEFI amb GPT.
4. Restaurar.
5. Ajustar la mida de les particions.
6. Personalitzar: nom, domini, llicència.
7. Instal·lar controladors i actualitzacions.
8. Provar.

### Des d'on

| Origen | Com |
| --- | --- |
| **USB** | Clonezilla amb la imatge al mateix disc o en un altre |
| **Xarxa, un equip** | *Unicast* |
| **Xarxa, molts** | ***Multicast***: s'envia una sola vegada per a tots |
| **Partició de recuperació** | Des del menú del fabricant |

Amb *multicast*, trenta equips triguen gairebé el mateix que un, però tots van al ritme del més lent.

### Problemes habituals

| Símptoma | Causa probable |
| --- | --- |
| No arrenca | UEFI i BIOS barrejats, o ordre d'arrencada |
| Pantalla blava en iniciar | Controlador del disc diferent (AHCI, RAID, NVMe) |
| Demana la clau de BitLocker | Ha canviat el TPM o l'arrencada |
| Sobra espai al disc | Cal ampliar la partició |
| Dos equips amb conflictes | No s'havia generalitzat |

### Recuperar o reinstal·lar

| Situació | Millor |
| --- | --- |
| Aula amb 30 equips iguals | Imatge |
| Un equip diferent dels altres | Instal·lació desatesa |
| Sospita de programari maliciós | Imatge **neta** coneguda, no reparar |
| Només falla un programa | Reparar-lo |

## Complements

### Mantenir les imatges

- Nom amb **data i versió**: `win11-aula-2027-01.wim`.
- Fer-ne una de nova cada pocs mesos: una imatge antiga necessita hores d'actualitzacions i, mentrestant, és **vulnerable**.
- Desar també com es va fer: qui, amb què i què inclou.
- Protegir-la: qui pot canviar la imatge, pot infectar tota l'aula.
- Comprovar que les **llicències** permeten clonar.

### Imatge i còpia de seguretat

| | Imatge de desplegament | Còpia de seguretat |
| --- | --- | --- |
| Objectiu | Tenir equips iguals | Recuperar **dades** |
| Conté dades d'usuari | No | Sí |
| Freqüència | Cada pocs mesos | Cada dia |

## Aprofundiment

### El límit de MBR, comprovat

Un disc de 4 TB amb taula MBR:

```text
The size of this disk is 4 TiB. DOS partition table format cannot be used on drives
for volumes larger than 2199023255040 bytes for 512-byte sectors. Use GPT.
g.img1   … 2T   Linux          ← es perd la meitat del disc
```

El mateix disc amb GPT, amb les particions que faria Windows:

```text
g.img1   512M   EFI System
g.img2    16M   Microsoft reserved
g.img3     4T   Microsoft basic data
```

D'on surt el 2 199 023 255 040? MBR desa la posició amb **32 bits**: 2³² sectors de 512 bytes = 2 TiB.

### GPT es pot reparar

S'esborra expressament el començament d'un disc de prova (els primers 34 sectors, on hi ha la taula):

```text
$ sgdisk -p disc.img
Caution: invalid main GPT header, but valid backup; regenerating main header from backup!
Main header: ERROR
Backup header: OK
```

La còpia que GPT desa **al final del disc** permet recuperar-la amb `gdisk` (menú `r`, opcions `b` i `c`, i desar amb `w`):

```text
No problems found.
   1   20.0 MiB   Sistema
   2   43.0 MiB   Dades
```

Les particions tornen a sortir i les dades no s'han tocat. Amb MBR, sense còpia, caldria una eina com TestDisk. En tots dos casos, primer es fa una **imatge** del disc i es treballa sobre la còpia.

### Tres maneres de copiar la mateixa partició

Partició de **2 GB** amb 123 MB ocupats (mides reals):

| Mètode | Mida |
| --- | --- |
| Per sectors (`dd`) | 2 147 MB |
| Per blocs usats (`partclone`) | 235 MB |
| Per blocs usats i comprimida amb zstd | **27 MB** |

Per a un desplegament, la tercera: 80 vegades menys. Per a una **anàlisi forense** o per recuperar fitxers esborrats, només serveix la primera, perquè les altres dues **ometen** l'espai lliure, que és on hi ha els esborrats.

### Quan el disc de destinació no té la mida justa

```text
Disc més petit:  Target partition size (1573 MB) is smaller than source (2148 MB).
Disc més gran:   2,0 GB visibles d'un disc de 3 GB
```

- En un de **més petit** no es deixa, tot i que només hi hagi 123 MB de dades. Cal **reduir** la partició abans de capturar. Truc: preparar la màquina de referència amb un disc petit.
- En un de **més gran** funciona, però sobra espai fins que s'amplia el sistema de fitxers (`resize2fs` a ext4; ampliar volum a Windows). Després, 2,9 GB. Eines com FOG i Clonezilla ho poden fer soles.

### WIM: desar una sola vegada el que es repeteix

Una carpeta de 163 MB que conté **dues còpies** del mateix:

| | Mida |
| --- | --- |
| Imatge WIM amb la carpeta | 22,3 MB |
| La mateixa, amb una **segona versió** que hi afegeix un programa | 22,9 MB |

Els fitxers repetits es desen una sola vegada, i dues imatges gairebé iguals al mateix fitxer costen poc més que una. Per això l'instal·lador de Windows porta Home, Pro i Education en un sol `install.wim`.

### Desplegar 30 equips: els números

Imatge de 25 GB per una xarxa d'1 Gbit/s (uns 110 MB/s reals):

| Mètode | Temps |
| --- | --- |
| Un USB, equip per equip, amb 15 minuts cadascun | 7,5 hores |
| Xarxa, *unicast*: 30 còpies que surten del mateix servidor | 30 × 25 000 / 110 = **114 minuts** |
| Xarxa, *multicast*: una sola còpia per a tots | **4 minuts** en teoria; a la pràctica, el ritme de l'equip més lent |

El límit de l'*unicast* és **la targeta del servidor**. Amb 10 Gbit/s també baixaria a uns 11 minuts, si el disc del servidor ho aguanta. El *multicast* necessita que els commutadors el gestionin bé (IGMP snooping); si no, inunda tota la xarxa.

### PXE, quan no arrenca

| On s'atura | Què falta |
| --- | --- |
| `PXE-E51: No DHCP offers` | El DHCP no contesta: VLAN, cable, servei |
| `PXE-E53: No boot filename` | Contesta un DHCP que **no** diu quin fitxer: sovint, el del centre |
| `PXE-E32: TFTP timeout` | Tallafoc o servei TFTP |
| `Access denied` o pantalla vermella | **Secure Boot**: carregador sense signatura vàlida |
| Es queda en un menú i torna a començar | L'equip no està registrat o no té cap tasca |

Un detall que enganya: BIOS i UEFI necessiten fitxers d'arrencada **diferents**. Si els PC vells arrenquen i els nous no, sol ser això.

### Secure Boot i les imatges antigues

Els certificats de Microsoft de 2011 amb què se signaven els carregadors han anat caducant el 2026: dos al juny i l'últim a l'octubre. Els substitueixen els de **2023**.

| Què cal revisar | Per què |
| --- | --- |
| Que els equips tinguin els certificats de 2023 | Sense, no rebran correccions de l'arrencada |
| USB d'instal·lació i imatges antigues | El seu carregador és signat amb el certificat vell |
| Eines (Clonezilla, FOG) | Fer servir versions recents |

Els equips amb els certificats vells **continuen arrencant**, però queden sense protecció nova. El detall és a la [guia de l'A3](../a3-firmware-diagnosi.md).

### Fer una imatge neta: la llista

| Abans de capturar | Si s'oblida |
| --- | --- |
| Actualitzar el sistema | 30 equips baixant el mateix alhora |
| Treure l'equip del domini | Trenta comptes d'equip en conflicte |
| Esborrar perfils i historials | Dades personals a tots els equips |
| Tancar sessions del navegador i del núvol | Tothom entra al compte de qui va fer la imatge |
| `sysprep` o `machine-id` buit | Equips repetits |
| Suspendre BitLocker | La imatge captura dades xifrades i no serveix |

## Exercicis resolts

??? example "1. Dissenyar particions"
    Un portàtil amb SSD d'1 TB per a una persona amb Windows i Linux. Proposa la taula.

    GPT. EFI de 512 MB (compartida), MSR de 16 MB, Windows de 450 GB, recuperació d'1 GB, Linux `/` de 150 GB, intercanvi de 8 GB i **dades** de 390 GB en NTFS, que tots dos llegeixen. Primer s'instal·la Windows i després Linux. BitLocker i arrencada dual conviuen malament: cal tenir la clau de recuperació.

??? example "2. Triar el mètode"
    a) Aula de 25 PC iguals que s'ha de deixar com nova cada estiu. b) 12 portàtils de cinc models diferents. c) Un servidor abans d'una actualització arriscada. d) El disc d'un equip que s'ha d'investigar.

    a) **Imatge** amb FOG. b) **Instal·lació desatesa** i llista de programari: els controladors són diferents. c) **Imatge** del sistema, o instantània si és virtual, i còpia de les dades. d) Còpia **per sectors**, amb bloquejador d'escriptura i resum.

??? example "3. La restauració que no arrenca"
    La imatge es va fer en un PC amb BIOS i MBR. El nou és UEFI pur. Després de restaurar: *No bootable device*. Què fas?

    La UEFI busca una partició **EFI** que no existeix. A Windows, `mbr2gpt /convert` pot transformar el disc. En general és millor **refer la imatge** en un equip UEFI: arreglar-ho en trenta màquines costa més. Es comprova sempre en **un** equip abans de llançar-ho a tots.

??? example "4. Escriure al disc equivocat"
    `lsblk` mostra `sda` 476,9G, `sdb` 28,9G (USB) i `nvme0n1` 931,5G amb `/`. Vols gravar una ISO a l'USB. Quina ordre i quina comprovació?

    ```bash
    lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS      # sdb: 28,9G, usb
    sudo umount /dev/sdb1
    sudo dd if=imatge.iso of=/dev/sdb bs=4M status=progress conv=fsync
    ```

    Mida, model i **connexió** (`usb`) coincideixen. S'escriu a `sdb`, el disc sencer, no a `sdb1`. Amb `sda` s'hauria destruït un disc de 477 GB sense cap pregunta.

## Preguntes de repàs

??? question "Quin tipus de taula de particions fas servir en un disc de 4 TB amb UEFI?"
    GPT. MBR només arriba a 2 TiB i no és la d'UEFI.

??? question "Copies una ISO de 6 GB a un USB amb FAT32 i dona error. Per què?"
    FAT32 no admet fitxers de 4 GiB o més. Cal exFAT o NTFS.

??? question "Què passa si clones un Windows sense fer servir sysprep?"
    Els equips tenen els mateixos identificadors i poden tenir problemes al domini i amb les actualitzacions.

??? question "Per què la imatge es captura des d'un altre sistema?"
    Perquè el disc no pot estar canviant mentre es copia: la imatge quedaria incoherent.

??? question "La imatge restaurada no arrenca en un equip nou, però sí en els antics. Què mires?"
    El mode d'arrencada (UEFI o heretat), el controlador del disc i Secure Boot.

??? question "Per què un servidor PXE va en una xarxa aïllada?"
    Perquè sol portar un servidor DHCP, que interferiria amb el de la xarxa del centre.

??? question "Una imatge de desplegament substitueix la còpia de seguretat?"
    No. No conté les dades dels usuaris.
