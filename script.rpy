define me = Character("Me", color="#228B22")
define nar = Character("", color="#888888")
define gardener = Character("Farmer", color="#CD853F")
define officer = Character("Inspector", color="#B22222")
define people = Character("Villager", color="#8b4819")
define music1 = "audio/music1.mp3"
define wang_shen = Character("Mrs. Wang", color="#DDA0DD", image="wangsheng")
define officer2 = Character("Field Official", color="#8B0000", image="office2")
define officer3 = Character("Supply Office Official", color="#00008B", image="office3")
define business = Character("Tea Merchant", color="#483D8B", image="business")
define officer4 = Character("Market Official", color="#2F4F4F", image="office4")
define business2 = Character("Northern Song Merchant", color="#483D8B", image="business2")
define zhanggui = Character("Shopkeeper", color="#8B4513", image="zhanggui")
define quangui1 = Character("Patrician A", color="#4682B4", image="quangui1")
define quangui2 = Character("Patrician B", color="#4682B4", image="quangui2")
define baixing = Character("Commoner", color="#556B2F", image="baixing")
define tanzhu = Character("Vendor", color="#8B4513", image="tanzhu")
define xixia = Character("Western Merchant", color="#B8860B", image="xixia")

# Images and transforms are reused from the original script for consistent staging.
image green = "images/green.jpg"
image hand = "images/hand.png"
image chanong = "images/chanong.png"
image tea_scence = "images/tea_scence.png"
image mountain = "images/mountain.png"
image office = "office.png"
image huangshan = "images/huangshan.png"
image chanong1 = "images/chanong1.png"
image chanong2 = "images/chanong2.png"
image chashan = "images/chashan.png"
image wangsheng = "images/wangsheng.png"
image tea_sprout = "images/tea_sprout.png"
image chashan2 = "images/chashan2.png"
image green2 = "images/green2.png"
image green3 = "images/green3.png"
image select = "images/select.png"
image shanchang = "images/shanchang.png"
image gongfang = "images/gongfang.png"
image office3 = "images/office3.png"
image business = "images/business.png"
image quehuowu = "images/bg_quehuowu.png"
image office4 = "images/office4.png"
image business2 = "images/business2.png"
image zhanggui = "images/zhanggui.png"
image quangui1 = "images/quangui1.png"
image quangui2 = "images/quangui2.png"
image baixing = "images/baixing.png"
image tanzhu = "images/tanzhu.png"
image xixia = "images/xixia.png"
image yunsong = "images/yunsong.png"
image chapu = "images/chapu.png"
image chasi = "images/chasi.png"
image saiwai = "images/saiwai.png"

transform tea_grow:
    alpha 0.0
    zoom 0.2
    align (0.5, 0.5)
    linear 2.0:
        alpha 0.8
        zoom 2.0
        align (0.5, 0.5)
    easein 0.5

transform chanong_left_bottom:
    zoom 0.5
    align (0.1, 0.85)

transform office_right_bottom:
    zoom 1.5
    align (0.9, 0.85)

transform office_center_bottom:
    zoom 1.5
    align (0.5, 0.85)

transform office2_center_bottom:
    zoom 0.5
    align (0.5, 0.85)

transform hand_small:
    alpha 0.0
    zoom 0.5
    align (0.5, 0.5)
    linear 1.5 alpha 1.0

transform chanong_center_bottom:
    zoom 0.5
    align (0.5, 0.85)

transform wangsheng_left_bottom:
    zoom 0.5
    align (0.2, 0.85)

transform office2_right_bottom:
    zoom 0.5
    align (0.9, 0.85)

transform office3_center_bottom:
    zoom 0.5
    align (0.5, 0.85)

transform office3_right_bottom:
    zoom 0.5
    align (0.9, 0.85)

transform zhanggui_left_bottom:
    zoom 0.5
    align (0.2, 0.85)

transform quangui_right_bottom:
    zoom 0.5
    align (0.9, 0.85)

transform baixing_right_bottom:
    zoom 1.0
    align (0.8, 0.85)

transform xixia_right_bottom:
    zoom 0.5
    align (0.9, 0.85)

transform business_left_bottom:
    zoom 0.5
    align (0.1, 0.85)

transform tanzhu_left_bottom:
    zoom 0.5
    align (0.2, 0.85)

transform business2_left_bottom:
    zoom 0.5
    align (0.1, 0.85)

transform office4_center_bottom:
    zoom 0.5
    align (0.5, 0.85)

screen goto_shanchang_button():
    tag menu
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xminimum 400
        yminimum 120
        xpadding 40
        ypadding 30
        background Solid("#00000080")
        textbutton "Go to Official Plantation":
            action Return()
            xalign 0.5
            yalign 0.5

