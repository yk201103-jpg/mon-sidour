# -*- coding: utf-8 -*-
def R(d, a, b, **kw):
    for i in range(a, b + 1):
        d.setdefault(i, {}).update(kw)
    return d

AT = {1: "Avot · les Patriarches", 2: "Guévourot · la puissance de D.", 3: "Kédouchat Hachem · la sainteté",
      4: "Daat · la connaissance", 5: "Téchouva · le retour", 6: "Séli'ha · le pardon", 7: "Guéoula · la délivrance",
      8: "Réfoua · la guérison", 9: "Birkat hachanim · l'année et les récoltes", 10: "Kibouts galouyot · le rassemblement des exilés",
      11: "Michpat · la justice", 12: "Contre les délateurs", 13: "Tsadikim · les justes", 14: "Yérouchalayim · Jérusalem",
      15: "Malkhout David · la royauté de David", 16: "Choméa téfila · l'écoute de la prière", 17: "Avoda · le service du Temple",
      18: "Hodaa · la reconnaissance", 19: "Chalom · la paix"}
KAD = "Kaddich · seulement avec minyan"
BAR = "Barékhou · seulement avec minyan"
N_ETE = "En été, de Pessa'h jusqu'au soir du 4 décembre (le 5 décembre l'année qui précède une année bissextile), on dit Barékhénou. Règle de la diaspora."
N_HIV = "En hiver, du soir du 4 décembre (le 5 décembre l'année qui précède une année bissextile) jusqu'à la veille de Pessa'h, on dit Barekh alénou. Règle de la diaspora."
N_TAL = "Été, de Pessa'h à Chémini Atséret : Morid hatal. Hiver, de Chémini Atséret à Pessa'h : Machiv haroua'h oumorid haguéchém."
N_AVOT = "S'incliner à « Baroukh », se redresser à « Ado-naï ». Même geste à la conclusion de cette bénédiction."
N_MODIM = "S'incliner à « Modim » et se redresser avant le Nom. Même geste à la conclusion « Baroukh Ata ... hatov chimkha »."
N_FIN19 = "Les 19 bénédictions sont dites. Reste debout, pieds joints, pour la conclusion."
N_OSSE = "Reculer de trois pas (gauche, droite, gauche) en restant incliné. S'incliner vers la gauche à « Ossé chalom bimromav », vers la droite à « hou béra'hamav yaassé chalom alénou », puis devant soi à « véal kol amo Yisraël »."
N_KED = "À la répétition de l'officiant. Pieds joints ; on se soulève sur la pointe des pieds à « Kadoch, kadoch, kadoch », « Baroukh » et « Yimlokh »."
INTRO_AMIDA = "Debout, pieds joints, tourné vers Jérusalem. Avancer de trois pas. Se dit à voix basse, en articulant, sans s'interrompre ni parler jusqu'à la fin. L'en-tête indique à quelle bénédiction tu en es sur 19."
N_SHEMA = "Couvrir ses yeux de la main droite et dire ce verset à voix haute, avec concentration. La phrase suivante (Baroukh chem) se dit à voix basse."
N_SPEC_ANENOU = "Jour de jeûne · Anénou"
N_YAALE = "Roch 'Hodech et 'Hol hamoed · Yaalé véyavo"
N_NISSIM = "'Hanouka et Pourim · Al hanissim"
N_AVINU = "Dix jours de pénitence · Avinou Malkénou"
N_NOTAH = "Jours sans Ta'hanoun · Yéhi chem"

def amida(first, t, kedusha=None, anenu_hz=None, anenu=None, yaale=None, modim_n=None, modim_d=None,
          nissim=None, cohanim=None, extra=None, avinu=None, notah=None, summer=None, winter=None, end=None,
          yihyu=None, osse=None, tal=None):
    m = {}
    for n, i in t.items():
        R(m, i, i, hd="%d|%s" % (n, AT[n]))
    R(m, first, first, n="Verset d'ouverture.")
    R(m, t[1], t[1], n=N_AVOT)
    if tal: R(m, tal, tal, n=N_TAL)
    if kedusha: R(m, kedusha[0], kedusha[1], c='minyan', l="Kédoucha · seulement avec minyan", n=N_KED)
    if anenu_hz: R(m, anenu_hz[0], anenu_hz[1], c='special', l="Jeûne public · Anénou de l'officiant")
    if anenu: R(m, anenu[0], anenu[1], c='special', l=N_SPEC_ANENOU)
    if yaale: R(m, yaale[0], yaale[1], c='special', l=N_YAALE)
    if modim_n: R(m, modim_n, modim_n, c='skip'); R(m, t[18], t[18], n=N_MODIM)
    if modim_d: R(m, modim_d[0], modim_d[1], c='minyan', l="Modim dérabanan · seulement avec minyan")
    if nissim: R(m, nissim[0], nissim[1], c='special', l=N_NISSIM)
    if cohanim: R(m, cohanim[0], cohanim[1], c='minyan', l="Bénédiction des Cohanim · seulement avec minyan")
    if extra:
        for (a, b, lab) in extra: R(m, a, b, c='special', l=lab)
    if avinu: R(m, avinu[0], avinu[1], c='special', l=N_AVINU)
    if notah: R(m, notah[0], notah[1], c='special', l=N_NOTAH)
    if summer: R(m, summer, summer, n=N_ETE); R(m, summer, summer + 1, se='s')
    if winter: R(m, winter, winter, n=N_HIV); R(m, winter, winter + 1, se='w'); R(m, winter + 1, winter + 1, hd="9|%s" % AT[9])
    if yihyu: R(m, yihyu, yihyu, hd="0|Conclusion", n=N_FIN19)
    if osse: R(m, osse, osse, n=N_OSSE)
    if end: R(m, end, end, end=1)
    return m

PP, WS, WM, WA = 'Preparatory Prayers', 'Weekday Shacharit', 'Weekday Mincha', 'Weekday Arvit'

