# Declare characters used by this game. The color argument colorizes the
# name of the character.
define e = Character("Narrator", who_color="#FFBF00") 
define j = Character("Mr. Juan", who_color="#FFBF00") 
define f = Character("Ferdinand Magellan", who_color="#FFBF00") 
define r = Character("Rajah Kolambu", who_color="#FFBF00") 
define p = Character("Fr. Pedro De Valderrama", who_color="#FFBF00") 
define priest = Character("Priest")
define gomez = Character("Fr. Gomez")
define burgos = Character("Fr. Burgos")
define zamora = Character("Fr. Zamora")
define rizal = Character("José Rizal")
define liga = Character("La Liga Filipina Member")
define kkk = Character("Katipunan Member")


# ============================================================
# Puzzle Logic (Python side)
# ============================================================
init python:
    # Define puzzle slots (targets) - unchanged
    puzzle_slots = [
        {"name": "slot1", "x": 400, "y": 235},
        {"name": "slot2", "x": 654, "y": 193},
        {"name": "slot3", "x": 410, "y": 417},
        {"name": "slot4", "x": 672, "y": 314},
        {"name": "slot5", "x": 636, "y": 506},
        {"name": "slot6", "x": 395, "y": 694},
        {"name": "slot7", "x": 380, "y": 757},
        {"name": "slot8", "x": 679, "y": 681},
        {"name": "slot9", "x": 670, "y": 853},

    ]

    # Define puzzle pieces (draggable objects) - unchanged
    puzzle_pieces = [
        {"name": "piece1", "image": "Layer1.png", "slot": "slot1"},
        {"name": "piece2", "image": "Layer2.png", "slot": "slot2"},
        {"name": "piece3", "image": "Layer3.png", "slot": "slot3"},
        {"name": "piece4", "image": "Layer4.png", "slot": "slot4"},
        {"name": "piece5", "image": "Layer5.png", "slot": "slot5"},
        {"name": "piece6", "image": "Layer6.png", "slot": "slot6"},
        {"name": "piece7", "image": "Layer7.png", "slot": "slot7"},
        {"name": "piece8", "image": "Layer8.png", "slot": "slot8"},
        {"name": "piece9", "image": "Layer9.png", "slot": "slot9"},

    ]

    # Check if all pieces are correctly placed
    def puzzle_solved():
        for d in renpy.store.draggables:
            if d.drag_name != d.drop_target:
                return False
        return True


# ============================================================
# Puzzle Screen
# ============================================================
screen puzzle_game():
    modal True
    add "images/pieces/SpanishMGtemplate.png"

    frame:
        #xalign 0.5
        #yalign 0.5
        xpos 239
        ypos 90
        #has fixed

        draggroup:
            id "puzzle"

            # Slots on left side
            for s in puzzle_slots:
                drag:
                    drag_name s["name"]
                    #child Solid("#4448", xysize=(576,864))
                    droppable True
                    draggable False
                    #xpos s["x"] ypos s["y"]

            # Pieces on right side (inside red box area)
            # Adjust xpos and ypos to match your image (e.g., x ~ 1000, y increments)
            $ start_x = 900
            $ start_y = 35
            $ gap = 35
            for i, p in enumerate(puzzle_pieces):
                drag:
                    drag_name p["slot"]
                    child Image(p["image"])
                    droppable False
                    draggable True
                    xpos start_x + (i * gap)
                    ypos start_y + (i * gap)
                    


# ============================================================
# Game Story Start
# ============================================================
label start:
    e "Welcome to Kasaysayan! A game designed to make learning Philippine history fun and engaging."

    # Custom gender selection screen using image buttons
    show male at left
    show female at right
    e "Please choose your gender:"
    menu:
        "Male":
            hide female
            jump choice_male
        "Female":
            hide male
            jump choice_female

    label choice_male:
        "You chose male."
        hide male
        jump name_input1

    label choice_female:
        "You chose female."
        hide female
        jump name_input2

    # Define the character with the user-defined name
    define pov = Character("[povname]", dynamic=True, who_color="#FFBF00")

