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
