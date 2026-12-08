# -*- coding: utf-8 -*-
"""Erzeugt die komplette Website „Der Aufräumer Cuxhaven“.

Aufruf:  python _build/build.py   (im Ordner website)
Texte, Kopf- und Fußzeile NUR hier ändern, nicht in den erzeugten HTML-Dateien.
"""
import json
import os
import datetime
from html import escape

import svg
import recht

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ Stammdaten (eine Stelle für alles)
DOMAIN = "https://www.der-aufraeumer-cuxhaven.de"   # neue Domain – hier ändern, falls eine andere gewählt wird
FIRMA = "Der Aufräumer Cuxhaven"
INHABER = "Matthias Borrmann"
STRASSE = "Detlev-Bremer-Str. 4"
PLZ, ORT = "27472", "Cuxhaven"
MOBIL_ANZEIGE, MOBIL_LINK = "0157 561 873 95", "+4915756187395"
FEST_ANZEIGE, FEST_LINK = "04721 5408083", "+4947215408083"
WHATSAPP = "4915756187395"          # Annahme: WhatsApp läuft über die Mobilnummer – beim Kunden bestätigen
MAIL = "aufraeumer-cuxhaven@web.de"
MAPS = "https://www.google.com/maps/search/?api=1&query=Detlev-Bremer-Str.+4,+27472+Cuxhaven"
HEUTE = datetime.date.today().isoformat()

I = svg.icon

AREA = ["Cuxhaven", "Otterndorf", "Bremerhaven", "Land Hadeln", "Wurster Nordseeküste", "Geestland",
        "Hemmoor", "Cadenberge", "Bremervörde", "Stade", "Landkreis Cuxhaven"]