label name_input1:
    show bg_classroom
    show male_half at left

    default povname = "Alex"
    $ povname = renpy.input("Please enter your character name: ", length=32)
    $ povname = povname.strip()

    # Dialogue
    pov "Hello [povname]!"
    e "Nice to meet you, [povname]! Are you ready to explore?"
    jump intro1

label name_input2:
    show bg_classroom
    show female_half at left

    $ povname = renpy.input("Please enter your character name: ", length=32)
    $ povname = povname.strip()
    if not povname:
        $ povname = "Alex"

    # Dialogue
    pov "Hello [povname]!"
    e "Nice to meet you, [povname]! Are you ready to explore?"
    jump intro2

label intro1:
    hide male_half 
    e "As the school bell rings, signaling the start of another history class, you slump in your seat, dreading the hours ahead."
    e "History has always felt like a tedious collection of dates and events, a subject that seems far removed from your everyday life."
    e "You glance around the classroom, noticing your classmates' disinterest mirrored in your own."
    e "Just as you begin to zone out, the door swings open, and in walks Mr. Juan, your history teacher, with an air of enthusiasm that seems almost contagious."
    show g_juan
    j "Good morning, class!"
    e "Mr. Juan exclaims, his voice brimming with energy."
    j "Today, we're going to embark on a journey through time!"
    hide g_juan
    e "You roll your eyes, thinking about how this will be just another lecture filled with names and dates."
    e "But Mr. Juan has a secret—one that he’s about to reveal. With a knowing smile, he leans closer to the class and says,"           
    show g_juan_half at left
    j "What if I told you that history isn’t just something to read about in books? What if you could actually experience it?"
    hide g_juan_half
    e "Before you can respond, he raises his hand, and a shimmering portal begins to form in the center of the classroom."
    e "The air crackles with energy, and your heart races with a mix of excitement and disbelief."
    show g_juan
    j "Step through this portal, and you’ll find yourself in the past, living the history you’ve only read about. Are you ready to see what it was really like?"
    hide g_juan
    e "Intrigued despite yourself, you feel a pull toward the portal."
    e "The thought of experiencing history firsthand is too tempting to resist."
    e "With a deep breath, you take a step forward, and in an instant, the classroom fades away."
    jump SpanishChap1male

label intro2:
    hide female_half 
    e "As the school bell rings, signaling the start of another history class, you slump in your seat, dreading the hours ahead."
    e "History has always felt like a tedious collection of dates and events, a subject that seems far removed from your everyday life."
    e "You glance around the classroom, noticing your classmates' disinterest mirrored in your own."
    e "Just as you begin to zone out, the door swings open, and in walks Mr. Juan, your history teacher, with an air of enthusiasm that seems almost contagious."
    show g_juan
    j "Good morning, class!"
    e "Mr. Juan exclaims, his voice brimming with energy."
    j "Today, we're going to embark on a journey through time!"
    hide g_juan
    e "You roll your eyes, thinking about how this will be just another lecture filled with names and dates."
    e "But Mr. Juan has a secret—one that he’s about to reveal."
    e "With a knowing smile, he leans closer to the class and says,"
    show g_juan_half at left
    j "What if I told you that history isn’t just something to read about in books? What if you could actually experience it?"
    hide g_juan_half
    e "Before you can respond, he raises his hand, and a shimmering portal begins to form in the center of the classroom."
    e "The air crackles with energy, and your heart races with a mix of excitement and disbelief."
    show g_juan
    j "Step through this portal, and you’ll find yourself in the past, living the history you’ve only read about. Are you ready to see what it was really like?"
    hide g_juan
    e "Intrigued despite yourself, you feel a pull toward the portal."
    e "The thought of experiencing history firsthand is too tempting to resist."
    e "With a deep breath, you take a step forward, and in an instant, the classroom fades away."
    jump SpanishChap1female

