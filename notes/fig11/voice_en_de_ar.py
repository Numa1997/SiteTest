# the texts for notes/fig11/voice_rewrite.py: (English, German, Arabic)
# the figure numbers in reading order (§1.4's energies agree with energy_path.py)
LOC = {'de': {'Figure 6': 'Abbildung 6', 'Figure 5': 'Abbildung 5'},
       'ar': {'Figure 6': 'الشكل 6', 'Figure 5': 'الشكل 5'}}
SUB[56] = [('Figure 6', 'Figure 5')]
SUB[62] = [('Figure 6', 'Figure 5')]
SUB[94] = [('Figure 5', 'Figure 6')]
SUB[95] = [('Figure 5', 'Figure 6')]
SUB[192] = [('19.22', '19.24'), ('-201.70', '-201.94'), ('120.09', '120.25'), ('0.52', '0.53'), ('22.14', '22.16')]
SUB[199] = [('-14.98', '-15.00')]

PRE[3] = (r'''<b>Our aim.</b> We want to understand how a machine can bring a swinging chain to rest although it may push only one of its three parts, well enough to write down the push ourselves.''',
 r'''<b>Unser Ziel.</b> Wir wollen verstehen, wie eine Maschine eine schwingende Kette zur Ruhe bringt, obwohl sie nur eines ihrer drei Teile anschieben darf, so gut, dass wir den Schub selbst hinschreiben können.''',
 r'''<b>هدفنا.</b> نريد أن نفهم كيف تُسكِّن آلةٌ سلسلةً متأرجحة مع أنّها لا تملك أن تدفع إلّا جزءًا واحدًا من أجزائها الثلاثة، فهمًا يكفي لأن نكتب الدفع بأنفسنا.''')

SUB.setdefault(51, [])
PRE[51] = (r'''Here we have to admit a shortcut.''', r'''Hier müssen wir eine Abkürzung zugeben.''', r'''وهنا علينا أن نعترف باختصار.''')

SUF[56] = (r'''These are numbers we computed from the model; nothing here was measured on a real machine.''',
 r'''Das sind Zahlen, die wir aus dem Modell berechnet haben; nichts davon wurde an einer wirklichen Maschine gemessen.''',
 r'''هذه أعداد حسبناها من النموذج، ولم يُقَس منها شيء على آلة حقيقية.''')

SUF[65] = (r'''Every number in this note is computed, by us or by the page, from these values and the equations below. None of them is a measurement, since the machine exists only as a model.''',
 r'''Jede Zahl in dieser Notiz ist berechnet, von uns oder von der Seite, aus diesen Werten und den Gleichungen unten. Keine ist eine Messung, denn die Maschine gibt es nur als Modell.''',
 r'''كلّ عدد في هذه المذكّرة محسوب، بأيدينا أو بالصفحة، من هذه القيم ومن المعادلات أدناه. وليس منها قياس واحد، فالآلة لا توجد إلّا نموذجًا.''')

PRE[89] = (r'''Our first task is to say where everything is with as few numbers as possible. Watch the machine move: the two rods swing and the cart slides, and once you know how far each has swung or slid, nothing is left to decide.''',
 r'''Unsere erste Aufgabe ist, mit möglichst wenigen Zahlen zu sagen, wo alles ist. Schauen Sie der Maschine zu: Die beiden Stäbe schwingen, der Wagen rutscht, und wenn man weiß, wie weit jeder geschwungen oder gerutscht ist, bleibt nichts mehr offen.''',
 r'''مهمّتنا الأولى أن نقول أين كلّ شيء بأقلّ عدد من الأرقام. راقب الآلة وهي تتحرّك: القضيبان يتأرجحان والعربة تنزلق، ومتى عرفت كم تأرجح كلٌّ منهما وكم انزلقت هي لم يبقَ شيء غير محدَّد.''')

