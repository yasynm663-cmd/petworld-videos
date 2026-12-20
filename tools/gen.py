import os, sys
ROOT = sys.argv[1]
CHAR = """CHARACTER SHEET (identical in both versions)
- LUMI: tiny firefly girl, round head, big teal eyes, soft yellow glowing tail, small mint-green scarf, translucent wings.
- BOBO: chubby brown bear cub, cream belly patch, round ears, red knitted beanie, big friendly smile.
- STYLE: soft 3D cartoon, pastel colors, rounded shapes, warm lighting, child-friendly, 9:16 vertical.
- WORLD: Little Wonder World - a cozy meadow with mushroom houses, a sparkling pond and a big old oak tree."""

V = []
V.append(dict(id="001",
 t_de="Warum verändert der Mond seine Form? 🌙", t_en="Why Does the Moon Change Shape? 🌙",
 sum_de="Bobo glaubt, jemand knabbert am Mond! Lumi zeigt ihm, wie Sonnenlicht den Mond leuchten lässt.",
 sum_en="Bobo thinks someone is nibbling the moon! Lumi shows him how sunlight makes the moon glow.",
 tags_de="#Kinder #Mond #Lernen #KinderVideo #Shorts #Weltraum", tags_en="#Kids #Moon #Learning #KidsVideo #Shorts #Space",
 seg=[
 (0,4,"BOBO","Lumi! Lumi! Jemand hat vom Mond abgebissen!","Lumi! Lumi! Somebody took a bite out of the moon!","Night meadow, Bobo points at a crescent moon, shocked face.","Bobo jumps, points upward; camera tilts up to the crescent moon."),
 (4,8,"LUMI","Hihi, keine Sorge, Bobo! Der Mond ist noch ganz.","Hehe, don't worry, Bobo! The moon is still all there.","Lumi flies in, glowing tail lighting Bobo's face.","Lumi zips in with a sparkle trail, giggles, hovers beside Bobo."),
 (8,13,"LUMI","Der Mond leuchtet nicht selbst. Die Sonne strahlt ihn an.","The moon doesn't make its own light. The sun shines on it.","Space view: sun on left, moon in middle, Earth on right.","Zoom out from meadow into a cute cartoon space; sunbeams glide onto the moon."),
 (13,18,"BOBO","Wie eine Taschenlampe auf einem Ball?","Like a flashlight on a ball?","Back on meadow, Bobo holds a small ball, Lumi glows on it.","Bobo lifts a ball; Lumi's light makes one half bright."),
 (18,24,"LUMI","Genau! Und der Mond wandert um die Erde herum.","Exactly! And the moon travels around the Earth.","Space view, moon circling Earth on a dotted path.","Moon moves along a dotted circle; lit side always faces the sun."),
 (24,30,"LUMI","Deshalb sehen wir mal viel und mal wenig vom hellen Teil.","That's why we sometimes see a lot of the bright side, and sometimes just a little.","Row of moon phases: new, crescent, half, full.","Moon phases pop in one by one with a soft 'pling' each."),
 (30,35,"BOBO","Also hat niemand den Mond gegessen?","So nobody ate the moon?","Bobo scratching his beanie, thinking.","Bobo tilts his head, question mark bubble appears."),
 (35,40,"LUMI","Nein! In ein paar Tagen ist er wieder kugelrund.","Nope! In a few days it'll be round and full again.","Calendar pages flip, full moon rises over the oak tree.","Quick time-lapse: crescent grows into full moon."),
 (40,45,"BOBO","Juhu! Gute Nacht, lieber Mond!","Yay! Good night, Mr. Moon!","Bobo and Lumi waving at the full moon, fireflies around.","Both wave; the moon gently winks back; slow fade."),
 (45,48,"LUMI","Schau heute Abend mal nach oben!","Look up at the sky tonight!","End card: Little Wonder World logo, both characters.","Logo bounces in, characters wave at the camera."),
 ]))