############################################################
# CHAPTER 1 – The Arrival of Magellan
############################################################
label SpanishChap1male:
    
    scene bg_beach

    play sound "audio/Wave.mp3" volume 0.5

    e "The PLAYER wakes up in a groggy state, laying on the sand while trying to recollect themselves. "

    show male
    pov"Mmm… Wh- What the… S-sand? B-Breeze? "
    pov"Ughhh… Am I on a… Beach??? "
    pov"How did I get here? Wasn’t I in class or something?"
    pov"And what am I wearing? What is this? "
    pov"What the hell is going on???"
    pov"Wait… I think I heared someone… "
    pov"Hold on… Is that… That’s that guy from my history class! Majealous or whatever… "
    hide male

    show g_juan
    j "Now, you have a choice to make."
    j "You can either approach Magellan and his crew to learn more about their intentions, or you can stay back and observe the reactions of the local leaders."
    j "What will you do?"
    
    menu:
        "Stay & Observe":
            jump staym
        "Approach the foreigner":
            jump approachm

label approachm:
    hide g_juan
    show magellan
    f "Ahh. New lands. Ripe with potential! "
    hide magellan
    pov "Hey, umm, this might sound crazy. But aren’t you Majealous? The guy from our textbooks? "
    show magellan
    f "Ahh. Our first local. I am surprised you ALMOST knew my name! "
    f "I am Ferdinand Magellan, I seek to navigate the world in the name of The King of Spain. Who are you? "
    hide magellan
    show male
    pov " Oh right, Magellan, sorry, I really suck at memorizing. I’m [povname] "
    pov "But wow, I can’t believe I am meeting THE guy from my textbooks. "
    hide male
    show magellan
    f "How peculiar. I am sure to make a name for myself after this voyage. But I did not foresee to gain popularity this early from writing. "
    f "And from a local in distant landsn no less. "
    hide magellan
    show male
    pov "Trust me, we don’t even hear the end of you. We learn about you almost every school year."
    hide male
    show magellan
    f "Come with me, fellow [povname]. Help us guide through these lands. "
    hide magellan
    show male
    pov "Oh… about that. I’m not really from around here. "
    hide male
    e "Rustling bushes behind the beach’s treeline startles MAGELLAN "
    show magellan
    f " Who goes there? Reveal yourself at once!"
    hide magellan
    e "A figure approaches, a LOCAL CHIEFTAIN named RAJAH KOLAMBU, eager to communicate with the FOREIGNER. "
    show rk
    r " Curious… You are not from these lands. Your skin is bright like sand."
    r "Where are you from, traveller?"
    hide rk
    show magellan
    f "I am Ferdinand Magellan, I am an Explorer from Spain, a far off land in a world called Europa."
    hide magellan
    show rk
    r "I am Rajah Kolambu, King of these lands. What is your purpose here, Ferdinand of Spain? "
    hide rk
    show magellan
    f "I seek no quarrel with you, King Kolambu. We are simply explorers from distant lands."
    f "With your permission, King Kolambu, may we set camp in your territory to rest from our travels?"
    hide magellan
    show rk
    r "Hmm… You may rest. My men will be observing from afar. "
    r " But know this, Ferdinand of Spain. Do anything to upset me, you and your men will never leave this island alive. "
    hide rk
    show magellan
    f "Understood, your highness. Men! Set up camp! The King has graced us with a long-needed rest! "
    hide magellan
    show male
    pov "This is crazy. Dream or not, I’m seeing this through! "
    hide male
    show magellan
    f " An eager adventurer too, I see. You and I will get along just well young [povname]. "
    hide magellan
    jump SpanishChap2m