# ---------- CHA'HARIT ----------
m_bir = {}
R(m_bir, 1, 1, n="Se laver les mains avec un récipient : trois fois sur chaque main en alternant, en commençant par la droite. Lever les mains, puis dire la bénédiction avant de les essuyer.")
R(m_bir, 3, 3, n="Acher yatsar : se dit après être allé aux toilettes, le matin comme à chaque fois dans la journée.")
R(m_bir, 5, 5, n="Élohaï néchama : s'enchaîne directement après Acher yatsar.")
R(m_bir, 7, 7, n="Les bénédictions du matin se disent à la suite, une par une.")
R(m_bir, 15, 15, n="La bénédiction suivante (chéassa li kol tsorki) ne se dit ni le 9 Av ni à Kippour.")
R(m_bir, 21, 21, c='skip'); R(m_bir, 23, 24, c='skip')
m_tal = R({}, 1, 1, c='full'); R(m_tal, 2, 2, n="Debout. Tenir le talit déployé derrière soi, dire la bénédiction, puis s'en couvrir la tête et s'en envelopper un instant avant de le laisser retomber sur les épaules.")
m_tef = R({}, 1, 1, c='full'); R(m_tef, 2, 2, n="Poser le boîtier sur le biceps du bras faible, face au cœur. Dire la bénédiction, serrer, puis faire sept tours autour de l'avant-bras. Ne pas parler entre le bras et la tête. Placer ensuite la téfila de la tête au-dessus du front, à la naissance des cheveux, puis finir les tours sur la main."); R(m_tef, 4, 5, c='full')
m_mp = R({}, 12, 12, n=N_SHEMA)
m_ket = R({}, 31, 34, c='minyan', l=KAD)
m_hodu = R({}, 6, 7, c='special', l="Dix jours de pénitence et Hochaana Raba"); R(m_hodu, 8, 8, n="On se lève pour les versets suivants.")
m_pdz = {}
R(m_pdz, 1, 1, n="Baroukh chéamar ouvre les Psaumes de louange. Debout.{tz} Tiens les deux tsitsit de devant dans la main droite et embrasse-les à la fin.{/} À partir d'ici et jusqu'après la Amida, on ne s'interrompt pas pour parler.")
for i in (2, 3, 4, 7, 8, 9, 10, 12, 14, 15, 16, 17): R(m_pdz, i, i, c='full')
R(m_pdz, 5, 5, n="Achré (Psaume 145). On peut s'asseoir. Au verset « Potéa'h ète yadékha », ouvrir les mains et penser que D. nourrit chaque créature.")
R(m_pdz, 13, 13, n="Debout pour Vaïvarekh David."); R(m_pdz, 13, 13, c='full')
R(m_pdz, 18, 18, n="Yichtaba'h clôt les Psaumes de louange. Debout.")
R(m_pdz, 19, 20, c='special', l="Dix jours de pénitence · Psaume 130")
R(m_pdz, 21, 22, c='minyan', l=KAD); R(m_pdz, 23, 25, c='minyan', l=BAR)
m_sh = {}
R(m_sh, 1, 1, n="Assis. Première bénédiction avant le Chéma : Yotser or.{tf} On touche la téfila du bras à « yotser or » et celle de la tête à « ouvoré 'hochekh ».{/}")
R(m_sh, 3, 3, n="La Kédoucha de Yotser se dit assis, même si l'on prie seul.")
R(m_sh, 6, 6, n="Deuxième bénédiction : Ahavat olam.")
R(m_sh, 9, 9, n=N_SHEMA + " Avant de commencer, penser que l'on accomplit le commandement de réciter le Chéma.{tz} À « Vayomer », tenir les tsitsit et les embrasser à chaque mention du mot « tsitsit ».{/}")
R(m_sh, 19, 19, n="Au mot « Téhilot », se lever et se préparer à la Amida. On enchaîne « Gaal Yisraël » et la Amida sans aucune interruption, sans même répondre Amen.")
m_am = amida(1, {1: 2, 2: 3, 3: 9, 4: 10, 5: 11, 6: 12, 7: 13, 8: 17, 9: 19, 10: 22, 11: 23, 12: 24, 13: 25, 14: 26, 15: 27, 16: 28, 17: 32, 18: 41, 19: 65},
             kedusha=(6, 8), anenu_hz=(14, 16), anenu=(29, 30), yaale=(33, 38), modim_n=40, modim_d=(42, 44), nissim=(45, 48),
             cohanim=(50, 64), avinu=(73, 105), notah=(106, 107), summer=18, winter=20, end=71, yihyu=66, osse=70, tal=4)
R(m_am, 72, 72, c='skip', n="À Roch 'Hodech, on dit ici le Hallel (non inclus pour l'instant).")
m_vid = {}
R(m_vid, 1, 1, n="Debout, légèrement incliné. À chaque faute énumérée (achamnou, bagadnou...), se frapper doucement la poitrine du poing droit.")
R(m_vid, 3, 3, n="Les Treize attributs de miséricorde (Ado-naï, Ado-naï, El ra'houm vé'hanoun...) ne se disent qu'avec minyan. Seul, on les saute ou on les lit avec la cantillation, comme une lecture de la Torah.")
R(m_vid, 5, 5, n="S'asseoir pour le Psaume 25 (Néfilat apayim). Chez les Séfarades on ne penche pas la tête sur le bras.")
R(m_vid, 10, 10, c='skip'); R(m_vid, 11, 11, c='skip'); R(m_vid, 12, 12, c='minyan', l=KAD)
R(m_vid, 13, 32, c='special', l="Lundi et jeudi · supplications ajoutées"); R(m_vid, 33, 33, c='minyan', l=KAD)
m_uva = R({}, 3, 7, c='minyan', l="Kaddich Titkabal · seulement avec minyan"); R(m_uva, 8, 9, c='minyan', l="Retour du Séfer Torah · seulement avec minyan")
m_ash = R({}, 4, 4, n="Les jours sans Ta'hanoun, on saute le psaume Lamnatséa'h (Psaume 20) qui suit.")
m_by = R({}, 1, 1, n="Les jours sans Ta'hanoun, on ne dit pas Téfila léDavid (Psaume 86) : commencer à Beit Yaakov.")
m_song = {}
for d in range(6):
    R(m_song, 2 + 2 * d, 3 + 2 * d, c='d%d' % d)
