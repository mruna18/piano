import pygame

pygame.init()
# Slightly larger buffer reduces crackle when many notes start/stop (Windows / pygame mixer).
pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=1024)

SCREEN_W, SCREEN_H = 900, 480
KEY_TOP = 128
KEY_H = 220
MARGIN_X = 56

screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Sargam Piano — Sa = C")

try:
    font_title = pygame.font.SysFont("segoe ui", 34, bold=True)
    font_sub = pygame.font.SysFont("segoe ui", 17)
    font_key = pygame.font.SysFont("segoe ui", 20, bold=True)
    font_small = pygame.font.SysFont("segoe ui", 13)
except Exception:
    font_title = pygame.font.Font(None, 40)
    font_sub = pygame.font.Font(None, 22)
    font_key = pygame.font.Font(None, 24)
    font_small = pygame.font.Font(None, 18)

# White keys: (pygame_key, wav, Sargam, Western)
WHITE_DEF = [
    ("a", "C.wav", "Sa", "C"),
    ("s", "D.wav", "Re", "D"),
    ("d", "E.wav", "Ga", "E"),
    ("f", "F.wav", "Ma", "F"),
    ("g", "G.wav", "Pa", "G"),
    ("h", "A.wav", "Dha", "A"),
    ("j", "B.wav", "Ni", "B"),
]
# Black keys: (pygame_key, wav, Western, index_between_whites 0..5)
BLACK_DEF = [
    ("w", "C#.wav", "C#", 0),
    ("e", "D#.wav", "D#", 1),
    ("t", "F#.wav", "F#", 3),
    ("y", "G#.wav", "G#", 4),
    ("u", "A#.wav", "A#", 5),
]

sounds = {k: pygame.mixer.Sound(path) for k, path, _, _ in WHITE_DEF}
for k, path, _, _ in BLACK_DEF:
    sounds[k] = pygame.mixer.Sound(path)

usable_w = SCREEN_W - 2 * MARGIN_X
gap = 3
white_w = (usable_w - gap * 6) // 7
black_w = max(28, int(white_w * 0.52))
black_h = int(KEY_H * 0.58)

BG_TOP = (42, 36, 52)
BG_MAIN = (245, 240, 232)
PANEL = (255, 252, 247)
WHITE_IDLE = (255, 254, 250)
WHITE_BORDER = (180, 168, 152)
WHITE_PRESS = (228, 216, 198)
BLACK_IDLE = (32, 32, 36)
BLACK_PRESS = (72, 72, 80)
ACCENT = (196, 120, 72)
TEXT_MUTED = (95, 88, 82)
TITLE = (252, 248, 242)
SUBTITLE = (200, 190, 210)


def white_rects():
    rects = []
    x = MARGIN_X
    for _ in WHITE_DEF:
        rects.append(pygame.Rect(x, KEY_TOP, white_w, KEY_H))
        x += white_w + gap
    return rects


def black_rects():
    rects = []
    whites = white_rects()
    for _, _, _, bi in BLACK_DEF:
        boundary_x = whites[bi].right + gap // 2
        bx = boundary_x - black_w // 2
        rects.append(pygame.Rect(bx, KEY_TOP, black_w, black_h))
    return rects


white_rects_cache = white_rects()
black_rects_cache = black_rects()


def draw_round_rect(surf, color, rect, radius=6, width=0):
    pygame.draw.rect(surf, color, rect, width=width, border_radius=radius)


def main():
    pressed = set()
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if getattr(event, "repeat", False):
                    continue
                k = pygame.key.name(event.key)
                if k in sounds:
                    pressed.add(k)
                    sounds[k].play()
            elif event.type == pygame.KEYUP:
                k = pygame.key.name(event.key)
                if k in sounds:
                    sounds[k].fadeout(55)
                pressed.discard(k)

        # Background
        screen.fill(BG_MAIN)
        header = pygame.Rect(0, 0, SCREEN_W, KEY_TOP - 24)
        pygame.draw.rect(screen, BG_TOP, header)

        title = font_title.render("Sargam Piano", True, TITLE)
        screen.blit(title, (MARGIN_X, 22))
        sub = font_sub.render("Indian sur · Western keys · Sa = middle C", True, SUBTITLE)
        screen.blit(sub, (MARGIN_X, 64))

        # Piano shelf
        shelf = pygame.Rect(MARGIN_X - 12, KEY_TOP - 14, SCREEN_W - 2 * (MARGIN_X - 12), KEY_H + 28)
        draw_round_rect(screen, PANEL, shelf, radius=12)
        pygame.draw.rect(screen, WHITE_BORDER, shelf, width=1, border_radius=12)

        whites = white_rects_cache
        blacks = black_rects_cache

        # White keys
        for i, (key_name, _, sargam, western) in enumerate(WHITE_DEF):
            r = whites[i]
            idle = WHITE_IDLE
            fill = WHITE_PRESS if key_name in pressed else idle
            shadow_r = pygame.Rect(r.x + 2, r.y + 4, r.width, r.height - 2)
            pygame.draw.rect(screen, (210, 200, 188), shadow_r, border_radius=5)
            draw_round_rect(screen, fill, r, radius=5)
            pygame.draw.rect(screen, WHITE_BORDER, r, width=1, border_radius=5)

            s_t = font_key.render(sargam, True, TEXT_MUTED)
            w_t = font_small.render(western, True, ACCENT)
            k_t = font_small.render(key_name.upper(), True, TEXT_MUTED)
            screen.blit(s_t, (r.centerx - s_t.get_width() // 2, r.bottom - 72))
            screen.blit(w_t, (r.centerx - w_t.get_width() // 2, r.bottom - 46))
            screen.blit(k_t, (r.centerx - k_t.get_width() // 2, r.bottom - 24))

        # Black keys (on top)
        for i, (key_name, _, western, _) in enumerate(BLACK_DEF):
            r = blacks[i]
            fill = BLACK_PRESS if key_name in pressed else BLACK_IDLE
            sh = pygame.Rect(r.x + 1, r.y + 3, r.width, r.height)
            pygame.draw.rect(screen, (18, 18, 22), sh, border_radius=4)
            draw_round_rect(screen, fill, r, radius=4)
            pygame.draw.rect(screen, (90, 88, 95), r, width=1, border_radius=4)
            highlight = pygame.Rect(r.x + 4, r.y + 4, r.width - 14, 3)
            pygame.draw.rect(screen, (70, 70, 78), highlight, border_radius=2)

            w_t = font_small.render(western, True, (235, 233, 240))
            k_t = font_small.render(key_name.upper(), True, (160, 158, 168))
            screen.blit(w_t, (r.centerx - w_t.get_width() // 2, r.y + 14))
            screen.blit(k_t, (r.centerx - k_t.get_width() // 2, r.bottom - 22))

        # Footer
        foot_y = KEY_TOP + KEY_H + 20
        hint = font_small.render(
            "White: A S D F G H J  ·  Black: W E  T Y U  ·  Release key to stop note  ·  Close to quit",
            True,
            TEXT_MUTED,
        )
        screen.blit(hint, (MARGIN_X, foot_y))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