# ------------------------------------------------------------------ Leistungen
SERVICES = [
    dict(
        slug="entruempelung-cuxhaven", nav="Entrümpelung", sub="Wohnung, Haus, Keller, Dachboden", icon="box",
        title="Entrümpelung Cuxhaven – diskret & besenrein | Der Aufräumer",
        desc="Entrümpelung in Cuxhaven und Umgebung: Wohnung, Haus, Keller, Dachboden oder Gewerbe. Kostenlose Besichtigung, Wertanrechnung, besenreine Übergabe.",
        h1="Entrümpelung in Cuxhaven",
        eyebrow="Entrümpelung · Cuxhaven & Umgebung",
        lead="Keller, Dachboden, Wohnung oder ganzes Haus: Wir räumen aus, entsorgen ordnungsgemäß und übergeben besenrein – in Cuxhaven, im Land Hadeln und bis Bremerhaven.",
        teaser="Wohnung, Haus, Keller, Dachboden oder Gewerbe: Wir räumen komplett aus und übergeben besenrein.",
        service_type="Entrümpelung",
        intro_h2="Platz schaffen, ohne selbst zu schleppen",
        intro=[
            "Irgendwann ist es so weit: Der Keller ist bis zur Decke voll, der Dachboden seit Jahren nicht mehr begehbar oder ein ganzes Haus muss leer werden. Der Aufräumer übernimmt das für Sie – vom einzelnen Raum bis zum kompletten Objekt. Wir tragen alles heraus, trennen und entsorgen ordnungsgemäß und übergeben Ihnen die Räume besenrein.",
            "Sie müssen dafür nichts vorbereiten und nichts sortieren. Bei der kostenlosen Besichtigung besprechen wir, was bleiben soll und was weg kann. Danach erhalten Sie ein unverbindliches Angebot. Wenn es schnell gehen soll, reichen für eine erste Einschätzung oft ein paar Fotos per WhatsApp.",
        ],
        checks=["Kostenlose Besichtigung vor Ort oder Einschätzung per Foto", "Unverbindliches Angebot vor Auftragsbeginn",
                "Wertanrechnung für gut erhaltene Gegenstände", "Demontage von Möbeln, Küchen und Einbauten",
                "Ordnungsgemäße Entsorgung", "Besenreine Übergabe"],
        grid_h2="Was wir in Cuxhaven entrümpeln",
        grid=[("home", "Wohnungen", "Von der Einzimmerwohnung bis zur großen Familienwohnung, auch in oberen Etagen ohne Aufzug."),
              ("building", "Häuser", "Komplette Häuser vom Keller bis zum Dachboden, auf Wunsch mit Garage, Schuppen und Garten."),
              ("stairs", "Keller & Dachböden", "Was sich über Jahrzehnte angesammelt hat, tragen wir Stück für Stück heraus."),
              ("key", "Garagen & Nebenräume", "Werkstatt, Abstellraum, Gartenhaus oder Lager: Wir schaffen wieder Platz."),
              ("layers", "Gewerbeobjekte", "Büros, Läden, Praxen und Lagerflächen räumen wir zügig und nach Absprache."),
              ("sofa", "Sperrmüll & Einzelstücke", "Auch wenn nur das alte Sofa, ein Schrank oder ein paar Kartons weg sollen, kommen wir vorbei.")],
        extra="wert",
        faq=[("Was kostet eine Entrümpelung in Cuxhaven?",
              "Der Preis richtet sich nach der Menge, der Etage, den Laufwegen und dem Entsorgungsaufwand. Deshalb schauen wir uns alles vorher an – kostenlos und unverbindlich – oder schätzen anhand Ihrer Fotos. Danach bekommen Sie ein Angebot. Gut erhaltene Gegenstände rechnen wir an, das senkt den Preis."),
             ("Wie schnell bekomme ich einen Termin?",
              "Rufen Sie an oder schreiben Sie uns per WhatsApp. Wir stimmen Besichtigung und Räumung direkt mit Ihnen ab. Wenn es eilt, etwa wegen einer Wohnungsübergabe, sagen Sie es uns gleich dazu."),
             ("Muss ich bei der Entrümpelung dabei sein?",
              "Nein. Viele Auftraggeber wohnen nicht in der Nähe. Nach der Absprache genügt uns der Schlüssel. Auf Wunsch schicken wir Ihnen nach der Räumung Fotos der leeren Räume."),
             ("Was passiert mit Dingen, die noch gut sind?",
              "Gegenstände mit Wert können wir auf den Auftragspreis anrechnen. Persönliches wie Fotos, Dokumente oder Schmuck legen wir zur Seite und übergeben es Ihnen.")],
        related=["wohnungsaufloesung-cuxhaven", "entruempelung-bremerhaven", "renovierung-abriss-cuxhaven"],
    ),
    dict(
        slug="wohnungsaufloesung-cuxhaven", nav="Wohnungsauflösung", sub="Haushaltsauflösung & Nachlass", icon="home",
        title="Wohnungsauflösung Cuxhaven – einfühlsam | Der Aufräumer",
        desc="Wohnungsauflösung und Haushaltsauflösung in Cuxhaven: nach Todesfall, bei Umzug ins Pflegeheim oder Hausverkauf. Respektvoll, diskret, mit Wertanrechnung.",
        h1="Wohnungsauflösung & Haushaltsauflösung in Cuxhaven",
        eyebrow="Wohnungsauflösung · Haushaltsauflösung",
        lead="Nach einem Todesfall, beim Umzug ins Pflegeheim oder beim Verkauf des Elternhauses: Wir lösen Wohnungen und Haushalte komplett auf – respektvoll, diskret und mit einem festen Ansprechpartner.",
        teaser="Nach Todesfall, bei Umzug ins Pflegeheim oder Hausverkauf: einfühlsam, diskret und komplett.",
        service_type="Wohnungsauflösung",
        intro_h2="Wir nehmen Ihnen die schwere Arbeit ab",
        intro=[
            "Eine Wohnung aufzulösen ist selten nur eine praktische Aufgabe. Oft steckt ein Abschied dahinter, und jeder Schrank erzählt eine Geschichte. Wir wissen, wie schwer das fallen kann. Deshalb gehen wir behutsam vor, nehmen uns Zeit für Ihre Fragen und behandeln jedes Zuhause mit Respekt.",
            "Bei der Besichtigung legen wir gemeinsam fest, was in der Familie bleibt, was angerechnet werden kann und was entsorgt wird. Fotos, Dokumente, Schmuck und Erinnerungsstücke, die wir beim Räumen finden, legen wir zur Seite und übergeben sie Ihnen. Am Ende ist die Wohnung leer und besenrein – auf Wunsch auch gereinigt und renoviert.",
        ],
        checks=["Fester Ansprechpartner von Anfang bis Ende", "Fundstücke und Persönliches gehen an Sie zurück",
                "Wertanrechnung senkt den Auftragspreis", "Diskret gegenüber Nachbarn und Vermieter",
                "Sorgsamer Umgang mit Treppenhaus, Türen und Böden", "Auf Wunsch Endreinigung und Renovierung"],
        grid_h2="Wann wir für Sie da sind",
        grid=[("heart", "Nach einem Todesfall", "Wir lösen den Haushalt eines Angehörigen auf und entlasten Sie in einer ohnehin schweren Zeit."),
              ("users", "Umzug ins Pflegeheim", "Wir bringen mit, was ins neue Zimmer soll, und lösen die alte Wohnung anschließend auf."),
              ("key", "Hausverkauf", "Das Elternhaus soll verkauft werden? Wir räumen es leer und richten es für Besichtigungen her."),
              ("door", "Wohnungsübergabe", "Sie brauchen die Wohnung termingerecht leer? Wir räumen und übergeben besenrein.")],
        grid_two=True,
        extra="story",
        faq=[("Was ist der Unterschied zwischen Entrümpelung und Wohnungsauflösung?",
              "Bei einer Entrümpelung geht es meist um einzelne Räume oder Dinge, die weg sollen. Eine Wohnungs- oder Haushaltsauflösung umfasst den gesamten Hausstand: Möbel, Küche, Keller, Dachboden. Am Ende ist das Objekt vollständig leer."),
             ("Was passiert mit persönlichen Gegenständen und Dokumenten?",
              "Wir achten beim Räumen auf Persönliches. Fotos, Unterlagen, Schmuck, Bargeld und Erinnerungsstücke legen wir zur Seite und übergeben sie Ihnen. Was wir in Ihren Räumen sehen, bleibt unter uns."),
             ("Können Sie die Wohnung auch für die Übergabe an den Vermieter herrichten?",
              "Ja. Nach der Räumung übergeben wir besenrein. Wenn der Vermieter mehr verlangt, übernehmen wir auch die Endreinigung, entfernen Bodenbeläge und Tapeten oder renovieren – alles aus einer Hand."),
             ("Was kostet eine Wohnungsauflösung?",
              "Das hängt von Größe, Menge und Zugang ab. Wir besichtigen kostenlos und nennen Ihnen den Preis vorab im Angebot. Gegenstände mit Wert rechnen wir an, sodass die Auflösung günstiger wird.")],
        related=["entruempelung-cuxhaven", "umzug-cuxhaven", "immobilien-verkaufsfertig"],
    ),
    dict(
        slug="umzug-cuxhaven", nav="Umzüge", sub="Privat, Senioren, Möbelmontage", icon="truck",
        title="Umzug Cuxhaven – Umzüge & Seniorenumzüge | Der Aufräumer",
        desc="Umzug in Cuxhaven und Umgebung: Privatumzug, Seniorenumzug, Möbelmontage und Küchenaufbau. Bis rund 500 km, Ausland auf Anfrage. Jetzt Angebot anfordern.",
        h1="Umzüge in Cuxhaven – vom Seniorenumzug bis zum Fernumzug",
        eyebrow="Umzüge · Möbelmontage · Küchenaufbau",
        lead="Wir packen an, transportieren sicher und bauen Ihre Möbel am neuen Ort wieder auf. In Cuxhaven, im Umkreis bis rund 500 Kilometer und auf Anfrage auch ins Ausland.",
        teaser="Privat- und Seniorenumzüge, Möbelmontage und Küchenaufbau – in der Region und bis rund 500 km.",
        service_type="Umzug",
        intro_h2="Umziehen mit Menschen, die mit anpacken",
        intro=[
            "Ein Umzug kostet Kraft, vor allem wenn helfende Hände fehlen. Wir übernehmen das Tragen, den Transport und den Aufbau, damit Sie sich um das Ankommen kümmern können. Ob eine Straße weiter in Cuxhaven, nach Bremerhaven, Hamburg oder quer durch Deutschland.",
            "Besonders am Herzen liegen uns Umzüge für Seniorinnen und Senioren, Familien und Alleinerziehende. Wir planen mit Ihnen in Ruhe, was mitkommt, und kalkulieren fair. Und wenn nach dem Umzug noch eine Wohnung aufgelöst werden muss, erledigen wir das gleich mit.",
        ],
        checks=["Umzüge in Cuxhaven und im Umkreis bis rund 500 km", "Auslandsumzüge und weitere Strecken auf Anfrage",
                "Ab- und Aufbau Ihrer Möbel", "Küchenabbau und Küchenaufbau",
                "Seniorenumzüge mit Zeit und Geduld", "Alte Wohnung wird auf Wunsch gleich aufgelöst"],
        grid_h2="Unsere Leistungen rund um Ihren Umzug",
        grid=[("home", "Privatumzüge", "Von der Wohnung bis zum Haus: Wir tragen, verladen, transportieren und stellen alles an seinen Platz."),
              ("heart", "Seniorenumzüge", "Der Umzug in eine kleinere Wohnung, ins betreute Wohnen oder ins Pflegeheim – einfühlsam begleitet."),
              ("users", "Familien & Alleinerziehende", "Wenn Freunde und Verwandte nicht helfen können, springen wir ein und kalkulieren fair."),
              ("wrench", "Möbelmontage", "Wir bauen Schränke, Betten und Regale fachgerecht ab und wieder auf – auch neue Möbel aus dem Möbelhaus."),
              ("plug", "Küchenaufbau", "Wir bauen Ihre Küche ab und am neuen Ort wieder auf oder montieren Ihre neue Küche."),
              ("truck", "Fernumzüge", "Auch längere Strecken innerhalb Deutschlands fahren wir für Sie. Ausland auf Anfrage.")],
        faq=[("Wie weit fahren Sie bei Umzügen?",
              "Umzüge fahren wir in der Regel im Umkreis bis rund 500 Kilometer. Weitere Strecken und Auslandsumzüge sind auf Anfrage möglich."),
             ("Bauen Sie auch Möbel und Küchen auf?",
              "Ja. Wir bauen Möbel ab und am Ziel wieder auf. Auch den Ab- und Aufbau von Küchen sowie die Montage neu gekaufter Möbel übernehmen wir."),
             ("Können Sie die alte Wohnung gleich mit auflösen?",
              "Ja, das ist gerade bei Seniorenumzügen oft gewünscht. Wir bringen ins neue Zuhause, was mitkommen soll, und lösen die alte Wohnung anschließend auf – besenrein, auf Wunsch gereinigt."),
             ("Was kostet ein Umzug?",
              "Das hängt von Umfang, Etagen und Strecke ab. Wir schauen uns alles kostenlos an oder schätzen anhand Ihrer Fotos und Angaben. Danach erhalten Sie ein unverbindliches Angebot.")],
        related=["wohnungsaufloesung-cuxhaven", "entruempelung-cuxhaven", "gebaeudereinigung-cuxhaven"],
    ),
    dict(
        slug="renovierung-abriss-cuxhaven", nav="Renovierung & Rückbau", sub="Böden, Wände, Trockenbau, Bad", icon="roller",
        title="Renovierung & Rückbau in Cuxhaven | Der Aufräumer",
        desc="Rückbau und Renovierung in Cuxhaven: Böden und Tapeten entfernen, Trockenbau, Tapezieren, neue Böden. Bad und Elektro mit Meisterbetrieben. Ein Ansprechpartner.",
        h1="Renovierung, Sanierung & Rückbau in Cuxhaven",
        eyebrow="Rückbau · Renovierung · Sanierung",
        lead="Nach der Räumung geht es oft weiter: alte Böden raus, Tapeten ab, Wände neu. Wir übernehmen Rückbau und Renovierung und koordinieren alle Gewerke. Sie haben einen Ansprechpartner.",
        teaser="Böden und Tapeten raus, Trockenbau, neue Böden, Türen und Wände – wir koordinieren alle Gewerke.",
        service_type="Renovierung und Rückbau",
        intro_h2="Vom Rückbau bis zur fertigen Wohnung",
        intro=[
            "Ist eine Wohnung oder ein Haus erst einmal leer, zeigt sich, was noch zu tun ist. Wir reißen alte Bodenbeläge heraus, entfernen Tapeten, bauen Bäder zurück und nehmen nach Rücksprache mit einem Statiker auch Wände heraus. Danach bauen wir wieder auf: mit Trockenbau, neuen Böden, Tapeten, Türen und Zargen.",
            "Für Sanitär und Elektro arbeiten wir mit Meisterbetrieben aus der Region zusammen. Die Planung, Abstimmung und Bauaufsicht liegen bei uns. Sie müssen also nicht fünf Firmen hinterhertelefonieren, sondern sprechen mit einem Ansprechpartner, der das Ganze im Blick behält.",
        ],
        checks=["Bodenbeläge entfernen: Teppich, Laminat und mehr", "Tapeten entfernen und neu tapezieren",
                "Trockenbau, Leichtbauwände, Verputzen und Spachteln", "Böden verlegen, Türen und Zargen einbauen",
                "Bad und Elektro über Partner-Meisterbetriebe", "Koordination und Bauaufsicht aus einer Hand"],
        grid_h2="Rückbau und Renovierung im Überblick",
        grid=[("layers", "Böden", "Alte Beläge wie Teppich oder Laminat nehmen wir heraus und verlegen auf Wunsch neue Böden."),
              ("roller", "Wände & Tapeten", "Wir entfernen alte Tapeten, verputzen, spachteln und tapezieren neu."),
              ("hammer", "Abriss & Rückbau", "Einbauten, Zwischenwände und alte Bäder bauen wir zurück – tragende Wände nur nach Rücksprache mit einem Statiker."),
              ("building", "Trockenbau", "Neue Raumaufteilung mit Leichtbauwänden, sauber verspachtelt und fertig zum Gestalten."),
              ("door", "Türen & Zargen", "Wir bauen neue Türen samt Zargen ein und passen sie sauber an."),
              ("drop", "Bad & Elektro", "Neues Bad, neue Leitungen: Das übernehmen Meisterbetriebe, mit denen wir fest zusammenarbeiten.")],
        extra="duhnen",
        faq=[("Kann nach der Entrümpelung direkt renoviert werden?",
              "Ja, genau dafür sind wir aufgestellt. Räumung, Rückbau, Renovierung und Endreinigung laufen bei uns in einem Ablauf. Sie stimmen alles mit einem Ansprechpartner ab."),
             ("Wer führt die Bad- und Elektroarbeiten aus?",
              "Sanitär- und Elektroarbeiten übernehmen Meisterbetriebe aus der Region, mit denen wir zusammenarbeiten. Wir koordinieren die Termine und überwachen die Arbeiten."),
             ("Dürfen Wände einfach entfernt werden?",
              "Nicht jede. Bei tragenden Wänden ziehen wir vorab einen Statiker hinzu. Leichte Trennwände und Einbauten können wir in der Regel direkt zurückbauen.")],
        related=["entruempelung-cuxhaven", "immobilien-verkaufsfertig", "gebaeudereinigung-cuxhaven"],
    ),
    dict(
        slug="immobilien-verkaufsfertig", nav="Immobilien verkaufsfertig", sub="Für Makler, Verwalter, Eigentümer", icon="building",
        title="Immobilie verkaufsfertig machen in Cuxhaven | Der Aufräumer",
        desc="Für Makler, Hausverwaltungen und Eigentümer: Wir räumen, reinigen, renovieren und richten Außenanlagen her, damit Ihre Immobilie in Cuxhaven verkaufsfertig ist.",
        h1="Immobilien verkaufsfertig machen – für Makler, Verwalter und Eigentümer",
        eyebrow="Für Makler · Hausverwaltungen · Eigentümer",
        lead="Leerräumen, reinigen, renovieren, Außenanlagen herrichten: Wir bringen Häuser und Wohnungen in einen Zustand, in dem sie sich gut zeigen, verkaufen und vermieten lassen.",
        teaser="Räumen, reinigen, renovieren, Garten herrichten: So zeigt sich Ihr Objekt von der besten Seite.",
        service_type="Immobilienaufbereitung für Verkauf und Vermietung",
        intro_h2="Der erste Eindruck entscheidet über den Preis",
        intro=[
            "Ein Haus voller alter Möbel, ein zugewachsener Garten, Müll auf dem Hof: So lässt sich eine Immobilie schwer vermarkten. Interessenten sehen dann die Arbeit und nicht das Potenzial. Wir sorgen dafür, dass Ihr Objekt innen wie außen gepflegt dasteht, bevor die ersten Fotos gemacht werden.",
            "Dafür arbeiten wir bereits mit Immobilienmaklern in Cuxhaven zusammen. Entweder beauftragt uns der Makler direkt oder er empfiehlt uns an die Eigentümer weiter. In beiden Fällen gilt: Sie nennen uns das Ziel und den Termin, wir kümmern uns um alles dazwischen.",
        ],
        checks=["Komplette Räumung von Haus, Wohnung und Grundstück", "Endreinigung für Fotos und Besichtigungen",
                "Renovierung: Böden, Wände, Küche, Bad", "Außenanlagen und Gartenpflege",
                "Umzug der bisherigen Bewohner, etwa ins Pflegeheim", "Ein Ansprechpartner für alle Arbeiten"],
        grid_h2="Das Rundum-Paket für Ihr Objekt",
        grid=[("box", "Räumen", "Möbel, Hausrat, Keller, Dachboden, Garage und Hof: Wir räumen das Objekt vollständig leer."),
              ("sparkle", "Reinigen", "Nach der Räumung reinigen wir gründlich, damit Räume hell und gepflegt wirken."),
              ("roller", "Renovieren", "Neue Böden, frische Wände, eine neue Küche oder ein neues Bad – nach Bedarf und Budget."),
              ("leaf", "Außenanlagen", "Wir bringen zugewachsene Grundstücke in Form und sorgen für einen gepflegten ersten Eindruck."),
              ("truck", "Umzug", "Wohnt noch jemand im Objekt, begleiten wir den Umzug, zum Beispiel ins Pflegeheim."),
              ("users", "Koordination", "Sie haben einen Ansprechpartner. Wir stimmen Termine ab und halten Sie auf dem Laufenden.")],
        extra="hof",
        faq=[("Wer beauftragt Sie – der Makler oder der Eigentümer?",
              "Beides ist möglich. Manche Makler beauftragen uns direkt, andere empfehlen uns an ihre Kunden weiter. Wir stimmen uns mit allen Beteiligten ab."),
             ("Wie schnell ist ein Objekt bereit für Fotos und Besichtigungen?",
              "Das hängt vom Umfang ab. Nach der Besichtigung nennen wir Ihnen im Angebot einen Zeitplan, damit Sie die Vermarktung planen können."),
             ("Arbeiten Sie auch regelmäßig für Hausverwaltungen und Wohnungsgesellschaften?",
              "Ja, sehr gern. Ob Wohnungsräumung nach Auszug, Entrümpelung von Kellern und Gemeinschaftsflächen oder Renovierung vor der Neuvermietung: Sprechen Sie uns an.")],
        related=["entruempelung-cuxhaven", "renovierung-abriss-cuxhaven", "gebaeudereinigung-cuxhaven"],
    ),
    dict(
        slug="gebaeudereinigung-cuxhaven", nav="Gebäudereinigung", sub="Büro, Praxis, Treppenhaus, Endreinigung", icon="sparkle",
        title="Gebäudereinigung Cuxhaven – Büro & Praxis | Der Aufräumer",
        desc="Gebäudereinigung in Cuxhaven: Unterhaltsreinigung für Büro, Praxis, Kita und Treppenhaus, Grundreinigung, Fensterreinigung und Endreinigung nach Entrümpelung.",
        h1="Gebäudereinigung in Cuxhaven",
        eyebrow="Unterhaltsreinigung · Grundreinigung · Endreinigung",
        lead="Zuverlässige Reinigung für Privat- und Geschäftskunden – vom Büro über Praxisräume bis zur Fenster- und Treppenhausreinigung.",
        teaser="Büro, Praxis, Treppenhaus, Fenster – und die Endreinigung nach Räumung oder Renovierung.",
        service_type="Gebäudereinigung",
        intro_h2="Sauberkeit, auf die Sie sich verlassen können",
        intro=[
            "Mit der Gebäudereinigung hat bei uns alles angefangen. Bis heute reinigen wir regelmäßig Büros, Praxen und Einrichtungen in Cuxhaven. Sie bekommen feste Abläufe, klare Absprachen und einen Ansprechpartner, der erreichbar ist.",
            "Dazu kommt, was unsere Kunden besonders schätzen: Nach einer Entrümpelung, Wohnungsauflösung oder Renovierung reinigen wir das Objekt gleich mit. So ist die Wohnung nicht nur leer, sondern bereit für die Übergabe.",
        ],
        checks=["Regelmäßige Unterhaltsreinigung nach festem Plan", "Grundreinigung, wenn es gründlich sein muss",
                "Fenster- und Treppenhausreinigung", "Endreinigung nach Auszug, Räumung oder Umbau"],
        grid_h2="Unsere Reinigungsleistungen",
        grid=[("building", "Büro- & Praxisreinigung", "Regelmäßig und planbar: Büros, Praxen sowie Gewerbe- und Verwaltungsgebäude."),
              ("users", "Schulen & Kitas", "Hygienische Sauberkeit dort, wo täglich viele Menschen zusammenkommen."),
              ("stairs", "Haus & Treppenhaus", "Gepflegte Eingänge und Treppenhäuser für Eigentümer und Hausverwaltungen."),
              ("drop", "Grundreinigung", "Intensiv und gründlich: Bodenflächen aller Art, Sanitär- und Nassbereiche, Küchen und Gemeinschaftsräume."),
              ("window", "Fensterreinigung", "Klare Sicht für Büro, Praxis, Laden und Zuhause."),
              ("sparkle", "Endreinigung", "Nach Renovierung, Umbau, Mieterwechsel oder Entrümpelung übergeben wir sauber.")],
        extra="rabatt",
        faq=[("Reinigen Sie auch Privathaushalte?",
              "Ja. Wir reinigen für Privat- und Geschäftskunden – vom Büro bis zum Haushalt."),
             ("Übernehmen Sie die Endreinigung nach einem Auszug?",
              "Ja. Nach Auszug, Renovierung oder Entrümpelung reinigen wir gründlich, damit die Übergabe an Vermieter oder Käufer reibungslos läuft."),
             ("Wie läuft eine Anfrage ab?",
              "Rufen Sie an oder schreiben Sie uns. Wir schauen uns das Objekt an, besprechen Umfang und Turnus und erstellen Ihnen ein unverbindliches Angebot.")],
        related=["entruempelung-cuxhaven", "immobilien-verkaufsfertig", "renovierung-abriss-cuxhaven"],
    ),
]
BY_SLUG = {s["slug"]: s for s in SERVICES}

