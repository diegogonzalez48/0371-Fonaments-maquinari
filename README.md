# 0371 · Fonaments de maquinari (ASIX1)

**🌐 Web dels apunts: <https://diegogonzalez48.github.io/0371-Fonaments-maquinari/>**

Apunts de teoria del mòdul **0371 (MP05) Fonaments de maquinari** del CFGS ASIX, perfil professional en
ciberseguretat, 1r curs, organitzats per resultats d'aprenentatge (RA1–RA5) i activitats (A1–A7), i aplicats al
taller (punts ESD, equips de sobretaula) i al laboratori (SuperMicro H8DGT-HF amb IPMI, Proxmox VE 9, FOG
Project, GLPI i emulador Redfish).

| Activitat | Tema | RA |
| --- | --- | --- |
| [Taller i laboratori](docs/laboratori.md) | Espais, normes i serveis | — |
| [A1](docs/a1-seguretat.md) | Treballar amb seguretat al taller | RA5 |
| [A2](docs/a2-muntatge.md) | Analitzar, muntar i connectar un equip | RA1 |
| [A3](docs/a3-firmware-diagnosi.md) | Firmware (UEFI, Secure Boot, TPM), diagnosi i avaries | RA1, RA3 |
| [A4](docs/a4-programari.md) | Seleccionar, instal·lar i inventariar programari | RA2 |
| [A5](docs/a5-imatges.md) | Crear, desplegar i restaurar imatges (Clonezilla, Sysprep, FOG) | RA3 |
| [A6](docs/a6-cpd.md) | Maquinari de CPD i gestió fora de banda (IPMI, Redfish) | RA4 |
| [A7](docs/a7-inventari-residus.md) | Inventari, documentació i residus | RA4, RA5 |
| [Annex](docs/annex-historic.md) | Del material de 2021-22 a 2026-27 | — |

## Web

El web es genera amb [Zensical](https://zensical.org/) (successor de Material for MkDocs, que llegeix el mateix
`mkdocs.yml`) i es publica a GitHub Pages automàticament amb cada `push` a `main`.

Per activar-ho la primera vegada: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Treballar en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

Les pàgines són fitxers Markdown a `docs/`; el menú es defineix a `mkdocs.yml`.

## Manteniment

El web és estàtic: el risc és a la cadena de construcció (Python, Zensical i les actions), no al servidor.
Aquest repositori comparteix la plantilla de manteniment amb MP07, MP08, MP14, C037, C038 i 0374.

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Zensical (generador) | 0.1.8 (beta, MIT) | sense data; manté `mkdocs.yml` |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner de GitHub Actions | `ubuntu-26.04` | 29/05/2031 |
| Actions (checkout, setup-python, pages) | fixades per SHA | Node 24: 30/04/2028 |

**Automàtic**

- Dependabot obre cada dilluns una PR agrupada si hi ha versions noves (amb 7 dies d'espera).
- El workflow *Auditoria de seguretat* passa `pip-audit` (PyPI i OSV) a cada *push*, PR i l'1 de cada mes, i revisa els enllaços externs.
- Cal tenir actives les alertes de Dependabot i el *secret scanning* amb *push protection* a *Settings → Advanced Security*.

**Revisions manuals**: cada setembre, fusionar les PR pendents i revisar aquesta taula; abans de l'octubre de
2030, passar a Python 3.15; abans del maig de 2031, canviar el runner a la següent LTS d'Ubuntu.

### Actualitzar les dependències a mà

```bash
pip install pip-tools
pip-compile --generate-hashes --strip-extras --allow-unsafe -o requirements.txt requirements.in
pip-compile --generate-hashes --strip-extras --allow-unsafe -o .github/audit/requirements.txt .github/audit/requirements.in
```

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Els textos oficials del currículum són de la Generalitat de Catalunya.
