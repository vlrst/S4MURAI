import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from Skill import Skill
from Sub import Sub

    
Intelligence = Sub("Intelligence", 3)


# ROW 1
EYE_IN_THE_SKY = Skill("EYE IN THE SKY", Intelligence, "Level 1: Automatically highlights nearby Access Point and cameras. When uploaded through cameras, Control quickhacks, Covert quickhacks and the Distract Enemies quickhacks have -1 RAM Cost and +50% Duration.")
FORCEKILL_CYPHER = Skill("Forcekill Cypher", Intelligence, "Level 1: Reduces sequence length required to hack Access Points by 1. Total sequence length cannot be reduced below 2 characters.")
WARNING_EXPLOSION_HAZARD = Skill("WARNING: EXPLOSION HAZARD", Intelligence, "+80% additional explosion damage to enemies affected by quickhacks (including Distract Enemies).")



OPTIMIZATION = Skill("OPTIMIZATION", Intelligence, "Level 1: +35% RAM recovery route")
PROXIMATE_PROPAGATION = Skill("PROXIMATE PROPAGATION", Intelligence, "Level 1: Reduced RAM cost the closer you are to the target (max. -35%)")
ENCRYPTION = Skill("ENCRYPTION", Intelligence, "Level 1: -30% traceability for all quickhacks")
SUBORDINATION = Skill("SUBORDINATION", Intelligence, "Level 1: +100% duration for Control quickhacks used on full-Health enemies")

CARHACKER = Skill("CARHACKER", Intelligence, "Level 1: Unlocks Vehicle Quickhacks, allowing you to remotely take control, set off alarms or even blow them up. The availability of a given quickhack depends on the Tier of your installed cyberdeck.")



# # ROW 2

HACK_QUEUE = Skill("HACK QUEUE", Intelligence, "Level 1: +1 max RAM Level 2: Unlocks quickhacks queues, allowing 2 quickhacks on a single enemy.")
FEEDBACK_LOOP = Skill("FEEDBACK LOOP", Intelligence, "Level 1: +25% RAM recovery rate for each quickhack currently in a queue")
DATA_RECYCLER = Skill("DATA RECYCLER", Intelligence, "Level 1: After neutralizing an enemy, recover 80% of the RAM cost from all quickhacks remaining in their queue")
COPY_PASTE = Skill("COPY-PASTE", Intelligence, "Level 1: When you're the target of an enemy netrunner, using a quickhack against them will also spread the quickhack's effect to other allies.")
COUNTER_A_HACK = Skill("COUNTER-A-HACK", Intelligence, "Level 1: When you are the target of an enemy netrunner, you are now able to counter quickhack them through walls and obstacles. -1 RAM cost for such counter quickhacks")

EMBEDDED_EXPLOIT = Skill("EMBEDDED EXPLOIT", Intelligence, "Level 1: +10% RAM recovery rate Level 2: +60% quickhack damage against enemies affected by Control quickhacks, Cover quickhacks or the Distract Enemies quickhack.")
SHADOWRUNNER =  Skill("SHADOWRUNNER", Intelligence, "Level 1: -100% trace progress after performing a Takedowm")
ICEPICK = Skill("ICEPICK", Intelligence, "Level 1: -1 RAM cost for combat quickhacks used on enemies affected by or targeted by Control Quickhacks, Covert Quickhacks or the Distract Enemies Quickhack.")
SYSTEM_OVERWHELM = Skill("SYSTEM OVERHWELM", Intelligence, "Level 1: +7% Quickhack damage for each unique quickhack and DOT effect affecting the target")
SPECULATION = Skill("SPECULATION", Intelligence, "Level 1: Neutralizing an enemy with a Combat quickhack recovers RAM equal to 25% of the total cost of all quickhacks affecting the target.")

SIPHON = Skill("SIPHON", Intelligence, "Level 1: Monowire attacks recover 0.5 RAM. Increases to 1 if the enemy is affected by or targeted by a quickhack")

RECIRCULATION = Skill("RECIRCULATION", Intelligence, "Level 1: +2 RAM after neutralizing an enemy with a Smart Weapon. If the enemy is affected by quickhacks, restored additional RAM equal to 50% of their total RAM cost.")


ACQUISITION_SPECIALIST = Skill("ACQUISITION SPECIALIST", Intelligence, "Level 1: 10% larger targeting reticle for Smart Weapons Level 2: Reloading Smart Weapons no longer interrupts target lock. +15% lock-on speed when hip-firing. +20% lock-on speed when aiming.")
PRECISION_SUBROUTINES = Skill("PRECISIION SUBROUTINES", Intelligence, "Level 1: +2% accuracy with Smart Weapons for each unit in your cyberdeck's Max RAM")
NO_ESCAPE = Skill("NO ESCAPE", Intelligence, "Level 1: When using Smart Weapons, if the target lock on an enemy about to end, shooting them resets it.")