label staym:
    hide g_juan
    e "PLAYER hides behind the bushes and EAVESDROPS on the conversation between the LOCAL CHIEFTAIN and the FOREIGNER. "
    f "Ahh. New lands. Ripe with potential! "
    f "Who goes there? Reveal yourself at once!"
    e "A figure approaches, a LOCAL CHIEFTAIN named RAJAH KOLAMBU, eager to communicate with the FOREIGNER. "
    r "Curious… You are not from these lands. Your skin is bright like sand."
    r "Where are you from, traveler?"
    f "I am Ferdinand Magellan, I seek to navigate the world in the name of The King of Spain. Who are you? "
    r "I am Rajah Kolambu, King of these lands. What is your purpose here, Ferdinand of Spain? "
    f "I seek no quarrel with you, King Kolambu. We are simply explorers from distant lands."
    f "With your permission, King Kolambu, may we set camp in your territory to rest from our travels?"
    r "Hmm… You may rest. My men will be observing from afar. "
    r " But know this, Ferdinand of Spain. Do anything to upset me, you and your men will never leave this island alive. "
    f "Understood, your highness. Men! Set up camp! The King has graced us with a long-needed rest! "
    e "PLAYER, hiding behind the bushes, whispers under his breath. "
    show male
    pov "Oh. My. God. Am I… Did I travel back into the past? "
    pov "No, this has to be a dream, right? But why does this feel so real? "
    hide male
    jump SpanishChap2m

label SpanishChap1female:
    play sound "audio/Wave.mp3" volume 0.5
    scene bg_beach
    e "The PLAYER wakes up in a groggy state, laying on the sand while trying to recollect themselves. "

    show female
    pov"Mmm… Wh- What the… S-sand? B-Breeze? "
    pov"Ughhh… Am I on a… Beach??? "
    pov"How did I get here? Wasn’t I in class or something?"
    pov"And what am I wearing? What is this? "
    pov"What the hell is going on???"
    pov"Wait… I think I heared someone… "
    pov"Hold on… Is that… That’s that guy from my history class! Majealous or whatever… "
    hide female
    show g_juan
    j "Now, you have a choice to make."
    j "You can either approach Magellan and his crew to learn more about their intentions, or you can stay back and observe the reactions of the local leaders."
    j "What will you do?"
    menu:
        "Stay & Observe":
            jump stayf
        "Approach the foreigner":
            jump approachf


label approachf:
    hide g_juan
    f "Ahh. New lands. Ripe with potential! "
    show female
    pov "Hey, umm, this might sound crazy. But aren’t you Majealous? The guy from our textbooks? "
    hide female
    f "Ahh. Our first local. I am surprised you ALMOST knew my name! "
    f "I am Ferdinand Magellan, I seek to navigate the world in the name of The King of Spain. Who are you? "
    show female
    pov " Oh right, Magellan, sorry, I really suck at memorizing. I’m [povname] "
    pov "But wow, I can’t believe I am meeting THE guy from my textbooks. "
    hide female
    f "How peculiar. I am sure to make a name for myself after this voyage. But I did not foresee to gain popularity this early from writing. "
    f "And from a local in distant lands no less. "
    show female
    pov "Trust me, we don’t even hear the end of you. We learn about you almost every school year."
    hide female
    f "Come with me, fellow [povname]. Help us guide through these lands. "
    show female
    pov "Oh… about that. I’m not really from around here. "
    hide female
    e "Rustling bushes behind the beach’s treeline startles MAGELLAN "
    f " Who goes there? Reveal yourself at once!"
    e "A figure approaches, a LOCAL CHIEFTAIN named RAJAH KOLAMBU, eager to communicate with the FOREIGNER. "
    r " Curious… You are not from these lands. Your skin is bright like sand."
    r "Where are you from, traveller?"
    f "I am Ferdinand Magellan, I am an Explorer from Spain, a far off land in a world called Europa."
    r "I am Rajah Kolambu, King of these lands. What is your purpose here, Ferdinand of Spain? "
    f "I seek no quarrel with you, King Kolambu. We are simply explorers from distant lands."
    f "With your permission, King Kolambu, may we set camp in your territory to rest from our travels?"
    r "Hmm… You may rest. My men will be observing from afar. "
    r " But know this, Ferdinand of Spain. Do anything to upset me, you and your men will never leave this island alive. "
    f "Understood, your highness. Men! Set up camp! The King has graced us with a long-needed rest! "
    show female
    pov "This is crazy. Dream or not, I’m seeing this through! "
    hide female
    f " An eager adventurer too, I see. You and I will get along just well young [povname]. "
    jump SpanishChap2f