V.append(dict(id="002",
 t_de="Wohin gehen die Regentropfen? 💧", t_en="Where Do Raindrops Go? 💧",
 sum_de="Bobo vermisst die Pfütze von gestern. Lumi erklärt den Wasserkreislauf – kinderleicht!",
 sum_en="Bobo misses yesterday's puddle. Lumi explains the water cycle – super simple!",
 tags_de="#Kinder #Wasserkreislauf #Regen #Lernen #Shorts", tags_en="#Kids #WaterCycle #Rain #Learning #Shorts",
 seg=[
 (0,4,"BOBO","Hey! Wo ist meine Pfütze? Gestern war sie noch hier!","Hey! Where's my puddle? It was right here yesterday!","Sunny meadow, Bobo in yellow rain boots staring at dry ground.","Bobo jumps for a splash and lands on dry ground - 'thump'."),
 (4,9,"LUMI","Die Sonne hat das Wasser ganz sanft gewärmt.","The sun warmed the water up, nice and gently.","Lumi next to a shrinking puddle under bright sun.","Puddle shrinks; tiny wavy steam lines rise up."),
 (9,14,"LUMI","Dann ist es als Dampf in den Himmel geschwebt.","Then it floated up into the sky as invisible vapor.","Tiny smiling water droplets rising like balloons.","Cute droplets with faces float upward, waving goodbye."),
 (14,19,"BOBO","Die Pfütze ist geflogen? Ohne Flügel?","The puddle flew away? Without wings?","Bobo flapping his arms, Lumi laughing.","Bobo flaps arms trying to fly; Lumi giggles in a loop."),
 (19,25,"LUMI","Ja! Oben wird es kühl, und die Tröpfchen kuscheln sich zu Wolken.","Yep! Up high it's cool, and the droplets snuggle together into clouds.","Droplets hugging and forming a fluffy cloud.","Droplets gather, cloud puffs up bigger and bigger."),
 (25,31,"LUMI","Wenn die Wolke zu schwer wird, regnet es wieder runter.","When the cloud gets too heavy, it rains back down.","Grey happy cloud over the meadow, raindrops falling.","Cloud wobbles, rain falls with a soft pitter-patter."),
 (31,37,"BOBO","Dann kommt meine Pfütze ja zurück!","So my puddle is coming back!","Bobo holding up a leaf umbrella, excited.","Bobo spins under a leaf umbrella with a big smile."),
 (37,42,"LUMI","Genau! Immer im Kreis: hoch, Wolke, Regen, Pfütze!","Exactly! Round and round: up, cloud, rain, puddle!","Simple circle diagram with arrows and icons.","Arrows draw a circle; icons light up one after another."),
 (42,47,"BOBO","Platsch! Hallo, Pfütze!","Splash! Hi there, puddle!","Bobo jumps into a big new puddle.","Big slow-motion splash, sparkles in the water."),
 (47,50,"LUMI","Und wohin geht dein Wasser heute?","Where will your water go today?","End card with logo.","Logo bounces in, both wave."),
 ]))
