import pygame
import random
from enum import Enum

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
BASE_FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.body = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
    
    def update(self):
        # Only change direction if it's not opposite to current direction
        if self.next_direction.value[0] * -1 != self.direction.value[0] or \
           self.next_direction.value[1] * -1 != self.direction.value[1]:
            self.direction = self.next_direction
        
        # Calculate new head position
        head_x, head_y = self.body[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, new_head_y := head_y + dy)
        
        # Add new head
        self.body.insert(0, new_head)
        
        # Remove tail
        self.body.pop()
    
    def grow(self):
        # Just add an extra segment by not removing the tail
        head_x, head_y = self.body[0]
        dx, dy = self.direction.value
        self.body.insert(0, (head_x + dx, head_y + dy))
    
    def check_collision(self):
        head = self.body[0]
        
        # Check wall collision
        if head[0] < 0 or head[0] >= GRID_WIDTH or \
           head[1] < 0 or head[1] >= GRID_HEIGHT:
            return True
        
        # Check self collision
        if head in self.body[1:]:
            return True
        
        return False
    
    def draw(self, screen):
        for segment in self.body:
            rect = pygame.Rect(segment[0] * GRID_SIZE, segment[1] * GRID_SIZE,
                             GRID_SIZE - 2, GRID_SIZE - 2)
            pygame.draw.rect(screen, GREEN, rect)

class Food:
    def __init__(self):
        self.position = (random.randint(0, GRID_WIDTH - 1),
                        random.randint(0, GRID_HEIGHT - 1))
    
    def spawn(self):
        self.position = (random.randint(0, GRID_WIDTH - 1),
                        random.randint(0, GRID_HEIGHT - 1))
    
    def draw(self, screen):
        rect = pygame.Rect(self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE,
                          GRID_SIZE - 2, GRID_SIZE - 2)
        pygame.draw.rect(screen, RED, rect)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.current_fps = BASE_FPS
        self.game_over = False
    
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    if self.snake.direction != Direction.DOWN:
                        self.snake.next_direction = Direction.UP
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    if self.snake.direction != Direction.UP:
                        self.snake.next_direction = Direction.DOWN
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    if self.snake.direction != Direction.RIGHT:
                        self.snake.next_direction = Direction.LEFT
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    if self.snake.direction != Direction.LEFT:
                        self.snake.next_direction = Direction.RIGHT
        
        return True
    
    def update(self):
        if self.game_over:
            return
        
        self.snake.update()
        
        # Check if snake ate food
        if self.snake.body[0] == self.food.position:
            self.snake.grow()
            self.food.spawn()
            self.score += 10
            self.current_fps *= 2
        
        # Check collision
        if self.snake.check_collision():
            self.game_over = True
    
    def draw(self):
        self.screen.fill(BLACK)
        
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        speed_text = self.font.render(f"Speed: {self.current_fps} FPS", True, YELLOW)
        self.screen.blit(speed_text, (10, 45))
        
        # Draw game over message
        if self.game_over:
            game_over_text = self.font.render("Game Over! Press Q to quit", True, RED)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(game_over_text, text_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(self.current_fps)
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
