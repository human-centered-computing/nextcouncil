# NextCouncil

**NextLife-Modul.**

**Sprache wählen:** [English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![NextCouncil: Unabhängige menschliche Prüfung](assets/module-cover.webp)

## Der Menschenrat von NextLife

Der Rat besteht aus Menschen unterschiedlicher Fachrichtungen und berücksichtigt die Erfahrungen der Betroffenen. Alle Mitglieder haben gleiches Gehör; es gibt keinen Vorsitz und keine Rangordnung der Mitglieder. Entscheidungen treffen befugte Menschen in ihrem Zuständigkeitsbereich. Der Rat kann thematische Arbeitsgruppen für Prüfung und Empfehlungen bilden; ohne dokumentierte Delegation erteilen sie keine Freigaben. NextCouncil dokumentiert die Arbeit des Rats, ersetzt ihn aber nicht. Dies ist ein Entwurf, keine Aktivierung von Befugnissen.

## NextLife-Governance-Regel: menschliche Rollen und Gruppen

**Alle Rollen, in denen Menschen im Auftrag von NextLife arbeiten, sowie alle menschlichen Räte und Arbeitsgruppen von NextLife werden unter dem Menschenrat von NextLife definiert und in NextCouncil dokumentiert.** Die Software erteilt keine Befugnisse. Aufgaben, Fachkompetenz, Zugriffsgrenzen, Delegation und Regeln für Interessenkonflikte werden festgehalten. Mitgliedschaft und gleiches Gehör verleihen keine pauschale Freigabebefugnis. Nutzende, Teilnehmende und Betroffene werden durch ihre Teilnahme nicht zu Ratsmitgliedern.

Ordnernamen und die maßgeblichen `README.md`-Dateien sind auf Englisch; türkische und deutsche Fassungen liegen im selben Ordner. NextEthics spiegelt die relevanten Rollenpfade. NextCouncil hält Aufgaben und Mandate fest, NextEthics die versionierten Ethikregeln. Die Links führen wechselseitig zur jeweiligen Sprachfassung. Anwendungen behalten ihre eigenen Abläufe und Aufzeichnungen.

- **Bestehendes Beispiel:** [Autorenschaft und Begutachtung für NextArticle](NextArticle/README.de.md) ↔ [zugehörige NextEthics-Regeln](https://github.com/human-centered-computing/nextethics/blob/main/NextArticle/README.de.md).
- **Künftiges Beispiel:** Eine Gruppe `Developers` kann hier menschliche Entwicklungsaufgaben beschreiben; die Arbeit selbst bleibt in NextDeveloper. Das Beispiel setzt keine Gruppe ein und ernennt niemanden.

## Rolle in NextLife

Befugte Menschen legen ethische Regeln fest und entscheiden im Rahmen ihres Mandats über Projektfreigaben. NextApproval dokumentiert die Entscheidungen.

### Umfang und Schutzmaßnahmen

Dokumentiert Nachweise, die Begründung der Entscheidung und die Folgemaßnahmen. Das Werkzeug ernennt keine Ratsmitglieder und erteilt keine Befugnisse.

## Zugehörige Module

- [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.de.md) · Dokumentiert die von befugten Personen festgelegten ethischen Regeln und Schutzmaßnahmen.
- [NextApproval](https://github.com/human-centered-computing/nextapproval/blob/main/README.de.md) · Dokumentiert die Entscheidung der befugten Person zur geprüften Projektfassung.
- [NextAudit](https://github.com/human-centered-computing/nextaudit/blob/main/README.de.md) · Prüft Nachweise und die jeweils konkrete Fassung unabhängig. Es trifft keine Freigabeentscheidungen.
- [NextHuman](https://github.com/human-centered-computing/nexthuman/blob/main/README.de.md) · Legt die Kriterien für die Zusammenarbeit zwischen Mensch und KI und für deren Bewertung fest.
- [NextHumanAI](https://github.com/human-centered-computing/nextroadmap/blob/main/NextHumanAI/README.de.md) · Spezialisierte Unterstützung auf Basis von NextAI. Sie ordnet Nachweise, weist auf Lücken oder Widersprüche hin und trifft keine Entscheidungen.

## Vorhandene Dokumentation

> Übersetzungsstatus: KI-unterstützter Entwurf, menschliche Sprachprüfung ausstehend.



**Status:** Arbeitsbereich im Aufbau – nur Dokumentation. Keine laufende Anwendung, kein aktiver Rat, keine Ernennungen, Fallentscheidungen oder Freigabesperren.

NextCouncil ist die eigenständige digitale Fallverwaltung für menschenzentrierte Governance und Prüfung im HCC-Ökosystem. Sie soll qualifizierte unabhängige Menschen bei effizienten, verantwortlichen und evidenzbasierten Entscheidungen unterstützen, ohne für gewöhnliche Fälle einen Vorsitz, feste Mitgliederzahl, Quorum oder kollektive Abstimmung vorzuschreiben.

- Der [Human-Centered Review Council](https://github.com/human-centered-computing/human-centered-review-council) legt institutionelle Regeln und menschliche Entscheidungsbefugnisse fest; er ist nicht die Software.
- [NextRoadmap: NextCouncil](https://github.com/human-centered-computing/nextroadmap/tree/main/NextCouncil) verfolgt Vorschlag und Umsetzungsvoraussetzungen.
- Die [HCC-Richtlinien](https://github.com/human-centered-computing/.github/blob/main/POLICIES.md) gelten für alle Arbeiten.

## Rolle in NextLife

![NextCouncil: Unabhängige menschliche Prüfung. Projektfreigabe.](assets/module-relationships.de.svg)

Im Rahmen seines Mandats legt der Rat ethische Regeln und Schutzmaßnahmen über [NextEthics](https://github.com/human-centered-computing/nextethics/blob/main/README.de.md) fest und trifft Projektfreigabeentscheidungen über [NextApproval](https://github.com/human-centered-computing/nextapproval/blob/main/README.de.md). Die zuständigen Ratsmitglieder entscheiden; die Software dokumentiert die Entscheidung zur geprüften Projektrevision.

## Technischer Entwurf (Vorschlag)
- [Anforderungen und Prüfablauf](docs/REQUIREMENTS.md)
- [Synthetischer Pilot und Abnahmetests](docs/SYNTHETIC-PILOT.md)

## Vorgesehene Funktionen
- Fallaufnahme, stabile Fall-ID, Projektrevision, benötigte Kompetenz und autorisierter Umfang.
- Mitglieder- und Delegationsregister mit Verweisen auf genehmigte menschliche Ernennungen, Annahme, Qualifikationen und Konflikte. Identität oder Zugang allein begründen keine Entscheidungsbefugnis.
- Unabhängige asynchrone Einzelprüfungen; Belegverweise, Feststellungen zum menschlichen Nutzen, begründete Entscheidungen, Auflagen, Korrekturmaßnahmen und Nachverfolgung.
- Zusätzliche unabhängige Prüfung bei schwerwiegenden Risiken, wesentlichen Streitfragen oder fehlender Expertise; befangene oder unzuständige Prüfer dürfen nicht freigeben.
- Unabhängige Rechtsbehelfsprüfung durch eine qualifizierte unbefangene Person, die nicht ursprünglich entschieden hat; andernfalls vertagen.
- Versionierte Auditspur, Korrektur und geschützte Veröffentlichung; Vertraulichkeit, minimale Rechte und barrierefreie mehrsprachige Oberflächen.

## Governance-Grenzen
Der HCC-Gründer wählt Mitglieder ausschließlich aus bestehenden HCC-Mitgliedern nach genehmigten Regeln. Die Auswahlbefugnis erlaubt weder Eingriffe in Fälle noch einen Vorsitz. Jedes qualifizierte, delegierte und unabhängige Mitglied kann gewöhnliche Fälle im zuständigen Umfang entscheiden. Projektverantwortliche können Belege vorlegen, nicht aber ihre eigene Arbeit unabhängig genehmigen. KI unterstützt verifizierte Analyse und Übersetzung, besitzt jedoch weder Mitgliedschaft noch Genehmigungsbefugnis. Bei unzureichenden Belegen, Befugnissen, Unabhängigkeit oder Schutzmaßnahmen muss das System die Freigabe verweigern.

NextCouncil misst keine Ergebnisse (NextResult), verifiziert keine Belege unabhängig (NextAudit), liefert keine Projekte aus (NextDeveloper), verwaltet keinen Quellcode (NextCode), führt keine Korrekturaufgaben aus (NextProject/NextTask) und organisiert keine allgemeine Abstimmung (NextVote). Anbieterneutrale Verträge und NextID/NextRole, NextStorage sowie NextLog sind geplante, nicht implementierte Integrationen.

## Entwicklung und Veröffentlichung
Das zunächst private Repository dient Anforderungen und Entwurf. Einen risikoarmen synthetischen Pilot erst nach gesonderter menschlicher Autorisierung und Governance-Bereitschaft umsetzen und testen. Keine echten Falldaten, Produktionsrechte oder verbindlichen Freigabesperren vor formeller Genehmigung von Rat und Kontrollen. Projektspezifischer Code, Tests und Releases bleiben hier; Planung in NextRoadmap. Englisch ist maßgebend; Lokalisierung mitentwerfen. HCC sieht standardmäßig AGPL-3.0 vor; ausdrückliche Lizenz und artefaktspezifische Ausnahmen vor Veröffentlichung prüfen.

- [NextArticle-Arbeitsgruppe](NextArticle/README.de.md)
