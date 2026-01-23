# **SwypePads Master Configuration Library**

**Version:** 1.0

**Generated Date:** December 04, 2025

**Total Presets:** 33 Specific Games + 8 Generic Starter Kits

## **1. Project Progress Tracker**

| Genre | Sub-Genre | Game Title | Status |  
| FPS | Standard / Looter | Cyberpunk 2077 | ✅ READY |  
| | | Destiny 2 | ✅ READY |  
| | | Call of Duty: Warzone | ✅ READY |  
| | Tactical / Sim | Rainbow Six: Siege | ✅ READY |  
| | Boomer / Arena | Ultrakill | ✅ READY |  
| | | Doom Eternal | ✅ READY |  
| SPORTS | Team Sports | EA Sports FC 24 | ✅ READY |  
| | | NBA 2K24 | ✅ READY |  
| | | Madden NFL 24 | ✅ READY |  
| TPS | Action RPG | The Witcher 3 | ✅ READY |  
| | Souls-Like | Elden Ring | ✅ READY |  
| | | Sekiro: Shadows Die Twice | ✅ READY |  
| | Hybrid / Open World | Grand Theft Auto V | ✅ READY |  
| | | Warframe | ✅ READY |  
| | | Fortnite | ✅ READY |  
| RACER | Open World / Sim-Cade | Forza Horizon 5 | ✅ READY |  
| | | The Crew Motorfest | ✅ READY |  
| | Arcade / Kart | Need for Speed Unbound | ✅ READY |  
| | | Mario Kart 8 Deluxe | ✅ READY |  
| | Sim | Art of Rally | ✅ READY |  
| | | F1 23 | ✅ READY |  
| STRATEGY | CRPG | Baldur's Gate 3 | ✅ READY |  
| | 4X / RTS | Civilization VI | ✅ READY |  
| | Deckbuilder | Slay the Spire | ✅ READY |  
| SIDESCROLL | Metroidvania | Hollow Knight | ✅ READY |  
| | Action Roguelite | Dead Cells | ✅ READY |  
| | Precision | Celeste | ✅ READY |  
| FIGHTING | 3D Fighter | Tekken 8 | ✅ READY |  
| | 2D Fighter | Mortal Kombat 1 | ✅ READY |  
| | | Street Fighter 6 | ✅ READY |  
| MMORPG | Tab-Target | Final Fantasy XIV | ✅ READY |  
| | Action MMO | Elder Scrolls Online | ✅ READY |  
| | | Black Desert Online | ✅ READY |

## **2. Genre: First-Person Shooter (FPS)**

### **2.1 Cyberpunk 2077 (Standard / RPG)**

* **Logic:** Open World complexity. **L1 (Scan)** is a hold action for hacking. **L2 (Brake)** dual-mapped for driving.

{  
  "cyberpunk_console": {  
    "gameName": "Cyberpunk 2077",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Scan (Hold)", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim / Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Crouch / Skip", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Grenade", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Shoot / Gas", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Melee", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Reload / Interact", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **2.2 Destiny 2 (Looter Shooter)**

* **Logic:** Bungie layout. **R1 (Melee)** is on bumper for quick access. **L4 (Class Ability)** mapped to B/Circle.

{  
  "destiny2_console": {  
    "gameName": "Destiny 2",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Grenade", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Crouch / Ability", "timing": "tap_or_hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Melee", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Reload", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "CHARACTER" } ]  
    }  
  }  
}

### **2.3 Call of Duty: Warzone (Battle Royale)**

* **Logic:** **L4 (Armor)** held while moving. **R3 (Slide)** mapped to stick click for slide-canceling.

{  
  "warzone_console": {  
    "gameName": "Call of Duty: Warzone",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Tactical", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Armor Plate", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Lethal", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Slide / Crouch", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Reload", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_HatUp", "value": "InputActionValue_HatUp", "label": "PING" } ]  
    }  
  }  
}

### **2.4 Rainbow Six: Siege (Tactical Sim)**

* **Logic:** **L3/R3 (Lean)** replaces Sprint/Jump. Leaning is core. **L4 (Scan)** used for cameras.