R(m_song, 14, 25, c='special', l="Jours particuliers · psaumes de jeûne, 'Hanouka, Pourim, maison de deuil")
R(m_song, 27, 29, c='minyan', l=KAD)
m_kav = R({}, 12, 15, c='minyan', l=KAD); R(m_kav, 16, 18, c='minyan', l=BAR)
m_al = R({}, 1, 1, n="Debout. À « vaana'hnou michta'havim », s'incliner."); R(m_al, 4, 5, c='full')

SHA = [
 dict(t="Modé Ani · au réveil", he="מודה אני", ess=True, src=[((PP, 'Modeh Ani'), 3, 3)],
      intro="Dès le réveil, encore au lit et avant même de se laver les mains : cette phrase ne contient pas le Nom divin."),
 dict(t="Bénédictions du matin", he="ברכות השחר", ess=True, src=[((PP, 'Morning Blessings'), 1, 26)], marks=m_bir,
      intro="Après s'être habillé et lavé les mains. Se disent à la maison ou à la synagogue, debout ou assis."),
 dict(t="Bénédictions de la Torah", he="ברכות התורה", ess=True, src=[((PP, 'Torah Blessings'), 1, 4)],
      intro="À dire avant toute étude ou lecture de versets dans la journée. On enchaîne avec la bénédiction des Cohanim, pour étudier tout de suite après avoir béni."),
 dict(t="Pata'h Éliyahou", he="פתיחת אליהו", src=[((WS, 'Petichat Eliyahu'), 3, 10)],
      intro="Texte du Zohar que l'on a l'usage de lire avant la prière. Facultatif."),
 dict(t="Talit", he="עטיפת ציצית", ess=True, req='tg', src=[((WS, 'Order of Talit'), 1, 2)], marks=m_tal, pos="Debout",
      intro="Vérifier les franges avant de s'envelopper."),
 dict(t="Téfilines", he="הנחת תפילין", ess=True, req='tf', src=[((WS, 'Order of Tefillin'), 1, 5)], marks=m_tef,
      intro="En semaine uniquement, jamais Chabbat ni jours de fête. Chez les Séfarades, on pose celle du bras assis et celle de la tête debout, avec une seule bénédiction pour les deux."),
 dict(t="Prière de 'Hanna", he="תפילת חנה", src=[((WS, "Hanna's Prayer"), 1, 1)]),
 dict(t="Akéda et sacrifices", he="עקידה וקרבנות", src=[((WS, 'Morning Prayer'), 1, 18)], marks=m_mp,
      intro="Le récit de la ligature d'Isaac, puis les passages sur les sacrifices quotidiens. Assis."),
 dict(t="L'encens · Kétoret", he="פטום הקטורת", src=[((WS, 'Incense Offering'), 1, 34)], marks=m_ket,
      intro="À lire lentement et avec attention, de préférence dans le texte."),
 dict(t="Hodou", he="הודו", src=[((WS, 'Hodu'), 1, 14)], marks=m_hodu),
 dict(t="Psaumes de louange · Pessouké déZimra", he="פסוקי דזמרה", ess=True, src=[((WS, "Pesukei D'Zimra"), 1, 25)], marks=m_pdz,
      intro="En version essentielle : Baroukh chéamar, Achré, le Psaume 150 et Yichtaba'h. C'est le minimum quand on manque de temps."),
 dict(t="Chéma Yisraël et ses bénédictions", he="קריאת שמע וברכותיה", ess=True, src=[((WS, 'The Shema'), 1, 20)], marks=m_sh, pos="Assis",
      intro="Deux bénédictions avant le Chéma, une après. Le Chéma du matin se dit avant la fin du premier quart de la journée."),
 dict(t="Amida", he="עמידה", ess=True, k='amida', src=[((WS, 'Amida'), 1, 107)], marks=m_am, pos="Debout", intro=INTRO_AMIDA),
 dict(t="Vidouï et Ta'hanoun", he="וידוי ותחנון", src=[((WS, 'Vidui'), 1, 33)], marks=m_vid,
      intro="Ne se dit pas Chabbat, jours de fête, Roch 'Hodech, tout le mois de Nissan, 'Hanouka, Pourim, ni dans la maison d'un endeuillé ou en présence d'un marié."),
 dict(t="Lecture de la Torah", he="קריאת התורה", minyan=True, src=[((WS, 'Torah Reading'), 1, 20)],
      intro="Lundi, jeudi, Roch 'Hodech et jours de jeûne, uniquement avec minyan."),
 dict(t="Achré et Ouva léTsion", he="אשרי · ובא לציון", src=[((WS, 'Ashrei'), 1, 5)], marks=m_ash, pos="Assis"),
 dict(t="Ouva léTsion", he="ובא לציון גואל", src=[((WS, 'Uva LeSion'), 1, 9)], marks=m_uva,
      intro="Contient la Kédoucha déSidra, que l'on dit assis, même seul."),
 dict(t="Beit Yaakov", he="בית יעקב", src=[((WS, 'Beit Yaakov'), 1, 4)], marks=m_by),
 dict(t="Psaume du jour", he="שיר של יום", k='song', src=[((WS, 'Song of the Day'), 1, 29)], marks=m_song,
      intro="Chaque jour de la semaine a son psaume, celui que les Lévites chantaient au Temple. Celui d'aujourd'hui est affiché."),
 dict(t="Kavé et Kétoret", he="קוה · אין כאלהינו", src=[((WS, 'Kaveh'), 1, 18)], marks=m_kav),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((WS, 'Alenu'), 1, 5)], marks=m_al, pos="Debout",
      intro="Dernière prière de l'office. Après Alénou, la prière du matin est terminée.{tf} On retire les téfilines.{/}{tg} Puis on retire le talit.{/}"),
]

