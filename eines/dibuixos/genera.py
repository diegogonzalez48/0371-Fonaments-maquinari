"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def blocs():
    d = Dibuix("blocs-ordinador", 440, "Les peces d'un ordinador i com es parlen",
        "La CPU és al centre i es comunica amb la memòria RAM, amb la gràfica i els discos NVMe per PCIe, i amb el xipset, d'on pengen els discos SATA, els ports USB i la xarxa.")
    d.bloc(400, 150, 190, 84, "CPU", "executa instruccions", c="t", ple=True, mida=20)
    d.bloc(122, 150, 176, 84, "Memòria RAM", "dades en ús", "es buida en apagar", c="b")
    d.bloc(680, 104, 176, 62, "Gràfica", "PCIe x16", c="o"); d.bloc(680, 196, 176, 62, "SSD NVMe", "PCIe x4 · M.2", c="o")
    d.bloc(400, 290, 190, 62, "Xipset", "reparteix la resta", c="l")
    d.linia([(212, 150), (303, 150)], BLAU, 4, doble=True); d.text(257, 138, "molt ràpid", 13, BLAU, pes=600)
    d.linia([(497, 134), (540, 134), (540, 104), (590, 104)], TARONJA, 4, doble=True); d.linia([(497, 166), (540, 166), (540, 196), (590, 196)], TARONJA, 4, doble=True)
    d.linia([(400, 194), (400, 257)], LILA, 3, doble=True)
    for x, t, s in ((122, "Discos SATA", "fins a 6 Gbit/s"), (680, "USB, xarxa, so", "perifèrics")):
        d.bloc(x, 290, 176, 62, t, s, c="g"); d.linia([(x + (90 if x < 400 else -90), 290), (303 if x < 400 else 497, 290)], SUAU, 2.6, doble=True)
    d.nota(344, "Com més a prop de la CPU, més ràpid. Per això la gràfica i l'NVMe hi van directes.", "Una segona ranura M.2 pot compartir línies amb els ports SATA: ho diu el manual de la placa.", "L'esquema és el d'un equip de sobretaula actual. Cada placa reparteix les línies a la seva manera.")
    return d


def jerarquia():
    d = Dibuix("jerarquia-memoria", 404, "Si un accés a la memòria cau fos un segon…",
        "Escala de temps d'accés. Si la memòria cau L1 trigués un segon, la RAM trigaria un minut i quaranta segons, un SSD NVMe unes catorze hores i un disc dur uns quatre mesos.")
    dades = (("Memòria cau L1", "1 ns", "1 segon", "de KB a MB", "t", 120), ("Memòria RAM", "100 ns", "1 minut i 40 segons", "8–64 GB", "b", 210), ("SSD NVMe", "50 µs", "gairebé 14 hores", "centenars de GB a TB", "o", 330), ("Disc dur", "10 ms", "gairebé 4 mesos", "diversos TB", "v", 470))
    d.text(28, 72, "Temps real", 13, SUAU, "start"); d.text(330, 72, "A la nostra escala", 13, SUAU, "start"); d.text(772, 72, "Mida habitual", 13, SUAU, "end")
    for i, (n, r, e, m, c, w) in enumerate(dades):
        y = 84 + i * 60; d.caixa(28, y, 744, 50, C[c][1], C[c][0], 8, 1.6)
        d.text(44, y + 31, n, 16, C[c][0], "start", 700); d.text(290, y + 31, r, 15, anc="end", mono=True); d.text(330, y + 32, e, 18, anc="start", pes=700); d.text(756, y + 31, m, 14, SUAU, "end")
    d.nota(338, "Són ordres de magnitud, no mesures d'un equip concret. Quan falta RAM i el sistema fa servir el disc,", "passa de minuts a hores: per això l'ordinador sembla aturat.")
    return d