{  
  "r6siege_console": {  
    "gameName": "Rainbow Six: Siege",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Gadget 2", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint / Lean L", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Scan / Swap", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Primary Gadget", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Melee / Lean R", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Reload", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **2.5 Ultrakill (Retro / Arena)**

* **Logic:** No ADS. **L2 (Slide)** for movement. **R1 (Parry)** for bullet punching.

{  
  "ultrakill_console": {  
    "gameName": "Ultrakill",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Whiplash", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Slide / Slam", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Dash", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Swap Variant", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Punch / Parry", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Alt Fire", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **2.6 Doom Eternal (Arena / Boomer)**

* **Logic:** **L3 (Dash)** for constant movement. **R1 (Weapon Wheel)**.

{  
  "doometernal_console": {  
    "gameName": "Doom Eternal",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Grenade", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Weapon Mod", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Dash", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Flame Belch", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Weapon Wheel", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Glory Kill", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Chainsaw", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

## **3. Genre: Sports**

### **3.1 EA Sports FC 24 (Football)**

* **Logic:** **R1 (Finesse)** modifier. **L3 (Move GK)**.

{  
  "fc24_console": {  
    "gameName": "EA Sports FC 24",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Run / Chip", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Jockey", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Move GK", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Through Ball", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Finesse", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Sprint", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Shoot / Tackle", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Pass", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **3.2 NBA 2K24 (Basketball)**

* **Logic:** **Right Stick (Pro Stick)** critical for dribbling. **L2 (Intense D)**.

{  
  "nba2k24_console": {  
    "gameName": "NBA 2K24",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Call Play", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Intense-D", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Values", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Block / Reb", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Icon Pass", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Sprint", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Shoot / Steal", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Pass", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **3.3 Madden NFL 24 (American Football)**

* **Logic:** Face buttons map to Receivers. **L4 (Hot Route)**.

{  
  "madden24_console": {  
    "gameName": "Madden NFL 24",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Def Assist", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Strafe", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Player Lock", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Catch / Hot Route", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Protect Ball", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Sprint", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Dive / Playmaker", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Snap / Stiff Arm", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

## **4. Genre: Third-Person Shooter (TPS)**

### **4.1 The Witcher 3 (Action RPG)**

* **Logic:** **R2 (Cast Sign)** for magic flow. **L3 (Dodge)** on stick click for agility.

{  
  "witcher3_console": {  
    "gameName": "The Witcher 3",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Sign Menu", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Parry / Senses", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Dodge / Jump", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Call Horse", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Bombs", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Cast Sign", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Fast Attack", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Strong Attack", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **4.2 Elden Ring (Souls-Like)**

* **Logic:** **R2 (Light Attack)** remapped to RB for accessibility. **L2 (Dodge)** for reflex survival.

{  
  "eldenring_console": {  
    "gameName": "Elden Ring",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Guard", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Dodge / Sprint", "timing": "tap_or_hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Skill (Ash)", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Heavy Attack", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Light Attack", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Lock On", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Use Item", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **4.3 Sekiro: Shadows Die Twice (Parry Focus)**

* **Logic:** **L1 (Deflect)** prioritized. **R2 (Prosthetic)** for charged tools.

{  
  "sekiro_console": {  
    "gameName": "Sekiro: Shadows Die Twice",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Deflect / Guard", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Grapple Hook", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Crouch", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_HatUp", "label": "Use Item", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Attack", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Prosthetic", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Dodge", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **4.4 Grand Theft Auto V (Hybrid)**

* **Logic:** **L3 (Sprint)** mapped to X (A) for tap-run. **L1 (Weapon)** hold for wheel.

{  
  "gtav_console": {  
    "gameName": "Grand Theft Auto V",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Weapon Wheel", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim / Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Sprint / Handbrake", "timing": "tap_or_hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_HatUp", "label": "Phone", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Cover", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Shoot / Gas", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Look Behind", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Reload / Punch", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **4.5 Warframe (Hybrid / Ninja)**

* **Logic:** **L1 (Crouch) + R3 (Jump)** enables Bullet Jump combo while aiming. **R1 (Melee)**.

{  
  "warframe_console": {  
    "gameName": "Warframe",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Crouch / Slide", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim / Glide", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_HatDown", "label": "Gear Wheel", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Melee", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Interact / Reload", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **4.6 Fortnite (Builder Royale)**

* **Logic:** **R4 (Switch Mode)** to toggle Build/Combat. Builder Pro mappings on shoulders.

{  
  "fortnite_console": {  
    "gameName": "Fortnite",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Prev Weapon / Roof", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim / Stair", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Pickaxe", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Next Weapon / Floor", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire / Wall", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "SWITCH MODE / Edit", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

## **5. Genre: Racer**

### **5.1 Forza Horizon 5 (Sim-Cade)**

* **Logic:** **R3 (Rewind)** mapped to Triangle. **L4 (Clutch)** for manual users.

{  
  "forza_console": {  
    "gameName": "Forza Horizon 5",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Downshift", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Handbrake", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Clutch", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Upshift", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Gas", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Rewind", "timing": "hold" },  
        "R4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Anna / Link", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **5.2 Need for Speed Unbound (Arcade)**

* **Logic:** **R1 (Nitrous)** moved for holding while steering. **L1 (Handbrake)** for drifting.

{  
  "nfs_unbound_console": {  
    "gameName": "Need for Speed Unbound",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Handbrake", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Engine Off", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Downshift", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Nitrous", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Gas", "timing": "hold" },  
        "R3": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "Photo", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Upshift", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **5.3 The Crew Motorfest (Open World)**

* **Logic:** **L1 (Nitrous)** held constantly. **R1 (Handbrake)** for drifts.

{  
  "crewmotorfest_console": {  
    "gameName": "The Crew Motorfest",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Nitrous", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Horn", "timing": "tap" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "Chat", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Handbrake", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Gas", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Back on Track", "timing": "hold" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "View", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **5.4 Mario Kart 8 Deluxe (Kart)**

* **Logic:** **R2 (Gas)** remapped from A for comfort. **L1 (Item)** for defense holding.

{  
  "mariokart_console": {  
    "gameName": "Mario Kart 8 Deluxe",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Item / Defend", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "Smart Steering", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Horn", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Drift / Hop", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Accelerate", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Look Behind", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "Pause", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **5.5 Art of Rally (Isometric Sim)**

* **Logic:** **L1 (Clutch)** for clutch kicking. **R1 (Recover)** for respawn.

{  
  "artofrally_console": {  
    "gameName": "Art of Rally",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Clutch", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Handbrake", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Downshift", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Recover", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Gas", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Horn", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Upshift", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **5.6 F1 23 (Sim)**

* **Logic:** **L1/R1 (Gears)** manual. **L4 (DRS)** toggle. **R3 (Overtake)** battery hold.

{  
  "f123_console": {  
    "gameName": "F1 23",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Gear Down", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Clutch / Handbrake", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "DRS", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Gear Up", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Accelerate", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Overtake (ERS)", "timing": "hold" },  
        "R4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatRight", "label": "MFD", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

## **6. Genre: Strategy**

### **6.1 Baldur's Gate 3 (CRPG)**

* **Logic:** **R2 (Radial)** opens menus. **L2 (Party)** manages team.

{  
  "bg3_console": {  
    "gameName": "Baldur's Gate 3",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Prev Char", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Party Panel", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Interact", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "End Turn / Jump", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Next Char", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Radial Menu", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Context Menu", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Cancel / Back", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **6.2 Civilization VI (4X)**

* **Logic:** **R1 (Next Turn)** prioritized. **L3 (Details)** for info.

{  
  "civ6_console": {  
    "gameName": "Civilization VI",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Prev Unit", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Back / Cancel", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "City Details", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Unit Action", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Next Turn", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Select / Move", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRightThumb", "label": "Encyclopedia", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Next Unit", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **6.3 Slay the Spire (Deckbuilder)**

* **Logic:** **R1/L1 (Decks)** for pile viewing. **R3 (End Turn)** hold safety.

{  
  "slaythespire_console": {  
    "gameName": "Slay the Spire",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Discard Pile", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Back / Cancel", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Potion", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonSelect", "label": "Map", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Draw Pile", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Confirm", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "End Turn", "timing": "hold" },  
        "R4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "Relics", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "SETTINGS" } ]  
    }  
  }  
}

## **7. Genre: Sidescroller**

### **7.1 Hollow Knight (Metroidvania)**

* **Logic:** **L2 (Super Dash)** charge. **L4 (Focus)** heal hold.

{  
  "hollowknight_console": {  
    "gameName": "Hollow Knight",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Quick Map", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Super Dash", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Focus / Heal", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Quick Cast", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Dash", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Attack", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Dream Nail", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "INVENTORY" } ]  
    }  
  }  
}

### **7.2 Dead Cells (Roguelite)**

* **Logic:** **R2/R3** for weapon thumb-rolling. **L1/R1** skills.

{  
  "deadcells_console": {  
    "gameName": "Dead Cells",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Left Skill", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Roll", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Heal", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Right Skill", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Weapon 1", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Weapon 2", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Interact", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **7.3 Celeste (Precision)**

* **Logic:** **L2 (Grab)** hold separation for climbing.

{  
  "celeste_console": {  
    "gameName": "Celeste",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Talk", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Grab / Climb", "timing": "hold" },  
        "L3": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Look Down", "timing": "hold" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "Look Up", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Dash (Alt)", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Dash", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Journal", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

## **8. Genre: Fighting**

### **8.1 Tekken 8 (3D)**

* **Logic:** Limbs on Face Buttons. **R2 (Rage)**.

{  
  "tekken8_console": {  
    "gameName": "Tekken 8",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Special Style", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Grab", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Left Kick", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Right Kick", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Heat Burst", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Rage Art", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Left Punch", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Right Punch", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **8.2 Mortal Kombat 1 (2D)**

* **Logic:** **R2 (Block)** essential. **R1 (Kameo)**.

{  
  "mk1_console": {  
    "gameName": "Mortal Kombat 1",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_HatDragged" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Throw", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Flip Stance", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Front Kick", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Back Kick", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Kameo Assist", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Block / Amp", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Front Punch", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Back Punch", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **8.3 Street Fighter 6 (2D)**

* **Logic:** Modern Layout. **R2 (Assist)** auto-combo hold.

{  
  "sf6_console": {  
    "gameName": "Street Fighter 6",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_HatDragged" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Drive Impact", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Parry", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Light Attack", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Medium Attack", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Heavy Attack", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Assist (Auto)", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Special Move", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Throw", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

## **9. Genre: MMORPG**

### **9.1 Final Fantasy XIV (Tab-Target)**

* **Logic:** **L2/R2** are modifiers for Cross Hotbar.

{  
  "ffxiv_console": {  
    "gameName": "Final Fantasy XIV",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Tab Target", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "XHB Left", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Map / Action", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Switch Hotbar", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "XHB Right", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Confirm", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Cancel", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **9.2 Elder Scrolls Online (Action MMO)**

* **Logic:** **L2 (Block)** active defense. **L1+R1** Ultimate (on L1).

{  
  "eso_console": {  
    "gameName": "Elder Scrolls Online",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Skill 4", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Block", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "tap" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Swap Weapon", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Skill 5", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Attack", "timing": "tap_or_hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Skill 1", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **9.3 Black Desert Online (Action MMO)**

* **Logic:** **R2 (Shift)** modifier for combos.

{  
  "bdo_console": {  
    "gameName": "Black Desert Online",  
    "triggers": {  
      "special": {  
        "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" },  
        "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" },  
        "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" }  
      },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Sub-Weapon", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Skill Mod 1", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Potion", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Main Attack", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Skill Mod 2 (Shift)", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Interact", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

## **10. Generic "Starter Kit" Presets**

### **10.1 Generic FPS**

{  
  "default_fps": {  
    "gameName": "Generic FPS",  
    "description": "Universal Shooter. L2 Aim, R2 Fire. L3 Sprint. R3 Jump.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Grenade", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Aim", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Crouch", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Melee", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Fire", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Reload", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **10.2 Generic TPS**

{  
  "default_tps": {  
    "gameName": "Generic Action",  
    "description": "Modern Action. R1/R2 Attack. L2 Block/Aim.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Skill", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Block / Aim", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "hold" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Heal", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Light Attack", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Heavy Attack", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump / Dodge", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Interact", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **10.3 Generic Racer**

{  
  "default_racer": {  
    "gameName": "Generic Racer",  
    "description": "Universal Racing. R2 Gas, L2 Brake. R1 Handbrake.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Boost", "timing": "hold" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Brake", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Shift Down", "timing": "tap" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Reset", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Handbrake", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Gas", "timing": "hold" },  
        "R3": { "type": "InputActionType_Hat", "value": "InputActionValue_HatUp", "label": "View", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Rewind", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **10.4 Generic Sports**

{  
  "default_sports": {  
    "gameName": "Generic Sports",  
    "description": "Universal Sports. R2 Sprint (Hold). L2 Defense Mod.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Modifier 1", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Defense Mod", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Triangle Action", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Square Action", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Modifier 2", "timing": "hold" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Sprint", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Circle Action", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Cross Action", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **10.5 Generic Strategy**

{  
  "default_strategy": {  
    "gameName": "Generic Strategy",  
    "description": "Menu & Turn-Based. R2 Select (A). L2 Back (B).",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Prev Tab", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Back / Cancel", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Info", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Context", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Next Tab", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Select / Confirm", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Alt Action", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "Menu", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonSelect", "label": "MAP" } ]  
    }  
  }  
}

### **10.6 Generic Fighting**

{  
  "default_fighting": {  
    "gameName": "Generic Fighter",  
    "description": "Arcade Layout. Face Buttons on Bottom. D-Pad Movement.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_HatDragged" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Assist / L1", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Super / L2", "timing": "tap" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Kick Low", "timing": "tap" },  
        "L4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Kick High", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Grab / R1", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Block / R2", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Punch Low", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Punch High", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}

### **10.7 Generic MMORPG**

{  
  "default_mmo": {  
    "gameName": "Generic MMORPG",  
    "description": "Cross Hotbar. Hold L2/R2 to activate Spell Sets.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Tab Target", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Set 1 Mod (Hold)", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLeftThumb", "label": "Sprint", "timing": "tap" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Map", "timing": "tap" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Switch Set", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Set 2 Mod (Hold)", "timing": "hold" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Confirm / A", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonB", "label": "Cancel / B", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "MENU" } ]  
    }  
  }  
}

### **10.8 Generic Sidescroller**

{  
  "default_platformer": {  
    "gameName": "Generic Sidescroller",  
    "description": "2D Precision. Jump on L3 (Left Hand) to free Right Hand.",  
    "triggers": {  
      "special": { "leftDrag": { "enabled": true, "type": "InputActionType_PadLeftStick" }, "rightDrag": { "enabled": true, "type": "InputActionType_PadRightStick" }, "rightTaphold": { "enabled": true, "type": "InputActionType_CircularMenu" } },  
      "pad": {  
        "L1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLB", "label": "Inventory", "timing": "tap" },  
        "L2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonLTrigger", "label": "Skill", "timing": "hold" },  
        "L3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonA", "label": "Jump", "timing": "tap" },  
        "L4": { "type": "InputActionType_Hat", "value": "InputActionValue_HatDown", "label": "Crouch", "timing": "hold" },  
        "R1": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRB", "label": "Cast", "timing": "tap" },  
        "R2": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonRTrigger", "label": "Dash", "timing": "tap" },  
        "R3": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonX", "label": "Attack", "timing": "tap" },  
        "R4": { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonY", "label": "Interact", "timing": "tap" }  
      },  
      "menu": [ { "type": "InputActionType_PadKey", "value": "InputActionValue_PadButtonStart", "label": "PAUSE" } ]  
    }  
  }  
}