label stayf:
    hide g_juan
    e "PLAYER hides behind the bushes and EAVESDROPS on the conversation between the LOCAL CHIEFTAIN and the FOREIGNER. "
    f "Ahh. New lands. Ripe with potential! "
    f "Who goes there? Reveal yourself at once!"
    e "A figure approaches, a LOCAL CHIEFTAIN named RAJAH KOLAMBU, eager to communicate with the FOREIGNER. "
    r "Curious… You are not from these lands. Your skin is bright like sand."
    r "Where are you from, traveler?"
    f "I am Ferdinand Magellan, I seek to navigate the world in the name of The King of Spain. Who are you? "
    r "I am Rajah Kolambu, King of these lands. What is your purpose here, Ferdinand of Spain? "
    f "I seek no quarrel with you, King Kolambu. We are simply explorers from distant lands."
    f "With your permission, King Kolambu, may we set camp in your territory to rest from our travels?"
    r "Hmm… You may rest. My men will be observing from afar. "
    r " But know this, Ferdinand of Spain. Do anything to upset me, you and your men will never leave this island alive. "
    f "Understood, your highness. Men! Set up camp! The King has graced us with a long-needed rest! "
    e "PLAYER, hiding behind the bushes, whispers under his breath. "
    show female
    pov "Oh. My. God. Am I… Did I travel back into the past? "
    pov "No, this has to be a dream, right? But why does this feel so real? "
    hide female

    jump SpanishChap2f

label mini_game1m:
    e "Welcome to the mini-game. Solve the puzzle to proceed to the next era."
    $ setup_puzzle()
    show screen puzzle_game
    jump puzzle_complete

label puzzle_complete:
    hide screen puzzle_game
    scene images/pieces/spanishmgshow.png with dissolve
    e "Congratulations! You completed the puzzle!"
    jump SpanishChap2f
 
label mini_game1f:
e "Welcome to minigame. Solve the puzzle to proceed to the next era."
jump SpanishChap2f

############################################################
# CHAPTER 2 – The First MASS
############################################################

label SpanishChap2f:
scene bg_fort
e "PLAYER attends the mass and stands in front of the priest. "
show female
pov "This must be when Christianity started in the Philippines. I always assumed we were all Christians from the start. "
hide female
p "Good graces to you all in attendance! "
p "Today is but a blessed day in the eyes of the Lord, for we have arrived in new and unexplored lands."
p "An opportunity to spread the gospel of the one true son of God. In no small part from our esteemed captain, Ferdinand Magellan!"
f "Thank you, Father. As you may know. The local chieftain, Rajah Kolambu and his men are in attendance with us today to observe our religious practice."
f "May you treat him and his men the same respect as any son of God."
r "You are welcome to preach as you please."
r "Once you are all finished here, may your shaman accompany us and speak more of this Jesus Christ you all worship."
r "A story worth telling our other neighboring tribes."
show female
pov "Get ready to eat bread and drink wine every Sunday I suppose."
hide female
e "The FIRST MASS continues and is finished with FR. VALDERRAMA accompanied by MAGELLAN and KOLAMBU to the other tribes to tell the stories of Jesus Christ. They return to commit to a SANDUGUAN."
r "My thanks to you, Father Valderrama. The son of god’s actions proved most respectable and is worthy of his worshippers."
r "May his endeavors be reminded to all his believers."
r "You might have even convinced some shamans in the other tribes to worship your religion as well."
p "It is always a privilege to spread the word of God. Thank you King Kolambu"
r "I believe it has been a pleasure to have met you, travelers. We shall be strong allies moving forward."
f "It is an honor, King Kolambu. The King of Spain extends his gratitude."
r "To solidify this alliance. We must commit- to a Sanduguan!"
show female
pov "Thank god we don’t do that anymore. Can’t stand the sight of blood."
hide female

