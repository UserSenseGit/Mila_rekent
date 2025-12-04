import tkinter as tk
import random

# --- DEEL 1: De Variabelen ---
# Hier houden we de stand bij en het antwoord van de huidige som
score = 0
juiste_antwoord = 0

# --- DEEL 2: De Functies (Wat het programma doet) ---

def bedenk_nieuwe_som():
    """Bedenkt een nieuwe som en zet deze op het scherm."""
    global juiste_antwoord
    
    # Maak het invulveld leeg voor de nieuwe ronde
    invulveld.delete(0, tk.END)
    
    # 1 = optellen, 2 = aftrekken
    soort_som = random.randint(1, 2)
    
    if soort_som == 1: # Optellen
        getal_a = random.randint(0, 10)
        rest = 10 - getal_a
        getal_b = random.randint(0, rest)
        juiste_antwoord = getal_a + getal_b
        tekst_som = f"{getal_a} + {getal_b} ="
        
    else: # Aftrekken
        getal_a = random.randint(0, 10)
        getal_b = random.randint(0, getal_a)
        juiste_antwoord = getal_a - getal_b
        tekst_som = f"{getal_a} - {getal_b} ="

    # Update de tekst in het venster
    label_som.config(text=tekst_som)
    label_feedback.config(text="Typ het antwoord en klik op Controleer")

def controleer_antwoord():
    """Kijkt of het ingevulde getal klopt."""
    global score
    
    try:
        # Haal de tekst uit het invulveld en maak er een getal van
        ingevoerd = int(invulveld.get())
        
        if ingevoerd == juiste_antwoord:
            score += 1
            label_feedback.config(text="GOED ZO! 🎉", fg="green")
            label_score.config(text=f"Score: {score}")
            # Wacht 1,5 seconde (1500 milliseconden) en doe dan een nieuwe som
            venster.after(1500, bedenk_nieuwe_som)
        else:
            label_feedback.config(text="Jammer, probeer het nog eens!", fg="red")
            
    except ValueError:
        # Dit gebeurt als ze per ongeluk letters typt of niets invult
        label_feedback.config(text="Typ alsjeblieft een cijfer", fg="orange")

# --- DEEL 3: Het Venster Bouwen (De 'GUI') ---

# Het hoofdvenster maken
venster = tk.Tk()
venster.title("Rekenapp voor Superhelden")
venster.geometry("400x300") # Breedte x Hoogte in pixels

# 1. Score bord
label_score = tk.Label(venster, text="Score: 0", font=("Arial", 14))
label_score.pack(pady=10)

# 2. De Som (Grote letters!)
label_som = tk.Label(venster, text="Som komt hier", font=("Arial", 40, "bold"))
label_som.pack(pady=20)

# 3. Invulveld
invulveld = tk.Entry(venster, font=("Arial", 20), width=5, justify="center")
invulveld.pack(pady=5)
# Zorg dat de cursor meteen in het vakje staat zodat ze kan typen
invulveld.focus()

# 4. De Knop
knop = tk.Button(venster, text="Controleer", font=("Arial", 14), bg="lightgray", command=controleer_antwoord)
knop.pack(pady=10)

# 5. Feedback tekst
label_feedback = tk.Label(venster, text="Klik op Start om te beginnen", font=("Arial", 12))
label_feedback.pack(pady=20)

# We kunnen ook op 'Enter' drukken om te controleren (handig!)
venster.bind('<Return>', lambda event: controleer_antwoord())

# Start de eerste som direct
bedenk_nieuwe_som()

# Start het programma
venster.mainloop()