# ---------- MIN'HA ----------
m_mk = {}
m_mas = R({}, 11, 11, n="Achré (Psaume 145), assis. Au verset « Potéa'h ète yadékha », ouvrir les mains."); R(m_mas, 14, 15, c='minyan', l=KAD)
m_mam = amida(1, {1: 2, 2: 3, 3: 8, 4: 9, 5: 10, 6: 11, 7: 12, 8: 16, 9: 18, 10: 21, 11: 22, 12: 23, 13: 24, 14: 25, 15: 29, 16: 30, 17: 34, 18: 43, 19: 63},
              kedusha=(7, 7), anenu_hz=(13, 15), anenu=(31, 32), yaale=(35, 40), modim_n=42, modim_d=(44, 44), nissim=(45, 48),
              cohanim=(51, 62), avinu=(72, 104), notah=(105, 106), summer=17, winter=19, end=71, yihyu=64, osse=70, tal=4,
              extra=[(26, 27, "9 Av · Na'hem"), (68, 69, "Jeûne individuel · déclaration et prière")])
R(m_mam, 28, 28, n="Conclusion habituelle de la bénédiction de Jérusalem.")
m_mv = {}
R(m_mv, 1, 1, n="Debout, légèrement incliné. Se frapper doucement la poitrine à chaque faute énumérée.")
R(m_mv, 3, 3, n="Les Treize attributs ne se disent qu'avec minyan. Seul, on les saute ou on les lit avec la cantillation.")
R(m_mv, 5, 5, n="S'asseoir pour le Psaume 25.")
R(m_mv, 10, 14, c='minyan', l="Kaddich Titkabal · seulement avec minyan")
R(m_mv, 15, 15, n="Lamnatséa'h (Psaume 67). On ne le dit pas la veille de Chabbat.")
R(m_mv, 17, 18, c='special', l="Veille de Chabbat · Psaume 93"); R(m_mv, 19, 20, c='special', l="Jeûne public · Psaume 102")
R(m_mv, 21, 23, c='minyan', l=KAD)
MIN = [
 dict(t="Préparation · sacrifices et encens", he="קרבנות", src=[((WM, 'Offerings'), 1, 10)],
      intro="Psaume 84, le sacrifice quotidien et l'encens. Facultatif quand on manque de temps."),
 dict(t="Achré", he="אשרי", ess=True, src=[((WM, 'Offerings'), 11, 15)], marks=m_mas, pos="Assis",
      intro="Min'ha se prie de la demi-heure qui suit midi solaire jusqu'au coucher du soleil. Se laver les mains avant."),
 dict(t="Amida", he="עמידה", ess=True, k='amida', src=[((WM, 'Amida'), 1, 106)], marks=m_mam, pos="Debout", intro=INTRO_AMIDA),
 dict(t="Vidouï et Ta'hanoun", he="וידוי ותחנון", src=[((WM, 'Vidui'), 1, 23)], marks=m_mv,
      intro="Ne se dit pas les jours sans Ta'hanoun, ni à Min'ha la veille de Chabbat ou d'un jour de fête."),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((WM, 'Alenu'), 1, 3)], pos="Debout",
      marks=R({}, 1, 1, n="Debout. À « vaana'hnou michta'havim », s'incliner."),
      intro="Après Alénou, Min'ha est terminée."),
]

# ---------- ARVIT ----------
m_ab = {}
R(m_ab, 1, 2, c='special', l="Soir de Roch 'Hodech · Psaume 104"); R(m_ab, 3, 3, c='full')
R(m_ab, 5, 6, c='minyan', l=KAD); R(m_ab, 8, 10, c='minyan', l=BAR)
m_as = {}
R(m_as, 1, 1, n="Assis. Deux bénédictions avant le Chéma du soir : Maariv aravim, puis Ahavat olam.")
R(m_as, 3, 3, n=N_SHEMA + "{tz} Le soir on ne tient pas les tsitsit.{/}")
R(m_as, 9, 9, n="Deux bénédictions après le Chéma : Émet véémouna, puis Hachkivénou.")
R(m_as, 11, 12, c='minyan', l=KAD)
m_aam = amida(1, {1: 2, 2: 3, 3: 6, 4: 7, 5: 11, 6: 12, 7: 13, 8: 14, 9: 16, 10: 19, 11: 20, 12: 21, 13: 22, 14: 23, 15: 24, 16: 25, 17: 29, 18: 38, 19: 44},
              anenu=(26, 27), yaale=(30, 35), modim_n=37, nissim=(39, 42), summer=15, winter=17, end=50, yihyu=45, osse=49, tal=4,
              extra=[(8, 9, "Sortie de Chabbat et de fête · Ata 'honantanou")])
m_aaf = {}
R(m_aaf, 52, 52, c='skip'); R(m_aaf, 53, 53, c='minyan', l=KAD)
R(m_aaf, 54, 65, c='special', l="Sortie de Chabbat · Chouva, Psaume 91, Véata kadoch")
R(m_aaf, 66, 66, n="Psaume 121, Chir lamaalot.")
R(m_aaf, 67, 69, c='minyan', l=KAD); R(m_aaf, 70, 72, c='minyan', l=BAR)
ARV = [
 dict(t="Ouverture · Véhou ra'houm", he="והוא רחום", ess=True, src=[((WA, 'Barchu'), 1, 10)], marks=m_ab,
      intro="Arvit se prie à partir de la sortie des étoiles. Le Chéma du soir doit être dit après la tombée de la nuit."),
 dict(t="Chéma Yisraël et ses bénédictions", he="קריאת שמע וברכותיה", ess=True, src=[((WA, 'The Shema'), 1, 12)], marks=m_as, pos="Assis"),
 dict(t="Amida", he="עמידה", ess=True, k='amida', src=[((WA, 'Amidah'), 1, 50)], marks=m_aam, pos="Debout",
      intro=INTRO_AMIDA + " Le soir, l'officiant ne répète pas la Amida."),
 dict(t="Après la Amida", he="שיר למעלות", ess=True, src=[((WA, 'Amidah'), 51, 72)], marks=m_aaf),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((WA, 'Alenu'), 1, 3)], pos="Debout",
      marks=R({}, 1, 1, n="Debout. À « vaana'hnou michta'havim », s'incliner."),
      intro="Après Alénou, Arvit est terminée."),
]