scene bg_beach
e "FERDINAND MAGELLAN and RAJAH KOLAMBU stand amidst their men. Both slicing their palms until they drew blood. They both shook hands and certified their alliance. "
r "With this act, we are now more than strangers from far off lands."
r "We are now- brothers in arms! Rejoice!"
f "I am honored King Kolambu. I am  pleased that you have offered fealty- to the King of Spain!"
show female
pov "Gross."
pov " Wait... did he just say... feallty?"
hide female
jump SpanishChap3f

label SpanishChap2m:
scene bg_fort
e "PLAYER attends the mass and stands in front of the priest. "
show male
pov "This must be when Christianity started in the Philippines. I always assumed we were all Christians from the start. "
hide male
p "Good graces to you all in attendance! "
p "Today is but a blessed day in the eyes of the Lord, for we have arrived in new and unexplored lands."
p "An opportunity to spread the gospel of the one true son of God. In no small part from our esteemed captain, Ferdinand Magellan!"
f "Thank you, Father. As you may know. The local chieftain, Rajah Kolambu and his men are in attendance with us today to observe our religious practice."
f "May you treat him and his men the same respect as any son of God."
r "You are welcome to preach as you please."
r "Once you are all finished here, may your shaman accompany us and speak more of this Jesus Christ you all worship."
r "A story worth telling our other neighboring tribes."
show male
pov "Get ready to eat bread and drink wine every Sunday I suppose."
hide male
e "The FIRST MASS continues and is finished with FR. VALDERRAMA accompanied by MAGELLAN and KOLAMBU to the other tribes to tell the stories of Jesus Christ. They return to commit to a SANDUGUAN."
r "My thanks to you, Father Valderrama. The son of god’s actions proved most respectable and is worthy of his worshippers."
r "May his endeavors be reminded to all his believers."
r "You might have even convinced some shamans in the other tribes to worship your religion as well."
p "It is always a privilege to spread the word of God. Thank you King Kolambu"
r "I believe it has been a pleasure to have met you, travelers. We shall be strong allies moving forward."
f "It is an honor, King Kolambu. The King of Spain extends his gratitude."
r "To solidify this alliance. We must commit- to a Sanduguan!"
show male
pov "Thank god we don’t do that anymore. Can’t stand the sight of blood."
hide male 

scene bg_beach
e "FERDINAND MAGELLAN and RAJAH KOLAMBU stand amidst their men. Both slicing their palms until they drew blood. They both shook hands and certified their alliance. "
r "With this act, we are now more than strangers from far off lands."
r "We are now- brothers in arms! Rejoice!"
f "I am honored King Kolambu. I am  pleased that you have offered fealty- to the King of Spain!"
show male
pov "Gross."
pov " Wait... did he just say... fealty?"
hide male

jump SpanishChap3m
############################################################
# CHAPTER 3 – The Execution of Gomburza
############################################################

label SpanishChap3m:
    scene bg_prison
    show male
    pov "This must be the cell of GomBurZa. They were falsely accused of treason by the Spanish."
    hide male

    menu:
        "Stay quiet and observe":
            gomez "Ah, a visitor... Do not fear. We are at peace with our fate."
            gomez "Brothers, we remain steadfast. We have done nothing but defend the rights of our fellow priests."
            show male
            pov "Their faith is unshaken, even in the face of death."
            hide male
            jump SpanishChap3m_end

        "Approach and greet him":
            gomez "You are kind to acknowledge us in this dark hour."
            gomez "Remember this moment well. The truth cannot be silenced forever."
            show male
            pov "His words weigh heavy on my heart."
            hide male
            jump SpanishChap3m_end

label SpanishChap3m_end:
    show male
    pov "This must be the beginning of a spark that will awaken the nation..."
    hide male
    jump SpanishChap4m


label SpanishChap3f:
    scene bg_prison
    show female
    pov "This must be the cell of GomBurZa. They were falsely accused of treason by the Spanish."
    hide female

    menu:
        "Stay quiet and observe":
            gomez "Ah, a visitor... Do not fear. We are at peace with our fate."
            gomez "Brothers, we remain steadfast. We have done nothing but defend the rights of our fellow priests."
            show female
            pov "Their faith is unshaken, even in the face of death."
            hide female
            jump SpanishChap3f_end

        "Approach and greet him":
            gomez "You are kind to acknowledge us in this dark hour."
            gomez "Remember this moment well. The truth cannot be silenced forever."
            show female
            pov "His words weigh heavy on my heart."
            hide female
            jump SpanishChap3f_end

