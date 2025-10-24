import pygame
import random
import os

# 🎮 Start pygame
pygame.init()

# 📏 Vindusstørrelse
BREDDE, HØYDE = 600, 400
vindu = pygame.display.set_mode((BREDDE, HØYDE))
pygame.display.set_caption("Snake-spill 🐍🍎")
klokke = pygame.time.Clock()

# 🎨 Farger (RGB)
GRØNN = (0, 180, 0)
RØD = (200, 0, 0)
ROSA = (255, 182, 193)
MØRK_ROSA = (199, 21, 133)  # 💗 Mørkerosa farge for poengsum
HVIT = (255, 255, 255)
GUL = (255, 255, 0)

# 📏 Rute
RUTE = 10

# 📂 Fil for high score
HIGHSCORE_FIL = "highscore.txt"


# 🧾 Hent høyeste poengsum fra fil
def hent_highscore():
    if os.path.exists(HIGHSCORE_FIL):
        with open(HIGHSCORE_FIL, "r") as f:
            try:
                return int(f.read())
            except ValueError:
                return 0
    return 0


# 💾 Lagre høyeste poengsum til fil
def lagre_highscore(score):
    with open(HIGHSCORE_FIL, "w") as f:
        f.write(str(score))


# 🧾 Funksjon for å vise poeng og highscore
def vis_score(vindu, score, highscore):
    font = pygame.font.SysFont("arial", 28, bold=True)
    tekst = font.render(f"Poeng: {score}", True, MØRK_ROSA)       # Poeng i mørkerosa
    vindu.blit(tekst, (10, 10))
    hs_tekst = font.render(f"Rekord: {highscore}", True, MØRK_ROSA)  # Highscore i mørkerosa
    vindu.blit(hs_tekst, (BREDDE - 200, 10))


# 💀 Game Over-funksjon med restartmulighet
def game_over(vindu, score, highscore):
    font = pygame.font.SysFont("arial", 50, bold=True)
    tekst = font.render("GAME OVER!", True, RØD)
    vindu.blit(tekst, (BREDDE / 2 - 150, HØYDE / 2 - 50))

    font2 = pygame.font.SysFont("arial", 30)
    poengtekst = font2.render(f"Poengsum: {score}", True, HVIT)
    vindu.blit(poengtekst, (BREDDE / 2 - 80, HØYDE / 2 + 10))

    font3 = pygame.font.SysFont("arial", 24)
    restart = font3.render("Trykk [R] for å starte på nytt eller [Q] for å avslutte", True, HVIT)
    vindu.blit(restart, (BREDDE / 2 - 220, HØYDE / 2 + 50))

    pygame.display.update()

    # Vent på spillerens valg
    venter = True
    while venter:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()
                elif event.key == pygame.K_r:
                    hovedspill()


# 🐍 Hovedspill-funksjon
def hovedspill():
    # Startverdier for hver ny runde
    snake_pos = [150, 100]
    snake_body = [[150, 100], [140, 100], [130, 100]]
    retning = "HØYRE"
    ny_retning = retning
    hastighet = 15
    score = 0

    # 🍎 Frukt
    frukt_pos = [random.randrange(1, (BREDDE // RUTE)) * RUTE,
                 random.randrange(1, (HØYDE // RUTE)) * RUTE]
    frukt_synlig = True

    # 🏆 Hent highscore
    highscore = hent_highscore()

    kjører = True
    while kjører:
        # --- Hendelser ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and retning != "NED":
                    ny_retning = "OPP"
                elif event.key == pygame.K_DOWN and retning != "OPP":
                    ny_retning = "NED"
                elif event.key == pygame.K_LEFT and retning != "HØYRE":
                    ny_retning = "VENSTRE"
                elif event.key == pygame.K_RIGHT and retning != "VENSTRE":
                    ny_retning = "HØYRE"

        retning = ny_retning

        # --- Beveg slangen ---
        if retning == "OPP":
            snake_pos[1] -= RUTE
        elif retning == "NED":
            snake_pos[1] += RUTE
        elif retning == "VENSTRE":
            snake_pos[0] -= RUTE
        elif retning == "HØYRE":
            snake_pos[0] += RUTE

        # --- Sjekk kollisjon med vegger ---
        if (snake_pos[0] < 0 or snake_pos[0] >= BREDDE or
            snake_pos[1] < 0 or snake_pos[1] >= HØYDE):
            if score > highscore:
                lagre_highscore(score)
            game_over(vindu, score, max(score, highscore))

        # --- Legg til hodet ---
        snake_body.insert(0, list(snake_pos))

        # --- Sjekk om frukt spises ---
        if snake_pos == frukt_pos:
            score += 1
            frukt_synlig = False
        else:
            snake_body.pop()

        # --- Ny frukt om spist ---
        if not frukt_synlig:
            frukt_pos = [random.randrange(1, (BREDDE // RUTE)) * RUTE,
                         random.randrange(1, (HØYDE // RUTE)) * RUTE]
            frukt_synlig = True

        # --- Sjekk om slangen treffer seg selv ---
        for blokk in snake_body[1:]:
            if snake_pos == blokk:
                if score > highscore:
                    lagre_highscore(score)
                game_over(vindu, score, max(score, highscore))

        # --- Tegn alt ---
        vindu.fill(ROSA)
        for blokk in snake_body:
            pygame.draw.rect(vindu, GRØNN, pygame.Rect(blokk[0], blokk[1], RUTE, RUTE))
        pygame.draw.rect(vindu, RØD, pygame.Rect(frukt_pos[0], frukt_pos[1], RUTE, RUTE))

        # --- Vis poeng og highscore ---
        vis_score(vindu, score, highscore)

        # --- Oppdater skjermen ---
        pygame.display.update()
        klokke.tick(hastighet)


# 🚀 Start spillet første gang
hovedspill()
pygame.quit()