SERVICES = [
 ('matin', "Cha'harit", 'שחרית', 'Matin', SHA),
 ('midi', "Min'ha", 'מנחה', 'Après-midi', MIN),
 ('soir', 'Arvit', 'ערבית', 'Soir', ARV),
]

# ================= CHABBAT =================
A7 = {1: AT[1], 2: AT[2], 3: AT[3], 4: "Kédouchat hayom · la sainteté du Chabbat", 5: AT[17], 6: AT[18], 7: AT[19]}
INTRO_AMIDA7 = "Debout, pieds joints, tourné vers Jérusalem. Avancer de trois pas. À voix basse, sans s'interrompre. La Amida de Chabbat compte 7 bénédictions : les trois premières et les trois dernières sont celles de la semaine, celle du milieu est propre au Chabbat."
def amida7(first, t, kedusha=None, yaale=None, modim_n=None, modim_d=None, nissim=None, cohanim=None,
           extra=None, end=None, yihyu=None, osse=None, tal=None, ked_label="Kédoucha · seulement avec minyan"):
    m = {}
    for n, i in t.items(): R(m, i, i, hd="%d|%s" % (n, A7[n]))
    R(m, first, first, n="Verset d'ouverture."); R(m, t[1], t[1], n=N_AVOT)
    if tal: R(m, tal, tal, n=N_TAL)
    if kedusha: R(m, kedusha[0], kedusha[1], c='minyan', l=ked_label, n=N_KED)
    if yaale: R(m, yaale[0], yaale[1], c='special', l=N_YAALE)
    if modim_n: R(m, modim_n, modim_n, c='skip'); R(m, t[6], t[6], n=N_MODIM)
    if modim_d: R(m, modim_d[0], modim_d[1], c='minyan', l="Modim dérabanan · seulement avec minyan")
    if nissim: R(m, nissim[0], nissim[1], c='special', l=N_NISSIM)
    if cohanim: R(m, cohanim[0], cohanim[1], c='minyan', l="Bénédiction des Cohanim · seulement avec minyan")
    if extra:
        for (a, b, lab) in extra: R(m, a, b, c='special', l=lab)
    if yihyu: R(m, yihyu, yihyu, hd="0|Conclusion", n="Les 7 bénédictions sont dites. Reste debout, pieds joints, pour la conclusion.")
    if osse: R(m, osse, osse, n=N_OSSE)
    if end: R(m, end, end, end=1)
    return m
KS, SA, SE, SS, SM, DM, SMI, HV = 'Kabbalat Shabbat', 'Shabbat Arvit', 'Shabbat Evening', 'Shabbat Shacharit', 'Shabbat Mussaf', 'Daytime Meal', 'Shabbat Mincha', 'Havdalah'
N_AL = R({}, 1, 1, n="Debout. À « vaana'hnou michta'havim », s'incliner.")

# --- vendredi soir ---
m_ks = R({}, 1, 6, c='full')
R(m_ks, 7, 7, n="Debout pour Mizmor léDavid (Psaume 29).")
R(m_ks, 8, 8, n="Lékha dodi : on accueille le Chabbat. Le refrain « Lékha dodi likrat kala » se reprend après chaque strophe.")
R(m_ks, 19, 19, n="Aux derniers mots, « Boï khala », on se tourne pour accueillir le Chabbat : d'abord vers la droite, puis vers la gauche, puis devant soi.")
R(m_ks, 24, 24, n="Psaume du Chabbat. En le disant, on reçoit le Chabbat sur soi : à partir d'ici, plus aucun travail.")
R(m_ks, 26, 29, c='full'); R(m_ks, 30, 34, c='minyan', l=KAD)
m_sab = R({}, 1, 2, c='full'); R(m_sab, 4, 4, c='minyan', l=KAD); R(m_sab, 5, 7, c='minyan', l=BAR)
m_sas = {}
R(m_sas, 1, 1, n="Assis. Deux bénédictions avant le Chéma du soir.")
R(m_sas, 3, 3, n=N_SHEMA)
R(m_sas, 10, 10, n="Deux bénédictions après le Chéma. Le soir de Chabbat, Hachkivénou se termine par « haporès soukat chalom ».")
R(m_sas, 12, 12, n="Véchamérou : debout, juste avant la Amida.")
R(m_sas, 13, 14, c='minyan', l=KAD)
m_saa = amida7(1, {1: 2, 2: 3, 3: 6, 4: 7, 5: 11, 6: 20, 7: 26}, yaale=(12, 17), modim_n=19, nissim=(21, 24), end=32, yihyu=27, osse=31, tal=4)
m_sav = {}
R(m_sav, 33, 33, c='skip'); R(m_sav, 34, 34, n="Vaykhoulou : debout, après la Amida. En minyan on le dit tous ensemble, à voix haute.")
R(m_sav, 35, 37, c='minyan', l="Bénédiction Méèn chéva de l'officiant · seulement avec minyan")
R(m_sav, 38, 42, c='minyan', l="Kaddich Titkabal · seulement avec minyan")
R(m_sav, 43, 43, n="Psaume 23, Mizmor léDavid.")
R(m_sav, 44, 46, c='minyan', l=KAD); R(m_sav, 47, 48, c='minyan', l=BAR)
m_sal = dict(N_AL); R(m_sal, 3, 3, c='skip'); R(m_sal, 4, 18, c='full')
m_kid = R({}, 1, 7, c='full')
R(m_kid, 8, 8, n="Debout, la coupe de vin pleine dans la main droite. Tous les présents écoutent et répondent Amen ; ils s'acquittent ainsi du Kiddouch.")
R(m_kid, 10, 10, n="Bénédiction sur le vin.")
R(m_kid, 12, 12, n="Bénédiction du Kiddouch. En la disant, penser que l'on accomplit le commandement de sanctifier le Chabbat.")
R(m_kid, 13, 13, c='skip', n="S'asseoir et boire la plus grande partie de la coupe, puis en donner aux présents.")
VEN = [
 dict(t="Kabalat Chabbat · l'accueil du Chabbat", he="קבלת שבת", ess=True, src=[((KS,), 1, 34)], marks=m_ks,
      intro="Vendredi soir, après Min'ha et l'allumage des bougies. En version essentielle : Mizmor léDavid, Lékha dodi et les Psaumes 92 et 93."),
 dict(t="Ouverture d'Arvit", he="ברכו", ess=True, src=[((SA, 'Barchu'), 1, 7)], marks=m_sab),
 dict(t="Chéma Yisraël et ses bénédictions", he="קריאת שמע וברכותיה", ess=True, src=[((SA, 'The Shema'), 1, 14)], marks=m_sas, pos="Assis"),
 dict(t="Amida", he="עמידה", ess=True, k='amida', tot=7, src=[((SA, 'Magen Avot'), 1, 32)], marks=m_saa, pos="Debout", intro=INTRO_AMIDA7),
 dict(t="Vaykhoulou et fin de l'office", he="ויכלו", ess=True, src=[((SA, 'Magen Avot'), 33, 48)], marks=m_sav, pos="Debout"),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((SA, 'Alenu'), 1, 18)], marks=m_sal, pos="Debout",
      intro="Après Alénou, l'office est terminé. En version complète, le chant Yigdal suit."),
 dict(t="Kiddouch du vendredi soir", he="קידוש ליל שבת", ess=True, src=[((SE, 'Kiddush'), 1, 13)], marks=m_kid, pos="Debout",
      intro="À la maison, à table, avant le repas. On ne mange ni ne boit rien avant le Kiddouch. Il est d'usage de chanter Chalom Alékhem et Échet 'Hayil avant (non inclus)."),
]

