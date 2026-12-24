# 2. Instal·lació de programari d'utilitat i propòsit general per a un sistema informàtic

!!! abstract "Resultat d'aprenentatge"
    **RA2.** Instal·la programari de propòsit general avaluant-ne les característiques i els entorns d'aplicació.

    A la pràctica: [Guia del laboratori · A4](../a4-programari.md).

## 2.1 Entorns operatius

Un **entorn operatiu** és el conjunt de sistema, interfície i aplicacions on treballa una persona. Un programa es fa per a un entorn concret.

| Entorn | On és | Exemples |
| --- | --- | --- |
| **Escriptori** | A l'equip | Windows, GNOME, macOS |
| **Mòbil** | Telèfon o tauleta | Android, iOS |
| **Web** | Al navegador | Correu, ofimàtica en línia |
| **Virtual o remot** | En un servidor | Escriptori remot, VDI |
| **Línia d'ordres** | Terminal | Bash, PowerShell |

Què cal mirar abans d'instal·lar:

- Sistema i **versió**.
- **Arquitectura**: x86-64 o ARM.
- Biblioteques i altres dependències.
- Idioma i permisos.

## 2.2 Tipus d'aplicacions

### Segons la funció

| Tipus | Funció | Exemples |
| --- | --- | --- |
| **De base** | Fer funcionar l'equip | Sistema operatiu, controladors |
| **D'aplicació** | Ajudar l'usuari | Editor, full de càlcul |
| **De desenvolupament** | Crear programes | Compiladors, editors de codi |
| **D'utilitat** | Mantenir el sistema | Compressors, còpies |

### Segons la llicència

La **llicència** diu què es pot fer amb el programa. Que sigui **gratuït** no vol dir que sigui **lliure**.

| Llicència | Es pot fer servir | Veure i modificar el codi | Redistribuir |
| --- | --- | --- | --- |
| **Propietari** | Segons contracte, pagant | No | No |
| ***Freeware*** | Gratis | No | De vegades |
| ***Shareware*** o de prova | Temps o funcions limitats | No | Sí, la versió de prova |
| **Lliure amb copyleft** (GPL) | Sí | Sí | Sí, **amb la mateixa llicència** |
| **Lliure permissiva** (MIT, BSD, Apache) | Sí | Sí | Sí, també dins d'un producte tancat |
| **Domini públic** | Sí | Sí | Sí |

Les quatre llibertats del **programari lliure**: executar-lo, estudiar-lo, redistribuir-lo i millorar-lo.

### Models de llicència comercial

| Model | Com es compta |
| --- | --- |
| **OEM** | Lligada a l'equip on es va vendre |
| ***Retail*** | Es pot passar a un altre equip |
| **Per volum** | Un contracte per a molts equips |
| **Per usuari** o per dispositiu | Segons qui hi accedeix |
| **Subscripció** | Mentre es paga |

!!! warning "Personal no vol dir empresa"
    Molts programes gratuïts ho són només per a ús personal. A l'empresa cal llegir la llicència: una auditoria pot sortir molt cara.

### Segons la distribució

| Format | Avantatge | Inconvenient |
| --- | --- | --- |
| **Instal·lador** (`.exe`, `.msi`) | Integrat al sistema | Cal permís d'administrador |
| **Paquet de repositori** (`.deb`, `.rpm`) | S'actualitza amb el sistema | Versió de vegades antiga |
| **Aïllat** (Flatpak, Snap, MSIX) | Inclou dependències, menys permisos | Ocupa més |
| **Portable** | Sense instal·lar | S'ha d'actualitzar a mà |
| **Web** (SaaS) | Res per instal·lar | Depèn de la xarxa i del proveïdor |

### Portables i no portables

| | Portable | Instal·lada |
| --- | --- | --- |
| Deixa rastre al registre | No, o poc | Sí |
| Funciona des d'un USB | Sí | No |
| Actualitzacions | Manuals | Automàtiques |
| Control de l'empresa | Difícil | Fàcil |

## 2.3 Instal·lació i proves d'aplicació

### Passos

1. **Requisits** de maquinari i de sistema.
2. **Origen** oficial i comprovació del resum o la signatura.
3. Punt de restauració o còpia.
4. Instal·lació: **personalitzada**, per no acceptar programes afegits.
5. Configuració inicial i actualització.
6. **Prova** de les funcions necessàries.
7. Inventari i documentació.