def arrencada():
    d = Dibuix("arrencada-avaries", 410, "Fins on arriba? Així se sap què falla",
        "Del botó al sistema: la font, el firmware, el POST, el gestor d'arrencada i el nucli. Per a cada fase, el que es veu quan s'hi atura i què cal mirar.")
    fases = (("g", "Font", "230 V → 12 V"), ("b", "UEFI i POST", "prova bàsica"), ("l", "Gestor", "a la partició ESP"), ("t", "Sistema", "nucli i serveis"))
    xs = d.cadena(104, fases, 64)
    casos = ((("Res de res", ""), ("cable, interruptor", "font, botó")), (("Ventiladors,", "sense imatge"), ("LED o codi: RAM,", "vídeo, CPU")), (("«No bootable", "device»"), ("ordre, disc,", "UEFI o CSM")), (("Pantalla d'error", "o reinicis"), ("disc, controladors,", "última actualització")))
    d.text(28, 168, "Si s'atura aquí, es veu…", 14, VERMELL, "start", 700); d.text(28, 264, "I es mira…", 14, TEAL, "start", 700)
    for x, (a, b) in zip(xs, casos):
        for y, (l1, l2), c in ((180, a, "v"), (276, b, "t")):
            d.caixa(x - 81, y, 162, 60, C[c][1], C[c][0], 8, 1.5); d.text(x, y + (26 if l2 else 35), l1, 14, pes=600); d.text(x, y + 45, l2, 14, pes=600)
    d.nota(352, "Primer es mira fins on ha arribat i després es toca. Canviar peces a l'atzar no és diagnosticar.")
    return d


def taules():
    d = Dibuix("mbr-gpt", 400, "El mateix disc, amb dues taules",
        "En un disc MBR la taula és només al primer sector i admet quatre particions primàries. En un disc GPT hi ha una taula al principi i una còpia al final, i una partició ESP amb els carregadors.")
    def disc(y, t, c, parts):
        d.text(28, y, t, 16, C[c][0], "start", 700); x = 28
        for n, s, w, k in parts:
            d.caixa(x, y + 14, w - 4, 66, C[k][1], C[k][0], 5, 1.6); d.text(x + w / 2 - 2, y + (44 if s else 52), n, 14, C[k][0], pes=700); d.text(x + w / 2 - 2, y + 64, s, 13, SUAU); x += w
    disc(80, "MBR · equips antics", "o", (("MBR", "512 B", 70, "v"), ("Primària 1", "", 170, "g"), ("Primària 2", "", 170, "g"), ("Primària 3", "", 170, "g"), ("Primària 4", "", 168, "g")))
    d.text(28, 184, "Fins a 2 TiB. Si es fa malbé el primer sector, es perd la taula.", 14, anc="start")
    disc(222, "GPT · equips amb UEFI", "t", (("GPT", "taula", 70, "t"), ("ESP", "FAT32", 90, "l"), ("Sistema", "NTFS o ext4", 220, "b"), ("Dades", "", 200, "b"), ("…", "fins a 128", 98, "g"), ("GPT", "còpia", 70, "t")))
    d.text(28, 326, "La còpia del final permet recuperar la taula. A l'ESP hi ha els carregadors .efi.", 14, anc="start")
    d.nota(342, "El primer sector d'un disc GPT porta un MBR «de protecció», perquè els programes antics no el creguin buit.")
    return d