PRE[101] = (r'''To get a heavy trolley moving you lean on it over a few steps, and the work you put in is then carried by the trolley. For a mass \(m\) pushed from rest, \(W = \int F\,dx = \int m\dot v\,v\,dt = \tfrac12 mv^2\), and this is the kinetic energy. To add it up for our three bodies we need their speeds.''',
 r'''Um einen schweren Rollwagen in Gang zu bringen, stemmt man sich einige Schritte lang dagegen, und die Arbeit, die man hineinsteckt, trägt danach der Wagen. Für eine aus der Ruhe angeschobene Masse \(m\) gilt \(W = \int F\,dx = \int m\dot v\,v\,dt = \tfrac12 mv^2\), und das ist die kinetische Energie. Um sie für unsere drei Körper zusammenzuzählen, brauchen wir ihre Geschwindigkeiten.''',
 r'''لتحرّك عربة ثقيلة تتّكئ عليها بضع خطوات، والشغل الذي تبذله تحمله العربة بعد ذلك. فلكتلة \(m\) تُدفع من السكون \(W = \int F\,dx = \int m\dot v\,v\,dt = \tfrac12 mv^2\)، وهذه هي الطاقة الحركية. ولكي نجمعها لأجسامنا الثلاثة نحتاج إلى سرعاتها.''')

PRE[109] = (r'''Lift a bag of shopping and your arm pays for the height; stretch a rubber band and it pays for the length. Both sums can be had back, and we call them potential energy. Lifting a mass against its weight \(mg\) from height 0 to \(y\) costs \(\int_0^y mg\,dy' = mgy\). Stretching a spring by \(x\) costs \(\int_0^x k_sx'\,dx' = \tfrac12 k_sx^2\), because the pull grows as we go.''',
 r'''Heben Sie eine Einkaufstasche, und der Arm bezahlt die Höhe; dehnen Sie ein Gummiband, und er bezahlt die Länge. Beides bekommt man zurück, und wir nennen es potentielle Energie. Eine Masse gegen ihr Gewicht \(mg\) von der Höhe 0 auf \(y\) zu heben kostet \(\int_0^y mg\,dy' = mgy\). Eine Feder um \(x\) zu dehnen kostet \(\int_0^x k_sx'\,dx' = \tfrac12 k_sx^2\), weil der Zug unterwegs wächst.''',
 r'''ارفع كيس تسوّق فتدفع ذراعك ثمن الارتفاع، ومدّ شريطًا مطّاطًا فتدفع ثمن الطول. والثمنان يُستردّان، ونسمّيهما طاقة وضع. رفع كتلة ضدّ وزنها \(mg\) من الارتفاع 0 إلى \(y\) يكلّف \(\int_0^y mg\,dy' = mgy\). ومدّ نابض بمقدار \(x\) يكلّف \(\int_0^x k_sx'\,dx' = \tfrac12 k_sx^2\)، لأنّ الشدّ يزداد ونحن نمدّ.''')

PRE[113] = (r'''Turn a small electric motor by hand with its wires joined and you feel it resist: a motor is also a generator, and our energy book has to know this.''',
 r'''Drehen Sie einen kleinen Elektromotor mit verbundenen Drähten von Hand, und Sie spüren, wie er sich sträubt: Ein Motor ist auch ein Generator, und unsere Energiebuchhaltung muss das wissen.''',
 r'''أدر محرّكًا كهربائيًا صغيرًا بيدك وسلكاه موصولان تشعر بمقاومته: فالمحرّك مولّد أيضًا، ودفتر الطاقة عندنا لا بدّ أن يعرف ذلك.''')

PRE[119] = (r'''Pull a drawer by a rubber band tied to its knob. A tug along the band stretches it and is felt at once; a small sideways move of your hand only swings the band round and hardly changes its length.''',
 r'''Ziehen Sie eine Schublade an einem Gummiband, das am Knopf hängt. Ein Ruck entlang des Bandes dehnt es und wird sofort gespürt; eine kleine Bewegung der Hand zur Seite schwenkt das Band nur und ändert seine Länge kaum.''',
 r'''اسحب دُرجًا بشريط مطّاطي مربوط بمقبضه. الشدّة على امتداد الشريط تمدّه فيُحَسّ بها فورًا، أمّا حركة صغيرة ليدك إلى الجانب فلا تفعل إلّا أن تميل الشريط ولا تكاد تغيّر طوله.''')