label SpanishChap3f_end:
    show female
    pov "This must be the beginning of a spark that will awaken the nation..."
    hide female
    jump SpanishChap4f


############################################################
# CHAPTER 4 – Publication of Noli & Fili
############################################################

label SpanishChap4m:
    scene bg_library
    e "You open your eyes inside a quiet study filled with books and manuscripts."
    show male
    pov "Looks like I landed in... a library?"
    hide male
    e "You notice a young man seated at a desk, carefully writing on sheets of paper. It’s Jose Rizal."

    menu:
        "Watch him silently":
            e "You stand in awe, silently observing the man as he writes with deep focus."
            jump _rizal_scene_m

        "Approach and greet him":
            e "You step forward and Rizal looks up, smiling faintly."
            jump _rizal_scene_m

label _rizal_scene_m:
    show rizal
    rizal "Ah, a curious soul. Sit, and witness the birth of a nation through words."
    rizal "This work shall open the eyes of my countrymen. They must see the injustices we suffer under Spanish rule."
    hide rizal
    e "You feel the pages glow faintly... and the world begins to shift again."
    jump SpanishChap5m


label SpanishChap4f:
    scene bg_library
    e "You open your eyes inside a quiet study filled with books and manuscripts."
    show female
    pov "Looks like I landed in... a library?"
    hide female
    e "You notice a young man seated at a desk, carefully writing on sheets of paper. It’s Jose Rizal."

    menu:
        "Watch him silently":
            e "You stand in awe, silently observing the man as he writes with deep focus."
            jump _rizal_scene_f

        "Approach and greet him":
            e "You step forward and Rizal looks up, smiling faintly."
            jump _rizal_scene_f

label _rizal_scene_f:
    show rizal
    rizal "Ah, a curious soul. Sit, and witness the birth of a nation through words."
    rizal "This work shall open the eyes of my countrymen. They must see the injustices we suffer under Spanish rule."
    hide rizal
    e "You feel the pages glow faintly... and the world begins to shift again."
    jump SpanishChap5f


############################################################
# CHAPTER 5 – La Liga Filipina & KKK
############################################################

label SpanishChap5m:
    scene bg_meeting
    e "You arrive in a dimly lit room filled with passionate men gathered in discussion."
    show male
    pov "Where am I now? Some kind of secret meeting?"
    hide male

    menu:
        "Blend in and listen":
            e "You quietly stay among the crowd, listening intently as history unfolds."
            jump _liga_kkk_m

        "Step forward to join the discussion":
            e "You move closer, catching the attention of some of the men."
            jump _liga_kkk_m

label _liga_kkk_m:
    show rizal
    rizal "Ah, another voice among us? Every patriot is welcome."
    rizal "Through La Liga Filipina, I dream of peaceful reforms."
    hide rizal
    show bonifacio
    bonifacio "But if peace fails, the Katipunan will rise. Freedom is worth any sacrifice!"
    hide bonifacio
    e "The room fills with determination. You feel the weight of their resolve before the world shifts once more..."
    jump mini_game1m


label SpanishChap5f:
    scene bg_meeting
    e "You arrive in a dimly lit room filled with passionate men gathered in discussion."
    show female
    pov "Where am I now? Some kind of secret meeting?"
    hide female

    menu:
        "Blend in and listen":
            e "You quietly stay among the crowd, listening intently as history unfolds."
            jump _liga_kkk_f

        "Step forward to join the discussion":
            e "You move closer, catching the attention of some of the men."
            jump _liga_kkk_f

label _liga_kkk_f:
    show rizal
    rizal "Ah, another voice among us? Every patriot is welcome."
    rizal "Through La Liga Filipina, I dream of peaceful reforms."
    hide rizal
    show bonifacio
    bonifacio "But if peace fails, the Katipunan will rise. Freedom is worth any sacrifice!"
    hide bonifacio
    e "The room fills with determination. You feel the weight of their resolve before the world shifts once more..."