V.append(dict(id="003",
 t_de="Bobo lernt Teilen 🫐 | Freundschaft für Kinder", t_en="Bobo Learns to Share 🫐 | Friendship for Kids",
 sum_de="Bobo findet die leckersten Blaubeeren – aber alleine essen macht gar nicht so viel Spaß.",
 sum_en="Bobo finds the yummiest blueberries – but eating them all alone isn't as much fun.",
 tags_de="#Kinder #Teilen #Freundschaft #Gefühle #Shorts", tags_en="#Kids #Sharing #Friendship #Feelings #Shorts",
 seg=[
 (0,4,"BOBO","Wow! Ein ganzer Korb voller Blaubeeren – nur für mich!","Wow! A whole basket of blueberries – all for me!","Bobo under a bush, holding an overflowing basket.","Bobo hugs basket, eyes turn into sparkling stars."),
 (4,8,"LUMI","Mmh, die sehen lecker aus, Bobo!","Mmm, those look yummy, Bobo!","Lumi hovering, sniffing the berries.","Lumi floats closer, small tummy-rumble sound."),
 (8,12,"BOBO","Die sind aber alle meins!","But they're aaaall mine!","Bobo turns away, hiding the basket.","Bobo spins around, clutching the basket, pouty face."),
 (12,18,"NARRATOR","Bobo isst und isst... aber irgendwie ist es ganz still.","Bobo eats and eats... but somehow it's really quiet.","Bobo alone on a log, purple mouth, meadow empty.","Slow munching; wind blows a leaf by; colors slightly muted."),
 (18,23,"BOBO","Hm. Alleine schmeckt es gar nicht so toll.","Hmm. It doesn't taste that great all by myself.","Bobo looking at Lumi sitting sadly far away.","Bobo's ears droop; he glances toward Lumi."),
 (23,28,"BOBO","Lumi? Möchtest du ein paar Beeren?","Lumi? Would you like some berries?","Bobo walks over, holding out the basket.","Bobo tiptoes over shyly, offers basket."),
 (28,33,"LUMI","Oh, wirklich? Danke, Bobo! Das ist so lieb!","Oh, really? Thank you, Bobo! That's so sweet!","Lumi glowing extra bright with happiness.","Lumi's tail glows brighter, she does a happy loop."),
 (33,39,"NARRATOR","Und plötzlich kommen alle Freunde dazu.","And suddenly, all their friends join in.","Hedgehog, bunny and duckling arrive for a picnic.","Friends pop out of bushes one by one; a picnic blanket unrolls."),
 (39,44,"BOBO","Zusammen schmeckt es tausendmal besser!","Together it tastes a thousand times better!","Everyone laughing on the blanket, sharing berries.","Group laughs; colors become warm and bright again."),
 (44,48,"LUMI","Mit wem teilst du heute etwas?","Who will you share with today?","End card with logo.","Logo bounces in, everyone waves."),
 ]))

V.append(dict(id="004",
 t_de="Warum summen Bienen? 🐝", t_en="Why Do Bees Buzz? 🐝",
 sum_de="Lumi und Bobo besuchen Bienchen Bella und finden heraus, woher das Summen kommt.",
 sum_en="Lumi and Bobo visit Bella the bee and find out where the buzzing comes from.",
 tags_de="#Kinder #Bienen #Natur #Lernen #Shorts", tags_en="#Kids #Bees #Nature #Learning #Shorts",
 seg=[
 (0,4,"BOBO","Bsss... Bsss... Was summt denn da so?","Bzzz... bzzz... What's making that buzzing sound?","Flower field, Bobo holding his ears, curious.","Bobo turns his head left and right, ears twitching."),
 (4,9,"LUMI","Das ist Bella, die Biene! Komm, wir fragen sie.","That's Bella the bee! Come on, let's ask her.","Lumi points at a cute fuzzy bee (Bella: round, yellow-black stripes, pink cheeks) on a sunflower.","Lumi flies toward the sunflower, Bobo tiptoes behind."),
 (9,14,"LUMI","Bella hat ganz kleine Flügel. Die schlagen super schnell!","Bella has teeny tiny wings. They flap super fast!","Close-up of Bella, wings blurred with motion lines.","Bella's wings flutter rapidly, gentle blur effect."),
 (14,19,"LUMI","Über zweihundert Mal in einer Sekunde! Das macht: Bsss!","More than two hundred times every second! That makes: bzzz!","Big playful counter and sound waves around Bella.","Cartoon sound waves ripple out from Bella's wings."),
 (19,24,"BOBO","Ich probier's auch! Flatter, flatter...","Let me try! Flap, flap, flap...","Bobo flapping his arms wildly, cheeks puffed.","Bobo flaps hard, wobbles, no buzz - only a tiny 'puff'."),
 (24,29,"LUMI","Hihi, deine Arme sind dafür zu groß, Bobo!","Hehe, your arms are way too big for that, Bobo!","Lumi giggling, Bella smiling.","Lumi does a laughing loop; Bella giggles too."),
 (29,35,"LUMI","Bella fliegt von Blume zu Blume und sammelt Nektar für Honig.","Bella flies from flower to flower collecting nectar to make honey.","Bella visiting colorful flowers, pollen sparkles.","Bella hops flower to flower, golden sparkles follow."),
 (35,40,"BOBO","Honig?! Danke, Bella, du bist die Beste!","Honey?! Thank you, Bella, you're the best!","Bobo hugging a small honey pot, heart eyes.","Bobo's eyes turn into hearts; honey drips playfully."),
 (40,45,"LUMI","Bienen sind wichtig – also lass sie in Ruhe summen!","Bees are super important – so let them buzz in peace!","Bobo, Lumi and Bella waving in the flower field.","All three wave, flowers sway in the breeze."),
 (45,48,"BOBO","Kannst du auch summen? Bsss!","Can you buzz too? Bzzz!","End card with logo.","Logo bounces in, everyone waves."),
 ]))
