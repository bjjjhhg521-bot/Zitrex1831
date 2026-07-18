import pygame
import random

pygame.init()

# إعدادات الشاشة
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zitrex1831: طالع عينو في العقيقي")
clock = pygame.time.Clock()

# الألوان
SKY = (135, 206, 235)
GROUND_COLOR = (139, 69, 19)
RED = (255, 0, 0)
SKIN = (255, 218, 185)

# اللاعب (زيتو)
player_x, player_y = 100, 450
player_w, player_h = 40, 50
vel_y = 0
on_ground = True
score = 0
lives = 3
JUMP_STRENGTH = -15
GRAVITY = 0.8

# عدو تجريبي (عسكري عقيقي)
enemy_x = 500
enemy_w, enemy_h = 35, 50
enemy_speed = 3

# شبشب (قذيفة)
shooting = False
shoe_x, shoe_y = 0, 0
shoe_w, shoe_h = 25, 10
shoe_speed = 10

# فول مدمس (باور أب)
beans = []
bean_w, bean_h = 25, 20

running = True
while running:
    screen.fill(SKY)
    
    # أرضية
    pygame.draw.rect(screen, GROUND_COLOR, (0, 500, WIDTH, 100))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground:
                vel_y = JUMP_STRENGTH
                on_ground = False
            if event.key == pygame.K_f:  # اضغط F لرمي شبشب
                if not shooting:
                    shooting = True
                    shoe_x, shoe_y = player_x + player_w, player_y + 20
    
    # فيزياء اللاعب
    vel_y += GRAVITY
    player_y += vel_y
    if player_y >= 450:
        player_y = 450
        on_ground = True
        vel_y = 0
    
    # حركة العدو (روح جيه)
    enemy_x += enemy_speed
    if enemy_x > WIDTH - 50 or enemy_x < 50:
        enemy_speed *= -1
    
    # شبشب طاير
    if shooting:
        shoe_x += shoe_speed
        pygame.draw.rect(screen, (0, 0, 0), (shoe_x, shoe_y, shoe_w, shoe_h))
        if shoe_x > WIDTH:
            shooting = False
        # كشف التصادم مع العدو
        if (shoe_x < enemy_x + enemy_w and shoe_x + shoe_w > enemy_x and
            shoe_y < enemy_y + enemy_h and shoe_y + shoe_h > enemy_y):
            score += 10
            enemy_x = random.randint(100, WIDTH-100)  # يظهر في مكان جديد
            shooting = False
    
    # رسم اللاعب (زيتو بشكل مبسط)
    pygame.draw.rect(screen, SKIN, (player_x, player_y, player_w, player_h))  # جسم
    pygame.draw.circle(screen, SKIN, (player_x+20, player_y-10), 20)  # رأس
    pygame.draw.circle(screen, (0,0,0), (player_x+15, player_y-15), 3)  # عين
    pygame.draw.circle(screen, (0,0,0), (player_x+25, player_y-15), 3)
    # طاقية (بلدي)
    pygame.draw.polygon(screen, (255, 100, 0), [(player_x+5, player_y-25), (player_x+35, player_y-25), (player_x+20, player_y-40)])
    
    # رسم العدو (عسكري عقيقي)
    pygame.draw.rect(screen, (0, 100, 0), (enemy_x, 450, enemy_w, enemy_h))
    pygame.draw.circle(screen, (255, 200, 150), (enemy_x+17, 440), 18)
    # شنطة أصلية على جنبه
    pygame.draw.rect(screen, (255, 215, 0), (enemy_x-10, 455, 12, 15))
    
    # عرض النتيجة والحياة
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"فلوس كافيهات: {score} جنيه", True, (255,255,255))
    lives_text = font.render(f"حياة: {lives}", True, (255,255,255))
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 50))
    
    # كشف اصطدام اللاعب بالعدو (تخسر حياة)
    if (player_x < enemy_x + enemy_w and player_x + player_w > enemy_x and
        player_y < enemy_y + enemy_h and player_y + player_h > enemy_y):
        lives -= 1
        enemy_x = random.randint(100, WIDTH-100)
        player_x, player_y = 100, 450
        if lives == 0:
            print("زيتو مات! 😂 العقيقي كسب!")
            running = False
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()