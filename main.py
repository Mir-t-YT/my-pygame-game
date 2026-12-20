import pygame

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode((618, 359))
pygame.display.set_caption("Pygame itProger Game")

bg = pygame.image.load('bg.png').convert()
bg = pygame.transform.smoothscale(bg, (618, 359))

label = pygame.font.SysFont('Arial', 40, bold=True)
lose_label = label.render('вы проиграли!', True, (193, 196, 199))
restart_label = label.render('Играть заново', True, (250, 250, 250))
lose_label_reg = lose_label.get_rect(center=(618 // 2, 359 // 2 - 40))
restart_label_reg = restart_label.get_rect(center=(618 // 2, 359 // 2 + 40))

bullets_left = 6
bullet_img_orig = pygame.image.load('images/pula.png').convert_alpha()
bullet_img = pygame.transform.scale(bullet_img_orig, (30, 30))
bullets = []

walk_left = [
    pygame.image.load('images/player_left/player_left1.png').convert_alpha(),
    pygame.image.load('images/player_left/player_left2.png').convert_alpha(),
    pygame.image.load('images/player_left/player_left3.png').convert_alpha(),
    pygame.image.load('images/player_left/player_left4.png').convert_alpha()
]

walk_right = [
    pygame.image.load('images/player_right/player_right1.png').convert_alpha(),
    pygame.image.load('images/player_right/player_right2.png').convert_alpha(),
    pygame.image.load('images/player_right/player_right3.png').convert_alpha(),
    pygame.image.load('images/player_right/player_right4.png').convert_alpha()
]

ghost = pygame.image.load('images/ghost.png').convert_alpha()
ghost_list_in_game = []

pygame.mixer.music.load('sounds/Человек бежит по гравию.mp3')
pygame.mixer.music.play(loops=-1)

ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 2500)

gameplay = True

player_anim_count = 0
bg_x = 0
player_speed = 5
player_x = 120
player_y = 230
ground_y = 230

player_dir = 'right'

is_jump = False
jump_count = 8

can_shoot = True

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if gameplay and event.type == ghost_timer:
            ghost_list_in_game.append(ghost.get_rect(topleft=(620, 230)))

        if gameplay and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c and bullets_left > 0:
                can_shoot = True

    if gameplay:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a] and player_x > 30:
            player_x -= player_speed
            player_dir = 'left'
        elif keys[pygame.K_d] and player_x < 550:
            player_x += player_speed
            player_dir = 'right'

        if not is_jump:
            if keys[pygame.K_SPACE]:
                is_jump = True
        else:
            if jump_count >= -8:
                if jump_count > 0:
                    player_y -= (jump_count ** 2) / 2
                else:
                    player_y += (jump_count ** 2) / 2
                jump_count -= 1
            else:
                is_jump = False
                jump_count = 8
                player_y = ground_y

        if can_shoot and bullets_left > 0:
            player_center_x = player_x + 20
            player_center_y = player_y + 10

            if player_dir == 'right':
                bullets.append(bullet_img.get_rect(topleft=(player_center_x + 15, player_center_y - 10)))
            else:
                bullets.append(bullet_img.get_rect(topleft=(player_center_x - 45, player_center_y - 10)))

            bullets_left -= 1
            can_shoot = False

        bg_x -= 2
        if bg_x <= -618:
            bg_x = 0

        player_anim_count = (player_anim_count + 1) % 4

        screen.blit(bg, (bg_x, 0))
        screen.blit(bg, (bg_x + 618, 0))

        player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))

        alive_bullets = []
        for b in bullets:
            b.x += 4
            screen.blit(bullet_img, b)

            hit = False
            for g in ghost_list_in_game:
                if b.colliderect(g):
                    hit = True
                    ghost_list_in_game.remove(g)
                    break

            if not hit and b.x < 630:
                alive_bullets.append(b)
        bullets = alive_bullets

        alive_ghosts = []
        for g in ghost_list_in_game:
            screen.blit(ghost, (g.x, g.y - 10))
            g.x -= 10
            if player_rect.colliderect(g):
                gameplay = False
            if g.x > -10:
                alive_ghosts.append(g)
        ghost_list_in_game = alive_ghosts

        frames = walk_left if player_dir == 'left' else walk_right
        screen.blit(frames[player_anim_count], (player_x, player_y))

    else:
        screen.fill((87, 88, 89))
        screen.blit(lose_label, lose_label_reg)
        screen.blit(restart_label, restart_label_reg)

        mouse = pygame.mouse.get_pos()
        if restart_label_reg.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gameplay = True
            player_x = 150
            player_y = ground_y
            player_dir = 'right'
            is_jump = False
            jump_count = 8
            ghost_list_in_game.clear()
            bullets.clear()
            bullets_left = 5  # сбрасываем патроны при рестарте

    pygame.display.update()
    clock.tick(18)

pygame.quit()