screen goto_huowu_button():
    tag menu
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xminimum 400
        yminimum 120
        xpadding 40
        ypadding 30
        background Solid("#00000080")
        textbutton "Go to Supply Office":
            action Return()
            xalign 0.5
            yalign 0.5

screen market_choice():
    tag menu
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xminimum 500
        yminimum 150
        xpadding 40
        ypadding 30
        background Solid("#00000080")
        vbox:
            spacing 20
            textbutton "Go to Bianjing Market":
                action Jump("bianjing_market_en")
                xalign 0.5
            textbutton "Go to Border Market":
                action Jump("border_market_en")
                xalign 0.5

label start:
    jump start_en

label start_en:
    scene black
    pause 0.8
    nar "I am a tea seed, having lain dormant for an untold length of time, until a pair of warm yet rough hands cupped me gently."
    pause 0.5
    me "I slowly opened my eyes..."
    pause 1.0
    hide hand

    scene green with fade
    show text "{size=100}{color=#006400}{b}The Farmer's Sweat and Shackles{/b}{/color}{/size}" at truecenter
    with dissolve
    pause 2.0

    scene tea_scence with fade
    nar "Chapter 1: Cultivation and Growth of Tea"
    pause 1.0
    nar "Huainan Qizhou (淮南蕲州) Tea Plantation, Northern Song Dynasty"
    pause 1.0
    nar "Distant mountains are wrapped in mist, and streams babble softly. Tea plantations stretch along the hills, surrounded by bamboo fences. At the entrance stands a stone tablet with the government’s tea‑monopoly notice, clearly stating:"
    pause 0.5
    nar "\"Anyone hiding tea seeds or trading tea privately will be given fifty cane strokes; serious offenders will be exiled three thousand li.\""
    show chanong at chanong_center_bottom
    me "I looked at the tea farmer holding me in his palm, his face showing unease and hesitation."
    pause 1.0
    gardener "(whispering) Where should this seed be planted? The court has ordered that all seeds be registered and planted on official plantations; hiding or selling tea privately is a crime. But our family is so poor. If we could steal a few seeds and plant them on a fallow slope, it might buy us some food."
    pause 1.0
    hide chanong

    jump choice_seed_en


label choice_seed_en:
    scene huangshan with fade
    me "The farmer's voice carried helplessness and struggle — I was about to face a choice that would decide my fate."

    menu:
        "Plant on private fallow land (a risky gamble for private gain)":
            jump bad_ending_en
        "Plant on the official plantation (follow the rules, seek safety)":
            jump good_ending_en

label bad_ending_en:
    scene mountain with fade
    show chanong1 at chanong_center_bottom
    nar "The farmer gritted his teeth and hurried to the private slope. He dug a hole, planted me, covered me with soil and hid the spot with weeds, then left in haste."
    gardener "(whispering a prayer) Grow well, little seed. Please don't let the inspectors find you!"
    hide chanong1
    scene black
    me "Darkness surrounded me in the soil; I could only struggle to grow, hoping someday to become a strong tea tree."
    nar "I do not know how long I was in darkness when the ground suddenly stirred..."
    nar "Inspectors and their retinue approached, faces stern, shouting as they walked."
    show office at office_right_bottom
    officer "By imperial order, I inspect this area! The Huainan plantations and supply offices oversee these lands. Tea seedlings and tea leaves are state property — private planting and private sales are strictly forbidden!"
    officer "Private planting and hoarding are banned; violators will be severely punished!"
    nar "The inspectors noticed newly turned soil and ordered their men to search. They dug up a sprout — me — and brought me before the official."
    officer "(icy and severe) How dare you! Planting in prohibited areas of state‑monopolized tea is an audacious crime. The person who planted this, come forward at once!"
    show chanong1 at chanong_left_bottom
    nar "The farmer was terrified, crawled out, and fell to his knees, face drained of color."
    gardener "(pleading) Please have mercy, sir! My household is poor, I made a foolish choice. I beg for clemency!"
    officer "The court has issued clear decrees: private planting is punished by the cane at minimum, and death at maximum! You acted with full knowledge of the law!"
    officer "Lock this old man up. Confiscate and destroy the seed as a warning to others!"
    hide chanong1
    hide office
    me "I do not know what happened. I was torn from the soil by human hands; my tender shoot was crushed. In my final moments, I realized I could never grow into a tea tree, and the farmer would be punished."
    nar "Ending Achieved: Misbegotten Private Planting"
    jump choice_seed_en

