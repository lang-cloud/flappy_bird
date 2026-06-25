import sys
import os
import random
import pygame


def resource_path(relative_path):
    """获取资源文件的绝对路径（兼容打包后的 exe）"""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


# ── 窗口与物理常量 ───────────────────────────────────────────────
WIDTH, HEIGHT = 400, 600
FPS = 60
GRAVITY = 0.5
JUMP_STRENGTH = -9
PIPE_SPEED = 3
PIPE_WIDTH = 60
PIPE_GAP = 160
PIPE_INTERVAL = 90       # 帧数
BIRD_RADIUS = 18
BIRD_X = 80


# ── 颜色 ────────────────────────────────────────────────────────
SKY      = (113, 197, 207)
GROUND   = ( 83, 154,  69)
PIPE_CLR = ( 56, 180,  74)
PIPE_BRD = ( 38, 130,  50)
BIRD_CLR = (255, 220,  50)
BIRD_BRD = (200, 150,  20)
WHITE    = (255, 255, 255)
BLACK    = (  0,   0,   0)
DARK     = ( 30,  30,  30)
SEMI     = (  0,   0,   0, 160)


def init_fonts():
    """加载字体，优先使用支持中文的字体。"""
    sizes = {}
    candidates_cn = [
        resource_path(os.path.join('assets', 'NotoSansSC-Regular.ttf')),
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
        '/usr/share/fonts/opentype/unifont/unifont.otf',
    ]

    def load(size):
        # 1. 尝试本地 assets 内中文字体
        for path in candidates_cn:
            if os.path.exists(path):
                try:
                    return pygame.font.Font(path, size)
                except Exception:
                    pass
        # 2. 尝试系统中文字体
        for name in ('wenquanyi zen hei', 'wqy zenhei', 'unifont', 'notosanssc',
                     'noto sans cjk sc', 'simsun', 'microsoftyahei'):
            try:
                f = pygame.font.SysFont(name, size)
                if f:
                    return f
            except Exception:
                pass
        # 3. 兜底：默认字体（不支持中文，但不崩溃）
        return pygame.font.Font(None, size)

    sizes['large']  = load(52)
    sizes['medium'] = load(36)
    sizes['small']  = load(26)
    sizes['tiny']   = load(20)
    return sizes


# ── 游戏实体 ────────────────────────────────────────────────────
def create_pipe():
    top_h = random.randint(80, HEIGHT - PIPE_GAP - 100)
    return {
        'x': WIDTH + PIPE_WIDTH,
        'top_height': top_h,
        'bottom_y': top_h + PIPE_GAP,
        'passed': False,
    }


def reset_game():
    return {
        'bird_y': HEIGHT // 2,
        'bird_vel': 0,
        'pipes': [],
        'score': 0,
        'started': False,
        'game_over': False,
        'pipe_timer': 0,
        'best': 0,          # 由调用方保留并传入
    }


def check_collision(bird_y, pipes):
    bx1 = BIRD_X - BIRD_RADIUS
    bx2 = BIRD_X + BIRD_RADIUS
    by1 = bird_y - BIRD_RADIUS
    by2 = bird_y + BIRD_RADIUS
    # 撞地 / 撞顶
    if by2 >= HEIGHT - 40 or by1 <= 0:
        return True
    for p in pipes:
        px1, px2 = p['x'], p['x'] + PIPE_WIDTH
        if bx2 > px1 and bx1 < px2:
            if by1 < p['top_height'] or by2 > p['bottom_y']:
                return True
    return False


# ── 绘制函数 ────────────────────────────────────────────────────
def draw_background(surface):
    surface.fill(SKY)
    pygame.draw.rect(surface, GROUND, (0, HEIGHT - 40, WIDTH, 40))


def draw_bird(surface, bird_y):
    cx, cy = BIRD_X, int(bird_y)
    pygame.draw.circle(surface, BIRD_BRD, (cx, cy), BIRD_RADIUS + 2)
    pygame.draw.circle(surface, BIRD_CLR, (cx, cy), BIRD_RADIUS)
    # 眼睛
    pygame.draw.circle(surface, BLACK, (cx + 8, cy - 5), 4)
    pygame.draw.circle(surface, WHITE, (cx + 9, cy - 6), 2)
    # 嘴巴
    pygame.draw.polygon(surface, (255, 140, 0),
                        [(cx + BIRD_RADIUS - 2, cy + 2),
                         (cx + BIRD_RADIUS + 8, cy + 6),
                         (cx + BIRD_RADIUS - 2, cy + 9)])


def draw_pipes(surface, pipes):
    for p in pipes:
        x, tw, boty = p['x'], PIPE_WIDTH, p['bottom_y']
        th = p['top_height']
        # 上管道
        pygame.draw.rect(surface, PIPE_CLR, (x, 0, tw, th))
        pygame.draw.rect(surface, PIPE_BRD, (x - 4, th - 22, tw + 8, 22))
        # 下管道
        pygame.draw.rect(surface, PIPE_CLR, (x, boty, tw, HEIGHT - boty))
        pygame.draw.rect(surface, PIPE_BRD, (x - 4, boty, tw + 8, 22))


