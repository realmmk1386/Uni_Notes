<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="README.fr.md">Français</a> · <strong>Deutsch</strong> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Lerne mit deinem eigenen KI-Agenten, was dich interessiert</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[Startpaket herunterladen](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.8.0/academy-starter.zip)** · [▶ Video auf Englisch · 58 Sek.](https://matinsenpai.github.io/senpai-academy/?v=0.8.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.8.0#film)

Entpacke die ZIP-Datei. Zum Lernen reichen die Markdown-Dateien und dein KI-Agent. Python ist optional.

Öffne den Projektordner mit einem KI-Assistenten, der Markdown lesen kann. Bitte ihn, [AGENTS.md](../../AGENTS.md) zu lesen, und nenne dein Lernziel. Für Erklärungen, Quellen und Notizen kannst du jeweils eine eigene Sprache wählen. Bitte einfach in deinen eigenen Worten um eine Übung oder eine andere Erklärung.

Du hast nur einen Chat? Kopiere die Anleitung aus [CHAT.md](../../adapters/CHAT.md) hinein und beschreibe dein Ziel, ohne den Agenten um Dateizugriff zu bitten.

<details>
<summary>Beispiele und optionale Werkzeuge ohne die gesamte Git-Historie klonen</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## Probiere eine Übung aus

Ganz neu im Thema? Sag „Zeig mir erst ein kurzes Beispiel und lass mich dann einen Schritt selbst probieren.“ Wenn du direkt üben möchtest, nimm diese Nachricht.

```text
Lies AGENTS.md. Ich möchte vor meiner Matheprüfung Gegenbeispiele üben. Gib mir eine Aussage über ganze Zahlen, die ich prüfen soll. Warte auf meine Begründung und speichere nichts.
```

Mit einer Frage oder kurzen Übung kannst du direkt beginnen. Falls du feststeckst, sag einfach „Gib mir einen einzigen Hinweis und lass es mich noch einmal versuchen.“

Du kannst auch eine Python-Schleife untersuchen, ein Bewerbungsgespräch üben oder auf Französisch eine Fahrkarte kaufen.

## Plane einen Kurs

Der Mentor klärt mit dir dein Ziel und fasst den Vorschlag kurz zusammen. Sobald du zustimmst, kannst du eine Einstufung machen oder sie überspringen. Danach siehst du den gesamten Lernweg und die Einzelheiten des ersten Kapitels.

## Mach später weiter

Du kannst ausschließlich im Chat lernen. Wenn du deinen Fortschritt speichern möchtest, erlaube dafür einen privaten Ordner außerhalb des Projekts oder einen Unterordner in deinem [Obsidian-Vault](../../OBSIDIAN.md). Bitte den Mentor, deinen Versuch und die bisherigen Hinweise festzuhalten. Nenne beim nächsten Mal den Kursnamen. Ohne Dateien kannst du eine Zusammenfassung in den nächsten Chat kopieren. Nach Kursende entscheidest du, ob du bei deiner Rückkehr etwas wiederholen möchtest.

Versuche nach einem Hinweis eine neue Aufgabe ohne Hilfe. Du kannst den Kurs ohne Abschlussaufgabe beenden. Um zu zeigen, dass du den Stoff beherrschst, musst du sie bestehen.

<p align="center"><a href="#start">Start</a> · <a href="#uses">Einsatzbereiche</a> · <a href="#lesson">Lektion</a> · <a href="#course">Kursablauf</a> · <a href="#shortcuts">Kurzbefehle</a> · <a href="#notebook">Weiterlernen</a> · <a href="#faq">FAQ</a></p>

<a id="start"></a>

## Hier beginnst du

1. Lade das Startpaket herunter und entpacke es, oder verwende die Chat-Anleitung.
2. Öffne den Ordner mit `AGENTS.md` in deinem KI-Agenten.
3. Beschreibe dein Ziel und was du selbst können möchtest.

Du brauchst weder Python noch Obsidian, um anzufangen. Dein Agent benötigt eigenen Modellzugang.

<a id="uses"></a>

## Was kannst du lernen?

| Ziel | Beispiel |
| --- | --- |
| Programmieren | Python oder Rust mit einem kleinen Projekt lernen und den ersten Schritt selbst schreiben. |
| Sprachen | Französisch oder Englisch in realistischen Dialogen üben und erst danach korrigieren. |
| Schule und Universität | Physik, Mathematik oder eine Forschungszusammenfassung anhand von Belegen prüfen. |
| Prüfungsvorbereitung | Neue, ähnliche Aufgaben lösen, während die Lösungen verborgen bleiben. |
| Netzwerke und Computer | Eine HTTP-Anfrage oder ein Netzwerkpaket Schritt für Schritt verfolgen. |
| Soft Skills | Bewerbungsgespräche oder schwierige Gespräche mit konkretem Feedback üben. |

<a id="course"></a>

## So funktioniert ein längerer Kurs

Du weißt noch nicht, was du lernen möchtest? Zu Kursbeginn kannst du kurze Aufgaben ohne Bewertung ausprobieren oder verschiedene Wege zu deinem Ziel vergleichen. Über persönliche Werte sprichst du nur, wenn du möchtest. Steht deine Wahl fest, geht es direkt zum Kursentwurf.

Der Tutor stellt jeweils eine Frage. Im blauen Beispiel geht es um einen Umsatzbericht. Die Frage im rosa Feld ist freiwillig.

[▶ Lernwege als Animation ansehen](https://matinsenpai.github.io/senpai-academy/?v=0.8.0&lang=de#paths)

<picture>
  <source media="(max-width: 720px)" srcset="../../assets/python-paths/start.de.mobile.svg">
  <img src="../../assets/python-paths/start.de.svg" width="100%" alt="Wie steigst du ein? Ich suche noch Ordne Fotos oder erzähle etwas. Was gefällt dir? · Ich will Python lernen Wofür brauchst du es? Für meinen Umsatzbericht. · Meine Wahl steht fest Überspring die Fragen. Schau dir den Entwurf an. · Warum Python? Wie erstellst du den Bericht bisher? Ich kopiere die Zahlen von Hand. Eine Tabelle wäre vielleicht schneller. Willst du auch programmieren lernen? Ich will mein eigenes Skript schreiben. · Nur wenn du magst Würdest du auch Python lernen, wenn der Bericht nur eine Minute dauert? · Du entscheidest Bleib bei deinem Weg oder wähle neu. · Plan bestätigen Chat oder speichern? Einstufung auf Wunsch Lernweg und Lektion">
</picture>

### Was möchtest du mit Python entwickeln?

An diesen drei Beispielen siehst du, wie dein Ziel die ersten beiden Übungen und das Abschlussprojekt bestimmt.

<picture>
  <source media="(max-width: 720px)" srcset="../../assets/python-paths/de.mobile.svg">
  <img src="../../assets/python-paths/de.svg" width="100%" alt="Python · Datenanalyse — Umsatzdaten einlesen — Monatssummen bilden — Monatsumsatz als Grafik · Backend — Buch über die ID finden — Fehlende Bücher erkennen — Eine Bücher-API testen · Automatisierung — Dateinamen einlesen — Datum extrahieren — Fotoordner als Vorschau">
</picture>

Für ein ernstes Lernziel zeigt der Mentor zuerst einen sichtbaren Blueprint und wartet auf deine Zustimmung. Danach fragt er **separat**, ob er einen Academy-Kursordner anlegen darf, und zeigt Pfad, Dateien und die Chat-only-Alternative. Nach der Speicherzustimmung fragt er separat, ob verknüpfte Lernnotizen oder ein fortlaufendes Notizbuch gewünscht sind. Anschließend fragt er, ob Obsidian bereits vorhanden ist oder ob du einen Installationsvorschlag möchtest. Ohne deine ausdrückliche Zustimmung werden weder Notizen geschrieben noch Software installiert. Markdown reicht immer aus.

Ein Programmierprojekt bleibt vom Kursordner getrennt. Dateien, Ausführung und Installationen brauchen jeweils eigene Zustimmung. Eine einzelne Frage oder kurze Übung überspringt die vollständige Kursaufnahme.

<a id="shortcuts"></a>

## Zwei optionale Kurzbefehle im Chat · v0.8.0

Frag mit eigenen Worten oder sende eine dieser Nachrichten. Die Ansicht nutzt jeweils den neuesten Stand im Chat oder in den freigegebenen Unterlagen.

- `:progress` · „Was kann ich schon allein?“ Sieh dir erledigte Schritte an, wo du Hilfe gebraucht hast und was du als Nächstes üben kannst.
- `:roadmap` · „Wo stehe ich im Kurs?“ Sieh dir das aktuelle, die abgeschlossenen, die verschobenen und die kommenden Kapitel an.

`●●○` · Jeder volle Punkt steht für einen erledigten Schritt, auch wenn Hilfe erlaubt war. Du kannst reinen Text anfordern.

<a id="notebook"></a>

## Pausieren und zurückkehren

Wähle eine kopierbare Übergabe oder erlaube einen privaten Ordner außerhalb des Projekts. Wenn du ablehnst, bleiben Chat und Markdown verfügbar. Speichere Versuche und Hinweise erst nach deiner Zustimmung. Teile deine Dateien oder Lernhistorie nicht ohne deine Entscheidung.

<a id="faq"></a>

## Häufige Fragen

<details><summary>Merkt sich der Agent mich automatisch?</summary>

Nein. Agenten werden nicht automatisch synchronisiert. Kursordner, Lernnotizen und Obsidian sind getrennte, zustimmungspflichtige Optionen. Prüfe Dateien vor dem Teilen.
</details>

<details><summary>Kann ich einen anderen Agenten verwenden?</summary>

Ja. Verwende einen Agenten, der den Projektordner oder `CHAT.md` lesen kann. Bitte ihn, `AGENTS.md` zu lesen und fehlenden Zugriff offen zu melden.
</details>

<details><summary>Muss ich die Abschlussaufgabe machen?</summary>

Du kannst den Kurs ohne sie beenden. Für einen belegten Beherrschungsnachweis ist eine unabhängige Abschlussaufgabe erforderlich.
</details>

<a id="lesson"></a>

## Eine kurze Lektion

Ein Preis von 100 steigt um 20 % und fällt danach um 20 % des neuen Preises. Liegt das Ergebnis über 100, darunter oder genau bei 100? Rate zuerst und öffne dann die Antwort.

<details><summary>Antwort prüfen</summary>

Der neue Preis ist 120. Der Rabatt beträgt 20 % von 120, also 24. Das Ergebnis ist **96**. Die Prozentsätze sind gleich, aber die Ausgangsbeträge sind verschieden.
</details>

## Leitfaden und wichtige Links

[Lehr-Skills](../../skills/README.md) · [Obsidian-Leitfaden](../../OBSIDIAN.md) · [Berechtigungen und Datenschutz](../../docs/PERMISSIONS.md) · [Updates und Wiederherstellung](../../UPDATES.md) · [Tests](../../tests/acceptance.md)

## Mitwirken

MatinSenPai pflegt dieses Projekt. Melde Fehler und Vorschläge als Issue. Bitte sende keine Pull Requests.


## Lizenz

SenPai Academy ist ein unabhängiges Projekt unter der [Apache License 2.0](../../LICENSE).

[Problem melden oder Verbesserung vorschlagen](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
<a id="guide"></a>

## Projektleitfaden

Technische Referenz, Berechtigungen und Datenschutz finden Sie in den verknüpften Dateien. [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## Mitwirken

MatinSenPai pflegt dieses Projekt. Melden Sie Fehler und Vorschläge als Issue, nicht als Pull Request.

<a id="license"></a>

## Lizenz

SenPai Academy steht unter der Apache-2.0-Lizenz. [LICENSE](../../LICENSE)
