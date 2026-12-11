# A7 · Inventari, documentació i residus

> **RA4.** Implanta maquinari específic de centres de processament de dades (CPD), analitzant-ne les
> característiques i aplicacions.
>
> **RA5.** Compleix les normes de prevenció de riscos laborals i de protecció ambiental, identificant-ne els
> riscos associats, les mesures i els equips per prevenir-los.

!!! abstract "A7 · Inventari, documentació i residus (3 h, setmanes 27–28)"
    - **Pt7** Inventari del maquinari de l'aula i del rack amb GLPI, organització de la documentació i els
      controladors, i pla de residus del taller.
    - **Q7** Qüestionari d'inventari i residus.
    - **Pe3** Prova individual del RA4 i el RA5 (setmana 27).

## 1. Inventari de maquinari

Sense inventari no se sap què cal mantenir, què està en garantia ni què cal substituir. Un bon inventari
registra, per a cada equip:

| Dada | Exemple |
| --- | --- |
| Identificador i etiqueta | `EMP-SRV-001` (etiqueta física amb codi QR o de barres) |
| Tipus, marca, model i número de sèrie | Servidor, SuperMicro, H8DGT-HF |
| Components | CPU, RAM, discos, targetes |
| Ubicació | Rack 1, posicions U10–U11 |
| Estat i garantia | En servei; garantia fins a… |
| Responsable | Departament de sistemes |
| Firmware i controladors | Versions instal·lades |

Amb **GLPI** i el seu agent, la major part d'aquestes dades s'omplen soles; la ubicació, l'etiqueta i la
garantia s'afegeixen a mà. La informació del maquinari surt de les taules **SMBIOS** del firmware
(`dmidecode`), un estàndard de DMTF.

### 1.1 Plànol del rack

Un esquema amb què hi ha a cada unitat U, de dalt a baix: safates de connexió, commutadors, servidors, SAI
(sempre a baix, perquè pesa). S'actualitza a cada canvi.

## 2. Documentació tècnica

| Què | On |
| --- | --- |
| Manuals i fitxes tècniques (PDF del fabricant) | Repositori de documentació, per model |
| Controladors i firmware | Carpeta per model i versió, amb el resum SHA-256 |
| Procediments (canvi de disc, actualització de firmware) | Informes tècnics de les pràctiques |
| Incidències | GLPI (mòdul d'incidències) |
| Accessoris (rails, cables, claus) | Inventari, associats a l'equip |

Una organització habitual: `documentacio/<fabricant>/<model>/{manuals,controladors,firmware,procediments}`.

## 3. Residus del taller

Al taller i al CPD es generen residus que **no es poden llençar a les escombraries**:

| Residu | Perill | Destinació |
| --- | --- | --- |
| Equips i components electrònics (RAEE) | Metalls pesants, plàstics amb retardants de flama | Punt de recollida de RAEE o gestor autoritzat |
| Piles i bateries (liti, plom del SAI) | Incendi, contaminació | Contenidor de piles i bateries; les de SAI, al gestor |
| Tòners i cartutxos | Pols de tòner | Recollida selectiva o retorn al fabricant |
| Pasta tèrmica, dissolvents de neteja | Químics | Residu especial |
| Embalatges (cartró, plàstic) | — | Recollida selectiva |

| Normativa | Contingut |
| --- | --- |
| RD 110/2015 | Residus d'aparells elèctrics i electrònics (RAEE) |
| Reglament (UE) 2023/1542 | Piles i bateries: recollida, reciclatge i bateries extraïbles |
| Agència de Residus de Catalunya | Gestors autoritzats i deixalleries |

!!! tip "Abans que residu, reutilització"
    Un equip que ja no serveix a l'empresa pot servir a una entitat o a l'aula. Abans de donar-lo o llençar-lo,
    **esborrar les dades de manera segura** (sobreescriptura o esborrat criptogràfic del disc) o destruir el
    disc: un disc llençat amb dades és una fuita d'informació.

## 4. Comprovació

**Pt7:** informe de GLPI amb el maquinari de l'aula i del rack, etiquetes posades, plànol del rack, estructura
del repositori de documentació i pla de residus del taller (residu, contenidor, gestor i normativa).

## Autoavaluació

??? question "Per què el SAI va a la part baixa del rack?"
    Perquè és l'equip més pesant (bateries): baixa el centre de gravetat i es manipula amb menys risc.

??? question "D'on treu GLPI el model i el número de sèrie de la placa?"
    De les taules SMBIOS del firmware, que l'agent llegeix en fer l'inventari.

??? question "Què cal fer amb el disc d'un equip que es dona a una entitat?"
    Esborrar-ne les dades de manera segura (o substituir-lo) perquè no es puguin recuperar.

??? question "On es porten les bateries de plom d'un SAI?"
    A un gestor autoritzat de residus o al punt de recollida que indiqui el proveïdor, mai a les escombraries.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 4g Documenta procediments, incidències i paràmetres utilitzats en la instal·lació i configuració de dispositius de maquinari. | 2 |
| 4h Utilitza eines d'inventariat, registrant les característiques dels dispositius de maquinari. | 1 |
| 4i Classifica i organitza la documentació tècnica, els controladors, les utilitats i els accessoris del maquinari. | 2 |
| 5f Identifica possibles fonts de contaminació de l'entorn ambiental. | 3 |
| 5g* Classifica els residus generats per la retirada selectiva segons la normativa de RAEE i de bateries. | 3 |
| 5h Valora l'ordre i la neteja d'instal·lacions i equips com a primer factor de prevenció de riscos. | 1.1, 3 |