### Gestors de paquets

Instal·len, actualitzen i treuen programes amb una ordre, i resolen les **dependències**:

| Sistema | Ordre |
| --- | --- |
| Windows | `winget install LibreOffice.LibreOffice` |
| Ubuntu, Debian | `sudo apt install libreoffice` |
| AlmaLinux, Fedora | `sudo dnf install libreoffice` |

Permeten instal·lacions **desateses**: la mateixa ordre serveix per a un equip o per a cent.

### Provar

| Prova | Pregunta |
| --- | --- |
| Funcional | Fa el que necessitem? |
| Compatibilitat | Obre els nostres fitxers? Trenca res? |
| Rendiment | Va prou bé en els equips que tenim? |
| Desinstal·lació | Es pot treure net? |

Es prova primer en un equip o màquina virtual, després en un **grup pilot** i finalment a tothom.

### Efectes de canviar programari

Actualitzar, modificar o eliminar una aplicació pot afectar **altres**: una biblioteca compartida, una associació de fitxers, un complement. S'apunta l'estat **abans** i es compara **després**.

## 2.4 Necessitats dels entorns d'explotació

Un **entorn d'explotació** és on es fa la feina real. Primer la necessitat, després el programa.

| Entorn | Necessitats | Programari típic |
| --- | --- | --- |
| **Oficina** | Documents, correu, reunions | Suite ofimàtica, videoconferència |
| **Escola** | Aula virtual, control de l'aula | Moodle, navegador gestionat |
| **Comerç** | Vendes, estoc | TPV, ERP |
| **Disseny** | Imatge, impressió | Edició gràfica |
| **Enginyeria** | Plànols, càlcul | CAD |
| **Sanitat** | Historial, confidencialitat | Programari sectorial, xifratge |
| **Desenvolupament** | Codi, proves | Editor, Git, contenidors |

Preguntes per fer: què fas cada dia? amb qui comparteixes fitxers? què passa si no funciona un dia? hi ha dades sensibles? treballes sense connexió?

## 2.5 Requeriments de les aplicacions

| Tipus | Exemples |
| --- | --- |
| **Maquinari** | CPU, RAM, disc, gràfica |
| **Sistema** | Versió, arquitectura |
| **Dependències** | .NET, Java, biblioteques |
| **Xarxa** | Ports, adreces, ample de banda |
| **Permisos** | Administrador, accés a carpetes |
| **Llicència** | Quantes i de quin tipus |
| **Suport** | Fins quan hi haurà actualitzacions |

Els requisits **mínims** són per arrencar; els **recomanats**, per treballar-hi. I se sumen: si l'aplicació demana 8 GB, calen més de 8 GB, perquè el sistema i el navegador també en gasten.

## 2.6 Comparació d'aplicacions. Avaluació i rendiment

Una comparació justa fixa els **criteris i el seu pes abans** de mirar els productes.

| Criteri | Pes | Producte A | Producte B |
| --- | --- | --- | --- |
| Fa el que cal | 40 % | 8 | 9 |
| Facilitat d'ús | 20 % | 9 | 6 |
| Cost a tres anys | 20 % | 10 | 5 |
| Suport i actualitzacions | 20 % | 7 | 9 |
| **Total** | 100 % | **8,4** | **7,6** |

*A: 0,4 × 8 + 0,2 × 9 + 0,2 × 10 + 0,2 × 7 = 8,4.*

El cost no és només la llicència: hi ha **formació**, **migració**, **suport** i el cost de **sortir-ne**. Els formats oberts (ODF, PDF, CSV) eviten quedar lligat a un proveïdor.

### Mesurar el rendiment

- Mateix equip, mateix fitxer i mateixa tasca.
- Repetir-ho tres vegades i fer la mitjana.
- Temps, memòria, CPU i disc.

## 2.7 Programari de propòsit general

El currículum hi inclou ofimàtica i documentació electrònica, imatge, disseny, multimèdia, programació, clients per a serveis d'Internet i programari a mida.

| Categoria | Funció | Exemples |
| --- | --- | --- |
| **Ofimàtica** | Textos, càlcul, presentacions | LibreOffice, Microsoft 365 |
| **Documentació electrònica** | PDF, signatura | Lectors de PDF, AutoFirma |
| **Imatge** | Fotografia (mapa de bits) | GIMP, Photoshop |
| **Disseny** | Vectors, plànols, 3D | Inkscape, FreeCAD, Blender |
| **Multimèdia** | Àudio i vídeo | Audacity, Kdenlive, VLC |
| **Programació** | Escriure i provar codi | VS Code, Git |
| **Clients d'Internet** | Web, correu, fitxers | Firefox, Thunderbird, FileZilla |

