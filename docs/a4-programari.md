# A4 · Seleccionar, instal·lar i inventariar programari

> **RA2.** Instal·la programari de propòsit general avaluant-ne les característiques i els entorns d'aplicació.

!!! abstract "A4 · Seleccionar, instal·lar i inventariar programari (8 h, setmanes 12–15)"
    - **Pt4** Comparativa de tres programes per categoria, instal·lació verificant-ne l'origen, utilitats de
      seguretat i de recuperació, aplicacions portables i inventari amb GLPI.
    - **Q4** Qüestionari de programari i llicències.

## 1. Tipus de programari i llicències

| Tipus | Què pots fer | Exemples |
| --- | --- | --- |
| Propietari | Usar-lo segons el contracte (EULA); no veure ni modificar el codi | Windows, Microsoft 365, Adobe |
| Lliure / codi obert | Usar, estudiar, modificar i redistribuir | LibreOffice, Firefox, GIMP, Linux |
| Freeware | Usar-lo gratis, sense accés al codi | Alguns lectors i utilitats |
| Subscripció (SaaS) | Usar-lo mentre pagues; sovint al núvol | Microsoft 365, Google Workspace |

Les llicències lliures més habituals es poden identificar amb un codi **SPDX** normalitzat:

| SPDX | Tipus | Obligació principal |
| --- | --- | --- |
| `GPL-3.0-only` | *Copyleft* fort | Les modificacions distribuïdes han de ser GPL |
| `LGPL-3.0-only` | *Copyleft* feble | Es pot enllaçar des de programari propietari |
| `MIT`, `BSD-2-Clause` | Permissiva | Mantenir l'avís de copyright |
| `Apache-2.0` | Permissiva | Avís i llicència de patents |

La Generalitat de Catalunya té un estàndard de programari i promou el programari lliure a l'Administració.

### 1.1 Criteris per triar programari

Llicència i cost, plataformes (Windows, Linux, macOS, web), requisits de maquinari, formats compatibles,
suport i actualitzacions, i la característica decisiva per a l'empresa. A la Pt4 compares **tres programes**
de cada categoria amb aquests criteris.

## 2. Instal·lar programari amb seguretat

La instal·lació és un punt d'entrada de programari maliciós. Regla: **instal·lar només des de fonts oficials i
verificar-ne l'origen**.

| Sistema | Gestor | Exemple |
| --- | --- | --- |
| Windows | winget | `winget search libreoffice` · `winget install --id TheDocumentFoundation.LibreOffice` |
| Windows | Microsoft Store | Aplicacions empaquetades i aïllades |
| Ubuntu | apt | `sudo apt install gimp` |
| Linux (qualsevol) | Flatpak (Flathub) | `flatpak install flathub org.gimp.GIMP` |
| Ubuntu | Snap | `sudo snap install vlc` |

Verificar un fitxer descarregat:

```bash
$ sha256sum fitxer.iso                      # comparar amb el resum publicat pel projecte
PS> Get-FileHash .\setup.exe -Algorithm SHA256
PS> Get-AuthenticodeSignature .\setup.exe   # signatura digital de l'editor
```

