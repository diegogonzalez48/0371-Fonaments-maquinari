# A3 · Firmware, diagnosi i avaries

> **RA1.** Configura equips microinformàtics, components i perifèrics, analitzant-ne les seves
> característiques i la relació amb el conjunt.
>
> **RA3 (3c).** Identifica i prova les diferents seqüències d'arrencada configurables en un equip.

!!! abstract "A3 · Firmware, diagnosi i avaries (8 h, setmanes 8–11)"
    - **Pt3** Configuració de l'UEFI (arrencada, Secure Boot, TPM, virtualització), comprovació dels certificats
      de Secure Boot, actualització del firmware, prova de rendiment i informe d'avaria.
    - **Q3** Qüestionari de firmware i diagnosi.
    - **Pe1** Prova individual del RA1 (setmana 11).

## 1. La posada en marxa

[![Font, UEFI i POST, gestor i sistema: què es veu i què es mira si s'atura a cada fase](assets/images/arrencada-avaries.svg){ width="800" loading=lazy }](assets/images/arrencada-avaries.svg)

1. La font estabilitza les tensions i avisa la placa (Power Good).
2. La CPU executa el **firmware** guardat a la memòria flaix de la placa.
3. El **POST** (*Power-On Self-Test*) comprova CPU, memòria i vídeo. Si falla, avisa amb pitets, LED de la
   placa o un codi de dues xifres (targeta POST o pantalla de la placa).
4. El firmware busca un dispositiu d'arrencada segons l'ordre configurat i carrega el gestor d'arrencada
   (Windows Boot Manager, GRUB…).

## 2. BIOS i UEFI

| | BIOS (llegat) | UEFI |
| --- | --- | --- |
| Taula de particions | MBR (discos fins a 2 TiB, 4 particions primàries) | GPT (discos enormes, 128 particions) |
| Arrencada | Codi al primer sector del disc | Fitxer `.efi` a la partició ESP (FAT32) |
| Seguretat | Cap | Secure Boot |
| Interfície | Text | Gràfica, amb ratolí |

El mode **CSM** emula la BIOS en equips UEFI; Windows 11 necessita UEFI amb Secure Boot capaç i TPM 2.0, així
que el CSM ha d'estar desactivat.

### 2.1 Opcions habituals del firmware

| Opció | Per a què |
| --- | --- |
| Boot order / Boot menu (F8, F11, F12…) | Triar des d'on arrenca |
| Secure Boot | Permetre només carregadors signats |
| TPM / fTPM / PTT | Activar el xip de seguretat |
| SVM (AMD) / VT-x (Intel), IOMMU / VT-d | Virtualització |
| XMP / EXPO | Perfil de velocitat de la memòria |
| Contrasenya d'administrador | Impedir canvis no autoritzats al firmware |

## 3. Secure Boot i TPM: la seguretat comença abans del sistema

**Secure Boot** fa que el firmware només executi carregadors d'arrencada signats per una autoritat de
confiança. Atura els *bootkits*, programari maliciós que s'executa abans que el sistema operatiu.

| Base de dades al firmware | Contingut |
| --- | --- |
| PK (*Platform Key*) | Clau del fabricant de l'equip |
| KEK | Claus que poden modificar db i dbx |
| db | Certificats permesos (Microsoft, distribucions Linux via *shim*) |
| dbx | Signatures revocades (carregadors vulnerables coneguts) |

!!! warning "Els certificats de Secure Boot de 2011 han caducat el 2026"
    Els certificats de Microsoft de 2011 que hi havia gairebé a tots els equips caduquen entre el juny i
    l'octubre de 2026 i se substitueixen pels de 2023. Un equip que no tingui els nous certificats al firmware
    deixa de rebre correccions de seguretat dels components d'arrencada. Per això, a la Pt3 comproves quins
    certificats té l'equip i si cal actualitzar el firmware.

El **TPM 2.0** (*Trusted Platform Module*) és un xip (o una funció de la CPU: fTPM, PTT) que guarda claus i
mesura l'arrencada. El fan servir BitLocker, Windows Hello i l'arrencada mesurada.

```bash
$ mokutil --sb-state                 # Linux: estat de Secure Boot
$ sudo mokutil --db | grep -i 'CN='  # certificats de la base db
PS> Confirm-SecureBootUEFI           # Windows: True si Secure Boot és actiu
PS> Get-Tpm                          # estat del TPM
```

## 4. Actualitzar el firmware

| Mètode | Notes |
| --- | --- |
| Utilitat del fabricant dins de l'UEFI (EZ Flash, M-Flash, Q-Flash…) | Fitxer en un USB FAT32 |
| **fwupd** + **LVFS** a Linux | `fwupdmgr get-updates` i `fwupdmgr update`; molts fabricants hi publiquen el firmware |
| Windows Update o eina del fabricant | Portàtils i equips de marca |

!!! danger "Abans d'actualitzar el firmware"
    Equip connectat a un endoll fiable (portàtil amb bateria carregada), fitxer correcte per al model exacte de
    placa i cap interrupció durant el procés. Un tall pot deixar la placa inservible.

## 5. Avaluar el rendiment

Una prova de rendiment només serveix si és **reproduïble**: mateixes condicions, diverses execucions i
comparació amb les dades del fabricant o d'equips semblants.

| Eina | Mesura |
| --- | --- |
| HWiNFO, CPU-Z (Windows); `lshw`, `inxi` (Linux) | Informació i sensors |
| Cinebench, Geekbench | CPU |
| `fio`, CrystalDiskMark | Disc (lectura/escriptura seqüencial i aleatòria) |
| `stress-ng`, OCCT | Estabilitat i temperatures sota càrrega |

```bash
$ fio --name=lectura --rw=read --bs=1M --size=1G --direct=1 --filename=/tmp/prova.fio
$ sensors                           # temperatures (paquet lm-sensors)
```

## 6. Diagnosi d'avaries

Mètode: **observar el símptoma, formular hipòtesis, provar de la més probable i barata a la menys, canviar
una sola cosa cada vegada i documentar-ho**.

| Símptoma | Causes probables | Eina |
| --- | --- | --- |
| No fa res en prémer el botó | Endoll, font, capçal del botó | Comprovador de fonts, multímetre |
| Ventiladors giren però sense imatge | RAM mal posada, vídeo, CPU | Codi POST, LED de la placa, mínim de components |
| Pantalla blava o penjades aleatòries | RAM defectuosa, temperatura, controlador | Memtest86+, sensors, registre d'esdeveniments |
| «No bootable device» | Ordre d'arrencada, disc, mode UEFI/CSM | Menú d'arrencada, `lsblk`, SMART |
| Disc lent o sorolls | Disc degradat | `smartctl -a /dev/sda` (sectors reubicats, pendents) |

```bash
$ sudo smartctl -H -a /dev/nvme0     # salut d'un disc NVMe
$ journalctl -b -p err               # errors de l'arrencada actual
PS> Get-WinEvent -LogName System -MaxEvents 50 | Where-Object Level -le 2
```

## 7. Comprovació

**Pt3:** captures de la configuració de l'UEFI (arrencada, Secure Boot, TPM, virtualització), sortida de
`mokutil` o `Confirm-SecureBootUEFI` i dels certificats, versió del firmware abans i després, taula de
resultats de rendiment (tres execucions i mitjana) comparada amb el fabricant, i un informe d'avaria per a
cada avaria provocada: símptoma, hipòtesis, proves, causa i solució.

## Autoavaluació

??? question "Què passa si actives Secure Boot i el carregador del sistema no està signat?"
    El firmware no l'executa i l'equip no arrenca aquest sistema fins que es desactiva Secure Boot o s'hi
    afegeix una clau de confiança.

??? question "Per què Windows 11 no s'instal·la en mode CSM?"
    Perquè exigeix arrencada UEFI amb Secure Boot capaç i TPM 2.0; el CSM emula una BIOS i no ho ofereix.

??? question "Quina diferència hi ha entre db i dbx?"
    db conté els certificats i signatures permesos; dbx, els revocats, que el firmware ha de rebutjar encara que
    estiguin signats.

??? question "Per què cal repetir una prova de rendiment diverses vegades?"
    Perquè el resultat varia per temperatura, processos en segon pla i memòria cau; la mitjana de diverses
    execucions és comparable.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1b Descriu la funció dels elements físics i lògics que intervenen en el procés de posada en marxa d'un equip. | 1 |
| 1d* Estableix els paràmetres de configuració d'un equip amb les utilitats específiques, incloent-hi UEFI, Secure Boot, TPM 2.0 i l'actualització del firmware. | 2, 3, 4 |
| 1e* Avalua les prestacions d'un equip amb proves de rendiment reproduïbles i les compara amb les dades del fabricant. | 5 |
| 1f Executa utilitats de revisió i diagnòstic. | 5, 6 |
| 1g* Identifica avaries i les seves causes, i en documenta el diagnòstic. | 6, 7 |
| 1j* Interpreta documentació professional en llengua anglesa. | 3, 4 |
| 3c* Identifica i prova les diferents seqüències d'arrencada configurables en un equip. | 2.1 |
