import pygame
import random
import sys

# 1. Initialize Game Constants
pygame.init()
WIDTH, HEIGHT = 600, 600
CELL = 30
ROWS, COLS = HEIGHT // CELL, WIDTH // CELL

# Colors
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (33, 33, 222)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Pac-Man")
clock = pygame.time.Clock()

# 2. Build the Map (1 = Wall, 0 = Dot, 2 = Empty)
level_map = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,0,1,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,1,1,1,1,0,1,0,1,1,0,1],
    [1,0,0,0,0,1,0,0,0,1,1,0,0,0,1,0,0,0,0,1],
    [1,1,1,1,0,1,1,1,2,1,1,2,1,1,1,0,1,1,1,1],
    [2,2,2,1,0,1,2,2,2,2,2,2,2,2,1,0,1,2,2,2],
    [1,1,1,1,0,1,2,1,1,2,2,1,1,2,1,0,1,1,1,1],
    [2,2,2,2,0,2,2,1,2,2,2,2,1,2,2,0,2,2,2,2],
    [1,1,1,1,0,1,2,1,1,1,1,1,1,2,1,0,1,1,1,1],
    [2,2,2,1,0,1,2,2,2,2,2,2,2,2,1,0,1,2,2,2],
    [1,1,1,1,0,1,2,1,1,1,1,1,1,2,1,0,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,0,1,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,1],
    [1,1,0,1,0,1,0,1,1,1,1,1,1,0,1,0,1,0,1,1],
    [1,0,0,0,0,1,0,0,0,1,1,0,0,0,1,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

# 3. Create the Player Class
class PacMan:
    def __init__(self):
        self.x, self.y = 9, 15
        self.dx, self.dy = 0, 0
        self.score = 0

    def update(self):
        # Calculate next position
        nx, ny = self.x + self.dx, self.y + self.dy
        
        # Check map boundaries and walls
        if 0 <= nx < COLS and 0 <= ny < ROWS:
            if level_map[ny][nx] != 1:
                self.x, self.y = nx, ny
                
                # Eat dots
                if level_map[self.y][self.x] == 0:
                    level_map[self.y][self.x] = 2
                    self.score += 10

    def draw(self):
        center = (self.x * CELL + CELL//2, self.y * CELL + CELL//2)
        pygame.draw.circle(screen, YELLOW, center, CELL//2 - 2)

# 4. Create the Enemy Class
class Ghost:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def update(self):
        # Gather all valid directions that aren't walls
        moves = [(0,1), (0,-1), (1,0), (-1,0)]
        valid = []
        for dx, dy in moves:
            nx, ny = self.x + dx, self.y + dy
            if 0 <= nx < COLS and 0 <= ny < ROWS and level_map[ny][nx] != 1:
                valid.append((dx, dy))
        
        # Pick a random valid direction
        if valid:
            dx, dy = random.choice(valid)
            self.x += dx
            self.y += dy

    def draw(self):
        rect = (self.x * CELL + 2, self.y * CELL + 2, CELL - 4, CELL - 4)
        pygame.draw.rect(screen, RED, rect)

# 5. Main Game Loop
def main():
    player = PacMan()
    ghosts = [Ghost(9, 8), Ghost(10, 8)]
    
    while True:
        # Handle inputs
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player.dx, player.dy = -1, 0
                elif event.key == pygame.K_RIGHT:
                    player.dx, player.dy = 1, 0
                elif event.key == pygame.K_UP:
                    player.dx, player.dy = 0, -1
                elif event.key == pygame.K_DOWN:
                    player.dx, player.dy = 0, 1

        # Update logic
        player.update()
        for g in ghosts:
            g.update()
            # Collision Check
            if g.x == player.x and g.y == player.y:
                print(f"Game Over! Final Score: {player.score}")
                pygame.quit()
                sys.exit()

        # Render graphics
        screen.fill(BLACK)
        
        for r in range(ROWS):
            for c in range(COLS):
                if level_map[r][c] == 1:
                    pygame.draw.rect(screen, BLUE, (c * CELL, r * CELL, CELL, CELL), 2)
                elif level_map[r][c] == 0:
                    pygame.draw.circle(screen, WHITE, (c * CELL + CELL//2, r * CELL + CELL//2), 3)

        player.draw()
        for g in ghosts:
            g.draw()

        pygame.display.flip()
        clock.tick(8) # Controls game speed (Frames per second)

if __name__ == "__main__":
    main()