BREMERHAVEN = dict(
    slug="entruempelung-bremerhaven", nav="Entrümpelung Bremerhaven", icon="pin",
    title="Entrümpelung Bremerhaven & Wohnungsauflösung | Der Aufräumer",
    desc="Entrümpelung und Wohnungsauflösung in Bremerhaven und Umland: Wohnung, Haus, Keller, Gewerbe. Kostenlose Besichtigung, Wertanrechnung, besenreine Übergabe.",
    h1="Entrümpelung & Wohnungsauflösung in Bremerhaven",
)

HOME_FAQ = [
    ("Was kostet eine Entrümpelung oder Wohnungsauflösung?",
     "Das hängt von der Menge, der Etage, den Laufwegen und dem Entsorgungsaufwand ab. Wir besichtigen kostenlos und unverbindlich oder schätzen anhand Ihrer Fotos. Danach erhalten Sie ein Angebot. Gegenstände mit Wert rechnen wir an."),
    ("Was bedeutet Wertanrechnung?",
     "Finden sich im Haushalt gut erhaltene Möbel, Geräte oder andere Dinge mit Wert, ziehen wir diesen Wert vom Auftragspreis ab. So wird die Räumung für Sie günstiger."),
    ("In welchem Gebiet sind Sie unterwegs?",
     "Zu Hause sind wir in Cuxhaven. Wir fahren regelmäßig nach Otterndorf, ins Land Hadeln, an die Wurster Nordseeküste und nach Bremerhaven. Auch Aufträge Richtung Stade, Bremen und Hamburg übernehmen wir – im Umkreis von rund 200 Kilometern und nach Absprache darüber hinaus."),
    ("Muss ich vor Ort sein?",
     "Nein. Nach der Absprache reicht uns der Schlüssel. Das ist besonders praktisch, wenn Sie nicht in der Region wohnen und zum Beispiel das Elternhaus auflösen müssen."),
    ("Was passiert mit persönlichen Dingen, die Sie beim Räumen finden?",
     "Fotos, Dokumente, Schmuck und Erinnerungsstücke legen wir zur Seite und übergeben sie Ihnen. Mit allem, was wir in Ihren Räumen sehen, gehen wir vertraulich um."),
    ("Können Sie nach der Räumung auch reinigen und renovieren?",
     "Ja. Auf Wunsch übernehmen wir die Endreinigung, entfernen Böden und Tapeten, renovieren und richten sogar die Außenanlage her. Sie haben dafür einen einzigen Ansprechpartner."),
]


# ------------------------------------------------------------------ Bausteine
def url(P, slug=""):
    if not slug:
        return P or "./"
    return f"{P}{slug}/"


