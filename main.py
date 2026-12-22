import os, random
random.seed(42)  # deterministic
lines=['At 3% I become a flashlight with abandonment issues.', 'Three percent left, so I am choosing violence and dimming myself.', 'I have 3% battery and 100% confidence you forgot the charger.']
line=random.choice(lines)
print(line)
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'entry.txt'),'w',encoding='utf-8').write(line)