### Mapa de bits i vectors

| | Mapa de bits | Vectorial |
| --- | --- | --- |
| Fet de | Píxels | Fórmules |
| En ampliar | Es veuen els quadres | Perfecte |
| Ús | Fotos | Logotips, plànols |
| Formats | JPEG, PNG, WebP | SVG, PDF |

### Programari a mida

| | Estàndard | A mida |
| --- | --- | --- |
| Cost inicial | Baix | Alt |
| S'adapta | L'empresa al programa | El programa a l'empresa |
| Disponible | Ja | Mesos |
| Manteniment | El fabricant | Cal contractar-lo: i si l'autor plega? |

Entremig hi ha l'estàndard **configurable**, com els ERP amb mòduls.

### Ajuda i documentació

Saber **buscar** és part de la feina: ajuda del programa (**F1**), `--help`, `man`, documentació oficial, base de coneixement del fabricant i, al final, fòrums. S'ha de comprovar que la informació és de la **nostra versió**.

## 2.8 Utilitats

El currículum hi inclou compressors, monitoratge i optimització del sistema, gestió de fitxers i recuperació de dades, gestió de discos, fragmentació i particions, seguretat, antivirus, antiespies i tallafocs.

### Compressors

| | Sense pèrdua | Amb pèrdua |
| --- | --- | --- |
| Es recupera l'original | Sí, exacte | No |
| Per a | Documents, programes | Foto, so, vídeo |
| Formats | ZIP, 7z, gzip, zstd | JPEG, MP3, H.264 |

Un ZIP amb contrasenya s'ha de fer amb **AES-256**; el xifratge clàssic de ZIP és feble.

### Monitoratge i optimització

L'administrador de tasques, `htop` o el monitor de recursos diuen **què** consumeix. Optimitzar és treure el que sobra a l'inici, alliberar espai i actualitzar. Els programes que «netegen el registre» **no acceleren** l'equip i poden espatllar-lo.

### Gestió de fitxers i recuperació de dades

Esborrar un fitxer només marca l'espai com a lliure. Per recuperar-lo:

1. **Deixar de fer servir** el disc immediatament.
2. Fer-ne una imatge i treballar sobre la còpia.
3. Desar el que es recupera en **un altre** disc.

En un **SSD** sovint no és possible, perquè TRIM buida els blocs. La recuperació és l'últim recurs; la còpia de seguretat, el primer.

L'**esborrat segur** és el contrari: xifrar el disc i destruir la clau, o l'ordre d'esborrat del fabricant.

### Gestió de discos, fragmentació i particions

Una **partició** divideix el disc. La **fragmentació** escampa trossos d'un fitxer:

| Disc | Què s'hi fa |
| --- | --- |
| **HDD** | Desfragmentar: el capçal es mou menys |
| **SSD** | **No** desfragmentar: només desgasta. Fer TRIM |

### Seguretat, antivirus, antiespies i tallafocs

| Utilitat | Funció |
| --- | --- |
| **Antivirus** | Detecta i bloqueja programari maliciós |
| **Antiespia** | Avui, integrat a l'antivirus |
| **Tallafoc** | Controla connexions |
| **Gestor de contrasenyes** | Una de diferent a cada lloc |
| **Xifratge** | BitLocker, LUKS, VeraCrypt |
| **Còpies** | Fitxers i imatge |

Només **un** antivirus actiu: dos es molesten. Windows ja en porta un.

## Complements

### Inventari de programari

| Camp | Exemple |
| --- | --- |
| Equip | `aula3-pc07` |
| Programa i versió | LibreOffice 26.2 |
| Llicència | MPL 2.0 |
| Clau o contracte | — |
| Data d'instal·lació | 14/01/2027 |
| Fi de suport | Data del fabricant |

Serveix per **complir** les llicències, saber què s'ha d'**actualitzar** quan surt una vulnerabilitat i no pagar el que ningú fa servir. A partir d'uns quants equips, es fa amb una eina com GLPI i un agent.

## Aprofundiment

### Quin compressor?