def canonical(slug):
    return f"{DOMAIN}/" if not slug else f"{DOMAIN}/{slug}/"


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


def business():
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness", "@id": f"{DOMAIN}/#firma",
        "name": FIRMA, "alternateName": "Der Aufräumer",
        "description": "Entrümpelung, Wohnungsauflösung, Umzüge, Renovierung und Gebäudereinigung in Cuxhaven, im Land Hadeln und bis Bremerhaven.",
        "url": f"{DOMAIN}/", "image": f"{DOMAIN}/Bilder/og-image.png", "logo": f"{DOMAIN}/Bilder/logo.png",
        "telephone": MOBIL_LINK, "email": MAIL,
        "founder": {"@type": "Person", "name": INHABER},
        "address": {"@type": "PostalAddress", "streetAddress": STRASSE, "postalCode": PLZ, "addressLocality": ORT,
                    "addressRegion": "Niedersachsen", "addressCountry": "DE"},
        "areaServed": [{"@type": "Place", "name": a} for a in AREA],
        "contactPoint": [{"@type": "ContactPoint", "telephone": MOBIL_LINK, "contactType": "customer service", "availableLanguage": "de"},
                         {"@type": "ContactPoint", "telephone": FEST_LINK, "contactType": "customer service", "availableLanguage": "de"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Leistungen", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["service_type"], "url": canonical(s["slug"])}} for s in SERVICES]},
    }


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": canonical(s)} for i, (n, s) in enumerate(items)]}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def brand(P, uid):
    return (f'<a class="brand" href="{url(P)}" aria-label="{FIRMA} – zur Startseite">{svg.emblem(uid)}'
            '<span class="brand-text"><span class="brand-top">Der</span><span class="brand-name">Aufräumer</span>'
            '<span class="brand-sub">Cuxhaven</span></span></a>')


def btn_call(cls="btn btn-sun", label=None):
    return f'<a class="{cls}" href="tel:{MOBIL_LINK}">{I("phone")}<span>{label or MOBIL_ANZEIGE}</span></a>'


def btn_wa(cls="btn btn-wa", label="WhatsApp schreiben"):
    return f'<a class="{cls}" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{I("whatsapp")}<span>{label}</span></a>'


def btn_offer(P, cls="btn btn-sun", label="Kostenloses Angebot anfordern"):
    return f'<a class="{cls}" href="{url(P, "kontakt")}"><span>{label}</span>{I("arrow", "ico ico-arrow")}</a>'


def head(P, slug, title, desc, ld, noindex=False):
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    can = canonical(slug)
    lds = "\n".join(jsonld(x) for x in ld)
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{can}">
<meta name="geo.region" content="DE-NI">
<meta name="geo.placename" content="Cuxhaven">
<meta name="theme-color" content="#0F2744">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="{FIRMA}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{can}">
<meta property="og:image" content="{DOMAIN}/Bilder/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{P}fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{P}fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}css/style.css">
<link rel="icon" href="{P}favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="{P}favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{P}favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{P}favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="{P}apple-touch-icon.png">
{lds}
<script>document.documentElement.classList.add('js')</script>
</head>
'''


def header(P, slug):
    def cur(s):
        return ' aria-current="page"' if s == slug else ""
    subs = "".join(
        f'<li><a href="{url(P, s["slug"])}"{cur(s["slug"])}>{I(s["icon"])}<span>{s["nav"]}<small>{s["sub"]}</small></span></a></li>'
        for s in SERVICES)
    return f'''<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="topbar"><div class="wrap">
<span class="topbar-left"><span class="dot"></span>Kostenlose Besichtigung · Cuxhaven, Land Hadeln und Bremerhaven</span>
<span class="topbar-right"><a href="tel:{MOBIL_LINK}">{I("phone")}{MOBIL_ANZEIGE}</a><a class="tb-mail" href="mailto:{MAIL}">{I("mail")}E-Mail</a></span>
</div></div>
<header class="header"><div class="wrap">
{brand(P, "h")}
<button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menü öffnen">{I("menu", "ico i-open")}{I("close", "ico i-close")}</button>
<nav class="nav" id="nav" aria-label="Hauptmenü">
<ul class="nav-list">
<li class="has-sub"><button class="nav-link" type="button" aria-expanded="false" aria-controls="sub-leistungen">Leistungen{I("chevron")}</button>
<ul class="sub" id="sub-leistungen">{subs}</ul></li>
<li><a class="nav-link" href="{url(P, "entruempelung-bremerhaven")}"{cur("entruempelung-bremerhaven")}>Bremerhaven</a></li>
<li><a class="nav-link" href="{url(P, "einsatzgebiet")}"{cur("einsatzgebiet")}>Einsatzgebiet</a></li>
<li><a class="nav-link" href="{url(P, "ueber-uns")}"{cur("ueber-uns")}>Über uns</a></li>
<li><a class="nav-link" href="{url(P, "kontakt")}"{cur("kontakt")}>Kontakt</a></li>
</ul>
<div class="nav-cta">{btn_call("btn btn-sun btn-s")}</div>
</nav>
</div></header>
<div class="nav-backdrop"></div>
<main id="inhalt">
'''


def footer(P):
    leist = "".join(f'<li><a href="{url(P, s["slug"])}">{s["nav"]}</a></li>' for s in SERVICES)
    return f'''</main>
<footer class="footer">
<div class="wrap footer-grid">
<div>
{brand(P, "f")}
<p>Entrümpelung, Wohnungsauflösung, Umzüge und Renovierung aus einer Hand. Persönlich, diskret und zuverlässig – in Cuxhaven und umzu.</p>
</div>
<div><h2>Leistungen</h2><ul>{leist}</ul></div>
<div><h2>Region</h2><ul>
<li><a href="{url(P, "entruempelung-cuxhaven")}">Entrümpelung Cuxhaven</a></li>
<li><a href="{url(P, "wohnungsaufloesung-cuxhaven")}">Wohnungsauflösung Cuxhaven</a></li>
<li><a href="{url(P, "entruempelung-bremerhaven")}">Entrümpelung Bremerhaven</a></li>
<li><a href="{url(P, "einsatzgebiet")}">Einsatzgebiet</a></li>
<li><a href="{url(P, "ueber-uns")}">Über uns</a></li>
<li><a href="{url(P, "kontakt")}">Kontakt</a></li>
</ul></div>
<div><h2>Kontakt</h2><ul class="footer-contact">
<li>{I("pin")}<span>{FIRMA}<br>{INHABER}<br>{STRASSE}<br>{PLZ} {ORT}</span></li>
<li>{I("phone")}<span><a href="tel:{MOBIL_LINK}">{MOBIL_ANZEIGE}</a><br><a href="tel:{FEST_LINK}">{FEST_ANZEIGE}</a></span></li>
<li>{I("mail")}<a href="mailto:{MAIL}">{MAIL}</a></li>
</ul></div>
</div>
<div class="wrap footer-bottom">
<span>© <span id="jahr">{HEUTE[:4]}</span> {FIRMA} · Website von <a href="https://www.timokochitsolutions.de" rel="noopener" target="_blank">Timo Koch IT Solutions</a></span>
<ul><li><a href="{url(P, "impressum")}">Impressum</a></li><li><a href="{url(P, "datenschutz")}">Datenschutz</a></li></ul>
</div>
</footer>
<div class="mbar">{btn_call("btn btn-sun", "Anrufen")}{btn_wa("btn btn-wa", "WhatsApp")}</div>
<script src="{P}js/main.js" defer></script>
</body>
</html>
'''


WAVE = ('<svg class="hero-wave" viewBox="0 0 1440 100" preserveAspectRatio="none" aria-hidden="true"{style}>'
        '<path fill="currentColor" d="M0 40c160 40 320 50 480 28s320-56 520-40 300 50 440 44v28H0Z"/>'
        '<path fill="currentColor" d="M0 62c180 30 360 34 540 14s340-40 520-22 260 32 380 26v20H0Z"/></svg>')


def wave(color=None):
    return WAVE.format(style=f' style="color:{color}"' if color else "")


def checks(items, cls="checks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{I('check')}<span>{x}</span></li>" for x in items) + "</ul>"


def feats(items, cls="feats"):
    return f'<div class="{cls}">' + "".join(
        f'<div class="feat reveal" style="--d:{i * .06:.2f}s">{I(ic)}<h3>{t}</h3><p>{x}</p></div>' for i, (ic, t, x) in enumerate(items)) + "</div>"


def faq_html(faq):
    return '<div class="faq">' + "".join(
        f'<details class="reveal"{" open" if i == 0 else ""}><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>'
        for i, (q, a) in enumerate(faq)) + "</div>"


def cta(P, h2="Erzählen Sie uns, was weg soll.", text="Ein Anruf oder eine WhatsApp mit ein paar Fotos genügt. Die Besichtigung und das Angebot sind für Sie kostenlos und unverbindlich."):
    return f'''<section class="cta"><div class="wrap cta-inner">
<div class="reveal"><h2>{h2}</h2><p>{text}</p></div>
<div class="btn-row reveal" style="--d:.1s">{btn_call("btn btn-navy")}{btn_wa()}</div>
</div></section>'''


def page_hero(P, eyebrow, h1, lead, crumbs, deco, buttons=True):
    cr = "".join(f'<li><a href="{url(P, s)}">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>'
                 for i, (n, s) in enumerate(crumbs))
    btns = f'<div class="btn-row">{btn_offer(P)}{btn_call("btn btn-ghost")}</div>' if buttons else ""
    return f'''<section class="page-hero"><div class="wrap">
{I(deco, "ico hero-deco")}
<nav aria-label="Brotkrumen"><ol class="crumbs">{cr}</ol></nav>
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{btns}
</div>{wave("#fff")}</section>'''


def aside(P, h="Kostenlose Besichtigung", p="Wir schauen uns alles vor Ort an oder schätzen anhand Ihrer Fotos. Das Angebot ist unverbindlich."):
    return f'''<aside class="aside-card reveal" style="--d:.1s">
<h2>{h}</h2><p>{p}</p>
<ul class="mini"><li>{I("camera")}Fotos per WhatsApp genügen</li><li>{I("tag")}Wertanrechnung möglich</li><li>{I("sparkle")}Besenreine Übergabe</li></ul>
{btn_call("btn btn-sun")}{btn_wa()}
</aside>'''


def ba(uid, note=True, dark=False):
    n = f'<small class="ba-note{" dark" if dark else ""}">Regler ziehen · Beispielgrafik, hier erscheinen später echte Projektfotos</small>' if note else ""
    return f'''<div class="ba-frame"><div class="ba">
<div class="ba-layer ba-after">{svg.room(True, uid + "a")}</div>
<div class="ba-layer ba-before">{svg.room(False, uid + "b")}</div>
<span class="ba-tag ba-tag-l">Vorher</span><span class="ba-tag ba-tag-r">Nachher</span>
<div class="ba-handle"><span></span></div>
<input type="range" min="0" max="100" value="50" step="0.1" aria-label="Vorher-nachher-Vergleich: Regler nach links oder rechts schieben">
</div></div>{n}'''


CALC = f'''<div class="calc reveal" style="--d:.1s" aria-label="Beispiel: So wirkt die Wertanrechnung">
<div class="calc-row"><span>{I("box")}Räumung & Entsorgung</span><b>Auftragspreis</b></div>
<div class="calc-row minus"><span>{I("tag")}Gut erhaltene Stücke</span><b>− Wert</b></div>
<div class="calc-sum"><span>Das zahlen Sie</span><b>weniger</b></div>
<small>So funktioniert das Prinzip. Den genauen Betrag nennen wir Ihnen nach der Besichtigung im Angebot.</small>
</div>'''

QUOTE = f'''<blockquote class="quote reveal" style="--d:.1s">
<p>Ein Freund rief mich an, nachdem seine Eltern kurz nacheinander verstorben waren. Er wollte das Elternhaus selbst räumen: über 300 Quadratmeter, bis unters Dach voll. Irgendwann sagte er: „Matthias, ich schaffe das nicht.“ Genau für solche Momente sind wir da.</p>
<footer><span class="avatar" aria-hidden="true">MB</span><span class="who"><strong>{INHABER}</strong><span>Inhaber · Der Aufräumer Cuxhaven</span></span></footer>
</blockquote>'''


def extra_block(kind, P):
    if kind == "wert":
        return f'''<section class="sec sec-paper"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Wertanrechnung</span><h2>Gutes senkt den Preis</h2>
<p class="lead">Nicht alles, was raus muss, ist Müll. Gut erhaltene Möbel, Geräte, Werkzeug oder Sammlerstücke haben einen Wert – und den rechnen wir Ihnen an.</p>
<p>Bei der Besichtigung schauen wir gemeinsam, was sich dafür eignet. Den Betrag ziehen wir vom Auftragspreis ab. So wird Ihre Entrümpelung günstiger, und brauchbare Dinge landen nicht auf dem Müll.</p></div>
{CALC}</div></section>'''
    if kind == "story":
        return f'''<section class="sec sec-navy"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Mit Fingerspitzengefühl</span><h2>Wenn es um mehr geht als um Möbel</h2>
<p class="lead">Wir achten Ihre Privatsphäre und die der Menschen, die hier gelebt haben. Was wir sehen, bleibt unter uns.</p>
{checks(["Persönliches und Wertvolles legen wir für Sie zur Seite", "Wir arbeiten ruhig, sauber und ohne Aufsehen", "Haus, Treppenhaus und Böden behandeln wir schonend"])}
</div>{QUOTE}</div></section>'''
    if kind == "duhnen":
        return f'''<section class="sec sec-paper"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Aus der Praxis</span><h2>Kompletter Wohnungsumbau in Cuxhaven-Duhnen</h2>
<p class="lead">In Duhnen haben wir eine Wohnung von Grund auf umgebaut: neue Raumaufteilung mit Leichtbauwänden, neue Türen und Zargen, alles aus einer Hand koordiniert.</p>
<p>Fotos von diesem und weiteren Projekten zeigen wir Ihnen gern bei der Besichtigung.</p>
{btn_offer(P, "btn btn-navy", "Projekt besprechen")}</div>
<div class="reveal" style="--d:.1s">{ba("d", dark=True)}</div></div></section>'''
    if kind == "hof":
        return f'''<section class="sec sec-navy"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Aus der Praxis</span><h2>Vom zugewachsenen Hof zum Blickfang</h2>
<p class="lead">Ein großer Bauernhof in der Region sollte verkauft werden. Das Haus war attraktiv, aber die Außenanlage völlig zugewachsen und der Hof wirkte ungepflegt.</p>
<p>Wir haben das Grundstück freigeschnitten, aufgeräumt und hergerichtet. Danach zeigte sich das Anwesen so, wie Kaufinteressenten es sehen sollten.</p></div>
<div class="reveal" style="--d:.1s">{feats([("leaf", "Außen", "Bewuchs entfernen, Flächen pflegen, Hof und Zufahrt aufräumen."), ("home", "Innen", "Räumen, reinigen und bei Bedarf renovieren."), ("camera", "Bereit für Fotos", "Das Objekt ist fertig für Exposé und Besichtigung."), ("key", "Bereit zur Übergabe", "Käufer oder Mieter können ohne Altlasten einziehen.")], "feats two")}</div>
</div></section>'''
    if kind == "rabatt":
        return f'''<section class="sec sec-paper"><div class="wrap"><div class="note sun reveal">
<p><strong>Angebot für Neukunden:</strong> Schließen Sie ein Reinigungs-Abo ab und erhalten Sie 20 % Rabatt auf die erste Reinigung. Sprechen Sie uns einfach darauf an.</p>
</div></div></section>'''
    return ""


def related(P, slugs):
    items = []
    for s in slugs:
        d = BY_SLUG.get(s) or BREMERHAVEN
        items.append(f'<a href="{url(P, d["slug"])}">{I(d["icon"])}<span>{d["nav"]}</span></a>')
    return f'''<section class="sec"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Passt dazu</span><h2>Weitere Leistungen</h2></div>
<div class="related reveal">{"".join(items)}</div></div></section>'''


# ------------------------------------------------------------------ Seiten
def write(slug, html):
    path = os.path.join(ROOT, slug, "index.html") if slug else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return path


def service_page(s):
    P = "../"
    crumbs = [("Startseite", ""), (s["nav"], s["slug"])]
    ld = [business(),
          {"@context": "https://schema.org", "@type": "Service", "name": s["h1"], "serviceType": s["service_type"],
           "description": s["desc"], "url": canonical(s["slug"]), "provider": {"@id": f"{DOMAIN}/#firma"},
           "areaServed": [{"@type": "Place", "name": a} for a in AREA]},
          crumbs_ld(crumbs), faq_ld(s["faq"])]
    intro = "".join(f"<p>{p}</p>" for p in s["intro"])
    body = f'''{page_hero(P, s["eyebrow"], s["h1"], s["lead"], crumbs, s["icon"])}
<section class="sec"><div class="wrap split wide-l top">
<div class="prose reveal"><h2>{s["intro_h2"]}</h2>{intro}{checks(s["checks"], "checks two")}</div>
{aside(P)}
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Leistungsumfang</span><h2>{s["grid_h2"]}</h2></div>
{feats(s["grid"], "feats two" if s.get("grid_two") else "feats")}
</div></section>
{extra_block(s.get("extra"), P)}
<section class="sec"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">So läuft es ab</span><h2>In vier Schritten erledigt</h2></div>
{steps()}
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Häufige Fragen</span><h2>Gut zu wissen</h2></div>
{faq_html(s["faq"])}
</div></section>
{related(P, s["related"])}
{cta(P)}'''
    write(s["slug"], head(P, s["slug"], s["title"], s["desc"], ld) + header(P, s["slug"]) + body + footer(P))


def steps():
    data = [("Anfragen", "Rufen Sie an oder schreiben Sie per WhatsApp. Gern mit ein paar Fotos der Räume."),
            ("Besichtigung & Angebot", "Wir schauen uns alles kostenlos an oder schätzen anhand Ihrer Fotos. Sie erhalten ein unverbindliches Angebot."),
            ("Räumung zum Wunschtermin", "Wir tragen, demontieren und entsorgen. Persönliches und Wertvolles legen wir für Sie zur Seite."),
            ("Besenreine Übergabe", "Sie bekommen leere, saubere Räume zurück. Auf Wunsch reinigen und renovieren wir gleich mit.")]
    return '<ol class="steps">' + "".join(
        f'<li class="step reveal" style="--d:{i * .08:.2f}s"><span class="step-num" aria-hidden="true"></span><h3>{t}</h3><p>{x}</p></li>'
        for i, (t, x) in enumerate(data)) + "</ol>"


def home():
    P = ""
    ld = [business(),
          {"@context": "https://schema.org", "@type": "WebSite", "@id": f"{DOMAIN}/#website", "url": f"{DOMAIN}/",
           "name": FIRMA, "inLanguage": "de-DE", "publisher": {"@id": f"{DOMAIN}/#firma"}},
          faq_ld(HOME_FAQ)]
    cards = []
    for i, s in enumerate(SERVICES):
        main = " card-main" if i == 0 else ""
        tag = '<span class="card-tag">Schwerpunkt</span>' if i < 2 else ""
        cards.append(f'<a class="card{main} reveal" style="--d:{(i % 3) * .08:.2f}s" href="{url(P, s["slug"])}">{tag}{I(s["icon"], "ico ico-lg")}'
                     f'<h3>{s["nav"]}</h3><p>{s["teaser"]}</p><span class="textlink">Mehr erfahren{I("arrow")}</span></a>')
    tick = ["Entrümpelung", "Wohnungsauflösung", "Haushaltsauflösung", "Umzüge", "Seniorenumzüge", "Möbelmontage",
            "Küchenaufbau", "Rückbau", "Renovierung", "Endreinigung", "Gartenpflege", "Gebäudereinigung"]
    tl = "".join(f"<li>{t}</li>" for t in tick)
    places = "".join(f'<li>{I("pin")}{p}</li>' for p in
                     ["Cuxhaven", "Otterndorf", "Altenbruch", "Nordholz", "Dorum", "Cadenberge", "Hemmoor", "Bad Bederkesa", "Stade", "Hamburg"])
    body = f'''<section class="hero">
<span class="blob blob-1"></span><span class="blob blob-2"></span>
<div class="wrap hero-grid">
<div>
<span class="eyebrow">Cuxhaven · Land Hadeln · Bremerhaven</span>
<h1>Entrümpelung &amp; Wohnungsauflösung in <em>Cuxhaven</em></h1>
<p class="lead">Der Aufräumer räumt Wohnungen, Häuser, Keller und Dachböden – zuverlässig, diskret und besenrein. Auf Wunsch übernehmen wir auch Umzug, Renovierung und Endreinigung. Alles aus einer Hand, in Cuxhaven und umzu.</p>
<div class="btn-row">{btn_offer(P)}{btn_call("btn btn-ghost")}</div>
<ul class="hero-checks"><li>{I("check")}Besichtigung kostenlos</li><li>{I("check")}Wertanrechnung möglich</li><li>{I("check")}Besenreine Übergabe</li></ul>
</div>
<div class="hero-visual">
<div class="badge-float badge-1">{I("camera")}<span>Fotos schicken<small>Angebot per WhatsApp</small></span></div>
<div class="badge-float badge-2">{I("tag")}<span>Wertanrechnung<small>senkt Ihren Preis</small></span></div>
{ba("h")}
</div>
</div>
{wave()}
</section>

<div class="trust"><div class="wrap"><div class="trust-grid reveal">
<div class="trust-item">{I("clock")}<div><strong>Kostenlose Besichtigung</strong><span>Vor Ort oder per Foto, immer unverbindlich</span></div></div>
<div class="trust-item">{I("tag")}<div><strong>Wertanrechnung</strong><span>Gut Erhaltenes senkt den Auftragspreis</span></div></div>
<div class="trust-item">{I("shield")}<div><strong>Diskret & respektvoll</strong><span>Besonders in schweren Situationen</span></div></div>
<div class="trust-item">{I("layers")}<div><strong>Alles aus einer Hand</strong><span>Räumen, renovieren, reinigen</span></div></div>
</div></div></div>

<section class="sec sec-paper" id="leistungen"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Unsere Leistungen</span><h2>Was wir für Sie erledigen</h2>
<p class="lead">Unser Schwerpunkt sind Entrümpelungen und Wohnungsauflösungen. Weil danach selten Schluss ist, bekommen Sie bei uns auch alles Weitere.</p></div>
<div class="cards">{"".join(cards)}</div>
</div></section>

<div class="ticker-clip"><div class="ticker" aria-hidden="true"><div class="ticker-track"><ul>{tl}</ul><ul>{tl}</ul></div></div></div>

<section class="sec" id="ablauf"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">So läuft es ab</span><h2>In vier Schritten zur leeren, sauberen Wohnung</h2></div>
{steps()}
</div></section>

<section class="sec sec-navy"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Mit Fingerspitzengefühl</span><h2>Wenn es um mehr geht als um Möbel</h2>
<p class="lead">Hinter einer Wohnungsauflösung steht oft ein Abschied: Ein Angehöriger ist verstorben, die Eltern ziehen ins Pflegeheim, das Elternhaus wird verkauft. Wir nehmen Ihnen die Arbeit ab – mit Ruhe, Respekt und einem offenen Ohr.</p>
{checks(["Persönliches und Wertvolles legen wir für Sie zur Seite", "Was wir in Ihren Räumen sehen, bleibt unter uns", "Haus, Treppenhaus und Böden behandeln wir schonend"])}
<a class="btn btn-sun" href="{url(P, "wohnungsaufloesung-cuxhaven")}"><span>Zur Wohnungsauflösung</span>{I("arrow", "ico ico-arrow")}</a>
</div>
{QUOTE}
</div></section>

<section class="sec sec-paper"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Wertanrechnung</span><h2>Gutes senkt den Preis</h2>
<p class="lead">Nicht alles, was raus muss, ist Müll. Gut erhaltene Möbel, Geräte oder Sammlerstücke haben einen Wert – und den rechnen wir Ihnen an.</p>
<p>Bei der Besichtigung schauen wir gemeinsam, was sich eignet. Den Betrag ziehen wir vom Auftragspreis ab. So wird Ihre Räumung günstiger.</p>
<a class="textlink" href="{url(P, "entruempelung-cuxhaven")}">Mehr zur Entrümpelung{I("arrow")}</a></div>
{CALC}
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Alles aus einer Hand</span><h2>Ein Ansprechpartner von der Räumung bis zur Übergabe</h2>
<p class="lead">Für Bad und Elektro arbeiten wir mit Meisterbetrieben aus der Region zusammen. Die Abstimmung und Aufsicht liegen bei uns.</p></div>
<ol class="chain reveal">
<li>{I("box")}<strong>Räumen</strong><span>Entrümpeln und entsorgen</span></li>
<li>{I("hammer")}<strong>Rückbau</strong><span>Böden, Tapeten, Einbauten</span></li>
<li>{I("roller")}<strong>Renovieren</strong><span>Wände, Böden, Türen</span></li>
<li>{I("sparkle")}<strong>Reinigen</strong><span>Gründliche Endreinigung</span></li>
<li>{I("key")}<strong>Übergeben</strong><span>Bereit für Verkauf oder Vermietung</span></li>
</ol>
<p class="center" style="margin-top:34px"><a class="textlink" href="{url(P, "immobilien-verkaufsfertig")}">Für Makler und Hausverwaltungen: Immobilien verkaufsfertig machen{I("arrow")}</a></p>
</div></section>

<section class="sec sec-paper"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Einblicke</span><h2>Vorher – nachher</h2>
<p class="lead">An dieser Stelle zeigen wir Fotos aus echten Projekten.</p></div>
<div class="shots">
<figure class="shot reveal"><div class="shot-img"><span>{I("camera")}Platz für Ihr Projektfoto</span></div><figcaption>Wohnungsauflösung</figcaption></figure>
<figure class="shot reveal" style="--d:.08s"><div class="shot-img"><span>{I("camera")}Platz für Ihr Projektfoto</span></div><figcaption>Kellerentrümpelung</figcaption></figure>
<figure class="shot reveal" style="--d:.16s"><div class="shot-img"><span>{I("camera")}Platz für Ihr Projektfoto</span></div><figcaption>Außenanlage</figcaption></figure>
</div>
</div></section>

<section class="sec" id="gebiet"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Einsatzgebiet</span><h2>Zu Hause in Cuxhaven, unterwegs im ganzen Elbe-Weser-Dreieck</h2>
<p class="lead">Von Cuxhaven aus sind wir schnell in Otterndorf, im Land Hadeln und an der Wurster Nordseeküste. Auch in Bremerhaven räumen wir regelmäßig.</p>
<ul class="places">{places}<li><a href="{url(P, "entruempelung-bremerhaven")}">{I("pin")}Bremerhaven</a></li></ul>
<a class="btn btn-line" href="{url(P, "einsatzgebiet")}"><span>Alle Orte ansehen</span>{I("arrow", "ico ico-arrow")}</a></div>
<div class="map-card reveal" style="--d:.1s">{svg.area_map()}</div>
</div></section>

<section class="sec sec-paper" id="fragen"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Häufige Fragen</span><h2>Gut zu wissen</h2></div>
{faq_html(HOME_FAQ)}
</div></section>

{cta(P)}'''
    write("", head(P, "", "Entrümpelung & Wohnungsauflösung Cuxhaven | Der Aufräumer",
                   "Entrümpelung, Wohnungsauflösung und Umzüge in Cuxhaven, im Land Hadeln und bis Bremerhaven. Kostenlose Besichtigung, Wertanrechnung, besenreine Übergabe.",
                   ld) + header(P, "") + body + footer(P))


def bremerhaven():
    P, b = "../", BREMERHAVEN
    crumbs = [("Startseite", ""), ("Entrümpelung Bremerhaven", b["slug"])]
    faq = [("Kommen Sie wirklich von Cuxhaven bis nach Bremerhaven?",
            "Ja, regelmäßig. Über die A 27 sind wir schnell in Bremerhaven und im Umland. Für Sie macht es keinen Unterschied, ob wir in Cuxhaven oder in Bremerhaven räumen."),
           ("Kostet die Anfahrt extra?",
            "Die Anfahrt kalkulieren wir im Angebot mit ein. Sie sehen also vorab, was die Entrümpelung insgesamt kostet."),
           ("Wie läuft die Besichtigung in Bremerhaven ab?",
            "Wir kommen kostenlos und unverbindlich vorbei. Wenn es schneller gehen soll, schicken Sie uns Fotos per WhatsApp und wir geben Ihnen eine erste Einschätzung."),
           ("Räumen Sie auch im Umland von Bremerhaven?",
            "Ja. Wir sind auch in Geestland, Schiffdorf, Loxstedt, Beverstedt und an der Wurster Nordseeküste unterwegs.")]
    ld = [business(),
          {"@context": "https://schema.org", "@type": "Service", "name": b["h1"], "serviceType": "Entrümpelung und Wohnungsauflösung",
           "description": b["desc"], "url": canonical(b["slug"]), "provider": {"@id": f"{DOMAIN}/#firma"},
           "areaServed": [{"@type": "City", "name": "Bremerhaven"}, {"@type": "Place", "name": "Geestland"},
                          {"@type": "Place", "name": "Schiffdorf"}, {"@type": "Place", "name": "Loxstedt"}]},
          crumbs_ld(crumbs), faq_ld(faq)]
    st = "".join(f"<li>{I('pin')}{x}</li>" for x in ["Lehe", "Geestemünde", "Mitte", "Leherheide", "Wulsdorf", "Surheide", "Schiffdorferdamm", "Weddewarden", "Fischereihafen"])
    um = "".join(f"<li>{I('pin')}{x}</li>" for x in ["Geestland", "Langen", "Bad Bederkesa", "Schiffdorf", "Loxstedt", "Beverstedt", "Dorum", "Wremen", "Nordholz"])
    body = f'''{page_hero(P, "Entrümpelung · Bremerhaven & Umland", b["h1"], "Von Cuxhaven aus sind wir über die A 27 schnell bei Ihnen: Der Aufräumer entrümpelt Wohnungen, Häuser, Keller und Gewerbeflächen in Bremerhaven und im Umland.", crumbs, "pin")}
<section class="sec"><div class="wrap split wide-l top">
<div class="prose reveal"><h2>Ihre Entrümpelung in Bremerhaven – persönlich betreut</h2>
<p>Ob Altbauwohnung in Lehe, Reihenhaus in Wulsdorf oder Lager am Fischereihafen: Wir räumen in ganz Bremerhaven. Dabei bekommen Sie denselben Service wie unsere Kunden in Cuxhaven: eine kostenlose Besichtigung, ein unverbindliches Angebot und eine besenreine Übergabe.</p>
<p>Viele unserer Aufträge in Bremerhaven sind Wohnungsauflösungen nach einem Todesfall oder beim Umzug ins Pflegeheim. Wir gehen damit behutsam um, legen Persönliches zur Seite und rechnen Gegenstände mit Wert auf den Preis an.</p>
{checks(["Entrümpelung von Wohnung, Haus, Keller und Dachboden", "Wohnungsauflösung und Haushaltsauflösung", "Wertanrechnung für gut erhaltene Stücke", "Besenreine Übergabe, auf Wunsch gereinigt", "Umzüge und Möbelmontage", "Rückbau und Renovierung aus einer Hand"], "checks two")}
</div>
{aside(P, "Angebot für Bremerhaven", "Schicken Sie uns ein paar Fotos per WhatsApp oder rufen Sie an. Die Besichtigung ist kostenlos und unverbindlich.")}
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Vor Ort</span><h2>Hier räumen wir in und um Bremerhaven</h2></div>
<div class="place-groups">
<div class="place-group reveal"><h3>{I("pin")}Stadtteile in Bremerhaven</h3><ul class="places">{st}</ul></div>
<div class="place-group reveal" style="--d:.08s"><h3>{I("pin")}Umland</h3><ul class="places">{um}</ul></div>
</div></div></section>
{extra_block("wert", P)}
<section class="sec"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">So läuft es ab</span><h2>In vier Schritten erledigt</h2></div>
{steps()}
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Häufige Fragen</span><h2>Gut zu wissen</h2></div>
{faq_html(faq)}
</div></section>
{related(P, ["entruempelung-cuxhaven", "wohnungsaufloesung-cuxhaven", "umzug-cuxhaven"])}
{cta(P)}'''
    write(b["slug"], head(P, b["slug"], b["title"], b["desc"], ld) + header(P, b["slug"]) + body + footer(P))


def einsatzgebiet():
    P, slug = "../", "einsatzgebiet"
    crumbs = [("Startseite", ""), ("Einsatzgebiet", slug)]
    title = "Einsatzgebiet: Cuxhaven bis Bremerhaven | Der Aufräumer"
    desc = "Entrümpelung, Wohnungsauflösung und Umzüge in Cuxhaven, Otterndorf, im Land Hadeln, an der Wurster Nordseeküste und in Bremerhaven – im Umkreis von rund 200 km."
    groups = [
        ("Cuxhaven und Stadtteile", ["Cuxhaven", "Duhnen", "Döse", "Sahlenburg", "Altenwalde", "Altenbruch", "Groden", "Lüdingworth", "Ritzebüttel"]),
        ("Land Hadeln", ["Otterndorf", "Cadenberge", "Hemmoor", "Ihlienworth", "Neuhaus (Oste)", "Wingst", "Neuenkirchen", "Wanna"]),
        ("Wurster Nordseeküste und Geestland", ["Nordholz", "Dorum", "Wremen", "Midlum", "Bad Bederkesa", "Langen", "Debstedt"]),
        ("Bremerhaven und Umland", ["Bremerhaven", "Schiffdorf", "Loxstedt", "Beverstedt", "Hagen im Bremischen"]),
        ("Weiter weg", ["Bremervörde", "Stade", "Buxtehude", "Hamburg", "Bremen"]),
    ]
    gh = ""
    for i, (h, pl) in enumerate(groups):
        lis = "".join(f"<li>{I('pin')}{p}</li>" for p in pl)
        gh += f'<div class="place-group reveal" style="--d:{(i % 2) * .08:.2f}s"><h3>{I("pin")}{h}</h3><ul class="places">{lis}</ul></div>'
    ld = [business(), crumbs_ld(crumbs)]
    body = f'''{page_hero(P, "Einsatzgebiet", "Unser Einsatzgebiet: Cuxhaven, Land Hadeln und Bremerhaven", "Wir sind in Cuxhaven zu Hause und im gesamten Elbe-Weser-Dreieck unterwegs. Im Umkreis von rund 200 Kilometern räumen wir für Sie, bei Umzügen fahren wir bis rund 500 Kilometer.", crumbs, "pin")}
<section class="sec"><div class="wrap split">
<div class="prose reveal"><h2>Zwischen Elbe und Weser kennen wir uns aus</h2>
<p>Die meisten unserer Aufträge liegen in Cuxhaven und den umliegenden Orten: Entrümpelungen in Altenwalde, Wohnungsauflösungen in Döse, Haushaltsauflösungen in Otterndorf. Kurze Wege bedeuten für Sie schnelle Termine und eine persönliche Besichtigung.</p>
<p>Genauso selbstverständlich fahren wir nach <a href="{url(P, "entruempelung-bremerhaven")}">Bremerhaven</a>, an die Wurster Nordseeküste und ins Land Hadeln. Für größere Aufträge kommen wir auch nach Stade, Bremen oder Hamburg. Fragen Sie einfach an, wir sagen Ihnen sofort, ob wir zu Ihnen kommen.</p>
<div class="btn-row" style="margin-top:1.6em">{btn_offer(P, "btn btn-navy")}{btn_wa()}</div></div>
<div class="map-card reveal" style="--d:.1s">{svg.area_map()}</div>
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Orte</span><h2>Hier sind wir für Sie im Einsatz</h2>
<p class="lead">Ihr Ort ist nicht dabei? Das heißt nur, dass die Liste nicht vollständig ist. Rufen Sie uns an.</p></div>
<div class="place-groups">{gh}</div>
</div></section>
{related(P, ["entruempelung-cuxhaven", "wohnungsaufloesung-cuxhaven", "entruempelung-bremerhaven"])}
{cta(P)}'''
    write(slug, head(P, slug, title, desc, ld) + header(P, slug) + body + footer(P))


def ueber_uns():
    P, slug = "../", "ueber-uns"
    crumbs = [("Startseite", ""), ("Über uns", slug)]
    title = "Über uns – Der Aufräumer Cuxhaven | Matthias Borrmann"
    desc = "Der Aufräumer Cuxhaven: Matthias Borrmann und sein Team räumen, renovieren und reinigen persönlich, diskret und zuverlässig. Lernen Sie uns kennen."
    ld = [business(), crumbs_ld(crumbs),
          {"@context": "https://schema.org", "@type": "AboutPage", "url": canonical(slug), "name": title, "about": {"@id": f"{DOMAIN}/#firma"}}]
    body = f'''{page_hero(P, "Über uns", "Der Aufräumer: persönlich, zuverlässig, aus Cuxhaven", "Hinter dem Aufräumer steht Matthias Borrmann mit seinem Team. Wir räumen nicht nur aus, wir kümmern uns – um Ihre Räume und um Ihr Anliegen.", crumbs, "users")}
<section class="sec"><div class="wrap split">
<div class="prose reveal"><h2>Warum wir das anders machen</h2>
<p>Wer eine Wohnung auflösen lässt, lässt Fremde in ein Zuhause. Das braucht Vertrauen. Deshalb ist bei uns der Chef selbst Ihr Ansprechpartner: Matthias Borrmann kommt zur Besichtigung, erstellt Ihr Angebot und behält die Arbeiten im Blick.</p>
<p>Seine ersten Entrümpelungen hat er schon vor rund 20 Jahren während des Studiums gemacht. Danach war er viele Jahre im Vertrieb und in der Vertriebsleitung tätig. Daher kommt, was unsere Kunden an uns schätzen: zuhören, klar absprechen und Zusagen einhalten.</p>
<p>Angefangen hat Der Aufräumer in Cuxhaven mit der Gebäudereinigung. Heute sind Entrümpelungen, Wohnungsauflösungen und Umzüge unser tägliches Geschäft. Für Renovierung, Bad und Elektro arbeiten wir mit Fachfirmen und Meisterbetrieben aus der Region zusammen. Koordination und Aufsicht bleiben bei uns.</p>
{checks(["Inhaber als persönlicher Ansprechpartner", "Respekt vor Ihrer Privatsphäre", "Sorgsamer Umgang mit Haus und Inventar", "Klare Absprachen, die gelten"], "checks two")}
</div>
<figure class="about-card reveal" style="--d:.1s"><div class="about-photo">{svg.emblem("a", 200)}<small>Hier erscheint später ein Foto von Matthias Borrmann und dem Team</small></div>
<figcaption>{INHABER}<span>Inhaber · Der Aufräumer Cuxhaven</span></figcaption></figure>
</div></section>
<section class="sec sec-navy"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">Dafür stehen wir</span><h2>Unsere Art zu arbeiten</h2></div>
{feats([("heart", "Einfühlsam", "Gerade nach einem Todesfall oder beim Umzug ins Pflegeheim nehmen wir uns Zeit und gehen behutsam vor."),
        ("shield", "Diskret", "Was wir in Ihren Räumen sehen, bleibt dort. Wir arbeiten ruhig und ohne Aufsehen."),
        ("tag", "Fair", "Sie bekommen vorab ein Angebot. Gegenstände mit Wert rechnen wir an."),
        ("layers", "Aus einer Hand", "Räumung, Rückbau, Renovierung und Reinigung mit einem Ansprechpartner."),
        ("users", "Für alle da", "Für Seniorinnen und Senioren, Familien und Alleinerziehende ebenso wie für Makler und Hausverwaltungen."),
        ("pin", "Aus der Region", "Wir sind in Cuxhaven zu Hause und kennen das Land zwischen Elbe und Weser.")])}
</div></section>
<section class="sec"><div class="wrap split">
<div class="reveal"><span class="eyebrow">Mit Fingerspitzengefühl</span><h2>Eine Geschichte, die uns geprägt hat</h2>
<p class="lead">Manche Aufträge vergisst man nicht. Sie erinnern uns daran, warum wir diese Arbeit so machen, wie wir sie machen.</p>
{btn_offer(P, "btn btn-navy", "Kontakt aufnehmen")}</div>
{QUOTE}
</div></section>
{cta(P)}'''
    write(slug, head(P, slug, title, desc, ld) + header(P, slug) + body + footer(P))


def kontakt():
    P, slug = "../", "kontakt"
    crumbs = [("Startseite", ""), ("Kontakt", slug)]
    title = "Kontakt & kostenloses Angebot | Der Aufräumer Cuxhaven"
    desc = "Jetzt kostenloses Angebot anfordern: per Telefon, WhatsApp oder E-Mail. Der Aufräumer Cuxhaven – Entrümpelung, Wohnungsauflösung und Umzüge."
    ld = [business(), crumbs_ld(crumbs),
          {"@context": "https://schema.org", "@type": "ContactPage", "url": canonical(slug), "name": title, "about": {"@id": f"{DOMAIN}/#firma"}}]
    opts = "".join(f"<option>{s['nav']}</option>" for s in SERVICES)
    body = f'''{page_hero(P, "Kontakt", "Kostenloses Angebot anfordern", "Rufen Sie an, schreiben Sie per WhatsApp oder nutzen Sie das Formular. Mit ein paar Fotos der Räume können wir Ihnen oft schon eine erste Einschätzung geben.", crumbs, "phone", buttons=False)}
<section class="sec"><div class="wrap contact-grid">
<div class="reveal">
<h2>So erreichen Sie uns</h2>
<div class="contact-list">
<a class="contact-item" href="tel:{MOBIL_LINK}">{I("phone")}<span><small>Mobil</small><strong>{MOBIL_ANZEIGE}</strong></span></a>
<a class="contact-item wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{I("whatsapp")}<span><small>WhatsApp</small><strong>Nachricht und Fotos schicken</strong></span></a>
<a class="contact-item" href="tel:{FEST_LINK}">{I("phone")}<span><small>Festnetz</small><strong>{FEST_ANZEIGE}</strong></span></a>
<a class="contact-item" href="mailto:{MAIL}">{I("mail")}<span><small>E-Mail</small><strong>{MAIL}</strong></span></a>
<a class="contact-item" href="{MAPS}" target="_blank" rel="noopener">{I("pin")}<span><small>Anschrift</small><strong>{STRASSE}, {PLZ} {ORT}</strong></span></a>
</div>
</div>
<form class="form reveal" style="--d:.1s" id="anfrage" data-wa="{WHATSAPP}" data-mail="{MAIL}" novalidate>
<h2>Anfrage in einer Minute</h2>
<p>Füllen Sie die Felder aus. Ihre Nachricht öffnet sich fertig formuliert in WhatsApp oder in Ihrem E-Mail-Programm.</p>
<div class="form-grid">
<div class="field"><label for="f-name">Ihr Name *</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-tel">Telefon für Rückruf</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel"></div>
<div class="field"><label for="f-leistung">Worum geht es?</label><select id="f-leistung" name="leistung">{opts}<option>Etwas anderes</option></select></div>
<div class="field"><label for="f-ort">Ort des Objekts</label><input id="f-ort" name="ort" type="text" autocomplete="address-level2" placeholder="z. B. Cuxhaven-Döse"></div>
<div class="field full"><label for="f-termin">Wunschtermin</label><input id="f-termin" name="termin" type="text" placeholder="z. B. bis Ende Januar"></div>
<div class="field full"><label for="f-nachricht">Was soll gemacht werden?</label><textarea id="f-nachricht" name="nachricht" placeholder="z. B. 3-Zimmer-Wohnung im 2. Stock, Keller, alles soll raus"></textarea></div>
</div>
<div class="btn-row"><button class="btn btn-wa" type="button" id="send-wa">{I("whatsapp")}<span>Per WhatsApp senden</span></button>
<button class="btn btn-navy" type="button" id="send-mail">{I("mail")}<span>Per E-Mail senden</span></button></div>
<p class="form-hint">Fotos können Sie anschließend direkt in WhatsApp oder in der E-Mail anhängen. Das Formular speichert nichts und überträgt keine Daten an diese Website. Hinweise zum Umgang mit Ihren Daten finden Sie in der <a href="{url(P, "datenschutz")}">Datenschutzerklärung</a>.</p>
</form>
</div></section>
<section class="sec sec-paper"><div class="wrap">
<div class="sec-head center reveal"><span class="eyebrow">So läuft es ab</span><h2>Was nach Ihrer Anfrage passiert</h2></div>
{steps()}
</div></section>'''
    write(slug, head(P, slug, title, desc, ld) + header(P, slug) + body + footer(P))


def legal(slug, name, content):
    P = "../"
    crumbs = [("Startseite", ""), (name, slug)]
    body = f'''<section class="page-hero"><div class="wrap">
<nav aria-label="Brotkrumen"><ol class="crumbs"><li><a href="{url(P)}">Startseite</a></li><li aria-current="page">{name}</li></ol></nav>
<h1>{name}</h1></div>{wave("#fff")}</section>
<section class="sec"><div class="wrap"><div class="legal">{content}</div></div></section>'''
    write(slug, head(P, slug, f"{name} | {FIRMA}", f"{name} von {FIRMA}, {STRASSE}, {PLZ} {ORT}.", [crumbs_ld(crumbs)], noindex=True)
          + header(P, slug) + body + footer(P))


def notfound():
    P = "/"
    body = f'''<section class="page-hero"><div class="wrap">
{I("box", "ico hero-deco")}
<span class="eyebrow">Fehler 404</span>
<h1>Diese Seite haben wir wohl mit entrümpelt.</h1>
<p class="lead">Die gesuchte Seite gibt es nicht oder nicht mehr. Hier geht es weiter:</p>
<div class="btn-row"><a class="btn btn-sun" href="/"><span>Zur Startseite</span>{I("arrow", "ico ico-arrow")}</a>{btn_call("btn btn-ghost")}</div>
</div>{wave("#fff")}</section>
{related(P, ["entruempelung-cuxhaven", "wohnungsaufloesung-cuxhaven", "umzug-cuxhaven"])}'''
    html = head(P, "", f"Seite nicht gefunden | {FIRMA}", "Die gesuchte Seite wurde nicht gefunden.", [], noindex=True) + header(P, "404") + body + footer(P)
    html = html.replace('href="/"', 'href="/"').replace('<link rel="canonical" href="' + DOMAIN + '/">\n', "")
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def extras():
    pages = [""] + [s["slug"] for s in SERVICES] + ["entruempelung-bremerhaven", "einsatzgebiet", "ueber-uns", "kontakt"]
    prio = {"": "1.0", "entruempelung-cuxhaven": "0.9", "wohnungsaufloesung-cuxhaven": "0.9", "entruempelung-bremerhaven": "0.8"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in pages:
        sm.append(f"<url><loc>{canonical(p)}</loc><lastmod>{HEUTE}</lastmod><priority>{prio.get(p, '0.7')}</priority></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /_build/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    host = DOMAIN.replace("https://www.", "").replace(".", "\\.")
    with open(os.path.join(ROOT, ".htaccess"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'''# Der Aufräumer Cuxhaven – wird von _build/build.py erzeugt
Options -Indexes
ErrorDocument 404 /404.html
AddDefaultCharset UTF-8

<IfModule mod_rewrite.c>
RewriteEngine On
# Nach dem Livegang aktivieren: immer https und www
# RewriteCond %{{HTTPS}} off [OR]
# RewriteCond %{{HTTP_HOST}} !^www\\.{host}$ [NC]
# RewriteRule ^ {DOMAIN}%{{REQUEST_URI}} [L,R=301]

# Adressen der alten Website
RewriteRule ^unserimpressum/?$ /impressum/ [L,R=301]
RewriteRule ^unserdatenschutz/?$ /datenschutz/ [L,R=301]
RewriteRule ^index\\.html$ / [L,R=301]

# Generator nicht ausliefern
RewriteRule ^_build(/|$) - [F,L]
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml text/plain application/json
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/html "access plus 1 hour"
ExpiresByType text/css "access plus 1 month"
ExpiresByType application/javascript "access plus 1 month"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType image/x-icon "access plus 1 year"
ExpiresByType image/webp "access plus 1 year"
ExpiresByType image/jpeg "access plus 1 year"
</IfModule>

<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
Header set X-Frame-Options "SAMEORIGIN"
</IfModule>
''')
    # Logo-Dateien
    em = svg.emblem("x", 64).replace('<svg class="emblem" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true">',
                                     '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">')
    with open(os.path.join(ROOT, "Bilder", "emblem.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(em)
    with open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(em)


if __name__ == "__main__":
    home()
    for s in SERVICES:
        service_page(s)
    bremerhaven()
    einsatzgebiet()
    ueber_uns()
    kontakt()
    legal("impressum", "Impressum", recht.IMPRESSUM)
    legal("datenschutz", "Datenschutzerklärung", recht.DATENSCHUTZ)
    notfound()
    extras()
    print("Fertig:", 5 + len(SERVICES) + 2, "Seiten + 404, Sitemap, robots.txt, .htaccess")