BEFORE[125] = [
 (r'''We have both energies, and what is missing is the law that turns them into motion. It is Newton’s law, rewritten so that the hinges never appear. A bead on a bent wire is pushed by the wire all the time, but only across the wire, so that push does no work on any move the bead can actually make. The same holds for our rods and hinges.''',
  r'''Beide Energien haben wir; es fehlt das Gesetz, das daraus Bewegung macht. Es ist Newtons Gesetz, so umgeschrieben, dass die Gelenke nie auftauchen. Eine Perle auf einem gebogenen Draht wird ständig vom Draht gedrückt, aber nur quer zum Draht, sodass dieser Druck bei keiner Bewegung, die die Perle wirklich ausführen kann, Arbeit verrichtet. Dasselbe gilt für unsere Stäbe und Gelenke.''',
  r'''صارت الطاقتان عندنا، وينقصنا القانون الذي يحوّلهما إلى حركة. وهو قانون نيوتن نفسه، مكتوبًا بحيث لا تظهر المفاصل أبدًا. الخرزة على سلك ملتوٍ يدفعها السلك طوال الوقت، لكن عرضًا على السلك فقط، فلا يبذل ذلك الدفع شغلًا في أيّ حركة تستطيعها الخرزة فعلًا. وكذلك قضباننا ومفاصلنا.'''),
 (r'''Write each mass as \(m_i\) at \(\mathbf r_i(\mathbf q)\), with Newton’s law \(m_i\ddot{\mathbf r}_i = \mathbf F_i + \mathbf C_i\), where \(\mathbf C_i\) are the forces of the hinges and the rail. Multiply by \(\partial\mathbf r_i/\partial q\), the way mass \(i\) moves when only \(q\) changes, and add over the masses. The \(\mathbf C_i\) drop out, since they do no work. On the left, the product rule gives \(m_i\ddot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q = \tfrac{d}{dt}\big(m_i\dot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q\big) - m_i\dot{\mathbf r}_i\cdot\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q\). The chain rule gives \(\dot{\mathbf r}_i = \sum_j (\partial\mathbf r_i/\partial q_j)\,\dot q_j\), hence \(\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial\dot q\) and \(\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial q\). With \(T = \sum_i \tfrac12 m_i\dot{\mathbf r}_i^2\) the left side is therefore \(\tfrac{d}{dt}\,\partial T/\partial\dot q - \partial T/\partial q\).''',
  r'''Schreiben Sie jede Masse als \(m_i\) am Ort \(\mathbf r_i(\mathbf q)\), mit Newtons Gesetz \(m_i\ddot{\mathbf r}_i = \mathbf F_i + \mathbf C_i\), wobei \(\mathbf C_i\) die Kräfte der Gelenke und der Schiene sind. Multiplizieren Sie mit \(\partial\mathbf r_i/\partial q\), also damit, wie sich Masse \(i\) bewegt, wenn sich nur \(q\) ändert, und summieren Sie über die Massen. Die \(\mathbf C_i\) fallen heraus, weil sie keine Arbeit verrichten. Links ergibt die Produktregel \(m_i\ddot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q = \tfrac{d}{dt}\big(m_i\dot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q\big) - m_i\dot{\mathbf r}_i\cdot\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q\). Die Kettenregel ergibt \(\dot{\mathbf r}_i = \sum_j (\partial\mathbf r_i/\partial q_j)\,\dot q_j\), also \(\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial\dot q\) und \(\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial q\). Mit \(T = \sum_i \tfrac12 m_i\dot{\mathbf r}_i^2\) ist die linke Seite daher \(\tfrac{d}{dt}\,\partial T/\partial\dot q - \partial T/\partial q\).''',
  r'''اكتب كلّ كتلة \(m_i\) في الموضع \(\mathbf r_i(\mathbf q)\)، وقانون نيوتن \(m_i\ddot{\mathbf r}_i = \mathbf F_i + \mathbf C_i\)، حيث \(\mathbf C_i\) قوى المفاصل والسكّة. اضرب في \(\partial\mathbf r_i/\partial q\)، أي في كيفية تحرّك الكتلة \(i\) حين يتغيّر \(q\) وحده، واجمع على الكتل. تسقط \(\mathbf C_i\) لأنّها لا تبذل شغلًا. وفي الطرف الأيسر تعطي قاعدة الضرب \(m_i\ddot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q = \tfrac{d}{dt}\big(m_i\dot{\mathbf r}_i\cdot\partial\mathbf r_i/\partial q\big) - m_i\dot{\mathbf r}_i\cdot\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q\). وتعطي قاعدة السلسلة \(\dot{\mathbf r}_i = \sum_j (\partial\mathbf r_i/\partial q_j)\,\dot q_j\)، ومنه \(\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial\dot q\) و\(\tfrac{d}{dt}\,\partial\mathbf r_i/\partial q = \partial\dot{\mathbf r}_i/\partial q\). ومع \(T = \sum_i \tfrac12 m_i\dot{\mathbf r}_i^2\) يكون الطرف الأيسر إذن \(\tfrac{d}{dt}\,\partial T/\partial\dot q - \partial T/\partial q\).'''),
 (r'''On the right, gravity and the spring give \(\sum_i\mathbf F_i\cdot\partial\mathbf r_i/\partial q = -\partial V/\partial q\), and the coil’s push is carried by the coupling term of (7). Since \(V\) does not depend on the speeds, both sides fit into one line with \(\mathcal L\). That line is Lagrange’s equation, and we use it once for each coordinate.''',
  r'''Rechts ergeben Schwerkraft und Feder \(\sum_i\mathbf F_i\cdot\partial\mathbf r_i/\partial q = -\partial V/\partial q\), und den Schub der Spule trägt der Kopplungsterm in (7). Da \(V\) nicht von den Geschwindigkeiten abhängt, passen beide Seiten mit \(\mathcal L\) in eine Zeile. Diese Zeile ist die Lagrange-Gleichung, und wir benutzen sie einmal für jede Koordinate.''',
  r'''وفي الطرف الأيمن تعطي الجاذبية والنابض \(\sum_i\mathbf F_i\cdot\partial\mathbf r_i/\partial q = -\partial V/\partial q\)، ودفعُ الملفّ يحمله حدّ الاقتران في (7). ولأنّ \(V\) لا يتعلّق بالسرعات يجتمع الطرفان مع \(\mathcal L\) في سطر واحد. ذلك السطر هو معادلة لاغرانج، ونستعمله مرّة لكلّ إحداثي.''')]