!!! note "Programari i ciberseguretat"
    El Reglament de ciberresiliència de la UE (2024/2847) obligarà els fabricants de productes amb elements
    digitals a gestionar les vulnerabilitats i a documentar els components que fan servir, per exemple amb una
    **SBOM** (*Software Bill of Materials*, llista de components d'un programa).

### 2.1 Actualitzar i desinstal·lar

```bash
PS> winget upgrade --all
$ sudo apt update && sudo apt upgrade
PS> winget uninstall --id VideoLAN.VLC
$ sudo apt remove --purge vlc && sudo apt autoremove
```

Després de desinstal·lar, comprova què queda: carpetes a `%APPDATA%` o `~/.config`, entrades d'inici
automàtic, serveis. Una actualització també pot canviar formats, opcions o compatibilitats: per això es prova
abans de desplegar-la a tota l'empresa.

## 3. Programari de propòsit general

| Categoria | Exemples |
| --- | --- |
| Ofimàtica | LibreOffice, Microsoft 365, Google Workspace, OnlyOffice |
| Imatge i disseny | GIMP, Inkscape, Krita |
| Multimèdia | VLC, Audacity, OBS Studio |
| Navegadors i clients | Firefox, Chrome, Thunderbird |
| Compressió | 7-Zip, PeaZip |

## 4. Utilitats

### 4.1 Recuperació de dades

| Eina | Què fa |
| --- | --- |
| **TestDisk** | Recupera particions perdudes i repara sectors d'arrencada |
| **PhotoRec** | Recupera fitxers esborrats per signatura, encara que el sistema de fitxers estigui malmès |
| Historial de fitxers / instantànies | Versions anteriors de fitxers |

!!! warning "Recuperar dades: primer, no escriure-hi"
    Cada escriptura al disc pot sobreescriure el fitxer esborrat. Es recupera sempre cap a un altre disc.

### 4.2 Seguretat bàsica

| Funció | Windows | Linux |
| --- | --- | --- |
| Antimalware | Microsoft Defender | ClamAV |
| Tallafocs local | Windows Defender Firewall | `ufw`, `firewalld` |
| Xifratge de disc | BitLocker (amb TPM) | LUKS |
| Gestor de contrasenyes | Bitwarden, KeePassXC | Bitwarden, KeePassXC |

## 5. Aplicacions portables

Una aplicació **portable** s'executa sense instal·lar-se i no escriu al registre ni fora de la seva carpeta
(PortableApps a Windows, AppImage a Linux). Avantatges: no cal ser administrador i no deixa rastre. Riscos:
no s'actualitza sola i es pot saltar les polítiques de l'empresa.

## 6. Inventari de programari

Una empresa ha de saber quin programari té instal·lat i amb quina llicència: per complir els contractes i per
saber quins equips cal actualitzar quan surt una vulnerabilitat.

**GLPI** és una eina lliure d'inventari i de gestió d'incidències. Un **agent** instal·lat a cada equip envia
l'inventari de maquinari i programari al servidor.

```bash
PS> winget list                                      # programari instal·lat (Windows)
$ dpkg -l | wc -l ; flatpak list                     # paquets (Ubuntu)
```

## 7. Comprovació

**Pt4:** taula comparativa (tres programes per categoria), registre de cada instal·lació amb la verificació
(resum o signatura), proves de recuperació amb PhotoRec, comparació portable/no portable i informe d'inventari
de GLPI amb el programari i les llicències de l'equip.

## Autoavaluació

??? question "Pots vendre una versió modificada d'un programa GPL sense donar-ne el codi?"
    No. Si el distribueixes, has d'oferir el codi font de la versió modificada amb la mateixa llicència.

??? question "Per què cal comprovar el resum SHA-256 d'una descàrrega?"
    Per assegurar que el fitxer és exactament el que ha publicat el projecte, sense errors ni manipulacions.

??? question "Per què no s'ha de recuperar un fitxer al mateix disc on estava?"
    Perquè l'escriptura pot sobreescriure les dades que s'intenten recuperar.

??? question "Per a què serveix l'inventari de programari en ciberseguretat?"
    Per saber ràpidament quins equips tenen una versió vulnerable quan es publica una vulnerabilitat.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2a* Cataloga els tipus de programari segons la llicència, la distribució i el propòsit, incloent-hi SPDX i models de subscripció. | 1 |
| 2b Analitza les necessitats específiques de programari associades a l'ús de sistemes informàtics en diferents entorns productius. | 1.1, 3 |
| 2c Instal·la i avalua utilitats per la gestió d'arxius, recuperació de dades, manteniment i optimització del sistema. | 4.1 |
| 2d* Instal·la i avalua utilitats de seguretat bàsica. | 4.2 |
| 2e Instal·la i avalua programari ofimàtic i d'utilitat general. | 2, 3 |
| 2f Consulta la documentació i les ajudes interactives. | 2 |
| 2g Verifica la repercussió de l'eliminació, modificació i/o actualització de les utilitats instal·lades en el sistema. | 2.1 |
| 2h Prova i compara aplicacions portables i no portables. | 5 |
| 2i* Realitza inventaris del programari instal·lat i les característiques de la seva llicència amb una eina d'inventari automàtic. | 6 |