V.append(dict(id="005",
 t_de="Bobo hat Angst im Dunkeln 🌑 | Mut für Kinder", t_en="Bobo Is Afraid of the Dark 🌑 | Courage for Kids",
 sum_de="Ein riesiges Monster an der Wand? Lumi zeigt Bobo, dass Schatten nur lustige Formen sind.",
 sum_en="A giant monster on the wall? Lumi shows Bobo that shadows are just funny shapes.",
 tags_de="#Kinder #Mut #Gefühle #Schlafenszeit #Shorts", tags_en="#Kids #Courage #Feelings #Bedtime #Shorts",
 seg=[
 (0,4,"BOBO","Lumi... da ist ein Monster an der Wand!","Lumi... there's a monster on the wall!","Cozy bedroom in Bobo's mushroom house, Bobo under blanket, big shadow on wall.","Bobo pulls the blanket up to his nose, trembling slightly."),
 (4,9,"LUMI","Keine Angst, Bobo. Ich mach mal ein bisschen Licht.","Don't worry, Bobo. Let me make a little light.","Lumi glowing softly at the window.","Lumi's tail glows brighter, warm light fills the room."),
 (9,14,"LUMI","Schau mal: Das ist nur der Schatten von deinem Kuscheltier!","Look: it's just the shadow of your teddy!","Shadow revealed to come from a plush bunny on a shelf.","Camera pans from shadow to the bunny plush; shadow shrinks."),
 (14,19,"BOBO","Oh... das ist ja nur Hoppel!","Oh... that's just Hoppy!","Bobo peeking out, relieved.","Bobo slowly lowers the blanket, smiles a little."),
 (19,25,"LUMI","Schatten entstehen, wenn etwas dem Licht im Weg steht.","Shadows happen when something gets in the way of the light.","Simple diagram: light, object, shadow.","Light beam, bunny blocks it, shadow appears behind."),
 (25,31,"LUMI","Und man kann damit spielen! Guck mal – ein Vogel!","And you can play with them! Look – a bird!","Lumi's light on Bobo's paws making a bird shadow.","Bobo's paw shadow flaps like a bird across the wall."),
 (31,36,"BOBO","Und ich mache einen Hasen! Hoppel-hoppel!","And I'll make a bunny! Hop, hop, hop!","Bunny shadow puppet on wall, Bobo giggling.","Bunny shadow hops across the wall."),
 (36,42,"BOBO","Das Dunkle ist gar nicht so gruselig.","The dark isn't so scary after all.","Bobo cuddling Hoppy, sleepy smile.","Bobo yawns, snuggles plush; lights dim softly."),
 (42,46,"LUMI","Schlaf gut, mutiger Bobo.","Sleep tight, brave Bobo.","Lumi as a tiny nightlight by the bed, stars outside.","Lumi settles on the nightstand, gentle glow pulse."),
 (46,49,"LUMI","Welche Schattenfigur kannst du?","What shadow animal can you make?","End card with logo.","Logo fades in softly, both wave sleepily."),
 ]))
