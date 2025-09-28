import pygame
import random
import sys
import time

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 700
ROWS, COLS = 4, 4
CARD_WIDTH, CARD_HEIGHT = 100, 150
PADDING = 20

WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

FONT = pygame.font.SysFont("Arial", 32)
SMALL_FONT = pygame.font.SysFont("Arial", 24)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory Puzzle Game")
clock = pygame.time.Clock()

# Card class
class Card:
    def __init__(self, x, y, value):
        self.rect = pygame.Rect(x, y, CARD_WIDTH, CARD_HEIGHT)
        self.value = value
        self.flipped = False
        self.matched = False

    def draw(self, surface):
        if self.matched:
            return  # don't draw matched cards
        if self.flipped:
            pygame.draw.rect(surface, GREEN, self.rect)
            text = FONT.render(str(self.value), True, BLACK)
            surface.blit(text, text.get_rect(center=self.rect.center))
        else:
            pygame.draw.rect(surface, GRAY, self.rect)

# Game class
class MemoryGame:
    def __init__(self):
        self.cards = []
        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.matches = 0
        self.score = 0
        self.start_time = time.time()
        self.time_limit = 60
        self.create_board()

    def create_board(self):
        values = list(range((ROWS * COLS) // 2)) * 2
        random.shuffle(values)
        self.cards = []
        for r in range(ROWS):
            for c in range(COLS):
                x = c * (CARD_WIDTH + PADDING) + PADDING
                y = r * (CARD_HEIGHT + PADDING) + PADDING
                self.cards.append(Card(x, y, values.pop()))

    def draw(self, surface):
        surface.fill(WHITE)
        for card in self.cards:
            card.draw(surface)

        # HUD
        elapsed = max(0, self.time_limit - int(time.time() - self.start_time))
        hud = FONT.render(f"Time: {elapsed}", True, BLACK)
        surface.blit(hud, (WIDTH - 200, 20))
        sub = SMALL_FONT.render(f"Matches: {self.matches}   Moves: {self.moves}   Score: {self.score}", True, BLACK)
        surface.blit(sub, (20, 20))

        if elapsed <= 0:
            over = FONT.render("Time's up! Press R to restart", True, RED)
            surface.blit(over, over.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    def update(self):
        if self.first_card and self.second_card:
            pygame.time.delay(500)
            if self.first_card.value == self.second_card.value:
                self.first_card.matched = True
                self.second_card.matched = True
                self.matches += 1
                self.score += 10
            else:
                self.first_card.flipped = False
                self.second_card.flipped = False
            self.first_card = None
            self.second_card = None
            self.moves += 1

    def handle_click(self, pos):
        if time.time() - self.start_time > self.time_limit:
            return
        for card in self.cards:
            if card.rect.collidepoint(pos) and not card.flipped and not card.matched:
                card.flipped = True
                if not self.first_card:
                    self.first_card = card
                elif not self.second_card:
                    self.second_card = card
                break

    def reset(self):
        self.first_card = None
        self.second_card = None
        self.moves = 0
        self.matches = 0
        self.score = 0
        self.start_time = time.time()
        self.create_board()

# Main loop
def main():
    game = MemoryGame()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_r:
                    game.reset()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game.handle_click(event.pos)

        game.update()
        game.draw(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()