# --- Chabbat matin ---
m_sps = {}
m_spz = {}
R(m_spz, 1, 1, n="Baroukh chéamar ouvre les Psaumes de louange. Debout.{tz} Tiens les deux tsitsit de devant dans la main droite et embrasse-les à la fin.{/} À partir d'ici et jusqu'après la Amida, on ne s'interrompt pas pour parler.")
for i in (4, 7, 8, 9, 10, 12, 14, 15, 16, 17): R(m_spz, i, i, c='full')
R(m_spz, 2, 2, n="Psaumes 92 et 93, propres au Chabbat.")
R(m_spz, 5, 5, n="Achré (Psaume 145). Au verset « Potéa'h ète yadékha », ouvrir les mains.")
R(m_spz, 19, 19, n="Nichmat kol 'haï : la grande louange du Chabbat. Debout ou assis selon l'usage ; à dire avec joie et attention.")
R(m_spz, 29, 29, n="Yichtaba'h clôt les Psaumes de louange. Debout.")
R(m_spz, 30, 31, c='special', l="Chabbat Chouva · Psaume 130")
R(m_spz, 33, 33, c='minyan', l=KAD); R(m_spz, 34, 36, c='minyan', l=BAR)
m_ssh = {}
R(m_ssh, 1, 1, n="Assis. Première bénédiction avant le Chéma, dans sa version longue de Chabbat.{tf}{/}")
R(m_ssh, 8, 8, n="La Kédoucha de Yotser se dit assis, même si l'on prie seul.")
R(m_ssh, 11, 11, n="Deuxième bénédiction : Ahavat olam.")
R(m_ssh, 14, 14, n=N_SHEMA + "{tz} À « Vayomer », tenir les tsitsit et les embrasser à chaque mention du mot « tsitsit ».{/}")
R(m_ssh, 24, 24, n="Au mot « Téhilot », se lever et se préparer à la Amida, que l'on enchaîne sans aucune interruption.")
m_ssa = amida7(1, {1: 2, 2: 3, 3: 8, 4: 9, 5: 14, 6: 23, 7: 43}, kedusha=(6, 7), yaale=(15, 20), modim_n=22, modim_d=(24, 24),
               nissim=(25, 28), cohanim=(30, 42), end=49, yihyu=44, osse=48, tal=4, extra=[(50, 77, "Chabbat Chouva · Avinou Malkénou")])
R(m_ssa, 79, 79, c='skip'); R(m_ssa, 80, 84, c='minyan', l="Kaddich Titkabal · seulement avec minyan")
m_sash = R({}, 4, 4, c='special', l="Jour de fête tombant en semaine")
R(m_sash, 6, 9, c='minyan', l="Retour du Séfer Torah · seulement avec minyan")
m_mus = R({}, 1, 1, c='full'); R(m_mus, 2, 3, c='minyan', l=KAD)
m_mus.update(amida7(4, {1: 5, 2: 6, 3: 11, 4: 13, 5: 24, 6: 26, 7: 46}, kedusha=(9, 10), modim_n=25, modim_d=(27, 27), nissim=(28, 31),
                    cohanim=(33, 45), end=52, yihyu=47, osse=51, tal=7, ked_label="Kédoucha Kéter · seulement avec minyan",
                    extra=[(16, 21, "Chabbat Roch 'Hodech · Ata yatsarta, à la place de Tikanta Chabbat")]))
R(m_mus, 12, 12, c='skip'); R(m_mus, 53, 53, c='skip')
R(m_mus, 55, 59, c='minyan', l="Kaddich Titkabal · seulement avec minyan")
m_mket = R({}, 9, 12, c='minyan', l=KAD); R(m_mket, 13, 15, c='minyan', l=BAR)
m_mal = dict(N_AL); R(m_mal, 3, 3, c='full')
m_kday = R({}, 1, 3, c='full'); R(m_kday, 4, 4, n="Debout ou assis selon l'usage, la coupe de vin dans la main droite."); R(m_kday, 9, 9, c='skip', n="S'asseoir et boire."); R(m_kday, 10, 11, c='full')
import copy
def wk(i, **kw):
    p = copy.deepcopy(SHA[i]); p.update(kw); return p