# # ROW 3
QUEUE_ACCELERATION = Skill("QUEUE-ACCELERATION", Intelligence, "Level 1: +1 Max RAM Level 2: -1 RAM Cost to quickhack devices and vehicles Level 3: +1 quickhack queue size +60% upload speed for quickhacks third or later in the queue")
FINISHER_LIVE_WIRE = Skill("FINISHER LIVE WIRE", Intelligence, "Level 1: Unlocks a Monowire Finisher. Press F when an enemy's health is low. The more quickhacks you have queued on an enemy, the more susceptible they are. Restores 15% Health and RAM") 
QUEUE_PRIORITIZATION = Skill("QUEUE PRIORITIATION", Intelligence, "Level 1: +50% Upload Speed for the first quickhack when you have at least 2 quickhacks queued on an enemy")
QUEUE_HACK_ROOT = Skill("QUEUE HACK_ROOT", Intelligence, "Level 1: -1 RAM cost for the first quickhand of each unique category (Covert, Combat, Control) second or later in the queue")



BLOOD_DAEMON = Skill("BLOOD DAEMON", Intelligence, "Level 1: When Overclock is active: +40 Health for each quickhack queued on an enemy at the time you neutralize them.")

OVERCLOCK = Skill("OVERCLOCK", Intelligence, "Level 1: +10% RAM recovery rate Level 2: +10% quickhack damage Level 3: Unlocks Overclock mode If you have a cyberdeck installed, press E to activate. In this mode, you can use quickhacks even with insufficient RAM, but each RAM unit over your max costs 10 Health instead. Duration: 14 sec. Cooldown: 30 sec.")
SUBLIMATION = Skill("SUBLIMATION", Intelligence, "Level 1: When Overclock is active, all RAM recovery effects also regenerate Health")
POWER_SURGE = Skill("POWER SURGE", Intelligence, "Level 1: Activating Overclock instantly restores Health equal to 5 times your max RAM")
RACE_AGAINST_MIND = Skill("RACE AGAINST MIND", Intelligence, "Level 1: When Overclock is active: Increased quickhack damage as Health decreases (max. +50%). Health is measured when you begin upload")



TARGET_LOCK_TRANSFER = Skill("TARGET LOCK TRANSFER", Intelligence, "Level 1: 10% Larger targeting reticle for Smart Weapons Level 2: Switching from aiming to hip-fire does not disengage target-lock on headshots, weakspots and Vulnerabilities. Level 3: Switching from one Smart weapon to another no longer interrupts target lock.")
TERMINAL_VELOCITY = Skill("TERMINAL VELOCITY", Intelligence, "Level 1: Increased projectile velocity and lock-on range for 10 sec, after neutralizing an enemy with a Smart Weapon. Stacks 3 times. New stacks reset duration. All stacks are removed when duration ends.")
TARGETING_PRISM = Skill("TARGETING PRISM", Intelligence, "Level 1: Enables multiple target locks when aiming, and increases the number of simultaneous targets for all Smart weapons by 1.")
# ROW 4

QUEUE_MASTERY = Skill("QUEUE MASTERY", Intelligence, "Level 1: +1 quickhack queue size The last quickhack to fill a queue has -50% RAM cost and locks the queue until all quickhacks have uploaded. +15% damage against enemies with a locked queue.")
SPILLOVER = Skill("SPILLOVER", Intelligence, "Level 1: When Overclock is active: +50% Chance for quickhands to spread to an additional target.")
SMART_SYNERGY = Skill("SMART SYNERGY", Intelligence, "Level 1: When Overclock is active, Smart Weapons gain: Instant Target Lock +25% Damage if the enemy is affected by a quickhack")






Intelligence_Levels = [
    [QUEUE_MASTERY], [SPILLOVER], [SMART_SYNERGY],
    [QUEUE_ACCELERATION, FINISHER_LIVE_WIRE, QUEUE_PRIORITIZATION, QUEUE_HACK_ROOT], [BLOOD_DAEMON], [TARGET_LOCK_TRANSFER, TERMINAL_VELOCITY, TARGETING_PRISM],
    [HACK_QUEUE, FEEDBACK_LOOP, DATA_RECYCLER, COPY_PASTE, COUNTER_A_HACK], [EMBEDDED_EXPLOIT, SHADOWRUNNER, ICEPICK, SYSTEM_OVERWHELM, SPECULATION], [SIPHON], [RECIRCULATION], [ACQUISITION_SPECIALIST, PRECISION_SUBROUTINES, NO_ESCAPE],
    [CARHACKER], [OPTIMIZATION, PROXIMATE_PROPAGATION, ENCRYPTION, SUBORDINATION], [EYE_IN_THE_SKY, FORCEKILL_CYPHER, WARNING_EXPLOSION_HAZARD]
    # [DEADEYE, CALIFORNIA_REAPER, HIGH_NOON, LONG_SHOT, QUICK_DRAW], [NINJUTSU, SHINOBI_SPRINT, CREEPING_DEATH, SERPENTINE, VANISHING_ACT], [JUGGLER, SLEIGHT_OF_HAND, FINISHER_ACT_OF_MERCY, PAY_IT_FORWARD, POUNCE],  # row 3
    # [FOCUS, NO_SWEAT, RINSE_AND_RELOAD, PULL, HEAD_TO_HEAD, DEEP_BREATH], [SCORPION_STING, PARASITE, NEUROTOXIN, ACCELERATED_TOXIN_ABSORPTION, CORROSION], # row 2 
    # [ROAD_WARRIOR], [FELINE_FOOTWORK, BLIND_SPOT, SMALL_TARGET, UNEXPOSED], [KILLER_INSTINCT, QUICK_GETAWAY, GAG_ORDER] # row 1
]