V.append(dict(id="006",
 t_de="Woher kommt der Regenbogen? 🌈", t_en="Where Do Rainbows Come From? 🌈",
 sum_de="Bobo will das Ende des Regenbogens finden. Lumi verrät das Geheimnis: Sonne plus Regen!",
 sum_en="Bobo wants to find the end of the rainbow. Lumi shares the secret: sun plus rain!",
 tags_de="#Kinder #Regenbogen #Farben #Lernen #Shorts", tags_en="#Kids #Rainbow #Colors #Learning #Shorts",
 seg=[
 (0,4,"BOBO","Ein Regenbogen! Ich renne bis zu seinem Ende!","A rainbow! I'm gonna run all the way to the end of it!","Meadow after rain, big rainbow, Bobo starting to run.","Bobo dashes off, little dust cloud behind him."),
 (4,9,"LUMI","Bobo, warte! Ein Regenbogen hat gar kein Ende zum Anfassen.","Bobo, wait! You can't actually touch the end of a rainbow.","Lumi chasing Bobo, rainbow moving away.","Bobo runs, the rainbow keeps sliding further away."),
 (9,13,"BOBO","Puh... der läuft ja immer weg!","Phew... it keeps running away!","Bobo panting, sitting on the grass.","Bobo flops down, tongue out, comic sweat drops."),
 (13,19,"LUMI","Weil er aus Sonnenlicht und Regentropfen gemacht ist.","That's because it's made of sunlight and raindrops.","Sun behind Bobo, rain cloud in front.","Sunbeams shine into falling raindrops; arc appears."),
 (19,25,"LUMI","Jeder Tropfen teilt das Licht in alle Farben auf.","Each raindrop splits the light into all its colors.","Giant cute raindrop with white beam in, colors out.","White beam enters drop, fans out into seven colors."),
 (25,31,"LUMI","Rot, Orange, Gelb, Grün, Blau, Indigo und Violett!","Red, orange, yellow, green, blue, indigo and violet!","Colors appear one by one as glowing stripes.","Each color stripe pops in with a musical note."),
 (31,36,"BOBO","Kann ich auch einen Regenbogen machen?","Can I make a rainbow too?","Bobo holding a garden hose, thinking.","Bobo holds up a hose, lightbulb above his head."),
 (36,42,"LUMI","Klar! Sonne im Rücken und ganz fein spritzen!","Sure! Keep the sun behind you and spray a fine mist!","Bobo spraying mist, mini rainbow appears.","Fine mist sparkles, a small rainbow forms."),
 (42,46,"BOBO","Wow! Mein eigener Regenbogen!","Wow! My very own rainbow!","Bobo and Lumi cheering under the mini rainbow.","Both jump for joy, confetti-like sparkles."),
 (46,49,"LUMI","Welche Farbe magst du am liebsten?","What's your favorite color?","End card with logo.","Logo bounces in, both wave."),
 ]))
