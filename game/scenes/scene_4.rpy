# label start:

label scene_4:
    # play music bgm_scene3_forest volume 1.0 loop
    camera
    play sound sfx_ambience_grasak_grusuk_daun_scene3 volume 0.5 loop
    scene transition_screen orange concentrationline02_w with dissolve
    show yuura netral eff_sweat_w at center, speaking with easeinright
    nd_narrator_brown "Aku terus berjalan, melewati pepohonan yang entah kenapa terasa sangat familiar. Tapi, meski terus berjalan, aku rasa aku sudah berputar-putar di tempat ini selama berjam-jam tanpa menemukan jalan keluar."

    play sound sfx_expression_sweat
    show yuura scared eff_sweat_w
    nd_narrator_brown "Kaki ku lemas, rasanya sangat sakit sekali. Aku benar-benar terus berjalan sepanjang hari, tapi tetap saja berakhir di tempat yang sama."
    stop sound 
    play music bgm_scene4 volume 1.0 loop
    
    scene hutan kuil with fade
    show yuura netral at center, speaking with easeinright
    nd_narrator_brown "Sampai akhirnya aku mendengar suara dari sebuah gitar yang menuntunku menuju sebuah kuil kecil di dalam hutan."
    
    show yuura at flip_loop_left
    nd_narrator_brown "Aku melihat sekitar, seraya mencari siapa yang memainkan gitar di hutan ini."
    
    show yuura eff_sweat_w
    nd_narrator_brown "Aku berjalan dengan tubuh yang terhuyung-huyung, rasanya tubuhku seperti dipukul palu besar."
    
    nd_narrator_brown "Aku mencoba berkeliling untuk mencari sumber suara itu dengan harapan bahwa aku akan bertemu seseorang."
    
    hide yuura
    show yuura none netral at right, face_flip, speaking
    with fade
    show haruto happy at left with easeinleft
    # pause 0.5
    $ renpy.pause(0.5, hard=True)
    
    show yuura none netral at right, face_default, speak_in_mind
    # nd_narrator_brown "Tanpa ku sadari seseorang datang menghampiriku dari belakang, membuatku berteriak kencang"
    
    play sound sfx_expression_shocked
    show yuura eff_surprise_y scared
    nd_you_brown "AHH!!"
    
    play sound sfx_expression_surprised
    show haruto happy eff_exclamation_y at speaking
    show yuura none at idle
    voice voice_1_4_39_haruto
    wd_unknown_brown "Aneki? Kenapa kamu bisa ada disini?" 
    
    camera:
        zoom 2.0
        xalign 0.7
        yalign 0.3
    show haruto at idle
    play sound sfx_expression_sweat
    show yuura eff_sweat_w netral at speak_in_mind
    nd_you_brown "(Sepertinya dia mengenaliku, sebaiknya aku berpura-pura mengenalinya juga.)"
    
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    show yuura at speaking
    nd_you_brown "Ah... erm a-aku sedang jalan-jalan saja kok."
    
    show haruto at speaking
    show yuura none at idle
    voice voice_1_4_41_haruto
    wd_unknown_brown "Oh begitukah? Bukannya jam segini harusnya kamu masih di penginapan ya?"
    
    show haruto at idle
    show yuura eff_sweat_w at speaking
    nd_you_brown "Ah... ermm... aku hanya bosan saja hahaha."
    
    show haruto sad eff_exclamation_y at speaking
    show yuura none at idle
    voice voice_1_4_43_haruto
    wd_unknown_brown "Kenapa kamu terlihat sangat berantakan? Apa kamu baik-baik saja?"
    
    show haruto none at idle
    show yuura eff_sweat_w at speaking
    nd_you_brown "I-Itu tidak penting sekarang, b-bisakah kamu menemani ku menuju jalan keluar dari hutan ini?"
    
    show haruto eff_question_mark_r at speaking
    show yuura none at idle
    voice voice_1_4_45_haruto
    wd_unknown_brown "Tentu? Tapi tumben banget kamu ingin ditemani seperti ini. Biasanya juga kamu pergi sendiri." 
    
    show haruto none at idle
    show yuura eff_sweat_w at speaking
    nd_you_brown "K-Karena aku sudah terlalu lelah berkeliling hutan ini, makanya aku minta ditemani."
    
    camera:
        zoom 2.0
        xalign 0.7
        yalign 0.3
    with dissolve
    show haruto at idle
    show yuura none happy at speak_in_mind
    nd_narrator_brown "Dia tampak bingung dengan alibiku, tapi dia tetap percaya padaku dengan sepenuh hatinya."
    
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve
    show haruto exhausted eff_laugh_r at speaking
    show yuura none at idle
    voice voice_1_4_47_haruto
    wd_unknown_brown "Baiklah, biar aku antarkan kamu kembali ke penginapan." 
    
    show haruto happy none at idle
    play sound sfx_expression_surprised
    show yuura eff_question_mark_r netral at speaking
    nd_you_brown "Penginapan? Bangunan besar yang bergaya jepang itu? K-Kenapa kita harus kesana?"
    
    show haruto at speaking
    show yuura none at idle
    voice voice_1_4_50_haruto
    wd_unknown_brown "Loh? Bukannya jalan keluar dari hutan ini memang di penginapan ya?" 
    
    show haruto sad at speaking
    voice voice_1_4_51_haruto
    wd_unknown_brown "Anee.. kamu yakin baik-baik saja?"
    
    show haruto at idle
    show yuura eff_sweat_w at speaking
    play sound sfx_expression_sweat
    nd_you_brown "Y-ya.. aku baik-baik saja, um.."
    
    show haruto exhausted eff_laugh_y at speaking
    show yuura none at idle
    voice voice_1_4_53_haruto
    wd_haruto_brown "Haruto anee, namaku Haruto." 
    
    show haruto none at idle
    show yuura at idle
    nd_narrator_brown "Haruto hanya bisa terdiam dan tertawa kecil melihat diriku yang seperti orang linglung."
    
    show haruto at idle
    show yuura at speaking
    nd_you_brown "Haruto, mengapa kamu mau membantuku?"
    
    show haruto happy
    show yuura at idle
    nd_narrator_brown "Aku menatapnya dengan keheranan, karena sepanjang pagi tadi aku terus saja mengalami kesialan, membuatku curiga padanya."
    
    show haruto exhausted eff_laugh_y at speaking
    show yuura at idle
    voice voice_1_4_56_haruto
    wd_haruto_brown "Hahaha.. pertanyaan macam apa itu Anee? tentu saja aku membantumu. Karena kamu selalu membantuku."
    
    camera:
        zoom 2.0
        xalign 0.7
        yalign 0.3
    with dissolve
    show haruto at idle
    show yuura at speak_in_mind
    nd_narrator_brown "Aku bingung dengan maksudnya, tapi aku seperti merasakan sesuatu yang nostalgia dalam dirinya."
    
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
    with dissolve
    scene inn entrance_2 with fade
    show haruto happy none at ease_custom(offscreenright, left, 1.3)
    show yuura happy none at ease_custom(offscreenright, right, 2.0)
    nd_narrator_brown "Haruto pun mengantarkan ku sampai di depan gerbang penginapan." 
    
    show haruto at ease_custom(left, offscreenright, 1.8)
    show yuura at center with ease
    nd_narrator_brown "Dia pun pamit karena masih ada banyak hal yang harus dia lakukan."
    
    show yuura happy at face_flip with dissolve

    nd_narrator_brown "Aku berterimakasih banyak pada Haruto atas kebaikannya. Dia hanya tersenyum sembari berjalan menjauh menuju hutan, dan menghilang dari pandanganku."
        # $ quick_menu = False
    stop music
    jump scene_5