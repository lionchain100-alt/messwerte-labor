from statistics import mean, median
import streamlit as st

st.set_page_config(page_title="Messwerte lesen: Median und Mittelwert", page_icon="📏")
st.title("Messwerte lesen")
st.header("Vier Zahlenreihen, zwei verschiedene Fragen")
st.write("Ein kleines Datenlabor für den Mathematikunterricht: Vergleiche Mittelwert, Median und Spannweite an vier vollständig erfundenen Messreihen. Es werden keine Namen, echten Messprotokolle oder Lernantworten abgefragt.")

REIHEN = {"A": [2, 3, 3, 4, 8], "B": [2, 3, 3, 4, 18], "C": [3, 3, 3, 3, 3], "D": [1, 2, 3, 4, 5]}
wahl = st.selectbox("Welche Reihe möchtest du untersuchen?", list(REIHEN))
zahlen = REIHEN[wahl]
st.write(f"Reihe {wahl}: " + ", ".join(map(str, zahlen)))
st.write("Lies die Zahlen zuerst selbst. Notiere auf Papier, welcher Wert in der Mitte steht und wie groß die Summe ist. Die Einheit ist hier eine frei erfundene Längeneinheit; alle Zahlen gehören zum selben Modell.")
if st.button("Rechenweg anzeigen"):
    st.success(f"Median: {median(zahlen):g} · Mittelwert: {mean(zahlen):g} · Spannweite: {max(zahlen)-min(zahlen):g}")
    st.write(f"Sortiert: {sorted(zahlen)}. Die dritte von fünf Zahlen ist der Median. Die Summe {sum(zahlen)} geteilt durch 5 ergibt {mean(zahlen):g}. Größter Wert minus kleinster Wert: {max(zahlen)} − {min(zahlen)} = {max(zahlen)-min(zahlen)}.")

st.header("Was die drei Kennzahlen beschreiben")
st.markdown("""
Der **Median** ist nach dem Sortieren der mittlere Wert. Bei unseren fünf Zahlen stehen links und rechts jeweils zwei Werte. Er muss nicht genau zwischen dem kleinsten und dem größten Wert liegen. Die Position in der geordneten Liste entscheidet. Bei einer geraden Anzahl von Werten wäre ein zusätzlicher Schritt nötig; dieser Fall gehört nicht zu den vier Aufgaben.

Der **arithmetische Mittelwert** verteilt die gesamte Summe gleichmäßig auf fünf Plätze. Addiere deshalb alle Werte und teile erst danach durch fünf. Nur den kleinsten und den größten Wert zu mitteln wäre eine andere Rechnung. Gleiche Mittelwerte bedeuten außerdem nicht, dass die ursprünglichen Listen gleich sind.

Die **Spannweite** ist die Differenz zwischen größtem und kleinstem Wert. Sie beschreibt eine Ausdehnung, aber nicht die Verteilung der Werte innerhalb dieser Grenzen. Eine Spannweite von null bedeutet in unseren Beispielen, dass alle fünf Werte gleich sind. Sie besagt nicht, dass überhaupt keine Daten vorhanden sind.
""")
st.header("Vergleichsaufträge mit vollständigen Lösungen")
st.markdown("""
**1. Vergleiche A und B.** Nur der letzte Wert steigt von 8 auf 18. Beide geordneten Reihen behalten die 3 an dritter Stelle: Der Median bleibt also 3. Die Summe steigt von 20 auf 30, entsprechend steigt der Mittelwert von 4 auf 6. Die Spannweite wächst von 6 auf 16. Die Änderung betrifft folglich zwei Kennzahlen und lässt eine unverändert.

**2. Vergleiche C und D.** Beide Summen ergeben 15, beide Mittelwerte ergeben 3 und beide Mediane sind 3. Trotzdem sind die Daten verschieden. C enthält ausschließlich Dreien und hat Spannweite 0. D reicht von 1 bis 5 und hat Spannweite 4. Zwei übereinstimmende Kennzahlen reichen hier nicht aus, um die ganze Reihe zu rekonstruieren.

**3. Prüfe die Behauptung „Der Mittelwert ist immer ein vorhandener Messwert“.** Reihe B widerlegt sie: Ihr Mittelwert ist 6, doch keine ihrer fünf Zahlen lautet 6. Dass der Mittelwert bei C und D tatsächlich in der Liste steht, macht die allgemeine Behauptung nicht richtig. Ein Gegenbeispiel genügt, um ein „immer“ zu widerlegen.

**4. Prüfe die Behauptung „Ein sehr großer Wert muss ein Fehler sein“.** Aus der Zahlenliste allein folgt das nicht. Ein ungewöhnlicher Wert kann Anlass sein, die Messung zu prüfen. Ohne Informationen über Gerät, Einheit und Versuch lässt sich aber kein Fehler beweisen. In diesem Labor sind alle Daten absichtlich erfunden; es gibt keinen verborgenen echten Versuch.
""")
st.header("So lässt sich das Labor verwenden")
st.markdown("""
Arbeitet zu zweit. Eine Person erklärt die Rechnung, die andere prüft sie an der sortierten Liste. Tauscht danach die Rollen. Beginnt mit C, wenn ihr zuerst eine einfache Kontrollrechnung braucht. Wählt A und B, wenn ihr den Einfluss eines großen Wertes untersuchen möchtet. Die Lösungen bleiben unten lesbar, auch wenn ihr den Knopf nicht benutzt.

Für eine optionale zufällige Reihenfolge könnt ihr A, B, C und D in das vom selben Betreiber angebotene [glücksrad](https://gluecksrad.io/) eintragen. Vier gefaltete Papierzettel erfüllen denselben Zweck. Die Auswahl entscheidet nur über die Besprechungsreihenfolge; sie verändert weder Daten noch Lösungen.

Das Labor verarbeitet ausschließlich die vier eingebauten Zahlenlisten und die gewählte Kennung. Es erhebt keine Schülernamen und bewertet keine Personen. Der Hostinganbieter kann technische Zugriffsdaten verarbeiten. Diese originale Übung wird von Leon Reed mit KI-Unterstützung bereitgestellt; eine schulische Partnerschaft oder wissenschaftliche Wirksamkeitsprüfung wird nicht behauptet.
""")
st.caption("Code: MIT. Text: CC BY 4.0. Fiktive Übungsdaten; keine Diagnose oder Leistungsmessung.")