def draw_text(surface, fonts, text, key, color, cx, cy):
    """居中渲染一行文字"""
    img = fonts[key].render(text, True, color)
    rect = img.get_rect(center=(cx, cy))
    surface.blit(img, rect)


def draw_text_shadow(surface, fonts, text, key, color, cx, cy):
    shadow = fonts[key].render(text, True, DARK)
    rect = shadow.get_rect(center=(cx + 2, cy + 2))
    surface.blit(shadow, rect)
    img = fonts[key].render(text, True, color)
    surface.blit(img, img.get_rect(center=(cx, cy)))


def draw_hud(surface, fonts, score):
    draw_text_shadow(surface, fonts, f'得分: {score}', 'medium', WHITE, WIDTH // 2, 40)


def draw_start_screen(surface, fonts):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 100))
    surface.blit(overlay, (0, 0))
    draw_text_shadow(surface, fonts, '飞翔的小鸟', 'large', WHITE, WIDTH // 2, HEIGHT // 2 - 80)
    draw_text_shadow(surface, fonts, '按空格键 或 点击 开始', 'small', WHITE, WIDTH // 2, HEIGHT // 2)
    draw_text_shadow(surface, fonts, '空格键 / 点击 = 跳跃', 'tiny', (220, 220, 220), WIDTH // 2, HEIGHT // 2 + 50)


def draw_game_over(surface, fonts, score, best):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 130))
    surface.blit(overlay, (0, 0))
    draw_text_shadow(surface, fonts, '游戏结束', 'large', (255, 80, 80), WIDTH // 2, HEIGHT // 2 - 100)
    draw_text_shadow(surface, fonts, f'得分: {score}', 'medium', WHITE, WIDTH // 2, HEIGHT // 2 - 30)
    draw_text_shadow(surface, fonts, f'最高分: {best}', 'medium', (255, 215, 0), WIDTH // 2, HEIGHT // 2 + 20)
    draw_text_shadow(surface, fonts, '空格键 / 点击 重新开始', 'small', (200, 255, 200), WIDTH // 2, HEIGHT // 2 + 80)
    draw_text_shadow(surface, fonts, 'R 键 返回主界面', 'tiny', (180, 180, 180), WIDTH // 2, HEIGHT // 2 + 120)


# ── 主循环 ──────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('飞翔的小鸟')
    clock = pygame.time.Clock()

    fonts = init_fonts()
    state = reset_game()
    best = 0

    running = True
    while running:
        clock.tick(FPS)

        # ── 事件处理 ─────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                is_space = (event.type == pygame.KEYDOWN and
                            event.key == pygame.K_SPACE)
                is_click = (event.type == pygame.MOUSEBUTTONDOWN)
                is_r     = (event.type == pygame.KEYDOWN and
                            event.key == pygame.K_r)

                if state['game_over']:
                    if is_space or is_click:
                        best = max(best, state['score'])
                        state = reset_game()
                        state['started'] = True
                        state['bird_vel'] = JUMP_STRENGTH
                    elif is_r:
                        best = max(best, state['score'])
                        state = reset_game()
                elif not state['started']:
                    if is_space or is_click:
                        state['started'] = True
                        state['bird_vel'] = JUMP_STRENGTH
                else:
                    if is_space or is_click:
                        state['bird_vel'] = JUMP_STRENGTH

        # ── 逻辑更新 ─────────────────────────────────────────
        if state['started'] and not state['game_over']:
            state['bird_vel'] += GRAVITY
            state['bird_y']   += state['bird_vel']

            # 管道
            state['pipe_timer'] += 1
            if state['pipe_timer'] >= PIPE_INTERVAL:
                state['pipes'].append(create_pipe())
                state['pipe_timer'] = 0

            for p in state['pipes']:
                p['x'] -= PIPE_SPEED
                if not p['passed'] and p['x'] + PIPE_WIDTH < BIRD_X:
                    p['passed'] = True
                    state['score'] += 1

            state['pipes'] = [p for p in state['pipes']
                              if p['x'] + PIPE_WIDTH > 0]

            if check_collision(state['bird_y'], state['pipes']):
                state['game_over'] = True

        # ── 渲染 ─────────────────────────────────────────────
        draw_background(screen)
        draw_pipes(screen, state['pipes'])
        draw_bird(screen, state['bird_y'])

        if state['started'] and not state['game_over']:
            draw_hud(screen, fonts, state['score'])

        if not state['started']:
            draw_start_screen(screen, fonts)
        elif state['game_over']:
            best = max(best, state['score'])
            draw_game_over(screen, fonts, state['score'], best)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    main()