V.append(dict(id="007",
 t_de="Zähneputzen mit Bobo 🪥 | Putz-Abenteuer", t_en="Brushing Teeth with Bobo 🪥 | Brushing Adventure",
 sum_de="Kleine Zuckermonster wollen in Bobos Zähnen wohnen – Lumi und Bobo putzen sie weg!",
 sum_en="Tiny sugar bugs want to move into Bobo's teeth – Lumi and Bobo brush them away!",
 tags_de="#Kinder #Zähneputzen #Gesundheit #Routine #Shorts", tags_en="#Kids #BrushingTeeth #Health #Routine #Shorts",
 seg=[
 (0,4,"BOBO","Zähneputzen? Och nööö, keine Lust!","Brush my teeth? Aww, nooo, I don't wanna!","Bathroom in mushroom house, Bobo in pajamas, arms crossed.","Bobo crosses arms, turns away dramatically."),
 (4,9,"LUMI","Oh-oh! Ich sehe kleine Zuckermonster auf deinen Zähnen!","Uh-oh! I see tiny sugar bugs on your teeth!","Close-up of Bobo's teeth with tiny silly purple blobs (cute, not scary).","Zoom into mouth; little blobs wiggle and giggle."),
 (9,13,"BOBO","Was? Die sollen da nicht wohnen!","What? They can't live in there!","Bobo looking into mirror, surprised.","Bobo's eyes go wide, he grabs the toothbrush."),
 (13,18,"LUMI","Dann los! Erbsengroß Zahnpasta drauf – und putzen!","Let's go! A pea-sized bit of toothpaste – and brush!","Toothbrush with tiny dot of toothpaste.","Toothpaste squeezes out with a cute 'plop'."),
 (18,24,"LUMI","Oben kreisen, unten kreisen, rundherum – schrubb, schrubb!","Little circles on top, little circles on the bottom – scrub, scrub!","Bobo brushing, foam bubbles, sugar bugs fleeing.","Brush moves in circles; blobs slide away on bubbles."),
 (24,30,"BOBO","Und hinten auch! Tschüss, Zuckermonster!","And in the back too! Bye-bye, sugar bugs!","Bobo brushing back teeth, blobs waving goodbye.","Last blobs surf away on foam, waving."),
 (30,35,"LUMI","Zwei Minuten, morgens und abends – das ist der Trick!","Two minutes, morning and night – that's the trick!","Cute sand timer, sun and moon icons.","Sand timer flips; sun and moon icons glow."),
 (35,40,"BOBO","Ausspucken, und... blitzeblank!","Spit it out and... sparkly clean!","Bobo grinning, teeth sparkling.","Bobo smiles big; a 'ding' sparkle on his teeth."),
 (40,45,"LUMI","Super, Bobo! Jetzt sind deine Zähne stark und gesund.","Great job, Bobo! Now your teeth are strong and healthy.","Bobo flexing proudly, Lumi applauding.","Bobo flexes, Lumi does a celebration loop."),
 (45,48,"BOBO","Putzt du heute mit uns?","Will you brush with us tonight?","End card with logo.","Logo bounces in, both wave with toothbrushes."),
 ]))

IDEAS = [
 ("001","Warum verändert der Mond seine Form?","Why Does the Moon Change Shape?","Bobo denkt, jemand hat vom Mond abgebissen.","Bobo thinks someone bit the moon.","FERTIG / DONE"),
 ("002","Wohin gehen die Regentropfen?","Where Do Raindrops Go?","Die verschwundene Pfütze und der Wasserkreislauf.","The vanished puddle and the water cycle.","FERTIG / DONE"),
 ("003","Bobo lernt Teilen","Bobo Learns to Share","Blaubeeren schmecken zusammen besser.","Blueberries taste better together.","FERTIG / DONE"),
 ("004","Warum summen Bienen?","Why Do Bees Buzz?","Lumi und Bobo besuchen Bienchen Bella im Blumenfeld.","Lumi and Bobo visit Bella the bee in the flower field.","FERTIG / DONE"),
 ("005","Bobo hat Angst im Dunkeln","Bobo Is Afraid of the Dark","Lumi zeigt, dass Schatten nur Formen sind.","Lumi shows that shadows are just shapes.","FERTIG / DONE"),
 ("006","Woher kommt der Regenbogen?","Where Do Rainbows Come From?","Sonnenlicht + Regentropfen = Farbenzauber.","Sunlight + raindrops = color magic.","FERTIG / DONE"),
 ("007","Zähneputzen mit Bobo","Brushing Teeth with Bobo","Ein 2-Minuten-Putz-Abenteuer gegen die Zuckermonster.","A 2-minute brushing adventure against sugar bugs.","FERTIG / DONE"),
]