CMA = [
 wk(0), wk(1), wk(2), wk(3),
 wk(4, intro="Le Chabbat on porte le talit, mais jamais les téfilines."),
 wk(6), wk(7), wk(8),
 wk(9, intro="Le Chabbat, après Hodou, on continue avec les psaumes propres au Chabbat."),
 dict(t="Psaumes du Chabbat", he="מזמורי שבת", src=[((SS, 'Psalms for Shabbat'), 2, 39)],
      marks=R({}, 14, 14, n="Psaume 136, le grand Hallel : chaque verset se termine par « ki léolam 'hasdo »."),
      intro="Psaumes ajoutés le Chabbat et les jours de fête avant les Psaumes de louange."),
 dict(t="Psaumes de louange · Pessouké déZimra", he="פסוקי דזמרה", ess=True, src=[((SS, "Pesukei D'Zimra"), 1, 36)], marks=m_spz,
      intro="En version essentielle : Baroukh chéamar, Psaumes 92 et 93, Achré, Psaume 150, Nichmat et Yichtaba'h."),
 dict(t="Chéma Yisraël et ses bénédictions", he="קריאת שמע וברכותיה", ess=True, src=[((SS, 'The Shema'), 1, 25)], marks=m_ssh, pos="Assis"),
 dict(t="Amida de Cha'harit", he="עמידה", ess=True, k='amida', tot=7, src=[((SS, 'Amidah'), 1, 84)], marks=m_ssa, pos="Debout", intro=INTRO_AMIDA7),
 dict(t="Lecture de la Torah", he="קריאת התורה", ess=True, minyan=True, src=[((SS, 'Ashrei'), 1, 1)],
      intro="À la synagogue, on lit ici la section de la semaine et la Haftara. Ces textes ne sont pas dans cette page : suis la lecture dans un 'Houmach."),
 dict(t="Achré", he="אשרי", ess=True, src=[((SS, 'Ashrei'), 1, 9)], marks=m_sash, pos="Assis",
      intro="Après la lecture de la Torah, avant Moussaf."),
 dict(t="Amida de Moussaf", he="מוסף", ess=True, k='amida', tot=7, src=[((SM, 'Amida'), 1, 59)], marks=m_mus, pos="Debout",
      intro="Moussaf est la prière supplémentaire du Chabbat, en souvenir du sacrifice ajouté ce jour-là. " + INTRO_AMIDA7),
 dict(t="Kol Yisraël et Ein kÉlohénou", he="אין כאלהינו", ess=True, src=[((SM, 'Amida'), 60, 63)]),
 dict(t="L'encens · Kétoret", he="פטום הקטורת", src=[((SM, 'Incense Offering'), 1, 15)], marks=m_mket),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((SM, 'Alenu'), 1, 3)], marks=m_mal, pos="Debout",
      intro="Après Alénou, l'office du matin est terminé.{tg} On retire le talit.{/}"),
 dict(t="Kiddouch du jour", he="קידוש היום", ess=True, src=[((DM, 'Kiddush'), 1, 11)], marks=m_kday,
      intro="À la maison ou à la synagogue, avant le repas de midi. On ne mange rien avant ce Kiddouch."),
]

# --- Chabbat après-midi ---
m_smu = {}
R(m_smu, 3, 4, c='minyan', l=KAD); R(m_smu, 5, 5, c='skip')
R(m_smu, 7, 20, c='minyan', l="Lecture de la Torah · seulement avec minyan"); R(m_smu, 21, 22, c='minyan', l=KAD)
m_sma = amida7(1, {1: 2, 2: 3, 3: 8, 4: 9, 5: 11, 6: 20, 7: 27}, kedusha=(6, 7), yaale=(12, 17), modim_n=19, modim_d=(21, 21),
               nissim=(22, 25), end=33, yihyu=28, osse=32, tal=4)
R(m_sma, 34, 34, c='skip')
R(m_sma, 35, 35, n="Tsidkatékha : se dit seulement les Chabbat où, un jour de semaine, on aurait dit Ta'hanoun.")
R(m_sma, 37, 37, n="Les autres Chabbat, on dit à la place Yéhi chem.")
R(m_sma, 39, 43, c='minyan', l="Kaddich Titkabal · seulement avec minyan")
R(m_sma, 44, 44, n="Psaume 111."); R(m_sma, 45, 47, c='minyan', l=KAD)
CMI = [
 dict(t="Préparation · sacrifices et encens", he="קרבנות", src=[((SMI, 'Offerings'), 1, 10)]),
 dict(t="Achré", he="אשרי", ess=True, src=[((SMI, 'Offerings'), 11, 12)], pos="Assis",
      marks=R({}, 11, 11, n="Achré (Psaume 145), assis. Au verset « Potéa'h ète yadékha », ouvrir les mains.")),
 dict(t="Ouva léTsion", he="ובא לציון גואל", ess=True, src=[((SMI, 'Uva LeSion'), 1, 22)], marks=m_smu,
      intro="Le Chabbat, Ouva léTsion se dit à Min'ha. Il contient la Kédoucha déSidra, que l'on dit assis, même seul."),
 dict(t="Amida", he="עמידה", ess=True, k='amida', tot=7, src=[((SMI, 'Amida'), 1, 47)], marks=m_sma, pos="Debout", intro=INTRO_AMIDA7),
 dict(t="Alénou léchabéa'h", he="עלינו לשבח", ess=True, src=[((SMI, 'Alenu'), 1, 2)], marks=N_AL, pos="Debout",
      intro="Après Alénou, Min'ha est terminée. Vient ensuite le troisième repas (Séouda chlichit)."),
]

