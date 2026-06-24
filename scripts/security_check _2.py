import subprocess #subprocess erlaubt Python normale Befehle auszuführen
keywords = [ #erzeugt eine Liste mit mehreren Werten
	"failed",
	"error",
	"denied",
	"timeout"
]
result = subprocess.run( #.run() führt den vorher stehenden Befehl aus
	["journalctl", "-p", "err", "-n", "50"], #-p err meint nur Fehlermeldungen, -n 50 nur die letzten 50
	capture_output=True, #meint ermittle die Ausgabe, behelte sie aber im Hintergrund
	text=True #wandelt Daten in Text um
)

#print(result.stdout)

count = {
    "failed": 0,
    "error": 0,
    "denied": 0,
    "timeout": 0
}

for line in result.stdout.lower().splitlines(): #der : beginnt eine Schleife, hier läuft sie durch jede Log-Zeilen
    #print(line) #in der Zeile nach dem Schleifenstart müssen 4 leerzeichen am Beginn stehen, sie ist aber auskommentiert

    # Für jede Zeile alle Suchbegriffe prüfen
    for keyword in keywords:
        if keyword in line:
            count[keyword] += 1

# Erst NACH der Auswertung die Datei schreiben
with open("/tmp/security.txt", "w") as f:
        f.write("Sicherheitsübersicht\n")
        f.write("-------------------\n")

        for keyword in keywords: #zweimal eingerückt bedeutet 8 Leerzeichen
            f.write(f"{keyword}: {count[keyword]}\n")
