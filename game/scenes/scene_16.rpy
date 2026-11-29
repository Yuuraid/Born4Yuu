# label start:

label scene_16:

    # define config.allow_skipping = False
    scene inn halaman
    camera:
        zoom 1.0
        truecenter
    camera
    play music bgm_scene15_judgment volume 1.0 loop
    $ renpy.music.set_volume(0.3, channel="music")
    show aergia psycho at idle, right
    with Dissolve(1.0)

    show yuura scared at face_flip, idle, left with easeinleft

        # show halaman belakang penginapan 
    nd_narrator_brown "───── hanya untuk menemukan Aergia sudah berdiri disana,  dengan raut wajah yang tak dapat ku mengerti."
 
    show aergia psycho at speaking
    voice voice_3_16_366_aergia_1
    wd_aergia_brown "Ahahaha kebetulan banget nih Yuur! Gua ketemu lu disini ..{nw}"
    
    voice voice_3_16_366_aergia_2
    show aergia smile_normal
    extend " eh…! eh iya... gua lupa kalo lu tuh sebenernya ga nyaman ya sama gua...{nw}"
    
    voice voice_3_16_366_aergia_3
    show aergia sad eff_sweat_b
    extend " sorry ya Yuur... uhh sorry."
    show aergia at idle
    
    show yuura scared at speaking, face_flip
    nd_you_brown "Apa maksu-"
    show yuura at idle, face_flip

    show aergia furious eff_yelling at speaking
    show aergia at shake
    voice voice_3_16_368_aergia_1
    wd_aergia_brown "DIAM! ARGGH{nw}"
    
    voice voice_3_16_368_aergia_2
    show aergia none sad
    extend " eh?"
    show aergia sad
    voice voice_3_16_369_aergia_1
    wd_aergia_brown "Eh maksudnya buk..bukan.. BUKAN GIT-{nw}"
    
    camera:
        zoom 2.0
        xalign 0.8
        yalign 0.25
    show aergia furious eff_yelling
    show layer master at shake
    voice voice_3_16_369_aergia_2
    nd_aergia_brown " ARGGGH!"
    # nd_aergia_brown "Ah... Maaf maksudnya bukan... {nw=0.5}"
    # show aergia angry
    # extend "ARGGGH!"
    show aergia none at idle

    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0

    nd_narrator_brown "Bentakan nya berhasil membuatku diam seribu bahasa, seperti saat pertama kami bertemu, ia marah karena hal yang tidak kuketahui."
    
    # stop music
    $ renpy.music.set_volume(0.5, channel="music")
        
    show aergia eff_yelling at speaking
    voice voice_3_16_370_aergia
    nd_aergia_brown "CUKUP! LU TU SIAPA!?"
    show aergia none at center, idle with ease

    nd_narrator_brown "Aergia mulai berjalan perlahan ke arahku. Aku ingin membantah pernyataan tersebut, tapi mulutku terbungkam ketika melihat energi-energi hitam mulai muncul di sekitarnya."
    
        # play sound angin
        
    show aergia at speaking
    voice voice_3_16_371_aergia
    nd_aergia_brown "Gua tau lu itu bukan Yuura!"
    
    voice voice_3_16_372_aergia
    nd_aergia_brown "Yuura yang asli tuh bakal inget sama gua!"
    
    voice voice_3_16_373_aergia
    nd_aergia_brown "Yuura bakal peduli sama semua orang yang ada disini!"
    show aergia at idle
    
    show yuura at speaking, face_flip
    nd_you_brown "Aku buka-"
    show yuura at idle, face_flip

    # play music bgm_scene15_judgment volume 1.0 loop  
    $ renpy.music.set_volume(1.0, channel="music")
        
    show aergia at speaking
    voice voice_3_16_375_aergia
    nd_aergia_brown "ARGGHHH BACOT!"

    show layer master at looping_shake 
    with wipe_j_atas(0.2)

    voice voice_3_16_376_aergia
    nd_aergia_brown "LU TUH BUKAN SIAPA-SIAPA! LU BUKAN YUURA ANJ-!"
    show aergia at idle

    nd_narrator_brown "Gelombang angin berhembus kencang akibat gertakannya, berhasil membuat benda-benda di sekitar berterbangan dari tempatnya."
    
        # play sound barang-barang pecah dan hancur
            
    show yuura at face_flip, speaking
    nd_you_brown "(Sial! kalau terus begini, aku akan terjebak bersama orang aneh ini...)"
    
    nd_you_brown "(Aku harus kabur!)"
    show yuura at idle, custom_sprite_pos(x=-0.3) with ease

        # play sound berpindah
    
    camera:
        zoom 2.0
        xalign 0.5
        yalign 0.25

    show aergia at speaking
    voice voice_3_16_378_aergia
    nd_aergia_brown "Mau ke mana lu ha??"

    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0

    show layer master at reset_shake

    $ renpy.music.set_volume(2.0, channel="music")
    play sound sfx_action_whoosh_scene13_16
    show aergia at idle, custom_sprite_pos(x=0.1) with ease
    show layer master at shake
    play sound sfx_punch_impact_02
    scene cg_arc_3_scene_16_cekik_shoot_01 with wipe_j_atas(0.2)
    pause 0.2
    scene cg_arc_3_scene_16_cekik_shoot_02 at looping_shake with wipe_j_bawah(0.2)

    play sound2 sfx_strangled_yuura volume 0.5

    nd_narrator_brown "Aergia mengarahkan tangan dan mencengkram."
    
    $ unlock_cg("cg_arc_3_scene_16_cekik_shoot_03")
    scene cg_arc_3_scene_16_cekik_shoot_03 at looping_shake with wipe_j_atas(0.2) 

    nd_narrator_brown "Yuura tersentak akibat tercekik."
    
        # There CG here
    nd_narrator_brown "Tubuhku melayang di udara dengan leherku yang tercekik oleh sesuatu yang tak terlihat, rasanya sangat menyakitkan membuat air mataku keluar. Dia berjalan menghampiriku dengan tatapan anehnya."
    
    # show aergia at speaking
    # nd_aergia_brown "JAWAB! DIMANA YUURA!?"
    # show aergia at idle
    
    $ unlock_cg("cg_arc_3_scene_16_cekik_shoot_04")
    scene cg_arc_3_scene_16_cekik_shoot_04 at looping_shake with wipe_j_atas(0.2)

    # show yuura hurt at speaking
    nd_you_brown "Tapi... aku..."
    # show yuura at idle

    # show aergia at speaking
    voice voice_3_16_381_aergia
    nd_aergia_brown "AH BANGSAT! DIMANA YUURA? YUURA YANG ASLI! DIMANA!"
    
    # nd_aergia_brown "DIMANA YUURA!?"
    # show aergia at idle

    scene cg_arc_3_scene_16_cekik_shoot_02 at looping_shake with wipe_j_atas(0.2)

    nd_narrator_brown "Aergia mencengkram leherku lebih kuat, membuat nafasku terputus saat itu juga. Kakiku menendang-nendang di udara, berusaha untuk lari. Namun itu sia-sia,"
    
    scene black with eye_close
    stop sound2

    nd_narrator_black "pandanganku mulai kabur..."
    
        # fx blur
        
    # show aergia at speaking
    # nd_aergia_brown "Tch"
    $ renpy.music.set_volume(0.2, channel="music")
    voice voice_3_16_382_aergia
    nd_aergia_black "Ah-- eh- e- sorry, ngapain gua gitu ke lu? Gua tau lu kan salah tapi kan..."
    
    $ renpy.music.set_volume(2.0, channel="music")
    voice voice_3_16_383_aergia
    nd_aergia_black "ARGHHH TAPI INI KAN DEMI SI YUURAAAA-!!"
    show aergia at idle

    scene inn gudang outside with dissolve
    play sound sfx_action_whoosh_scene13_16
    show yuura sad at face_flip, ease_custom(offscreenright, offscreenleft, 0.5)
    pause 0.1

    scene black with fade
    play sound sfx_action_tanah_retak_scene16
    with hpunch 
    nd_narrator_black "Aergia mengangkat dan membanting diriku ke gudang."
    
        # fx stop blur
    # show gudang with shake
        # play sound kayu patah
    nd_narrator_black "Setelah mencekikku dengan kuat, kini ia menghantamkan diriku ke tanah secara biadab. Sekujur tubuhku kesakitan, belum lagi debu-debu yang berterbangan di sekitarku."
    
    nd_narrator_black "Tapi ini belum berakhir, Aergia perlahan berjalan ke arahku, aura di sekitarnya semakin menguat. Aku ingin lari... Tapi tubuhku sudah terlalu lemah untuk itu..."
    
    $ renpy.music.set_volume(2.5, channel="music")
    # show aergia at speaking

    # TODO: make this shake a little
    show layer master at looping_shake
    show cg_arc_3_scene_16_balikin_1 with dissolve
    voice voice_3_16_384_aergia
    nd_aergia_black "BALIKIN YUURA YG GUA KENAL SEKARANG JUGA!"
    # show aergia at idle

        # aergia memukul Yuura
    show layer master at reset_shake
    # show yuura at speaking
    # show yuura at shake
    show cg_arc_3_scene_16_balikin_2 with dissolve
    nd_you_black "KHAKK..."
    # show yuura at idle

    $ unlock_cg("cg_arc_3_scene_16_balikin_3")
    show cg_arc_3_scene_16_balikin_3:
        xalign 0.5
        yalign 0
        ease 5.0 yalign 0.5
    with dissolve
    pause 4.0

    # scene black with fade
    init python:
        def wipe_bawah(time=0.15):
            return CropMove(time, mode="wipedown")

        def wipe_atas(time=0.15):
            return CropMove(time, mode="wipeup")

        def wipe_kanan(time=0.15):
            return CropMove(time, mode="wiperight")

        def wipe_kiri(time=0.15):
            return CropMove(time, mode="wipeleft")
    # define wipe_kiri = CropMove(0.15, mode="wipeleft")
    # define wipe_atas = CropMove(0.15, mode="wipeup")
    # define wipe_kanan = CropMove(0.15, mode="wiperight")
    # define wipe_bawah = CropMove(0.15, mode="wipedown")
    scene black with fade

    play sound sfx_punch_1
    show pe punch purple transparent as p1:
        rotate 50
        yoffset -750
        xoffset -200
    with wipe_kiri(.15)
    hide p1
    with Fade(.1, .0, .0)

    play sound sfx_punch_2
    show pe punch purple transparent as p2:
        rotate 215
        center
        yoffset 300
        xoffset 0
        zoom 0.7
        flip_image
    with wipe_atas(.15)
    hide p2
    with Fade(.1, .0, .0)

    play sound sfx_punch_3
    show pe punch purple transparent as p3:
        rotate 105
        center
        yoffset 300
        xoffset 0
        zoom 0.7
        flip_image
    with wipe_bawah(.15)
    hide p3
    with Fade(.1, .0, .0)
    
    play sound sfx_punch_4
    show pe punch purple transparent as p4:
        rotate 0
        center
        yoffset 250
        xoffset 100
        zoom 0.6
    with wipe_kiri(.15)

    play sound sfx_punch_5
    show pe punch purple transparent as p5:
        rotate 10
        center
        yoffset 300
        xoffset -100
        zoom 0.75
        flip_image
    with wipe_kanan(.15)

    # nd_narrator_black "Aergia mulai melancarkan pukulan ke arahku, dengan tenaga yang tersisa, aku mengangkat kedua lenganku, menjadikan mereka sebagai bentuk pertahanan terakhir."

    nd_narrator_black "Kuangkat lenganku untuk bertahan."

    # pause

    scene black with fade

    # named
    # camera:
    #     zoom 1.5
    #     xoffset -960
    #     yoffset -250
        
    # camera at cam_move

    camera:
        zoom 1 xpos 0 ypos 0 

    play sound sfx_punch_1
    show pe punch purple transparent as p6:
        rotate 0
        center
        yoffset 150
        xoffset 400
        zoom 0.6
    with wipe_kiri(.15)
    camera:
        easein 0.25 zoom 1.25 xoffset -480 yoffset -125

    pause 0.25
    
    play sound sfx_punch_1
    show pe punch purple transparent as p7:
        rotate 25
        center
        yoffset 300
        xoffset 0
        zoom 0.8
        flip_image
    with wipe_bawah(.15)

    camera:
        easein 0.5 zoom 1.0 xoffset 0 yoffset 0

    pause 0.5

    play sound sfx_punch_3
    show pe punch purple transparent as p8:
        rotate 150
        center
        yoffset 500
        xoffset -350
        zoom 1
    with wipe_atas(.15)
    
    nd_narrator_black "Makin cepat! Makin sakit! Aku sudah tidak sanggup menghalaunya lagi..."
    
    # stop music
    scene black with fade

    voice voice_3_16_386_aergia
    nd_aergia_black "Balikin ga? BALIKIN!"

    # play sound sfx_punch_1
    stop music
    play sound sfx_action_lesatan_cepat_scene18
    show pe punch purple transparent as p9:
        # rotate 0
        center
        yoffset 600
        xoffset 100
        zoom 4.0
    with wipe_kiri(.1)

    # play sound sfx_punch_1
    # show pe punch purple transparent as p10:
    #     rotate 0
    #     center
    #     yoffset 200
    #     xoffset -100
    #     zoom 0.6
    #     flip_image
    # with wipe_kanan(.15)
    # play sound sweeping blow

    nd_narrator_black "Sial, dia mau menghantam mukaku...!{w=1}"

    scene black with fade

    # nd_narrator_black "Seberharga itukah Yuura di mata mereka... Sialan... Kenapa ini selalu terjadi padaku..."

    $ renpy.music.set_volume(1.0, channel="music")
    play music bgm_scene16_trigger volume 1.0 loop
    voice voice_3_16_387_dawam
    wd_unknown_black "Hal yang kau perbuat itu sungguh menjijikan."
    
    nd_narrator_black "Tiba-tiba seseorang melayangkan tendangan ke arah Aergia."
    
    nd_narrator_black "Aergia dengan sigap mundur menghindari tendangan orang itu."
    
    show aergia hurt at center, zorder 2
    with dissolve
    play sound sfx_punch_9
    show pe swing dawam
    with wipe_kiri(.15)
    show aergia at shake
    hide pe swing dawam
    with dissolve
    pause .5
    voice voice_3_16_388_aergia
    nd_aergia_black "AHHH BACOT emangnya lu tau apa hah?!"
    show aergia at idle

    image white = Solid("#ffffff")

    play sound sfx_action_death_scene15
    transform swipe_kiri:
        xpos 0 ypos 0
        size (960, 1080)
        easein 1.0 xpos -960

    transform swipe_kanan:
        xpos 960 ypos 0
        size (960, 1080)
        easein 1.0 xpos 1920

    scene white
    
    show black as kiri at swipe_kiri
    show black as kanan at swipe_kanan
    pause 1.0
    hide kiri
    hide kanan

    show dawam angry at center, silhouette
    with dissolve
    nd_narrator_brown "Ketika mataku kembali terbuka, samar-samar aku melihat sosok tinggi dan besar sedang membelakangiku, dia... melindungiku?"
    
    show dawam at silhouette
    voice voice_3_16_389_dawam
    wd_unknown_brown "Maaf atas keterlambatanku nona Yuura. Perkenalkan, namaku Dawam."
        
    show yuura at speaking
    nd_you_brown "Kau..."
    show yuura at idle
            
    show dawam at speaking
    with dissolve
    voice voice_3_16_391_dawam
    wd_dawam_brown "Aku kesini atas perintah langsung Tuan Muda Maharaja Risol FRB."
    show dawam at idle
    
    show yuura at speaking
    nd_you_brown "Risol..."
    show yuura at idle

    nd_narrator_brown "Meski ingin tahu siapa sosok yang ingin membantuku, tubuhku terlalu lemah untuk menanyakan hal tersebut. Penglihatanku mulai menghitam dan akhirnya kesadaranku pun mulai menghilang."
    
    scene black with eye_close

    # should we make a black scene or transition for Yuura POV or what??
    
    show aergia at speaking
    voice voice_3_16_393_aergia
    nd_aergia_black "Hahaha kenapa kalian lagi, kalian lagi hahaha."
    
    voice voice_3_16_394_aergia
    nd_aergia_black "Udah sering lupain gua sekarang kalian malah lindungin ni orang ha?!"
    show aergia at idle
            
    show dawam at speaking
    voice voice_3_16_396_dawam
    wd_dawam_black "Itu bukan urusanku, misi ku di sini hanya karena Tuan Muda Risol."
    
    voice voice_3_16_397_dawam
    wd_dawam_black "Yang terpenting adalah... Selesaikan perintah... Tanpa adanya kesalahan."
    show dawam at idle
    
    scene inn gudang outside 
    with Dissolve(1.0)

    show dawam angry at left
    with dissolve
    play sound sfx_action_lesatan_cepat_scene18
    show dawam:
        ease .3 right
    pause .3
    hide dawam 
    with wipe_kanan(.35)
    # pause

    scene black with Dissolve(.25)
    play sound sfx_punch_1
    show pe swing dawam
    with wipe_kiri(.15)
    pause .5
    hide pe swing dawam
    with Dissolve(.1)
    # pause .5

    scene inn gudang outside
    with Dissolve(0.5)
    # pause .5
    show aergia hurt at right, flip_image
    pause .15
    play sound sfx_body_fall
    show aergia:
        ease .15 left 
        shake
    # pause 
    # There are CG here
    # nd_narrator_brown "Dawam langsung berpindah dengan cepat dan segera melayangkan tendangan ke arah Aergia yang membuatnya terdorong beberapa meter meski tidak melukainya."
    nd_narrator_brown "Dawam melompat cepat dan melayangkan tendangan, membuat Aergia terdorong mundur!"

    define flashbulb = Fade(0.2, 0.0, 0.8, color='#fff')

    play sound sfx_shadow_dash_2
    scene pe dash negative_blue:
        zoom 1.0
        truecenter
        ease 1.0 zoom 1.5 rotate 15
    with flashbulb
    # camera:
    #     linear .5 rotate 45
    scene black with Fade(0.2, 0.0, 0.5)
    play sound sfx_punch_1
    show pe punch yellow 0 transparent:
        center rotate 45 yoffset 500
    with wipe_kiri(.15)
    # nd_narrator_black "Tapi tak berhenti disana, Dawam sudah berada di depannya ketika kepulan debu memudar dan segera memberikan uppercut padanya yang membuatnya terpental."
    nd_narrator_black "Dawam menerobos debu dan menghantamnya dengan uppercut!"
    
    # Dawam appear

    transform matrix_sketch:
        matrixcolor InvertMatrix(1.0) * SaturationMatrix(0.0) * TintMatrix("#d0d8d0") * ContrastMatrix(1.0)

    show inn gudang outside 
    with Dissolve(.5)

    pause 1.0

    define circleirisout = ImageDissolve("assets/effects/partial_effects/imagedissolve circleiris.png", 1.0, 8)

    play sound sfx_time_rewind_1
    show inn gudang outside at matrix_sketch 
    with circleirisout

    pause 0.2

    scene white with Flash

    pause 0.5

    play sound sfx_dark_energy_aergia loop
    $ unlock_cg("cg_arc_3_scene_16_aer_aura_01")
    show cg_arc_3_scene_16_aer_aura_01:
        xalign 0.5
        yalign 1.0
        zoom 2.0
        ease 4.0 yalign 0.4

    show layer master at looping_shake

    # nd_narrator_brown "Meski begitu, serangan itu nampaknya malah jadi pemicu bagi Aergia, energi di sekitarnya makin menjadi-jadi, terlebih lagi ia melayang yang di mana hal itu mungkin dapat mempengaruhi Dawam."

    nd_narrator_brown "Bukannya terluka, Aergia malah makin menggila. Ia kini melayang dan mengeluarkan energy yang membutakan!"

    $ unlock_cg("cg_arc_3_scene_16_aer_aura_02")
    show cg_arc_3_scene_16_aer_aura_02:
        xalign 0.5
        yalign 0.4
        zoom 2.0
    with dissolve

    play sound sfx_action_heartbeat_scene10
    show aergia at speaking
    voice voice_3_16_398_aergia
    nd_aergia_brown "Kenapa... Kenapa! Kenapa!! Kenapa!!! Kenapa!!!! Kenapa!!!!!  KENAPA!? "


    voice voice_3_16_399_aergia
    nd_aergia_brown "Gua tahu kalau gua ga pantes disini! TAPI KENAPA! "
    
    show cg_arc_3_scene_16_aer_aura_02:
        xalign 0.5
        yalign 0.4
        zoom 2.0
        ease 3.0 zoom 0.5 xalign 0.5 yalign 0.5
        # xalign 0.5
        # yalign 0.5
        # zoom 0.5
    # with ease

    voice voice_3_16_400_aergia
    nd_aergia_brown "ARGHHH MATI LU SEMUA!!!"
    show aergia at idle

    # There are CG here

    # camera at camera_reset 
    camera:
        zoom 1 xpos 0 ypos 0  

    play sound sfx_projectile_laser
    scene pe red_projectile full_CG
    camera:
        zoom 2 
    with wipe_kiri(.05)
    pause .1
    camera:
        zoom 2 xpos -1920 ypos -1080
    with wipe_kanan(.05)
    pause .1
    camera:
        zoom 2 xpos 0 ypos -1080
    with wipe_kiri(.05)
    pause .1
    camera:
        zoom 2 xpos -1920 ypos 0
    with wipe_kanan(.05)
    pause .1 
    camera:
        zoom 1 xpos 0 ypos 0
    with wipe_kiri(.05)


    nd_narrator_brown "Serangan proyektil hitam mulai bertebaran mengarah langsung ke Dawam."
    # scene pe dash negative_blue
    pause .5
    play sound sfx_aergia_beam_punch
    # zoom + rotate nya masih blm bisa
    camera:
        truecenter
        ease 1.0 zoom 1.34 rotate 12 
    # pause
    
    scene black with dissolve
    camera:
        truecenter
        zoom 1.0 rotate 0
        # rotate 0 xoffset 125 yoffset 100

    play sound sfx_punch_1
    show pe punch yellow transparent as p11:
        truecenter zoom 0.75 xoffset 150 
    with wipe_kiri(.15)
    # camera:
    #     easein 0.25 zoom 1.25 xoffset -480 yoffset -125

    play sound sfx_punch_1
    show pe punch yellow 0 transparent as p12:
        truecenter zoom 1.25 rotate 260 xoffset -200 
    with wipe_bawah(.15)

    # camera:
    #     easein 0.5 zoom 1.0 xoffset 0 yoffset 0

    play sound sfx_punch_1
    show pe punch yellow transparent as p13:
        truecenter zoom 1 rotate 150 xoffset -400 
    with wipe_atas(.15)
    # pause

    nd_narrator_black "Tapi Dawam tak gentar! Ia menerjang maju sambil menepis proyektil-proyektil itu!"
    scene inn gudang outside
    with Dissolve(.25)
    camera:
        zoom 1.5 xoffset 300
        ease 5.0 xoffset 400

    show aergia full_angry:
        zoom .45
        center 
        flip_image
        yanchor .79
        xoffset -200

    show aergia zorder 2:
        ease 5.0 xoffset -510
    pause 1.0

    play sound sfx_projectile_laser
    show pe red_projectile ball_0 transparent zorder 1 as a1:
        xoffset -500
        zoom .5 yoffset 200
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a2:
        xoffset -500
        zoom .5 yoffset 500
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a3:
        xoffset -500
        zoom .5 yoffset 400
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 1 as a4:
        xoffset -500
        zoom .5 yoffset 300
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a5:
        xoffset -500
        zoom .5 yoffset 550
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 1 as a6:
        xoffset -500
        zoom .5 yoffset 350
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a7:
        xoffset -500
        zoom .5 yoffset 250
        linear .25 xoffset 4000
    pause .2
    
    play sound sfx_projectile_laser
    show pe red_projectile ball_0 transparent zorder 3 as a8:
        xoffset -500
        zoom .5 yoffset 450
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a9:
        xoffset -500
        zoom .5 yoffset 550
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 1 as a10:
        xoffset -500
        zoom .5 yoffset 350
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a11:
        xoffset -500
        zoom .5 yoffset 250
        linear .25 xoffset 4000
    pause .2
    
    show pe red_projectile ball_0 transparent zorder 3 as a12:
        xoffset -500
        zoom .5 yoffset 450
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 1 as a13:
        xoffset -500
        zoom .5 yoffset 200
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a14:
        xoffset -500
        zoom .5 yoffset 500
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 3 as a15:
        xoffset -500
        zoom .5 yoffset 400
        linear .25 xoffset 4000
    pause .2

    show pe red_projectile ball_0 transparent zorder 1 as a16:
        xoffset -500
        zoom .5 yoffset 300
        linear .25 xoffset 4000
    pause .2

    pause 1.0
    hide aergia
    
    show dawam full_angry:
        zoom .45
        center 
        yanchor .79
        xoffset 200
        ease .5 xoffset 600

    # $ renpy.pause(0.5, hard=True)

    camera:
        zoom 1.5 xoffset -400
    with wipe_kiri(.5)

    $ renpy.pause(0.5, hard=True)

    play sound sfx_shadow_dash_2
    hide dawam
    with wipe_kanan(.5)
    # pause .5
    $ renpy.pause(0.5, hard=True)
    
    transform cin_atas:
        xpos 0 ypos -360
        size (1920, 360)
        easein 1.0 ypos 0
    
    transform cin_bawah:
        xpos 0 ypos 1080
        size (1920, 360)
        easein 1.0 ypos 720

    transform cin_out_atas:
        xpos 0 ypos 0
        size (1920, 360)
        easein .5 ypos -360

    transform cin_out_bawah:
        xpos 0 ypos 720
        size (1920, 360)
        easein .5 ypos 1080
        
    camera:
        ease .5 xoffset 0

    scene inn gudang outside:
        xoffset 230
        matrix_sketch
    
    show black as atas at cin_atas
    show black as bawah at cin_bawah

    show aergia full_angry:
        zoom .45
        center 
        flip_image
        yanchor .8
        xoffset -80
    with moveinleft


    pause .5
    
    show inn gudang outside:
        ease .5 xoffset 320

    show aergia:
        ease .5 xoffset -80

    nd_narrator_brown "Saat Aergia bersiap menyerang, Dawam tiba-tiba lenyap dari pandangan!"

    show inn gudang outside:
        ease .5 zoom 1.25 xoffset -220 yoffset -175

    show aergia zorder 1:
        ease .35 yoffset 550 zoom .8 xoffset -280

    pause .5
    play sound sfx_shadow_teleport
    show dawam full_angry behind aergia:
        xoffset -1000 zoom .8 yanchor .01
        idle
        ease .25 xoffset -0
     
    nd_narrator_brown "Tiba-tiba Dawam sudah berada dibelakang Aergia"
    scene black
    camera:
        truecenter zoom 1.0
    voice voice_3_16_401_dawam
    wd_dawam_black "Dasar lalat pengganggu!"
    
    voice voice_3_16_402_aergia
    nd_aergia_black "Hahaha, iya lalat. ya ya lalat ya \n{w=6.22}iya... TERUS EMANG KENAPA KALAU GW LALAT HAH!!"

    # CG here
    play sound sfx_punch_1
    show pe punch yellow 0 transparent as b1:
        truecenter
        rotate 20
    with wipe_bawah(.15)

    play sound sfx_punch_1
    show pe punch yellow 0 transparent as b2:
        truecenter
        yoffset -200
        rotate 20
        flip_image
    with wipe_bawah(.15)

    nd_narrator_black "Dawam menghantamkan kedua tangannya ke arah Aergia"
    play sound sfx_shadow_dash_1
    scene pe dash blue:
        zoom 1.0
        truecenter 
        ease 1.0 zoom 1.5 rotate 15
    pause 1.0

    scene inn gudang outside:
        truecenter
        zoom 1.65 xoffset 270
    
    pause .1
    show inn gudang outside:
        ease .5 xoffset 320
    pause .1
    show aergia full_angry:
        flip_image
        truecenter zoom .675 xoffset 200
        ease .5 xoffset -600 yoffset 300
        linear 0.05 xoffset -615
        linear 0.05 xoffset -585
        linear 0.05 xoffset -610
        linear 0.05 xoffset -590
        linear 0.05 xoffset -600
    with dissolve

    play sound sfx_body_fall
    $ renpy.pause(0.75, hard=True)
    nd_narrator_brown "Tepat sebelum menghantam tanah, Aergia langsung melapisi tubuhnya dengan energi pertahanan!"

    scene inn gudang outside:
        truecenter
        zoom 1.65 xoffset -270
    
    pause .1
    show inn gudang outside:
        ease .5 xoffset -600
    pause .1
    show dawam full_angry:
        truecenter zoom .675 xoffset 200
        ease .5 xoffset 550 yoffset 300
        linear 0.05 xoffset 565
        linear 0.05 xoffset 545
        linear 0.05 xoffset 560
        linear 0.05 xoffset 540
        linear 0.05 xoffset 550
    with wipe_kanan(.5)

    play sound sfx_body_fall
    $ renpy.pause(0.75, hard=True)
    nd_narrator_brown "Dawam mendarat dengan selamat setelah melancarkan serangan serangan udara yang bukan keahliannya." 
    define irisoutdawam = ImageDissolve("assets/effects/fade.png", 1.0, 8)

    show inn gudang outside:
        ease 1.0 zoom 2.0 xoffset -600
    play sound sfx_time_rewind_2
    show inn gudang outside at matrix_sketch 
    # ----------------------- PERLU DI FIXX------------------
    with irisoutdawam
    show dawam:
        matrixcolor TintMatrix("#ffffff")
        ease 1.0 zoom 1.0 yoffset 700 xoffset 200 matrixcolor TintMatrix("#000000")

    $ renpy.pause(1.0, hard=True)

    nd_narrator_brown "Meski begitu, ia tetap waspada sambil memperhatikan jelas kabut debu yang kian memudar."
    
    hide dawam full_angry
    with dissolve
    
    show black as atas at cin_atas
    show black as bawah at cin_bawah
    
    # pause 1.5
    $ renpy.pause(1.5, hard=True)
    
    show dawam full_angry:
        truecenter
        xoffset 1920 
        yoffset 700
        ease .35 xoffset 500
    # with moveinright
    $ renpy.pause(0.85, hard=True)
    # pause .5

    nd_narrator_brown "------!!!!"
    
    # play sound tanah retak
    show black as atas at cin_out_atas
    # pause
    show black as bawah at cin_out_bawah
    # pause 1.0
    $ renpy.pause(0.1, hard=True)
    hide atas
    hide bawah
    
    show dawam:
        ease .5 yoffset 700 
    $ renpy.pause(0.5, hard=True)
    play sound sfx_time_rewind_4
    show inn gudang outside:
        linear .5 matrixcolor TintMatrix("#ffffff")
    with circleirisout
    # pause 1.0
    $ renpy.pause(0.5, hard=True)

    play sound sfx_api_aergia
    show dawam:
        linear .05 yoffset 710
        linear .05 yoffset 700
        linear .05 yoffset 710
        linear .05 yoffset 700
        linear .05 yoffset 620
    show inn gudang outside:
        linear .05 yoffset 20
        linear .05 yoffset 0
        linear .05 yoffset 20
        linear .05 yoffset 0
        linear .05 yoffset 180
        linear .5 yoffset 0
    # pause .1
    $ renpy.pause(0.1, hard=True)
    hide dawam with dissolve
    # pause .2
    $ renpy.pause(0.2, hard=True)
    play sound sfx_api_aergia_burning
    show pe purple_flame flame_front as f1:
        zoom .75 yoffset 160 xoffset 1000
    show pe purple_flame flame_behind as f2:
        zoom .75 yoffset 160 xoffset 750
    show pe purple_flame flame_front as f3:
        zoom .75 yoffset 160 xoffset 500
    show pe purple_flame flame_full as f4:
        zoom .75 yoffset 160 xoffset 250
    show pe purple_flame flame_front as f5:
        zoom .75 yoffset 160 xoffset 0
    show pe purple_flame flame_behind as f6:
        zoom .75 yoffset 160 xoffset -1000
    show pe purple_flame flame_front as f7:
        zoom .75 yoffset 160 xoffset -750
    show pe purple_flame flame_full as f8:
        zoom .75 yoffset 160 xoffset -500
    show pe purple_flame flame_behind as f9:
        zoom .75 yoffset 160 xoffset -250
    with Dissolve(.2)
    nd_narrator_brown "Semburan api ungu yang keluar dari tanah dengan kuatnya diikuti semburan-semburan api lainnya, memaksa Dawam untuk berpindah."
    
    play sound sfx_shadow_dash_1
    scene pe dash blue:
        truecenter
        zoom 1.0
        ease .5 zoom 1.6 rotate -20

    pause 0.5
    scene black:
        truecenter
        zoom 1.0
    # pause
    play sound sfx_punch_1
    show pe punch purple transparent as d1:
        truecenter zoom .65 rotate 270 xoffset -200 yoffset -100
    pause 0.2
    play sound sfx_punch_1
    show pe punch purple transparent as d2:
        truecenter zoom .65 xoffset -200 yoffset -100
        flip_image
    with wipe_kanan(.25)

    hide d1 
    hide d2 
    with Fade(.25, .0, .0)

    play sound sfx_punch_1
    show pe punch swipe transparent as d3:
        truecenter
    with wipe_kiri(.25)

    camera:
        zoom 1.0
        truecenter

    nd_narrator_black "Belum sempat menyentuh tanah, Aergia melesat dari kepulan debu dan melayangkan pukulan telak yang membuat Dawam terpental jauh!"
    
    # TODO: marker do switch place

    scene inn gudang outside:
        truecenter
        zoom 1.65 xoffset 250
        # ease 5.0 xoffset 400
    with Dissolve(.25)

    play sound2 sfx_aergia_red_beam
    scene pe red_blast full_CG:
        truecenter 
        flip_image
        zoom 1.75 xoffset -720 yoffset -405
    with wipe_j_bawah(1.0)

    # pause 1.0

    show layer master at looping_shake
    show pe red_blast full_CG:
        linear .75 zoom 1.0 xoffset 0 yoffset 0

    nd_narrator_brown "Tepat ketika mendarat, sebuah pusaran energi melesat mengarah tepat padanya."

    scene black with fade

    play sound sfx_projectile_laser_parried
    show pe punch yellow 0 transparent as s1 with wipe_kiri(.15):
        truecenter rotate 12 yoffset -200
    play sound sfx_projectile_laser_parried
    show pe punch yellow 0 transparent as s2 with wipe_kanan(.15):
        truecenter
        flip_image rotate 22 yoffset -200

    # pause

    nd_narrator_black "Sebelum sempat mengenai tubuhnya, Dawam menepuk kedua tangannya, menghasilkan gelombang angin yang sanggup memecah pusaran energi itu."

    # scene pe red_blast full_CG at flip_image
    # with Dissolve(1.0)

    # pause 

    # scene inn gudang outside:
    #     truecenter zoom 1.75 xoffset -650 yoffset 175
    # show dawam angry at right
    
    # show inn gudang outside:
    #     linear .5 xoffset -600 yoffset 150
    #     linear .5 xoffset -600 yoffset 150
    #     linear .5 xoffset -600 yoffset 150
    #     linear .5 xoffset -600 yoffset 150

    # ---

    show aergia at speaking
    voice voice_3_16_403_aergia
    nd_aergia_black "BAJINGAN! Berhenti ganggu gw, DASAR BANGSAT!"
    show aergia at idle

    scene inn gudang outside:
        truecenter
        zoom 1.65 xoffset -270
    
    pause .1
    show inn gudang outside:
        ease .5 xoffset -600
    pause .1
    show dawam full_angry:
        truecenter zoom .675 xoffset 200
        ease .5 xoffset 600 yoffset 300
        linear 0.05 xoffset 615
        linear 0.05 xoffset 585
        linear 0.05 xoffset 610
        linear 0.05 xoffset 590
        linear 0.05 xoffset 600
    with wipe_kanan(.5)
    
    play sound sfx_body_fall

    # pause 1.0
    $ renpy.pause(1.0, hard=True)

    play sound sfx_shadow_dash_1
    show flame_front behind dawam at custom_sprite_pos(x=-4.0, y=0.5), silhouette
    show flame_behind at custom_sprite_pos(x=-4.0, y=0.5), silhouette
    with wipe_atas(0.2)

    nd_narrator_brown "Begitu berbalik untuk menyerang, tubuh Dawam mendadak lumpuh dan terikat energi hitam. Padahal Aergia masih berada beberapa meter darinya!"

    
    # show dawam at speaking
    voice voice_3_16_404_dawam
    wd_dawam_brown "Keuugh..."
    # show dawam at idle
    
    show aergia at speaking
    voice voice_3_16_405_aergia 
    nd_aergia_brown "Bahkan pas lu lawan orang bodo kaya gua aja lu kalah ya?  hah~"
    
    voice voice_3_16_406_aergia
    nd_aergia_brown "Atau lu nya aja yg lebih bodo daripada gw?"
    show aergia at idle

    hide dawam
    hide flame_front
    hide flame_behind
    show layer master at looping_shake
    play sound sfx_dark_charge_release
    show aergia full_psycho:
        zoom .75
        center 
        flip_image
        yoffset 400
        truecenter
    with dissolve

    # pause 

    init python:
        renpy.add_layer("effects", above="master")
        

    label gokil:
        show pe particle ring transparent as z1 onlayer effects:
            truecenter
            zoom .5 
            rotate 270
            yoffset 100 xoffset 400
            ease 5.0 xoffset -200 

        show pe particle ring transparent as z2 onlayer effects:
            truecenter
            zoom .4 
            rotate 270
            yoffset 100 xoffset 500
            ease 5.0 xoffset -150

        show pe particle ring transparent as z3 onlayer effects:
            truecenter
            zoom .3 
            rotate 270
            yoffset 100 xoffset 600
            ease 5.0 xoffset -100
        
        show aergia:
            ease 5.0 xoffset -510
        
        show inn gudang outside:
            ease 5.0 xoffset 450

        with { "effects": wipe_kiri(5.0) }
        $ renpy.pause(5.0, hard=True)

    # pause 
    scene black 
    hide z1
    hide z2
    hide z3
    with fade

    play sound sfx_aergia_beam_punch
    show pe punch purple transparent as p1:
        rotate 50
        yoffset -750
        xoffset -200
    with wipe_kiri(.15)
    hide p1
    with Fade(.1, .0, .0)

    play sound sfx_aergia_beam_punch
    show pe punch purple transparent as p2:
        rotate 215
        center
        yoffset 300
        xoffset 0
        zoom 0.7
        flip_image
    with wipe_atas(.15)
    hide p2
    with Fade(.1, .0, .0)

    play sound sfx_aergia_beam_punch
    show pe punch purple transparent as p3:
        rotate 105
        center
        yoffset 300
        xoffset 0
        zoom 0.7
        flip_image
    with wipe_bawah(.15)
    hide p3
    with Fade(.1, .0, .0)
    
    play sound sfx_aergia_beam_punch
    show pe punch purple transparent as p4:
        rotate 0
        center
        yoffset 250
        xoffset 100
        zoom 0.6
    with wipe_kiri(.15)

    play sound sfx_aergia_beam_punch
    show pe punch purple transparent as p5:
        rotate 10
        center
        yoffset 300
        xoffset -100
        zoom 0.75
        flip_image
    with wipe_kanan(.15)

    nd_narrator_black "Aergia melepaskan tembakan energi pekat berkecepatan tinggi! Meski ditepis, satu proyektil telak menghantam ulu hati Dawam, membuatnya lumpuh"
    
    show layer master at shake
    play sound sfx_heavy_punch_2
    nd_narrator_black "Tak berhenti di sana, dua gundukan tanah melesat tepat ke arah dagu Dawam yang membuat dia terpental jauh saking kuatnya."
    
    scene black with fade

    play sound2 sfx_dark_energy_aergia loop
    $ unlock_cg("cg_arc_3_scene_16_aer_cg")
    show cg_arc_3_scene_16_aer_cg:
        xalign 0.3
        yalign 0.5
        zoom 0.9
        alpha 0.0
        ease 3.0 alpha 1.0
        ease 4.0 zoom 0.5 xalign 0.5 yalign 0.5
    show layer master at looping_shake

    nd_narrator_black "Aergia berjalan dengan sebuah bola energi yang berputar di telapak tangannya,"
    
    nd_narrator_black "ketika debu-debu di tempat jatuhnya Dawam memudar, tampak Dawam terduduk sembari tersenyum dengan darah segar yang mengalir dari mulutnya."
    
    show aergia at speaking
    # nd_aergia_brown "Tch"
    
    voice voice_3_16_407_aergia
    nd_aergia_black "Haa... Udahlah, nyerah aja. Lagian buat apa sih bangkit-bangkit terus kalau endingnya terus sama kayak gini terus ha?! Udahlah."
    show aergia at idle

    scene black with dissolve

    nd_narrator_black "Dawam berdiri sembari menyeka luka di wajah."
                
    stop sound2
    # show dawam at speaking
    camera:
        xalign 0.5
        yalign 0.45
        zoom 3.0
    show dawam hurt_smile at center with fade
    voice voice_3_16_409_dawam
    wd_dawam_black "{i}Waruni na{/i}... tapi kali ini kupastikan lebih menyenangkan!"
    # show dawam at idle
    stop sound2

    scene black
    camera
    with fade

    # play sound kretek tangan
    stop music
    jump scene_17
    
    return