label good_ending_en:
    scene chashan
    show chanong2 at chanong_left_bottom
    nar "The farmer breathed a sigh of relief and walked to the official plantation. The farmers planted in order, and inspectors patrolled in the distance."
    gardener "(murmuring with relief) Follow the rules and you survive; you cannot defy the court."
    nar "The farmer dug at the marked spot and planted me properly, careful and methodical."
    me "The soil was loose and I had many neighbors. I absorbed water peacefully and grew strong; the farmer's hands no longer trembled."
    nar "Inspectors entered the tea fields with their retinues, shouting warnings."
    show office at office_right_bottom
    officer "Inspecting the official plantation! All seeds and seedlings are state property and must be registered; private hoarding or private sales are forbidden and will be punished!"
    nar "The farmers answered in unison: We obey, sir!"
    officer "Plant properly and remember: Huainan's plantations and the supply offices manage these lands. Tea seedlings and leaves are state property without exception."
    gardener "(bowing) I will remember. This seed has been registered; when it grows it will be handed over to the authorities."
    hide chanong2
    hide office

    scene chashan2
    show tea_sprout at tea_grow
    me "Time passed and I grew into a small, tender sprout."
    nar "One day, the peace of the plantation was broken."
    hide tea_sprout
    show office at office_right_bottom
    officer "(shouting) You lawless people! Hiding and selling tea privately is a crime under the law — seize them!"
    nar "A mounted inspector in blue approaching, flanked by two guards with clubs."
    show wangsheng at wangsheng_left_bottom
    me "I saw Mrs. Wang's neighbor brought in — because she hid a small basket of tea to buy medicine for her child, she was arrested on the spot."
    hide wangsheng
    hide office
    show chanong at chanong_center_bottom
    gardener "(sighing softly) Private sales bring caning or exile, but official tea prices make it impossible to survive..."
    hide chanong
    show chanong at chanong_left_bottom
    show office at office_right_bottom
    officer "(stern) The official price is twenty wen per jin; market price is forty. That is the rule. Hiding, price gouging or colluding with private merchants violates the monopoly and punishes the whole family."
    hide office
    hide chanong
    nar "The farmer knelt for a long time, shoulders trembling."
    me "I trembled in the spring breeze."
    me "Only then did I understand: the state used household registration to bind farmers to the land, extracting almost all of their harvest at prices far below the market."
    me "My growth was the beginning of the state's monopoly over tea. From the moment I sprouted, my life was never solely my own."

label chapter2_en:
    scene green2 with fade
    show text "{size=100}{color=#006400}{b}Tea Processing and Monopoly{/b}{/color}{/size}" at truecenter
    with dissolve
    pause 2.0

    scene select
    nar "Spring thunder has passed, and the morning mist lingers over the fields."
    me "My tip had grown tender and full — it was my most vital moment, but also the moment of harvest."
    nar "At dawn, farmers picked tea under cover of darkness."
    nar "I was plucked gently and sent with thousands of buds to the official plantation — the heart of the tea monopoly."
    nar "All tea must be sold, graded and processed here."
    scene green2
    call screen goto_shanchang_button

    scene shanchang
    show office2 at office2_right_bottom
    gardener "(holding fresh leaves) Sir, the pre-rain shoots this year are the best..."
    show chanong2 at chanong_left_bottom
    nar "The plantation official glanced coldly, took a handful of leaves, smelled and examined their color."
    officer2 "Color medium, aroma ordinary — graded second class. Purchase at second-class price."
    hide chanong2
    show chanong at chanong_left_bottom
    gardener "(murmuring, lowering his head) Yes... sir..."
    hide office2
    hide chanong
    scene gongfang
    me "I was sent into the steaming workshop."
    nar "Artisans steamed, rolled, crushed, pressed and dried me."
    nar "Every step followed strict rules while officials paced and supervised."
    show office2 at office2_center_bottom
    officer2 "All must be made to official standards! Poor shape, insufficient drying, or weak aroma will be remade and fined!"
    officer2 "No private retention or secret processing — all tea is official tea. Anyone caught with private tea will be punished!"
    hide office2
    me "I was transformed from a living bud into a cold, pressed cake stamped with the state's mark."
    me "I was no longer a natural plant but a commodity belonging to the state."

    call screen goto_huowu_button

    scene quehuowu
    nar "I was transported with many cakes to the Yangzhou Supply Office. This is the center of the tea monopoly: prices, distribution and sales are all controlled here."
    show office3 at office3_center_bottom
    officer3 "(raising his pen, chanting) A batch of official tea from the Huainan plantations has arrived. Verify grade and quantity, then take into custody!"
    nar "I was placed in the government storehouse and listened to officials plan distribution."
    officer3 "Part of this batch will be sold in Bianjing; part will be sent to border towns for trade."
    officer3 "Prices are set by the court to strictly control circulation and prevent private tea from undercutting official markets."
    me "I finally understood: plantations handle acquisition and processing; the supply office controls price and flow."
    me "Through the supply office, the state tightly held pricing, allocation and distribution of tea."
    hide office3
    show office3 at office3_right_bottom
    show business at business_left_bottom
    business "(bowing respectfully) I request to pay and receive tea permits so I may legally trade."
    officer3 "(holding up a permit sternly) The permit records the tea type, grade, quantity and allowed selling regions."
    officer3 "No permit, no trade; cross-border sales are forbidden — violation is a serious crime!"
    hide office3
    hide business
    nar "Merchants accepted permits like treasures and thanked the officials."
    me "With this permit, I could finally enter circulation."
    jump chapter3_en

