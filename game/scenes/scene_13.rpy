# label start:

label scene_13:

    camera
    scene inn resepsionis
    with Dissolve(1.0) 

    show yuura netral at face_flip, ease_custom(offscreenleft, center, 7.0)

    nd_narrator_brown "Aku berjalan menuju kamar itu untuk mengembalikan botol ini ke tempat semula."
    
    $ renpy.music.set_volume(1.0, channel="music")
    play music bgm_scene1_foto_foto_kenangan fadein 1.0 loop

    show yuura at face_flip, center
    nd_narrator_brown "Tapi entah mengapa aku banyak sekali mendengar hal-hal aneh di sekitar, mereka tampak seperti sedang membicarakanku."
    
    camera:
        zoom 2.0
        xalign 0.55
        yalign 0.25
    show yuura scared eff_sweat_w
    nd_narrator_brown "Apakah fakta bahwa aku hanya berpura-pura menjadi Yuura sudah tersebar?"
    
    nd_narrator_brown "Tepat ketika aku sedang melamun, aku mendengar suara langkah kaki dengan cepat menghampiriku."

    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0

    play music bgm_scene1_rock volume 1.0 loop
    # play sound pressure

    play sound sfx_punch_4
    scene pe kick kick_set_alter:
        zoom 0.95
        xzoom -1
        xalign 0.5
        yalign 0.5
        linear 0.5 zoom 1.05
    with Flash

        # play sound pressure
        # Use CG here
    nd_narrator_brown "Seseorang melancarkan tendangan ke arahku.{w=0.5}{nw}" 
    
    scene inn resepsionis
    show yuura scared none at face_flip, center
    # pause 0.2
    $ renpy.pause(0.2, hard=True)
    # play sound sfx_action_whoosh_scene13_16
    # show yuura at face_flip, ease_custom(center, left, 0.25)

    # nd_narrator_brown "Tapi sebelum sempat bereaksi{w=0.5}{nw}"

    play sound sfx_shadow_teleport
    show pe purple_flame flame_full at custom_sprite_pos(x=0.5, y=0.5), silhouette
    show yuura at face_flip, consumed_by_darkness

    # pause 0.2
    $ renpy.pause(0.2, hard=True)
    hide pe purple_flame flame_full with dissolve
    # scene inn resepsionis with fast_fade

    # nd_narrator_brown "Pijakanku tiba-tiba menghilang dan aku tenggelam ke dalam kegelapan.."

    hide yuura
    
        # play sound wind blow

    show akasyah angry at left, idle with easeinleft
    show dityo angry at right, idle with easeinright
    
    # pause 0.5
    $ renpy.pause(0.5, hard=True)
    show akasyah eff_angry at speaking
    voice voice_3_13_197_akasyah
    nd_akasyah_brown "BRENGSEK SEIYA!!!"
    show akasyah at idle
    
    show dityo at speaking
    voice voice_3_13_198_dityo
    nd_dityo_brown "Berhasil kabur lagi?"
    show dityo at idle
            
    show akasyah none at speaking
    voice voice_3_13_199_akasyah
    nd_akasyah_brown "Hah? Kabur? Dari gue? Ga mungkin! Ga bakal gua biarin si tua itu kabur dari gua. Gimana Dit? Lu udah nemu belum kelemahannya si Seiya?"
    show akasyah at idle
    
    show dityo at speaking
    voice voice_3_13_201_dityo
    nd_dityo_brown "Udah. Menurut pengamatanku, Seiya hanya dapat berpindah dari radius 20 meter dari tempat ia terakhir berdiri."
    show dityo at idle
            
    show akasyah eff_question_mark_r at speaking
    voice voice_3_13_202_akasyah_1
    nd_akasyah_brown "HAH 20 METER?{nw}" 
    
    show akasyah smug eff_sparkle at speaking
    voice voice_3_13_202_akasyah_2
    extend " Ya elah segitu doang mah bisa gua kejar!{nw}"
    
    show akasyah angry eff_angry at speaking
    voice voice_3_13_202_akasyah_3
    extend " Berani nya si Seiya itu merusak rencana gua!"
    
    play sound sfx_action_whoosh_scene13_16
    hide akasyah 
    with moveoutright
    
        # play sound whoosh
    
    nd_narrator_brown "Akasyah berlari meninggalkan Dityo sendirian."
    
        # play krik krik
    show dityo eff_exclamation_r at speaking
    voice voice_3_13_203_dityo_1
    nd_dityo_brown "WOI! TUNGGU, EMANGNYA LU TAU DIA LARI KE...{nw}"
    
    voice voice_3_13_203_dityo_2
    show dityo eff_sigh at speaking
    extend " Ah sudahlah, tidak ada untungnya mengharapkan dia untuk bekerja sama."
    show dityo at idle
    play sound sfx_action_whoosh_scene13_16
    hide dityo with moveoutright
    # stop music
    jump scene_14

    return