El mateix conjunt de documents i programes, de 109 MB (mesures reals, amb un nucli):

| Eina | Mida | Comprimir | Descomprimir |
| --- | --- | --- | --- |
| gzip | 32,3 MB | 3,4 s | 0,6 s |
| **zstd**, nivell 3 | 28,3 MB | **0,4 s** | **0,1 s** |
| zstd, nivell 19 | 20,7 MB | 38 s | 0,1 s |
| xz | 19,6 MB | 37 s | 1,5 s |

- Una còpia diària: zstd ràpid.
- Una imatge que es desa **una** vegada i es restaura cent: nivell alt. Es paga un cop, i descomprimir continua sent ràpid.
- 100 MB de dades aleatòries (com un fitxer xifrat o un vídeo) continuen ocupant **100 MB**: el que ja és comprimit no es pot tornar a comprimir.

### Un ZIP amb contrasenya que ensenya massa

| | ZIP clàssic | ZIP amb AES | 7z amb noms xifrats |
| --- | --- | --- | --- |
| Mètode que mostra l'eina | `ZipCrypto` | `AES-256` | — |
| Es veuen els **noms** dels fitxers sense contrasenya? | **Sí** | **Sí** | No |
| És segur? | **No** | Sí, amb una bona contrasenya | Sí, amb una bona contrasenya |

Encara que el contingut estigui xifrat, un ZIP amb un fitxer que es diu `acomiadament-marta.pdf` ja ha explicat massa. I la contrasenya no s'envia al **mateix correu**.

### El format adequat per a cada imatge

Dues imatges de 1 200 × 800 píxels, en formats diferents:

| | PNG | JPEG | WebP | SVG |
| --- | --- | --- | --- | --- |
| Imatge amb molts matisos, com una foto | 1 684 KB | 154 KB | **60 KB** | — |
| Cercle blau sobre blanc, com un logotip | 7,4 KB | 17,2 KB | — | **0,1 KB** |

El JPEG guanya de molt a la foto i **perd** al logotip, on a més hi deixa taques al voltant de les vores. No hi ha un format millor: depèn del contingut.

### Recuperar un fitxer esborrat

S'esborren una foto i un logotip d'un disc de prova i es passa PhotoRec:

| | Resultat |
| --- | --- |
| Fitxers trobats | Tots dos |
| Contingut | **Idèntic** byte a byte (mateix SHA-256) |
| Nom i carpeta | **Perduts**: `f0016008.jpg`, `f0114688.png` |

Després es fa **TRIM**, com fa un SSD automàticament, i es repeteix:

| | Resultat |
| --- | --- |
| Fitxers trobats | **Cap** |

Tres conclusions:

1. «Esborrar» no elimina el contingut: no donis un disc amb els fitxers només esborrats.
2. En un SSD, recuperar és qüestió de sort i de minuts.
3. Encara que funcioni, trobar 4 000 fotos sense nom ni data és un malson. La **còpia** és el camí.

### Verificar una descàrrega

```bash
sha256sum -c programa.iso.sha256        # programa.iso: OK
gpg --verify SHA256SUMS.gpg SHA256SUMS  # Good signature from …
```

| Què fas | Què demostra |
| --- | --- |
| Comparar el resum | Que s'ha baixat bé |
| Verificar la **signatura** del fitxer de resums | Que l'ha publicat **l'autor** |
| Res | Confies en la sort |

El primer resultat d'un cercador pot ser un **anunci** que porta a una web falsa amb un instal·lador modificat. Escriu l'adreça oficial o fes servir el gestor de paquets.

### Desplegar a tota l'aula

```powershell title="Windows: una llista per a tots els equips"
winget export -o programari.json          # a l'equip de referència
winget import -i programari.json --accept-package-agreements --accept-source-agreements
```

```bash title="Linux"
sudo apt install -y libreoffice gimp inkscape keepassxc
```

| | A mà | Amb una llista |
| --- | --- | --- |
| 30 equips, 6 programes | 30 × 40 min = **20 hores** | Preparar-ho, 2 hores, i s'executa sol |
| Tots iguals? | Difícil | Sí |
| Documentat? | No | La llista **és** la documentació |
| Refer un equip | 40 minuts | Una ordre |

### El cost de debò: tres anys

Suite ofimàtica per a 25 persones:

| Concepte | Subscripció | Programari lliure |
| --- | --- | --- |
| Llicències | 25 × 11 € × 36 = 9 900 € | 0 € |
| Migració de documents | 0 € | 1 500 € |
| Formació | 0 € | 25 × 4 h × 20 € = 2 000 € |
| Suport | Inclòs | 1 800 € |
| **Total** | **9 900 €** | **5 300 €** |

«Gratuït» costa 5 300 €, i tot i així surt millor **si** les macros i els formats dels clients funcionen. Això es descobreix amb una **prova pilot**, no al full de càlcul. I la subscripció pot incloure correu i emmagatzematge que l'altra opció hauria de sumar.

### Programari sense suport

| Producte | Situació |
| --- | --- |
| **Windows 10** | Suport acabat el 14/10/2025. Només rep pedaços qui està inscrit a les actualitzacions ampliades: fins al 12/10/2027 per a ús personal, i fins a l'octubre de 2028, de pagament, per a organitzacions |
| **Office 2021** | Suport acabat el 13/10/2026 |

Opcions: actualitzar, canviar de sistema (Linux allarga la vida d'un PC que no admet Windows 11), pagar l'ampliació o **aïllar-lo** de la xarxa. «Encara funciona» no és una opció: cada mes surten vulnerabilitats que ja no es corregiran.

## Exercicis resolts

??? example "1. Pots fer-ho amb aquesta llicència?"
    a) Instal·lar en 20 PC de l'empresa un programa «gratuït per a ús personal». b) Modificar un programa GPL i fer-lo servir només dins de l'empresa. c) Vendre un producte tancat que inclou una biblioteca MIT. d) Passar un Windows OEM d'un PC vell a un de nou.

    a) **No**. b) **Sí**, i sense publicar els canvis: l'obligació apareix en **distribuir-lo**. c) **Sí**, mantenint l'avís de l'autor. d) **No**: l'OEM està lligada al primer equip.

??? example "2. Fer una comparativa"
    Tres editors de PDF. Criteris: signatura digital (imprescindible), cost, facilitat. El B no signa. Com el puntues?

    No es puntua: és un requisit **eliminatori** i el B queda fora. Els pesos són per als criteris desitjables. Si es posés un 0 a la signatura, el B encara podria guanyar per barat, i no serviria.

??? example "3. L'equip va lent"
    Un PC amb 8 GB triga quatre minuts a estar a punt. Hi ha 23 programes a l'inici, dos antivirus i un «optimitzador». Pla?

    1. Apuntar com està **ara** (temps, memòria). 2. Treure un antivirus i l'optimitzador, amb la desinstal·lació normal. 3. Desactivar de l'inici el que no cal, **de mica en mica**. 4. Mirar la salut i l'espai del disc. 5. Tornar a mesurar. Si amb això no n'hi ha prou, SSD o memòria.

??? example "4. Una eina portable"
    Un company vol portar en un USB una eina portable per recuperar contrasenyes i fer-la servir als equips dels clients. Què li dius?

    Que cal **autorització escrita** del client, que l'antivirus la bloquejarà i que no es pot demostrar d'on surt la versió. Si és per a una tasca concreta, es baixa de la font oficial, se'n verifica la signatura, es fa servir i es treu. I un USB que passa per molts equips és una bona manera d'escampar infeccions.

## Preguntes de repàs

??? question "Un programa és gratuït. És programari lliure?"
    No necessàriament. El *freeware* és gratuït però no permet veure ni modificar el codi.

??? question "Vols fer servir codi amb llicència GPL dins d'un programa tancat que vendràs. Pots?"
    No sense publicar-lo amb la GPL. Amb una llicència MIT, sí, mantenint l'avís.

??? question "Per què s'han de fixar els pesos abans de comparar?"
    Per no ajustar-los inconscientment perquè guanyi el que ja ens agradava.

??? question "Has esborrat unes fotos d'un disc dur. Què és el primer que has de fer?"
    Deixar de fer-lo servir, perquè res no escrigui a sobre.

??? question "Convé desfragmentar un SSD?"
    No. No millora la velocitat i el desgasta. Necessita TRIM.

??? question "Un logotip es veu borrós en imprimir-lo gran. Què ha passat?"
    És un mapa de bits. Cal la versió vectorial (SVG).

??? question "Un programa demana 8 GB de RAM mínims. N'hi ha prou amb un equip de 8 GB?"
    Per obrir-lo, potser; per treballar-hi, no. El sistema i els altres programes també en necessiten.
