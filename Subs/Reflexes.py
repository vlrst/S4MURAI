import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from Skill import Skill
from Sub import Sub

 
Reflexes = Sub("Reflexes", 3)
STUNTJOCK = Skill("STUNTJOCK", Reflexes, "Level 1: Unlocks new ways to exit vehicles Jump out - double-tap Slide out - Hold F while at high speed You can also draw and fire weapons during these stunts While driving you have No bullet spread penalty from movement and -50% bullet spread overall", None, None)