jump mini_game1f
############################################################
# Transition to next minigame
############################################################

label mini_game2m:
e "Welcome to the next minigame. Solve the challenge to continue the story."
jump next_chapterm

label mini_game2f:
e "Welcome to the next minigame. Solve the challenge to continue the story."
jump next_chapterf




label AmericanChap1m:
    scene bg_fort
    e "As you take in your surroundings, you notice the fort’s sturdy stone walls, a remnant of Spanish colonial rule, now standing as a symbol of the transition to American governance."
    e "The fort is alive with activity—American soldiers in crisp uniforms patrol the grounds, while local citizens move about, some with expressions of curiosity, others with apprehension."
    e "Mr. Juan turns to you, his expression serious yet encouraging."
    j "Now, you have a choice to make."
    j "You can either join a group of students attending a new American-style class being held in the fort, eager to learn about the new educational system,"
    j "or you can listen in on a gathering of local leaders discussing their concerns about American governance and the future of the Philippines."
    j "What will you do?"

    menu:
        "Join a gathering of local leaders":
            jump joinm
        "Visit the fort’s museum":
            jump visitm

label joinm:
    e "You decide to attend a meeting where local leaders are discussing their strategies for advocating for Filipino rights under American rule."
    e "You want to understand their hopes and concerns as they navigate this new political landscape."
    jump mini_game2

label visitm:
    e "You choose to explore the historical exhibits within Fort Santiago, eager to learn about the events that led to American colonization and how the fort has played a role in the Philippines' history."
    jump mini_game2

label AmericanChap1f:
    scene bg_fort
    e "As you take in your surroundings, you notice the fort’s sturdy stone walls, a remnant of Spanish colonial rule, now standing as a symbol of the transition to American governance."
    e "The fort is alive with activity—American soldiers in crisp uniforms patrol the grounds, while local citizens move about, some with expressions of curiosity, others with apprehension."
    e "Mr. Juan turns to you, his expression serious yet encouraging."
    j "Now, you have a choice to make."
    j "You can either join a group of students attending a new American-style class being held in the fort, eager to learn about the new educational system,"
    j "or you can listen in on a gathering of local leaders discussing their concerns about American governance and the future of the Philippines."
    j "What will you do?"

    menu:
        "Join a gathering of local leaders":
            jump joinf
        "Visit the fort’s museum":
            jump visitf

label joinf:
    e "You decide to attend a meeting where local leaders are discussing their strategies for advocating for Filipino rights under American rule."
    e "You want to understand their hopes and concerns as they navigate this new political landscape."
    jump mini_game2

label visitf:
    e "You choose to explore the historical exhibits within Fort Santiago, eager to learn about the events that led to American colonization and how the fort has played a role in the Philippines' history."
    jump mini_game2

label AmericanChap2:
label AmericanChap3:
label AmericanChap4:
label AmericanChap5:

label mini_game2:
    e "Welcome to minigame. Solve the puzzle to proceed to the next chapter."
    jump JapaneseChap1

label JapaneseChap1:
    scene bg_ruins
    e "As the vibrant scenes of the American period begin to fade, you feel a sudden shift in the air, a palpable tension that sends a shiver down your spine."
    e "The sounds of bustling activity and lively conversation are replaced by an eerie silence, punctuated only by the distant rumble of thunder and the faint echo of marching boots."
    e "Before you know it, the world around you transforms, and you find yourself standing once again at the gates of Fort Santiago, but this time, the atmosphere is heavy with uncertainty."

    menu:
        "labbemeel":
            jump l1
        "insert":
            jump l2

label l1:
    e "placeholder1"
    jump mini_game3

label l2:
    e "placeholder2"
    jump mini_game3

label mini_game3:
    e "minigame3"

label JapaneseChap2:
label JapaneseChap3:
label JapaneseChap4:
label JapaneseChap5:

label Ending:
    e "ending"

return