PRE[145] = (r'''Before we disturb the machine we should know where it is content to stay. Leave a hanging chain alone and it finds such a place by itself.''',
 r'''Bevor wir die Maschine stören, sollten wir wissen, wo sie gern bleibt. Eine hängende Kette, die man in Ruhe lässt, findet so einen Ort von selbst.''',
 r'''قبل أن نزعج الآلة ينبغي أن نعرف أين ترضى أن تبقى. والسلسلة المتدلّية، إن تُركت وشأنها، تجد ذلك الموضع بنفسها.''')

PRE[155] = (r'''Pluck a guitar string and let your finger follow it: a small sideways pull is met by a force that grows in step with the distance. We now show that our taut strut behaves in just this way.''',
 r'''Zupfen Sie eine Gitarrensaite und lassen Sie den Finger mitgehen: Einem kleinen Zug zur Seite antwortet eine Kraft, die im Takt mit der Strecke wächst. Wir zeigen jetzt, dass sich unsere gespannte Strebe genau so verhält.''',
 r'''انقر وتر غيتار ودع إصبعك تتبعه: يقابل الشدَّ الجانبي الصغير قوّةٌ تنمو مع المسافة خطوة بخطوة. وسنبيّن الآن أنّ دعامتنا المشدودة تتصرّف هكذا تمامًا.''')

SUB.setdefault(163, [])
SUF[163] = (r'''At first sight this is puzzling: we built a spring into the strut, and for small swings its stiffness does not matter at all. Only its pull does, exactly as for the guitar string.''',
 r'''Auf den ersten Blick ist das rätselhaft: Wir haben eine Feder in die Strebe gebaut, und bei kleinen Schwingungen spielt ihre Steifigkeit gar keine Rolle. Nur ihr Zug zählt, genau wie bei der Gitarrensaite.''',
 r'''يبدو هذا للوهلة الأولى محيّرًا: بنينا نابضًا داخل الدعامة، ثمّ لا يكون لصلابته أيّ أثر في التأرجحات الصغيرة. لا يؤثّر إلّا شدّه، تمامًا كما في وتر الغيتار.''')

SUF[169] = (r'''The vector \(\mathbf u\) says how far each part moves in one such swing and \(\omega\) how fast; a solution other than \(\mathbf u = 0\) exists only if the determinant vanishes. These are the ways in which the machine likes to sway when nobody pushes, a slow one with the rods almost together and quicker ones in which the parts work against each other.''',
 r'''Der Vektor \(\mathbf u\) sagt, wie weit sich jedes Teil bei einer solchen Schwingung bewegt, und \(\omega\), wie schnell; eine Lösung außer \(\mathbf u = 0\) gibt es nur, wenn die Determinante verschwindet. So schaukelt die Maschine gern, wenn niemand schiebt: einmal langsam, mit beiden Stäben fast im Gleichtakt, und schneller, wenn die Teile gegeneinander arbeiten.''',
 r'''المتّجه \(\mathbf u\) يقول كم يتحرّك كلّ جزء في تأرجح كهذا، و\(\omega\) يقول بأيّ سرعة، ولا يوجد حلّ غير \(\mathbf u = 0\) إلّا إذا انعدم المحدّد. هذه هي الطرائق التي تحبّ الآلة أن تتمايل بها حين لا يدفعها أحد: واحدة بطيئة والقضيبان فيها معًا تقريبًا، وأخرى أسرع تعمل فيها الأجزاء بعضها ضدّ بعض.''')

