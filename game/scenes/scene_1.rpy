# The script of the game goes in this file.

label scene_1:
    camera
    scene black
    $ renpy.pause(0.4, hard=True)

    # scene vid_intro
    # $ renpy.movie_cutscene("assets/videos/intro.webm")
    stop music
    scene vid_intro:
        xalign 0.5
        yalign 0.5
    with fade
    # $ renpy.pause(15, hard=True)
    $ renpy.pause(22, hard=True)

    $ config.allow_skipping = True

    # $ quick_menu = True
    # play music start with fadein 1.0 -> define dulu
    # play sound "audio/sfx/knock_door.ogg"
    play music bgm_scene1_start volume 1.0 loop
    scene black
    nd_narrator_black "Aku mendengar suara berisik dari luar"
    
    nd_narrator_black "membuatku terbangun dari mimpi indahku."
    
        # First half-blink
        # scene inn kamar_yuura morning with Dissolve(0.2)
        # scene black with Dissolve(0.2)
    
    scene inn kamar_yuura morning with eye_open
        # $ quick_menu = False
        # show kamar pagi at panorama_kiri_ke_kanan with Dissolve(1.0)
        # pause 4.0
        # scene kamar pagi with Dissolve(2.0) 
        # pause 1.0
        # $ quick_menu = True
        # show yuura normal animated at center
        # with moveinbottom
        # with nongol_dari_bawah # <-- blm jadi :""
    camera:
        zoom 2.0
        xalign 0.45
        yalign 0.3
    
    play sound sfx_expression_drowsy
    show yuura netral eff_drowsy_w at jump_in_bottom(duration=2.0), speaking

    $ renpy.pause(2.0, hard=True)

    nd_you_brown "Iya iya... Hooam..." 

    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve

    show yuura at idle
    nd_narrator_brown "Aku terbangun dari tidurku,{w} duduk sebentar sebelum benar-benar beranjak dari kasurku."
    
    nd_narrator_brown "Rasanya benar-benar malas untuk beranjak dari kas-"
    
    nd_narrator_brown "{w=0.5}.{w=0.5}.{w=0.5}.{nw}"
    
    $ renpy.music.set_pause(True, channel="music")
    play sound sfx_expression_shocked
    show yuura scared eff_surprise_y at shake, speaking
    nd_you_brown "(LOH KENAPA AKU DI LANTAI!?)"
    
    show yuura scared none at idle
    
    $ renpy.music.set_pause(False, channel="music")
    nd_narrator_brown "Aku langsung sadar ketika menyadari ada yang janggal,{w} dan mendapati bahwa aku tidur di kasur yang dibentangkan di lantai?..."
    
    play sound sfx_expression_sweat
    show yuura scared eff_sweat_w at pacing_left_right, idle
    nd_narrator_brown "Aku segera melihat sekitar"
    
    show yuura scared at center, idle
    nd_narrator_brown "Dan benar saja" 

    camera:
        zoom 2.0
        xalign 0.45
        yalign 0.3
    
    $ renpy.music.set_pause(True, channel="music")
    play sound sfx_expression_shocked
    show yuura scared none at center, shake, speaking #kalo boleh ada dissapointed
    nd_you_brown "INI BUKAN KAMARKU!!"
    # $ renpy.music.set_pause(False, channel="music")
    play music bgm_scene1_foto_foto_kenangan volume 1.0 loop
    
    show yuura netral eff_question_mark_r at center, speaking
    play sound sfx_expression_surprised
    nd_you_brown "Kemarin aku salah masuk kamar apa gimana dah?{w} Kok bisa-bisanya kebangun di sini?"
    
    scene black
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve

    # show yuura netral none at center, idle
    nd_narrator_black "Aku meminggirkan selimut yang selama ini menutupi setengah badanku dan berdiri melihat sekitar."
    
    nd_narrator_black "Aku melihat cermin. Cermin itu memantulkan rupaku yang sama persis sebelum aku tertidur karena kelelahan."
    
    camera:
        zoom 2.0
        xalign 0.45
        yalign 0.3
    show yuura netral at center, speaking
    nd_you_black "Nggak ada yang aneh sih..."
    hide yuura netral
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve
    show kamar_yuura_shoot_1:
        xalign 1.0
        ease 9.8 xalign 0.0
    with dissolve
    # show yuura netral at center, idle
    nd_narrator_brown "Aku berjalan kecil, mengelilingi kamar nan asing ini yang entah kenapa.. terasa familiar bagiku.{w=5.0}{nw}"
    
    # nd_narrator_brown "Lukisan-lukisan aneh yang tergantung di dinding kamar, juga topeng topeng yang digantung di dinding membuat suasana agak seram"

    show kamar_yuura_shoot_3:
        xalign 0.0
        ease 10.55 xalign 1.0
    with dissolve
    nd_narrator_brown "Dekorasi jejepangan pun menghiasi dinding ruangan ini.{w=5.0}{nw}"
    
    show kamar_yuura_shoot_2:
        zoom 1.3
        ease 10.55 zoom 1.0
    with dissolve
    nd_narrator_brown "Belum lagi pencahayaan yang redup, Sepertinya kamar ini didesain untuk membuat sang pemilik susah untuk bangun.{w=5.0}{nw}"
        # play sound "audio/sfx/cubit_pipi.ogg"
    
    # play sound sfx_action_cubit_pipi_scene1
    nd_narrator_brown "*Cubit pipi{w=1.0}{nw}"

    # show yuura sad at center, shake, speaking
    show layer master at shake
    nd_you_brown "Aduh..."
    
    scene inn kamar_yuura morning
    show yuura sad at center, idle, face_flip
    with dissolve
    
    # show yuura netral at center, idle
    nd_narrator_brown "(Aku benar-benar udah kebangun nih.. Tapi kok bisa yah aku tidur disini!?...)"
    
    show yuura at ease_custom(center, offscreenright, 2.0)

    nd_narrator_brown "Aku terus keliling melihat sekitar, mana tau menemukan hal menarik."
    
    nd_narrator_brown "Aku mendekati sebuah zirah yang terpajang gagah beserta pedang dengan sarungnya yang berwarna merah muda."
    
    
    show yuura scared eff_exclamation_y at center, speaking with easeinright
    play sound sfx_expression_shocked
    $ renpy.music.set_pause(True, channel="music")
    camera:
        zoom 2.0
        xalign 0.60
        yalign 0.3
    show layer master at shake
    nd_you_brown "Uh... kayaknya pemilik kamar ini adalah orang yang menakutkan..."
    
    play sound sfx_expression_sweat
    show yuura scared eff_sweat_w at center, idle
    nd_narrator_brown "Di dekat zirah itu terdapat meja kecil di mana alat penghisap tembakau dan topeng berbentuk hewan ada di atasnya."
    
    play sound sfx_expression_shocked
    show layer master at shake
    show yuura scared eff_surprise_y at center, shake, speaking
    nd_you_brown "Beneran kriminal ini mah.."

    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0

    stop music
    play music bgm_scene1_foto_foto_kenangan fadeout 1.0 fadein 1.0 volume 1.0 loop
    # Start CG

    $ unlock_cg("cg_arc_1_scene_01_primary_taro_foto-meja")
    show cg_meja_kamar_yuura:
        zoom 1.0
        xalign 0.5
        yalign 0.5
        ease 9.4 zoom 1.5
    with dissolve
    hide yuura

    nd_narrator_brown "Tak jauh dari sana, aku melihat sebuah meja yang di atasnya terdapat banyak sekali foto.{w=5.0}{nw}"

    show cg_meja_kamar_yuura:
        # Initial position (zoomed out at the right side)
        zoom 1.5
        xalign 1.0
        yalign 0.2
        
        # Pan across to the left over 5 seconds
        ease 12.05 xalign 0.0
    with dissolve

    nd_narrator_brown "Ketika kudekati, terlihat jelas foto-foto itu adalah momen kebersamaan si pemilik kamar dengan teman maupun keluarganya.{w=6.0}{nw}"
    
    # Zoomed into picture frame
    show cg_meja_kamar_yuura:
        zoom 2.0
        xalign 1.0
        yalign 0.5
    with dissolve

    nd_narrator_brown "Aku mengambil sebuah foto dan mengamati lebih jelas.{w=2.6}{nw}"

    stop music
    scene inn kamar_yuura morning 
    # Reset camera
    # camera:
    #     zoom 1.0
    #     xalign 0.0
    #     yalign 0.0

    play sound sfx_expression_shocked
    show yuura scared eff_exclamation_y at center, shake, speaking
    nd_you_brown "ANJIR!!"
    
    play music bgm_scene1_jade_bottle fadeout 1.0 fadein 1.0 volume 1.0 loop
    nd_you_brown "NIH ORANG MIRIP BANGET SAMA GUE COK!"
    
    show yuura netral none at center, idle
    nd_narrator_brown "Aku mengamati beberapa foto lainnya. Benar saja, perempuan yang mirip denganku itu nampaknya pemilik kamar ini."
    
    nd_narrator_brown "Aku meletakkan kembali foto-foto itu ke tempat semula."
    
    camera:
        zoom 2.0
        xalign 0.3
        yalign 0.3
    with dissolve

    play sound sfx_expression_confused
    show yuura netral eff_question_mark_r at center, speaking
    nd_you_brown "Kok bisa yah, ada orang yang beneran mirip sama aku..?"

    scene black
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve

    # BGM jade bottle
    # stop music fadeout 2.5
    
    # show yuura netral none at center, idle
    nd_narrator_black "Di tengah kebingungan itu, aku melihat sebuah benda yang bersinar. Pandanganku langsung tertuju pada benda itu dan melesat mendekatinya."
    
    nd_narrator_black "Sebuah botol berwarna Jade yang sejuk dan cerah, tidak salah lagi kalau botol ini terbuat dari batu Jade yang berharga!"

    nd_narrator_black "Aku memegang botol hijau zamrud itu dan memandangi keindahan nya. Hingga.."
    
    stop music fadeout 1.0
    # play sound sfx_action_knocking_door_scene1
    voice voice_1_1_12_haruto
    wd_unknown_black "Anee, waktunya bangun"

    # BGM rock
    scene inn kamar_yuura morning
    play sound sfx_expression_shocked
    play music bgm_scene1_rock fadeout 1.0 volume 1.0 loop
    camera:
        zoom 2.0
        xalign 0.45
        yalign 0.3
    show yuura scared eff_exclamation_y at center, shake, speaking
    nd_you_brown "ANJIR,TERNYATA ADA ORANG LAIN JUGA DISINI!!"
    
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve
    play sound sfx_expression_sweat
    show yuura scared eff_sweat_w at pacing_left_right, idle
    nd_narrator_brown "Aku segera memutar otak ku, dan menemukan jawaban."
    
    play sound sfx_expression_sweat
    show yuura scared eff_sweat_w at center, speaking
    nd_you_brown "AKU HARUS LARI SEBELUM KETAHUAN!!!"
    
    play sound sfx_action_whoosh_scene13_16
    hide yuura with easeoutleft
    nd_narrator_brown "Tepat ketika pintu kamar terbuka sempurna, aku menerjang keluar dan melesat bagai kilat."
    
    show layer master at shake

    play sound sfx_action_fall_down_scene5_14
    nd_narrator_brown "Tak menyadari bahwa orang yang membukakan pintu terjatuh karena ku, tapi peduli apa aku."
    
    nd_you_brown "Argh di mana sih.. Ah ini dia!"
    
    nd_narrator_brown "Segera kutembakkan Grappling Gun ku dan melesat tanpa melihat ke belakang."
        # $ quick_menu = False

    play sound sfx_action_grappling_gun_scene2

    jump scene_2