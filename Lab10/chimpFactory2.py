# Name: Victor
# Date: 11/29/2025
# Lab: Chimp Refactor
# Description: Refactored chimp.py into OOP with Entity superclass, 
# error-handled sound loading, and organized main() function.

import os
import pygame

# Entity class
class Entity(pygame.sprite.Sprite):
    def __init__(self, image_name, colorkey=None, scale=1, data_dir="data"):
        super().__init__()
        fullname = os.path.join(data_dir, image_name)
        self.image = pygame.image.load(fullname).convert()
        self.image = pygame.transform.scale_by(self.image, scale)
        if colorkey is not None:
            if colorkey == -1:
                colorkey = self.image.get_at((0, 0))
            self.image.set_colorkey(colorkey, pygame.RLEACCEL)
        self.rect = self.image.get_rect()

# Fist class
class Fist(Entity):
    def __init__(self, data_dir="data"):
        super().__init__("fist.png", -1, 1, data_dir)
        self.fist_offset = (-235, -80)
        self.punching = False

    def update(self):
        pos = pygame.mouse.get_pos()
        self.rect.topleft = pos
        self.rect.move_ip(self.fist_offset)
        if self.punching:
            self.rect.move_ip(15, 25)

    def punch(self, target):
        if not self.punching:
            self.punching = True
            hitbox = self.rect.inflate(-5, -5)
            return hitbox.colliderect(target.rect)

    def unpunch(self):
        self.punching = False

# Chimp class
class Chimp(Entity):
    def __init__(self, data_dir="data"):
        super().__init__("chimp.png", -1, 4, data_dir)
        screen = pygame.display.get_surface()
        self.area = screen.get_rect()
        self.rect.topleft = (10, 90)
        self.move = 18
        self.dizzy = False

    def update(self):
        if self.dizzy:
            self._spin()
        else:
            self._walk()

    def _walk(self):
        newpos = self.rect.move((self.move, 0))
        if not self.area.contains(newpos):
            if self.rect.left < self.area.left or self.rect.right > self.area.right:
                self.move = -self.move
                newpos = self.rect.move((self.move, 0))
                self.image = pygame.transform.flip(self.image, True, False)
        self.rect = newpos

    def _spin(self):
        center = self.rect.center
        self.dizzy = self.dizzy + 12
        if self.dizzy >= 360:
            self.dizzy = False
            self.image = self.original
        else:
            rotate = pygame.transform.rotate
            self.image = rotate(self.original, self.dizzy)
        self.rect = self.image.get_rect(center=center)

    def punched(self):
        if not self.dizzy:
            self.dizzy = True
            self.original = self.image

# Safe sound loader
def load_sound(name, data_dir="data"):
    class NoneSound:
        def play(self):
            pass

    if not pygame.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(data_dir, name)
    try:
        sound = pygame.mixer.Sound(fullname)
    except pygame.error:
        print(f"Error loading sound: {name}")
        sound = NoneSound()
    return sound

def main():
    # Initialize Everything
    pygame.init()
    if not pygame.font:
        print("Warning, fonts disabled")
    if not pygame.mixer:
        print("Warning, sound disabled")

    main_dir = os.path.split(os.path.abspath(__file__))[0]
    data_dir = os.path.join(main_dir, "data")

    screen = pygame.display.set_mode((1280, 480), pygame.SCALED)
    pygame.display.set_caption("Monkey Fever")
    pygame.mouse.set_visible(False)

    # Background
    background = pygame.Surface(screen.get_size()).convert()
    background.fill((170, 238, 187))
    font = pygame.Font(None, 64)
    text = font.render("Pummel The Chimp, And Win $$$", True, (10, 10, 10))
    textpos = text.get_rect(centerx=background.get_width() / 2, y=10)
    background.blit(text, textpos)
    screen.blit(background, (0, 0))
    pygame.display.flip()

    # Game objects
    whiff_sound = load_sound("whiff.wav", data_dir)
    punch_sound = load_sound("punch.wav", data_dir)
    chimp = Chimp(data_dir)
    fist = Fist(data_dir)
    all_sprites = pygame.sprite.Group(chimp, fist)
    clock = pygame.time.Clock()

    # Main loop
    going = True
    while going:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                going = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                going = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    punch_sound.play()
                    chimp.punched()
                else:
                    whiff_sound.play()
            elif event.type == pygame.MOUSEBUTTONUP:
                fist.unpunch()

        all_sprites.update()
        screen.blit(background, (0, 0))
        all_sprites.draw(screen)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()