PRE[172] = (r'''A tree bent a little by the wind springs back in proportion to the bend, and only a large bend shows anything more complicated. We use the same idea: close to a rest, every force is nearly a straight-line function of the small deviations, and straight-line equations are the ones we know how to solve.''',
 r'''Ein vom Wind leicht gebogener Baum federt im Verhältnis zur Biegung zurück, und erst eine große Biegung zeigt Verwickelteres. Dieselbe Idee nutzen wir: Nahe einer Ruhelage ist jede Kraft fast eine lineare Funktion der kleinen Abweichungen, und lineare Gleichungen können wir lösen.''',
 r'''الشجرة التي تحنيها الريح قليلًا ترتدّ بقدر انحنائها، ولا يظهر شيء أعقد من ذلك إلّا مع انحناء كبير. ونستعمل الفكرة نفسها: قرب السكون تكون كلّ قوّة دالّة خطّية تقريبًا في الانحرافات الصغيرة، والمعادلات الخطّية هي التي نعرف كيف نحلّها.''')

PRE[178] = (r'''We have one push and six numbers to bring home, and it is not at all obvious that this can be done. Think of parking a car with a trailer: you control less than you want to move, and yet with some going back and forth you get there.''',
 r'''Wir haben einen einzigen Schub und sechs Zahlen, die nach Hause müssen, und dass das geht, ist keineswegs offensichtlich. Denken Sie ans Einparken mit Anhänger: Man steuert weniger, als man bewegen will, und mit etwas Vor und Zurück kommt man doch an.''',
 r'''لدينا دفعة واحدة وستّة أعداد علينا أن نعيدها إلى موضعها، وليس من البديهي أبدًا أنّ ذلك ممكن. فكّر في ركن سيّارة تجرّ مقطورة: ما تتحكّم فيه أقلّ ممّا تريد تحريكه، ومع ذلك تصل ببعض التقدّم والرجوع.''')

SUF[179] = (r'''The Cayley–Hamilton theorem used above says that a \(6 \times 6\) matrix obeys its own polynomial of degree six, so \(\mathbf A^6\) is already a mix of the lower powers. We should be plain about one point: at \(N_0 = 0\) exactly, the page’s numerical test still reports rank 6, because it mistakes round-off crumbs of size about \(10^{-10}\) for real directions. The rank of the exact model there is 2.''',
 r'''Der oben benutzte Satz von Cayley-Hamilton besagt, dass eine \(6 \times 6\)-Matrix ihr eigenes Polynom sechsten Grades erfüllt, also ist \(\mathbf A^6\) schon eine Mischung der niedrigeren Potenzen. Einen Punkt sagen wir offen: Bei genau \(N_0 = 0\) meldet der numerische Test der Seite trotzdem Rang 6, weil er Rundungskrümel der Größe von etwa \(10^{-10}\) für echte Richtungen hält. Der Rang des exakten Modells ist dort 2.''',
 r'''ومبرهنة كايلي وهاملتون المستعملة أعلاه تقول إنّ المصفوفة \(6 \times 6\) تحقّق كثيرة حدودها الخاصّة من الدرجة السادسة، فـ \(\mathbf A^6\) مزيج من القوى الأدنى. ونقول أمرًا بصراحة: عند \(N_0 = 0\) تمامًا يظلّ الاختبار العددي في الصفحة يعطي الرتبة 6، لأنّه يحسب فتات التقريب بحجم نحو \(10^{-10}\) اتّجاهات حقيقية. ورتبة النموذج الدقيق هناك 2.''')

