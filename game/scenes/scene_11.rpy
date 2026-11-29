# label start:

label scene_11:

    scene inn parkiran with Dissolve(2.0)
    
    # play music "<loop 10>audio/sfx/SFX_Action_Melangkah_Scene7-18.ogg"
    play music bgm_scene1_start volume 1.0 loop

    show yuura netral at face_flip, ease_custom(offscreenleft, offscreenright, 15.0) zorder 10
    
    # pause 2.0
    $ renpy.pause(2.0, hard=True)
    show josua netral at ease_custom(offscreenright, left, 10.0), idle
    show ibe netral at ease_custom(offscreenright, right, 10.0), idle

    nd_narrator_brown "Aku melanjutkan perjalananku. Aku masih sangat bingung dengan semua yang terjadi seharian ini, namun aku harus tetap bersikap normal agar tidak dicurigai orang-orang."

    show josua eff_exclamation_r at speaking, left
    show ibe at idle, right
    voice voice_2_11_163_josua
    wd_unknown_brown "{font=alien}Ibe be Yuura tadi Ibe, gokil juga baru nyampe udah ketemu artis kita{/font}\n(Be be Yuura tadi Ibe, gokil juga baru nyampe udah ketemu artis kita.)"

    # play sound people chatter

    show ibe at speaking
    show josua none at idle
    voice voice_2_11_164_ibe
    wd_ibe_brown "{font=alien}Yuura? kamu yakin itu Yuura?{/font}\n(Yuura? kamu yakin itu Yuura Jos?)"

    show ibe at idle
    show josua at speaking
    voice voice_2_11_163_josua
    wd_josua_brown "{font=alien}Kok gitu? emangnya ada yang salah kah?{/font}\n(Kok gitu? Emang ada yang salah kah?)"

    show ibe at speaking
    show josua at idle
    voice voice_2_11_164_ibe
    wd_ibe_brown "{font=alien}Nggak, cuman firasat aja{/font}\n(Nggak, cuman firasat aja.)"

    show ibe at idle
    show josua at speaking
    voice voice_2_11_163_josua
    wd_josua_brown "{font=alien}Ah ngibul kamu, mending kita beli YOYU biar kamu nggak halusinasi. {/font}\n(Ah ngibul kamu, mending kita beli YOYU biar kamu nggak halusinasi lagi.)"
    
    # hide ibe
    # hide josua
    # with dissolve
    show josua at idle, ease_custom(left, offscreenleft, 7.0)
    show ibe at idle, ease_custom(right, offscreenleft, 6.0)

    # nd_narrator_brown "Mendengar itu aku hanya bisa diam, tak peduli. Aku rasa ini semua hanya kesalahan dan akan segera selesai."
    
    scene garden_2
    show aergia netral at left, silhouette
    with fade

    show axia cute at ease_custom(offscreenright, right, 5.0), idle

    stop music fadeout 1.0
    play music bgm_scene15_judgment volume 1.0 loop fadein 1.0
    $ renpy.music.set_volume(0.4, channel="music")

    nd_narrator_brown "(Sementara itu di tempat lain, Axiaregis bertemu dengan seseorang yang misterius.)"
    
    show axia at right, idle

    nd_narrator_brown "(Wajahnya yang terlihat sangat lelah dengan semua ini membuatnya hawa sekitarnya makin suram. Dia berdiri diam menatap orang pacaran di taman tanpa bergeming sedikit pun.)"
    
        # Aergia
    
    show aergia at silhouette, face_flip, speaking
    voice voice_2_11_165_aergia
    wd_unknown_brown "Ha... Lu lagi lu lagi, kenapa sih harus selalu lu terus yang datang ke tempat gua, hah?"
    show aergia at silhouette, idle
    
    show axia sassy eff_sparkle at speaking
    voice voice_2_11_166_axiaregis
    wd_axiaregis_brown "Kira-kira kenapa ya? Apa jangan-jangan aku suka kamu? Kyahh~"
    show axia none at idle
    
    play sound sfx_api_aergia
    show pe purple_flame flame_full at custom_sprite_pos(x=-3.0, y=0.5) with Dissolve(0.2)
    # pause 0.3
    # play sound sfx_api_aergia_burning volume 0.8 loop
    show axia hurt at shake
    # pause 0.4
    $ renpy.pause(0.4, hard=True)
    play sound sfx_api_aergia_burning volume 0.8 loop
    nd_narrator_brown "Api langsung membakar Axiaregis{nw}"
    extend "."
    
    show aergia at silhouette, speaking
    voice voice_2_11_167_aergia
    wd_unknown_brown "Eh bangsat! Jijik banget anjing!" 
    
    voice voice_2_11_168_aergia
    wd_unknown_brown "Kenapa sih lu tiap dateng tuh selalu aja bikin gua kesel, hah?"
    show aergia at silhouette, idle
    
    show axia at speaking
    voice voice_2_11_169_axiaregis
    wd_axiaregis_brown "T-Tolonggg ahhh panassss...wuhahahaha.."
    stop sound fadeout 1.0
    hide pe purple_flame flame_full with dissolve
    show axia at idle
    
    show aergia at silhouette, speaking
    voice voice_2_11_170_aergia
    wd_unknown_brown "Cukup! Jelaskan alasan lu ada sini dan pergi dari sini sekarang!"
    show aergia at silhouette, idle
        
    show axia cute at speaking
    voice voice_2_11_171_axiaregis
    wd_axiaregis_brown "Dinginnya… apa kau tak bisa lembut pada orang seimut diriku ini?"
    show axia at idle
    
    show aergia angry at silhouette, speaking
    voice voice_2_11_172_aergia
    wd_unknown_brown "Ha.. ngomong atau lu mau beneran gua jadiin femboy bakar sekarang, hah?"
    show aergia at silhouette, idle
        
    show axia netral at speaking
    voice voice_2_11_173_axiaregis
    wd_axiaregis_brown "Baiklah-baiklah... ini semua tentang Yuura."
    show axia at idle
    
    show aergia at silhouette, speaking
    voice voice_2_11_174_aergia
    wd_unknown_brown "Hah Yuura?! Emangnya, kenapa sama si Yuura?"
    show aergia at silhouette, idle

    show axia sassy eff_sparkle at speaking
    voice voice_2_11_175_axiaregis
    wd_axiaregis_brown "Sebenarnya..."
    show axia at idle
    
    # hide axia with dissolve
    # hide aergia with dissolve

    scene garden_1     
    show extras_1 netral eff_realization at custom_sprite_pos(y=0.65):
        zoom 0.2
    
    show extras_3 netral at custom_sprite_pos(x=-0.2, y=0.5):
        zoom 0.3
        rotate -210

    show garden_1_bush
    
    show extras_2 netral eff_realization at custom_sprite_pos(x=0.37, y=0.73):
        zoom 0.23
        xzoom -1.0

    with dissolve
    $ renpy.music.set_volume(1.0, channel="music")
    play music bgm_scene1_start volume 1.0 loop

    show yuura netral at custom_sprite_pos(x=1.5) with easeinright


    nd_narrator_brown "Sembari berkeliling mencari jalan keluar, aku jadi tersadar dengan seberapa janggalnya tempat ini."

    nd_narrator_brown "Tidak peduli kemanapun aku pergi, selalu ada saja kejadian yang membuat orang geleng kepala,"

    extend " contohnya:"

    show yuura none at idle
    show extras_1 netral at speak_in_mind
    show extras_2 netral at idle
    voice voice_2_11_163_josua
    wd_unknown_brown "Weh Ber! Lagi ngapain?"

    show extras_2 netral at speak_in_mind
    show extras_1 netral at idle
    voice voice_2_11_164_ibe
    wd_cyber_brown "Nyari orang Bun. Liat Ivan sama Rian ga Bun?"

    show extras_1 netral at speak_in_mind
    show extras_2 netral at idle
    voice voice_2_11_163_josua
    wd_kebun_brown "Oh Rian tadi lagi jalan-jalan sama kuda nil kesana."

    camera:
        zoom 2.0
        xalign 1.0
        yalign 0.25
    show extras_1 netral at idle
    show yuura scared eff_pale at speaking
    nd_you_brown "Kuda nil...? {w}Jalan-jalan...?"


    camera:
        zoom 2.0
        xalign 0.3
        yalign 0.5
    show yuura netral none at idle
    show extras_1 netral at speak_in_mind
    show extras_2 netral at idle
    voice voice_2_11_163_josua
    wd_kebun_brown "Untuk Ivan... liat aja ke belakang. Gund*mnya masuk ke rerumputan, katanya tadi dia yakin liat robotnya bisa terbang jadi cobalah dia lempar."

    camera:
        zoom 2.0
        xalign 1.0
        yalign 0.25
    with dissolve

    # show extras_1 netral at idle
    # show yuura netral at speak_in_mind
    # nd_you_brown "..."

    show yuura none at speak_in_mind
    nd_narrator_brown "Aku pikir buku tamu ini melebih-lebihkan dengan berbagai macam hobi dan detail absurd tentang pengunjungnya. Tapi tak kusangka bahwa yang ditulis benar-benar sama dengan aslinya."

    show yuura happy at speak_in_mind
    nd_narrator_brown "Tapi melihat mereka, ada rasa hangat yang timbul di dalam dadaku."

    # hide yuura with easeoutleft

    # nd_narrator_brown "Melihat rangkaian kejanggalan ini, aku memutuskan untuk kembali berjalan."

    camera:
        zoom 3.0
        xalign 1.0
        yalign 0.35

    show yuura happy eff_sigh at speak_in_mind
    nd_you_brown "...tempat gak jelas."

    show yuura at idle

    # ===

    # nd_narrator_brown "Semakin lama aku berkeliling, semakin aku melihat banyak mahkluk aneh disekitar sini."
    
    # nd_narrator_brown ", ada seseorang yang sangat menyukai gundam bernama Ivan."
    
    # nd_narrator_brown "Ada juga seseorang om-om berbaju batik putih yang sedang berkebun. Terus ada seorang anak laki-laki yang sedang berbicara dengan kuda nil? Ah entahlah aku tidak mengerti lagi."
    
    # # # show yuura netral at center, idle
    # nd_narrator_brown "Aku benar-benar bingung dengan situasi di tempat ini, terkadang mereka terlihat santai dan tenang."
    
    # show extras_1 netral none
    # show extras_2 netral none
    # show extras_1 netral eff_yelling
    # show extras_2 netral eff_yelling

    # nd_narrator_brown "Tapi terkadang mereka terlihat sangat ricuh."
    
    # nd_narrator_brown "Aku terus bergerak, tanpa memperdulikan apapun di sekitarku. Aku hanya ingin beristirahat dari semua keanehan ini."

    stop music
    jump scene_12

    return