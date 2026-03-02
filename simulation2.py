import pygame
import math
import random as rd

pygame.init()

WIDTH, HEIGHT = 1200, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Simulation")

# Central Particle (no specific units)
center_x, center_y = 600, 450
center_radius = 10
center_mass = 1000

# Gravitational constant (no specific units)
G = 5000


# List to hold orbiting particles
particles = []

def add_particle(x, y):
    # Calculation of vector to center to determine tangent velocity for the orbit
    particle_mass = rd.randint(10, 500)
    dx = x - center_x
    dy = y - center_y
    dist = math.sqrt(dx**2 + dy**2)
    
    if dist > 0:
        # Orbital velocity
        speed = math.sqrt(G * center_mass / dist)
        
        # Randomly choose orbit direction, either clockwise or anticlockwise
        direction = rd.choice([-1, 1])
        
        # Tangent vector 
        vx = (-dy / dist) * speed * direction
        vy = (dx / dist) * speed * direction
    else:
        vx, vy = 0, 0
        
    particles.append({'x': x, 'y': y, 'vx': vx, 'vy': vy, 'radius': 5, 'history': [], 'mass':particle_mass})


#initial particle
add_particle(400, 150)

clock = pygame.time.Clock()
FPS = 120

frame_count = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Adds a new particle at mouse position
            mouse_x, mouse_y = pygame.mouse.get_pos()
            add_particle(mouse_x, mouse_y)
            
    # Adds a random particle every second
    frame_count += 1
    if frame_count % 120 == 0:
        rd_particle_x = rd.randint(100, 700)
        rd_particle_y = rd.randint(100, 500)
        add_particle(rd_particle_x, rd_particle_y)
    

    for p in particles:
        dx = center_x - p['x']
        dy = center_y - p['y']
        dist_sq = dx**2 + dy**2
        dist = math.sqrt(dist_sq)
        
        # Prevents division by zero
        if dist > center_radius:
            # Force/Acceleration magnitude
            accel = (G * center_mass) / dist_sq
            
            # Acceleration
            ax = accel * (dx / dist)
            ay = accel * (dy / dist)
            
            # Update velocity
            p['vx'] += ax * (1 / FPS)
            p['vy'] += ay * (1 / FPS)
        
        # Calculation of effects by a nearby particle 
        for i in particles:
            if p is not i:
                dx = i['x']-p['x']
                dy = i['y']-p['y']
                dist = math.sqrt(dx**2 + dy**2)
                if dist < 75 and dist > 0:
                    # 'p' gets pulled towards 'i' based on 'i's mass
                    accel = (G * i['mass']) / (dist**2)

                    ax = accel * (dx/dist)
                    ay = accel * (dy/dist)

                    p['vx'] += ax * (1 / FPS)
                    p['vy'] += ay * (1 / FPS)            
        
        #tail of a particle
        p['history'].append((p['x'], p['y']))
        if len(p['history']) > 120: # Max length of the tail
            p['history'].pop(0)

        # Updating position
        p['x'] += p['vx'] * (1 / FPS)
        p['y'] += p['vy'] * (1 / FPS)

    # Remove particles that have passed outside the window
    particles = [p for p in particles if 0 <= p['x'] <= WIDTH and 0 <= p['y'] <= HEIGHT]

    screen.fill((0, 0, 0))
            
    # central particle
    pygame.draw.circle(screen, (255, 255, 255), (int(center_x), int(center_y)), center_radius)
    
    # Draw orbiting particles and their tails
    for p in particles:
        if len(p['history']) > 1:
            points = [(int(hx), int(hy)) for hx, hy in p['history']]
            points.append((int(p['x']), int(p['y'])))
            pygame.draw.lines(screen, (255, 255, 255), False, points, 1)
            
        pygame.draw.circle(screen, (150, 200, 255), (int(p['x']), int(p['y'])), p['radius'])
        
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()