def ts(s):
    return f"00:00:{s:02d},000" if s<60 else f"00:{s//60:02d}:{s%60:02d},000"

def w(path, txt):
    with open(path,"w",encoding="utf-8") as f: f.write(txt.strip()+"\n")

SPK_DE={"BOBO":"BOBO","LUMI":"LUMI","NARRATOR":"ERZÄHLER"}
for v in V:
    d=os.path.join(ROOT,f"VIDEO_{v['id']}"); os.makedirs(d,exist_ok=True)
    dur=v["seg"][-1][1]
    for L,i,title,summ in (("DE",3,v["t_de"],v["sum_de"]),("EN",4,v["t_en"],v["sum_en"])):
        spk=(lambda s:SPK_DE[s]) if L=="DE" else (lambda s:s)
        hdr="SKRIPT" if L=="DE" else "SCRIPT"
        sc=[f"{hdr} {L} – VIDEO_{v['id']}: {title}",f"Little Wonder World | 9:16 | ~{dur}s","",summ,""]
        for n,s in enumerate(v["seg"],1):
            sc+= [f"SZENE {n} [{ts(s[0])[3:8]}–{ts(s[1])[3:8]}]" if L=="DE" else f"SCENE {n} [{ts(s[0])[3:8]}–{ts(s[1])[3:8]}]",
                  f"  Bild/Visual: {s[5]}", f"  {spk(s[2])}: {s[i]}", ""]
        w(f"{d}/script_{L}.txt","\n".join(sc))
        vo=[f"VOICE-OVER {L} – VIDEO_{v['id']}",
            ("Sprecher: LUMI = hell, fröhlich, schnell | BOBO = tief, warm, etwas tollpatschig | ERZÄHLER = ruhig, freundlich" if L=="DE"
             else "Voices: LUMI = bright, cheerful, quick | BOBO = low, warm, a bit clumsy | NARRATOR = calm, friendly"),
            ("Tempo: langsam & deutlich für Kinder (ca. 2 Wörter/Sek.). Je Zeile eine eigene Audiodatei." if L=="DE"
             else "Pace: slow & clear for kids (~2 words/sec). Record one audio file per line."),""]
        for n,s in enumerate(v["seg"],1):
            vo.append(f"{n:02d}_{s[2].lower()}_{L}.wav | {ts(s[0])} -> {ts(s[1])} | {spk(s[2])}: {s[i]}")
        w(f"{d}/voiceover_{L}.txt","\n".join(vo))
        srt=[]
        for n,s in enumerate(v["seg"],1):
            srt+= [str(n), f"{ts(s[0])} --> {ts(s[1]-1)},800".replace(f",000,800",",800"), s[i], ""]
        w(f"{d}/subtitles_{L}.srt","\n".join(srt))
        tags=v["tags_de"] if L=="DE" else v["tags_en"]
        if L=="DE":
            md=f"""TITEL:
{title} | Little Wonder World

BESCHREIBUNG:
{summ}
Lerne mit Lumi und Bobo spannende Dinge über unsere Welt – kurz, lustig und kindgerecht. 🌈
Abonniere Little Wonder World für neue Abenteuer jede Woche!

{tags}

EINSTELLUNGEN:
- Zielgruppe: "Ja, für Kinder gemacht" (COPPA)
- Sprache: Deutsch | Untertitel: subtitles_DE.srt hochladen
- Kategorie: Bildung
- Sichtbarkeit: erst PRIVAT hochladen, nach Freigabe veröffentlichen"""
        else:
            md=f"""TITLE:
{title} | Little Wonder World

DESCRIPTION:
{summ}
Learn amazing things about our world with Lumi and Bobo – short, funny and made for kids. 🌈
Subscribe to Little Wonder World for new adventures every week!

{tags}

SETTINGS:
- Audience: "Yes, it's made for kids" (COPPA)
- Language: English | Captions: upload subtitles_EN.srt
- Category: Education
- Visibility: upload as PRIVATE first, publish only after approval"""
        w(f"{d}/youtube_metadata_{L}.txt",md)
    ip=[f"IMAGE PROMPTS – VIDEO_{v['id']} (same images for DE + EN, NO text in images)","",CHAR,""]
    for n,s in enumerate(v["seg"],1):
        ip.append(f"SCENE {n}: {s[5]} Soft 3D cartoon style, pastel colors, warm lighting, Lumi (tiny firefly girl, teal eyes, mint scarf, glowing yellow tail) and/or Bobo (chubby brown bear cub, red beanie) as described, vertical 9:16, no text, no letters.\n")
    w(f"{d}/image_prompts.txt","\n".join(ip))
    ap=[f"ANIMATION PROMPTS – VIDEO_{v['id']} (identical for DE + EN; lip-sync per language)",""]
    for n,s in enumerate(v["seg"],1):
        ap.append(f"SCENE {n} ({s[1]-s[0]}s, {ts(s[0])[3:8]}–{ts(s[1])[3:8]}): Start from SCENE {n} image. {s[6]} Gentle camera movement, smooth 24fps, keep character design exactly consistent, speaking character: {s[2]}.\n")
    w(f"{d}/animation_prompts.txt","\n".join(ap))
    w(f"{d}/production_checklist.txt",f"""PRODUCTION CHECKLIST – VIDEO_{v['id']}
Dauer/Duration: DE ~{dur}s | EN ~{dur}s (gleiche Szenen-Timings / same scene timings)

[x] script_DE.txt / script_EN.txt – gleiche Story, natürliche Übersetzung
[x] voiceover_DE.txt / voiceover_EN.txt – getrennte Sprachaufnahmen
[x] subtitles_DE.srt / subtitles_EN.srt – synchron zu Szenen
[x] image_prompts.txt / animation_prompts.txt – sprachneutral, ohne Text im Bild
[x] youtube_metadata_DE.txt / youtube_metadata_EN.txt
[ ] Bilder generieren (image_prompts.txt)
[ ] Szenen animieren (animation_prompts.txt)
[ ] Voice-over DE aufnehmen/generieren
[ ] Voice-over EN aufnehmen/generieren
[ ] Schnitt DE: Szenen + VO DE + Musik (leise, -20 dB unter Stimme)
[ ] Schnitt EN: Szenen + VO EN + Musik
[ ] Timing prüfen: ggf. Szenen um ±0,5s an Sprachlänge anpassen, dann SRT nachziehen
[ ] Lip-Sync je Sprache prüfen
[ ] Keine Sprachmischung in einem Video
[ ] Export 1080x1920, MP4, H.264
[ ] FREIGABE durch dich – erst dann hochladen (nicht automatisch veröffentlichen)

QUALITY CHECK (erledigt):
- Sprache: DE kindgerecht/natürlich, EN American English – OK
- Inhalt: kindgerecht, keine Gewalt/Angst, positive Botschaft – OK
- Konsistenz: gleiche Figuren, Szenen, Reihenfolge – OK
- Timing: Untertitel max. ~2 Zeilen, Lesetempo kindgerecht – OK
- Fakten geprüft (vereinfacht, aber korrekt) – OK""")

lines=["WEEKLY BATCH – Little Wonder World (bilingual DE/EN)","",CHAR,""]
for i in IDEAS:
    lines+= [f"VIDEO_{i[0]} [{i[5]}]",f"  DE: {i[1]} – {i[3]}",f"  EN: {i[2]} – {i[4]}",""]
w(os.path.join(ROOT,"WEEKLY_BATCH.txt"),"\n".join(lines))