def pxe():
    d = Dibuix("pxe-pas-a-pas", 524, "Arrencar per xarxa, pas a pas",
        "El client demana adreça. El DHCP li dona l'adreça, el servidor d'arrencada i el nom del fitxer. El client baixa el fitxer per TFTP, arrenca iPXE, rep el menú de FOG i baixa la imatge.")
    for x, n, s, c in ((120, "Equip client", "sense sistema", BLAU), (400, "Servidor DHCP", "", LILA), (680, "Servidor FOG", "TFTP, HTTP i NFS", TEAL)):
        (d.pc if c == BLAU else d.servidor)(x, 96, c); d.text(x, 138, n, 15, pes=700); d.text(x, 156, s, 13, SUAU); d.linia([(x, 166), (x, 440)], VORA, 2, "5 5")
    for i, (a, b, t, s, c) in enumerate(((120, 400, "«Necessito una adreça»", "", BLAU), (400, 120, "adreça i next-server", "i filename: què ha de baixar", LILA), (120, 680, "TFTP: dona'm ipxe.efi", "client UEFI. Amb BIOS, undionly.kpxe", BLAU), (680, 120, "menú: registrar, capturar o desplegar", "", TEAL), (680, 120, "la imatge, a trossos", "unicast: a un equip · multicast: a tots alhora", TEAL))):
        y = 196 + i * 54; d.linia([(a, y), (b, y)], c, 2.8, fletxa=True); m = (a + b) / 2; d.etiqueta(m, y - 1, t, c, FONS, 14, w=len(t) * 7.6 + 18); d.numero(a + (22 if b > a else -22), y, i + 1, c)
        if s: d.text(m, y + 26, s, 13, SUAU)
    d.nota(454, "Si té adreça i no passa d'aquí: next-server o filename. Si baixa el fitxer i no arrenca: BIOS o UEFI, o Secure Boot.", "Dos DHCP a la mateixa xarxa es trepitgen: per això es fa en una xarxa aïllada.")
    return d


def passadissos():
    d = Dibuix("passadis-fred-calent", 420, "L'aire fred entra per davant i el calent surt per darrere",
        "Dos bastidors cara a cara comparteixen el passadís fred. Cada un expulsa l'aire calent cap a un passadís calent, d'on torna a la refrigeració. Un forat sense tapa deixa que l'aire calent torni al davant.")
    d.caixa(28, 70, 170, 250, VERMELL_C, VERMELL, 10, 1.5); d.caixa(602, 70, 170, 250, VERMELL_C, VERMELL, 10, 1.5); d.caixa(310, 70, 180, 250, BLAU_C, BLAU, 10, 1.5)
    d.text(113, 98, "Passadís CALENT", 15, VERMELL, pes=700); d.text(687, 98, "Passadís CALENT", 15, VERMELL, pes=700); d.text(400, 98, "Passadís FRED", 15, BLAU, pes=700)
    for x in (204, 496):
        d.caixa(x, 70, 100, 250, FONS, TINTA, 6, 2); d.text(x + 50, 312, "bastidor", 13, SUAU)
        for i in range(6):
            buit = x == 496 and i == 2
            d.caixa(x + 8, 80 + i * 36, 84, 28, FONS if buit else GRIS_C, VERMELL if buit else SUAU, 4, 1.6, "4 3" if buit else ""); d.text(x + 50, 99 + i * 36, "forat" if buit else ("SAI" if i == 5 else "servidor"), 13, VERMELL if buit else TINTA)
    for y in (130, 202, 238):
        d.linia([(360, y), (308, y)], BLAU, 3.4, fletxa=True); d.linia([(440, y), (492, y)], BLAU, 3.4, fletxa=True) if y != 166 else None
        d.linia([(200, y), (150, y)], VERMELL, 3.4, fletxa=True); d.linia([(600, y), (650, y)], VERMELL, 3.4, fletxa=True)
    d.linia([(640, 166), (452, 166)], VERMELL, 2.6, "6 4", True); d.creu(660, 166)
    d.text(400, 290, "18–27 °C a l'entrada", 14, BLAU, pes=600)
    d.nota(336, "Pels forats buits, l'aire calent torna al davant i escalfa els altres servidors: es tapen amb panells cecs.", "El SAI va a baix de tot perquè pesa. El marge de 18 a 27 °C és el que recomana l'ASHRAE.")
    return d


desa(blocs, jerarquia, arrencada, taules, pxe, passadissos)