label chapter3_en:
    scene green3 with fade
    show text "{size=100}{color=#006400}{b}Tea in Markets and Borderlands{/b}{/color}{/size}" at truecenter
    with dissolve
    pause 2.0
    nar "Chapter 3: The Circulation of Tea"
    jump chapter3_menu_en

label chapter3_menu_en:
    scene green2
    call screen market_choice
    return

label bianjing_market_en:
    scene yunsong
    nar "Merchants packed me carefully into crates, hiring drivers and guards for the long journey."
    nar "This is the Northern Song's rule: officials supervise merchant transport."
    nar "After months on the road and many checkpoints, the caravan reached prosperous Bianjing. I would face two very different markets there."
    me "In Bianjing I might be sent to a luxurious tea house to be savored by the elite, or to a common market to be brewed for ordinary people."
    menu:
        "Luxurious Tea House":
            jump luxury_tea_house_en
        "Common Market":
            jump folk_tea_market_en

label luxury_tea_house_en:
    scene chasi
    nar "In the tea house, carved beams and elegant decor set the scene. The shopkeeper carefully opened the tea cake and ground it finely. The young elites sat around, tasting and discussing."
    show zhanggui at zhanggui_left_bottom
    show quangui1 at quangui_right_bottom
    zhanggui "(serving respectfully) Gentlemen, this year's tribute-grade official tea from top southern plantations has arrived. Priced by the supply office, each cake is worth a fortune; ordinary families cannot afford it."
    quangui1 "(smelling) Truly deserving of its name — rich aroma and lingering sweetness. I'll take another cake for my father."
    hide quangui1
    show quangui2 at quangui_right_bottom
    quangui2 "(nodding) Yes, such tea is only for people like us; commoners will never see it."
    hide quangui1
    hide quangui2
    hide zhanggui
    me "Here I was treated as a rarity; every scent was cherished. I knew I would enter palaces and mansions, a sign of status as official tea."
    nar "Ending Achieved: Elite Delicacy"
    jump chapter3_menu_en

label folk_tea_market_en:
    scene chapu
    nar "The street stall was simple but lively. The vendor brewed official tea in a pot and served the common people. A cup cost only a few coins, easing daily burdens."
    show baixing at baixing_right_bottom
    baixing "(raising a coarse bowl) Owner, another cup! This official tea isn't as fancy but tastes good, and a few coins buy a warm drink."
    show tanzhu at tanzhu_left_bottom
    tanzhu "(smiling) Good taste, friend. This is regulated official tea — affordable and honest."
    baixing "(nodding) Yes, thanks to the court, we can afford such tea without merchants gouging prices."
    hide baixing
    hide tanzhu
    me "Here I lacked grandeur but warmed ordinary lives. A cup of tea eased toil and comforted hearts — my value in the common world."
    nar "Ending Achieved: Market Hearth"
    jump chapter3_menu_en

label border_market_en:
    scene saiwai
    nar "The border market buzzed with voices. Liao and Western merchants, dressed in foreign garb, negotiated prices with Northern Song traders while officials supervised and checked certificates. Crates bound for the frontier awaited trade."
    me "Unlike those sent to Bianjing, I traveled with caravans across long distances to reach this remote land. It lacked the capital's splendor but held a different everyday vitality, scented with grass and dust."
    show xixia at xixia_right_bottom
    xixia "(pointing at crates) This official tea looks good. We'll take a hundred crates to Xixia to trade for horses and furs, priced according to the supply office's rates."
    show business2 at business2_left_bottom
    business2 "(nodding) Agreed. These crates passed checkpoints and are verified. After the trade, I will hand over the certificates to the market official."
    nar "Officials inspected certificates, stamped them and cleared the trade."
    hide xixia
    hide business2
    show office4 at office4_center_bottom
    officer4 "(raising his voice) Trade is compliant. Clear to proceed. Remember — private sales are forbidden and border trade must follow regulations."
    hide xixia
    hide business2
    hide officer4
    nar "Merchants loaded crates onto wagons, joyful — these teas would become prized goods abroad and link the Central Plains with border regions."
    me "I crossed mountains and rivers as a link between center and frontier, witnessing how the monopoly shaped border stability."
    nar "Ending Achieved: Border Trade Link"
    jump chapter3_menu_en