PRE[182] = (r'''Now comes the part we came for. Balancing a broom on your palm, you neither wait until it has almost fallen nor jerk your hand about at every tremble; you weigh how far off it is against how hard you are prepared to work. We turn that trade into a number and ask for the push that makes it smallest.''',
 r'''Nun kommt der Teil, um den es uns geht. Wer einen Besen auf der Hand balanciert, wartet weder, bis er fast gefallen ist, noch reißt er bei jedem Zittern die Hand herum; man wägt ab, wie weit er daneben ist und wie sehr man sich anstrengen will. Aus diesem Handel machen wir eine Zahl und suchen den Schub, der sie am kleinsten macht.''',
 r'''الآن يأتي ما جئنا من أجله. حين توازن مكنسة على كفّك لا تنتظر حتّى تكاد تسقط، ولا تنتفض بيدك عند كلّ ارتعاشة، بل تقارن بين مقدار ميلها ومقدار ما تقبل أن تتعب. سنجعل هذه المقايضة عددًا، ونطلب الدفع الذي يجعله أصغر ما يمكن.''')

PRE[195] = (r'''A marble let go in a bowl of honey creeps downhill and can never climb. If we can find such a bowl for our machine, we know it comes to rest without solving for the motion.''',
 r'''Eine Murmel in einer Schale Honig kriecht bergab und kann nie steigen. Finden wir eine solche Schale für unsere Maschine, so wissen wir, dass sie zur Ruhe kommt, ohne die Bewegung zu berechnen.''',
 r'''الكرة الصغيرة في وعاء من العسل تزحف إلى أسفل ولا تقدر أن تصعد أبدًا. فإن وجدنا لآلتنا وعاءً كهذا علمنا أنّها تسكن دون أن نحسب الحركة.''')

SUF[196] = (r'''It is a pleasing result: the very matrix we found to make the bill small also proves that the machine gets home.''',
 r'''Ein erfreuliches Ergebnis: Dieselbe Matrix, die wir für die kleinste Rechnung gefunden haben, beweist auch, dass die Maschine nach Hause findet.''',
 r'''وهذه نتيجة تسرّ: المصفوفة نفسها التي وجدناها لنجعل الفاتورة صغيرة تبرهن أيضًا أنّ الآلة تبلغ موضعها.''')

PRE[202] = (r'''A computer cannot follow the motion continuously, so it walks: from the state now it estimates the slopes four times across one short step, takes a weighted average of them, and moves on. This is the fourth-order Runge–Kutta method.''',
 r'''Ein Rechner kann der Bewegung nicht stetig folgen, also geht er in Schritten: Vom jetzigen Zustand aus schätzt er die Steigungen viermal innerhalb eines kurzen Schritts, bildet ihr gewichtetes Mittel und rückt vor. Das ist das Runge-Kutta-Verfahren vierter Ordnung.''',
 r'''لا يستطيع الحاسوب أن يتبع الحركة اتّباعًا متّصلًا، فيمشي خطوات: من الحالة الراهنة يقدّر الميول أربع مرّات عبر خطوة قصيرة، ويأخذ متوسّطها الموزون، ثمّ يتقدّم. وهذه طريقة رونغه وكوتا من الرتبة الرابعة.''')

SUF[203] = (r'''The target need not stand still either. When you play a target curve, \(r\) follows the chosen shape, and for every stored sample the page finds the rest and the holding force for that value of \(r\) afresh by Newton’s method and holds them for 10 ms. The gains \(\mathbf K\) stay those designed for where the curve ends, and the run starts at rest at the curve’s first value.''',
 r'''Auch das Ziel muss nicht stillstehen. Spielen Sie eine Zielkurve ab, folgt \(r\) der gewählten Form, und für jede gespeicherte Probe bestimmt die Seite Ruhelage und Haltekraft für diesen Wert von \(r\) neu mit dem Newton-Verfahren und hält sie 10 ms lang. Die Verstärkungen \(\mathbf K\) bleiben die für das Ende der Kurve entworfenen, und der Lauf beginnt in Ruhe beim ersten Wert der Kurve.''',
 r'''ولا يلزم أن يقف الهدف مكانه أيضًا. فحين تشغّل منحنى للهدف يتبع \(r\) الشكل المختار، وتجد الصفحة لكلّ عيّنة مخزونة السكون وقوّة الإمساك لتلك القيمة من \(r\) من جديد بطريقة نيوتن، وتثبّتهما مدّة 10 ms. أمّا معاملات الكسب \(\mathbf K\) فتبقى المصمَّمة لنهاية المنحنى، ويبدأ الشوط من السكون عند القيمة الأولى للمنحنى.''')