# --- sortie de Chabbat ---
m_hv = R({}, 1, 2, c='full')
R(m_hv, 3, 3, c='skip', n="Prendre la coupe de vin dans la main droite. Avoir devant soi des plantes ou épices odorantes et une bougie à plusieurs mèches (ou deux flammes réunies).")
R(m_hv, 9, 9, n="Bénédiction sur le vin. On ne boit pas encore.")
R(m_hv, 10, 10, c='skip')
R(m_hv, 11, 11, n="Bénédiction sur les parfums : prendre les épices dans la main droite, dire la bénédiction, puis les sentir.")
R(m_hv, 12, 12, c='skip')
R(m_hv, 13, 13, n="Bénédiction sur le feu : après l'avoir dite, replier les doigts de la main droite vers la paume et regarder ses ongles à la lumière de la flamme.")
R(m_hv, 14, 14, n="Bénédiction de la séparation. Reprendre la coupe dans la main droite.")
R(m_hv, 15, 15, c='skip', n="S'asseoir et boire la coupe. Si l'on en a bu la quantité requise (environ 86 ml), on dit ensuite la bénédiction finale sur le vin.")
R(m_hv, 17, 19, c='special', l="Roch 'Hodech et 'Hol hamoed · ajouts")
SOR = [
 dict(t="Arvit de la sortie de Chabbat", he="ערבית למוצאי שבת", ess=True, src=[((HV, 'Havdala'), 0, 0)],
      intro="Après la sortie des étoiles, on prie l'office du soir de semaine (onglet Semaine, Soir). Dans la Amida, on ajoute « Ata 'honantanou » à la quatrième bénédiction : il se trouve dans le bloc replié « Sortie de Chabbat et de fête ». Après la Amida, ouvrir aussi le bloc « Sortie de Chabbat »."),
 dict(t="Havdala", he="הבדלה", ess=True, src=[((HV, 'Havdala'), 1, 20)], marks=m_hv,
      intro="À la maison, après Arvit. Tant que l'on n'a pas fait la Havdala, on ne mange pas. Si l'on doit faire un travail avant, dire d'abord « Baroukh hamavdil bein kodech lé'hol »."),
]

# ================= GUIDES =================
GUI = [
 dict(t="Mettre les téfilines", he="הנחת תפילין", ess=True, src=[((WS, 'Order of Tefillin'), 2, 3)],
      intro="Les téfilines se mettent les jours de semaine, le matin, pour la prière. Jamais Chabbat ni jours de fête. Au minimum, on les garde pendant le Chéma et la Amida. Les gestes varient un peu d'une communauté à l'autre : la première fois, fais-toi montrer par quelqu'un.",
      steps=["Préparation. Mains propres. Dégager le bras faible jusqu'au-dessus du biceps : le bras gauche pour un droitier, le droit pour un gaucher. Retirer montre et bracelets.",
             "Le bras, assis (usage séfarade). Sortir d'abord la téfila du bras. Poser le boîtier sur le biceps, dans la moitié basse du haut du bras, légèrement tourné vers le cœur. Le petit nœud en forme de youd reste collé au boîtier, du côté du cœur.",
             "La bénédiction. Avant de serrer, dire la bénédiction « léhania'h téfilin » (ci-dessous). Serrer ensuite la boucle sur le biceps.",
             "Les sept tours. Enrouler la lanière sept fois autour de l'avant-bras, face noire à l'extérieur, puis la passer provisoirement autour de la paume. Le sens d'enroulement dépend des communautés : suis l'usage de ta famille ou de ta synagogue.",
             "Silence. Entre le bras et la tête, on ne parle pas et on ne s'interrompt pas, même pour répondre Amen.",
             "La tête, debout. Poser le boîtier au-dessus du front, là où commencent les cheveux, bien au centre entre les deux yeux. Le nœud se place à l'arrière, au creux de la nuque, à la base du crâne. Les deux lanières retombent devant, face noire visible.",
             "Pas de seconde bénédiction chez les Séfarades. On ne dit « al mitsvat téfilin » que si l'on a parlé entre le bras et la tête.",
             "La main. Dérouler la lanière de la paume et faire trois tours autour du majeur : un sur la phalange du milieu, deux sur celle du bas, en disant les versets « Véérastikh li » (ci-dessous). Enrouler le reste autour de la paume.",
             "Pour les retirer, debout et dans l'ordre inverse : d'abord les tours du majeur, puis la tête (de la main faible), puis le bras. Les ranger avec soin."]),
 dict(t="Mettre le talit", he="עטיפת ציצית", ess=True, src=[((WS, 'Order of Talit'), 2, 2)],
      intro="Le talit gadol se met le matin, avant les téfilines. On le porte aussi le Chabbat et les jours de fête.",
      steps=["Debout. Déplier le talit et vérifier les quatre tsitsit : aucun fil coupé, aucun nœud défait. Démêler les fils.",
             "Tenir le talit déployé des deux mains, derrière la tête, prêt à s'en envelopper.",
             "Dire la bénédiction « léhitatef bétsitsit » (ci-dessous).",
             "S'en couvrir la tête, puis ramener les quatre coins par-dessus l'épaule gauche et rester ainsi enveloppé quelques secondes.",
             "Laisser retomber le talit sur les épaules. Il doit couvrir la plus grande partie du dos.",
             "Le talit katan (les tsitsit portés sous la chemise) a sa propre bénédiction, « al mitsvat tsitsit ». Elle n'est pas encore dans cette page. Celui qui met ensuite un talit gadol ne la dit pas : la bénédiction du talit gadol couvre les deux."]),
]

SERVICES = [
 ('matin', "Cha'harit", 'שחרית', 'Matin', SHA, 'sem'),
 ('midi', "Min'ha", 'מנחה', 'Après-midi', MIN, 'sem'),
 ('soir', 'Arvit', 'ערבית', 'Soir', ARV, 'sem'),
 ('chabbat-soir', 'Kabalat Chabbat, Arvit', 'ליל שבת', 'Vendredi soir', VEN, 'chab'),
 ('chabbat-matin', "Cha'harit, Moussaf", 'שחרית ומוסף', 'Matin', CMA, 'chab'),
 ('chabbat-midi', "Min'ha", 'מנחה', 'Après-midi', CMI, 'chab'),
 ('chabbat-sortie', 'Havdala', 'הבדלה', 'Sortie', SOR, 'chab'),
 ('guides', 'Téfilines et talit', 'תפילין וטלית', 'Pas à pas', GUI, 'gui'),
]
