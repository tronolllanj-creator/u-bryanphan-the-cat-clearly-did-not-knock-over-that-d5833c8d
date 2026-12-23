import os
from PIL import Image, ImageDraw

def generate():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    im = Image.new('RGB', (1024, 1024), '#8FA89B')
    d = ImageDraw.Draw(im)
    
    # Sage-green wall and wooden tabletop
    d.rectangle([0, 0, 1024, 690], fill='#8FA89B')
    d.rectangle([0, 690, 1024, 1024], fill='#C49A6C')
    
    # Plank lines on table
    for y in range(750, 1024, 60):
        d.line([(0, y), (1024, y)], fill='#A87E52', width=4)
        
    # Round window high centre-right
    d.ellipse([570, 80, 770, 280], fill='#6D8C9E', outline='#2D3B45', width=8)
    d.line([(670, 80), (670, 280)], fill='#2D3B45', width=6)
    d.line([(570, 180), (770, 180)], fill='#2D3B45', width=6)
    
    # Soft oval shadows
    d.ellipse([100, 840, 520, 950], fill='#A47D53')
    d.ellipse([540, 800, 990, 940], fill='#A47D53')
    
    # CAT EARS (drawn BEFORE head, overlapping head top)
    d.polygon([(205, 455), (255, 300), (330, 420)], fill='#E88A36', outline='#2A2521', width=8)
    d.polygon([(220, 440), (260, 320), (315, 410)], fill='#F4A460', outline=None)
    d.polygon([(330, 420), (415, 300), (440, 460)], fill='#E88A36', outline='#2A2521', width=8)
    d.polygon([(345, 410), (405, 325), (425, 440)], fill='#F4A460', outline=None)
    
    # CAT BODY
    d.ellipse([100, 580, 520, 910], fill='#E88A36', outline='#2A2521', width=8)
    d.ellipse([160, 720, 460, 900], fill='#FDF6E2', outline=None)
    
    # Orange tail curved band around left/base of body
    d.arc([80, 700, 220, 920], start=90, end=270, fill='#E88A36', width=35)
    d.arc([80, 700, 220, 920], start=90, end=270, fill='#2A2521', width=8)
    
    # CAT HEAD (drawn after body)
    d.ellipse([165, 385, 475, 695], fill='#E88A36', outline='#2A2521', width=8)
    
    # Forehead stripes
    d.line([(320, 390), (320, 450)], fill='#C76B1C', width=8)
    d.line([(290, 400), (280, 440)], fill='#C76B1C', width=6)
    d.line([(350, 400), (360, 440)], fill='#C76B1C', width=6)
    
    # Huge white eyes
    d.ellipse([223, 488, 307, 572], fill='#FFFFFF', outline='#2A2521', width=7)
    d.ellipse([333, 488, 417, 572], fill='#FFFFFF', outline='#2A2521', width=7)
    d.ellipse([250, 510, 282, 542], fill='#2A2521', outline=None)
    d.ellipse([360, 510, 392, 542], fill='#2A2521', outline=None)
    d.ellipse([255, 513, 267, 525], fill='#FFFFFF', outline=None)
    d.ellipse([365, 513, 377, 525], fill='#FFFFFF', outline=None)
    
    # Pink triangle nose and deadpan mouth
    d.polygon([(305, 575), (335, 575), (320, 600)], fill='#F29CA3', outline='#2A2521', width=5)
    d.line([(320, 600), (320, 620)], fill='#2A2521', width=5)
    d.line([(295, 620), (345, 620)], fill='#2A2521', width=5)
    
    # Fanning whiskers
    d.line([(180, 580), (240, 595)], fill='#2A2521', width=4)
    d.line([(175, 605), (240, 610)], fill='#2A2521', width=4)
    d.line([(180, 630), (235, 625)], fill='#2A2521', width=4)
    d.line([(400, 595), (460, 580)], fill='#2A2521', width=4)
    d.line([(400, 610), (465, 605)], fill='#2A2521', width=4)
    d.line([(405, 625), (460, 630)], fill='#2A2521', width=4)
    
    # Neat front paws with toe lines
    d.ellipse([210, 830, 290, 910], fill='#E88A36', outline='#2A2521', width=8)
    d.line([(250, 860), (250, 900)], fill='#2A2521', width=5)
    d.line([(230, 870), (230, 900)], fill='#2A2521', width=4)
    
    d.ellipse([310, 830, 390, 910], fill='#E88A36', outline='#2A2521', width=8)
    d.line([(350, 860), (350, 900)], fill='#2A2521', width=5)
    d.line([(330, 870), (330, 900)], fill='#2A2521', width=4)
    
    # Coffee droplet on right paw
    d.ellipse([340, 840, 360, 865], fill='#3B1F0B', outline='#2A2521', width=3)
    
    # MUG AND SPILL
    # Coffee puddle and stream (drawn behind/under mug where appropriate)
    d.ellipse([540, 810, 980, 930], fill='#4A2511', outline='#2A2521', width=8)
    d.polygon([(640, 720), (680, 720), (620, 830), (570, 820)], fill='#4A2511')
    d.line([(640, 720), (570, 820)], fill='#2A2521', width=6)
    d.line([(680, 720), (620, 830)], fill='#2A2521', width=6)
    
    # Splash droplets
    d.ellipse([510, 840, 535, 865], fill='#4A2511', outline='#2A2521', width=4)
    d.ellipse([525, 875, 545, 895], fill='#4A2511', outline='#2A2521', width=4)
    d.ellipse([950, 800, 975, 825], fill='#4A2511', outline='#2A2521', width=4)
    d.ellipse([970, 845, 995, 870], fill='#4A2511', outline='#2A2521', width=4)
    d.ellipse([935, 875, 955, 895], fill='#4A2511', outline='#2A2521', width=4)
    
    # Mug Handle (on top of body near right end)
    d.arc([790, 565, 920, 690], start=270, end=90, fill='#2A2521', width=28)
    d.arc([790, 565, 920, 690], start=270, end=90, fill='#1F7A8C', width=18)
    
    # Mug Body (teal rounded rectangle)
    d.rounded_rectangle([640, 640, 915, 800], radius=40, fill='#1F7A8C', outline='#2A2521', width=8)
    
    # White polka dots on mug
    dot_coords = [(690, 680), (750, 670), (810, 680), (870, 670),
                  (670, 740), (730, 730), (790, 740), (850, 730)]
    for cx, cy in dot_coords:
        d.ellipse([cx-12, cy-12, cx+12, cy+12], fill='#FFFFFF')
        d.ellipse([cx-12, cy-12, cx+12, cy+12], outline='#2A2521', width=3)
        
    # Mug Mouth (pale cream ellipse drawn AFTER body)
    d.ellipse([600, 630, 680, 810], fill='#F2E8DC', outline='#2A2521', width=8)
    
    # Dark-brown coffee inside mouth ellipse
    d.ellipse([620, 660, 665, 780], fill='#3B1F0B', outline='#2A2521', width=5)
    
    # Soft pale-grey steam curls as smooth arcs above mug
    d.arc([680, 520, 740, 610], start=0, end=270, fill='#D0D9D4', width=8)
    d.arc([740, 480, 810, 570], start=90, end=360, fill='#D0D9D4', width=8)
    
    # Validation and save
    assert im.size == (1024, 1024)
    path = os.path.join(out_dir, 'entry.png')
    im.save(path)
    print(f'File created at {path} taking up {os.path.getsize(path)} bytes.')

if __name__ == '__main__':
    generate()
