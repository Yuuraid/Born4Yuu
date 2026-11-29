label scene_10:
    
    scene transition_screen orange concentrationline02_w with fade
    show yuura scared at ease_custom(offscreenright, center, 0.5), speaking

    nd_narrator_brown "Aku berlari tanpa melihat ke belakang, tak peduli dengan pertengkaran mereka berdua. Saat ini yang paling penting adalah keselamatanku."

    hide yuura with easeoutleft
    stop music
    scene inn ruang_tamu_2
    show dityo netral mahakarya at left, silhouette
    with fade

    show yuura scared at ease_custom(offscreenright, left, 0.5), idle
    # pause 0.5
    $ renpy.pause(0.5, hard=True)
    play music bgm_scene1_jade_bottle volume 1.0 loop
    show yuura none at ease_custom(left, center, 0.2), idle
    nd_narrator_brown "Meskipun aku sudah lolos dari mereka berdua, keberuntunganku tidak bertahan selama itu. Aku bertemu om-om yang tadi mengejarku. Apakah dia menungguku disini?"
    
    camera:
        zoom 2.0
        xalign 0.1
        yalign 0.0
    show dityo at speaking, silhouette
    voice voice_2_10_101_dityo
    wd_unknown_brown "Fufufufu.. mau ke mana kamu Anee?"
    
    voice voice_2_10_102_dityo
    wd_unknown_brown "Aku kan udah bilang kamu ga bakal bisa pergi dariku..."
    
    show yuura angry eff_angry at speaking
    show dityo at idle, silhouette
    # nd_you_brown "Apasih! Minggir! Aku sudah muak banget ya sama kalian semua! Dari pagi dikejar-kejar mulu"

    camera:
        zoom 2.0
        xalign 0.5
        yalign 0.3
    nd_you_brown "Apasih! Minggir! Aku sudah muak banget ya dari tadi lari-lari mulu, aku mau pergi dari sini!"
    
    show dityo eff_sweat_b at speaking, silhouette
    show yuura at idle
    voice voice_2_10_104_dityo
    wd_unknown_brown "T-Tapi Anee, bukannya--"
        # show yuura shake??
    
    show yuura angry at speaking
    show dityo none at idle, silhouette
    show layer master at shake
    nd_you_brown "MINGGIR!"
    
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0

    show yuura at idle
    show yuura at custom_sprite_pos(x=0.2) with ease
    play sound sfx_card_destroyed
    hide dityo
    show dityo netral behind yuura at left, silhouette 
    show layer master at shake
    # pause 0.2
    show yuura none at center with ease

    # pause 0.4
    $ renpy.pause(0.4, hard=True)
    # nd_narrator_brown "Aku berusaha menerobos melewati orang itu, tapi sayangnya, mahakarya yang ia bawa tersenggol dan hancur."
        # nd_you_brown "DIEM! (Aku memukul tangan Dityo dan bikin mahakaryanya jatuh.)"
    
    camera:
        zoom 2.0
        xalign 0.5
        yalign 0.3
    show yuura scared eff_pale at speaking
    nd_you_brown "Ah..."
    
    camera:
        zoom 2.0
        xalign 0.1
        yalign 0.0
    show dityo at speak_in_mind, silhouette
    show yuura none at idle
    wd_unknown_brown "..."
    show dityo at speaking, silhouette
    voice voice_2_10_107_dityo
    wd_unknown_brown "Kenapa ne? Kenapa kamu jadi seperti ini? Ini bukan seperti Anee yang aku kenal..."
    
    voice voice_2_10_108_dityo
    wd_unknown_brown "Yuura yang kukenal tidak akan langsung merusak barang orang lain! Dia orang yang baik, penyayang."
        # show dityo marah with shake??

    $ renpy.run(QuickSave())

    show layer master at shake
    voice voice_2_10_109_dityo
    nd_unknown_brown "BUKAN ORANG YANG KASAR KAYAK GINI!"

    show dityo at idle, silhouette
    camera:
        zoom 1.0
        xalign 0.0
        yalign 0.0
        # show yuura with shake??
    # stop music
        # play music foto mantan fadein(1.0)
    menu:
        "APA SIH! ORANG DARI AWAL JUGA KAMU YANG NGEJAR-NGEJAR AKU! KENAPA SEMUA MALAH JADI AKU YANG SALAH!":
            $ dityo_route = "Bad end"
            camera:
                zoom 2.0
                xalign 0.5
                yalign 0.3
            # play music bgm_scene1_foto_foto_kenangan volume 1.0 loop
            show yuura angry eff_angry at speaking
            show dityo at idle, silhouette
            nd_you_brown "APA SIH! ORANG DARI AWAL JUGA KAMU YANG NGEJAR-NGEJAR AKU! KENAPA SEMUA MALAH JADI AKU YANG SALAH!"
                # show yuura panik
                # show dityo serius
            
            camera:
                zoom 2.0
                xalign 0.1
                yalign 0.0
            show dityo at speaking, silhouette
            show yuura none at idle
            voice voice_2_10_111_dityo
            nd_unknown_brown "Jadi menurut kamu ini salah aku? SALAHKU? APA ANEE KIRA BIKIN KAYAK GINI GAMPANG?"
                # show dityo marah with shake
            
            voice voice_2_10_112_dityo
            nd_unknown_brown "KAMU DENGAN MUDAHNYA NGANCURIN MAHAKARYA AKU??"
            
            # voice voice_2_10_113_dityo
            # nd_unknown_brown "Kalo bukan kamu yang minta juga aku ga mungkin bikin alat ini!"
            
            # show dityo at idle, silhouette
            # nd_narrator_brown "Orang itu pergi tanpa berkata-kata. Dia meninggalkan semua barangnya dan tidak pernah kembali lagi ke penginapan."

            # Disable the quick menu for this specific scene/cutscene
            $ quick_menu = False

            $ renpy.call_screen("game_over_screen", reason_text="Orang itu pergi tanpa berkata-kata. Dia meninggalkan semua barangnya dan tidak pernah kembali lagi ke penginapan.")
            stop music
            return

        "A-aku beneran ga sengaja… sumpah, aku tadi niatnya cuma mau ngelewatin kamu bukan buat ngancurin karya yang kamu buat.":
            $ dityo_route = "Good end"
            play music bgm_scene3_pelukan volume 1.0 loop
            show yuura sad eff_pale at speaking
            show dityo at idle, silhouette
            nd_you_brown "A-Aku beneran ga sengaja… sumpah. Aku tadi niatnya cuma mau ngelewatin kamu, bukan ngancurin karya kamu."
            
            show dityo at speaking, silhouette
            show yuura none at idle
            nd_unknown_brown "..."
            
            show yuura eff_sweat_b at speaking
            show dityo at idle, silhouette
            nd_you_brown "Sumpah aku ga sengaja... A-Aku beneran minta maaf..."
            
            show dityo sad at idle, silhouette
            show yuura at idle
            nd_narrator_brown "Benar... aku ingat orang ini."
            
            nd_narrator_brown "Nama orang ini juga ada di buku tamu yang Shark berikan padaku.{w} Namanya adalah..."
            
            show yuura at speaking
            show dityo at idle with dissolve
            nd_you_brown "Maaf, Dityo..."

            show dityo at speaking
            show yuura none at idle
            voice voice_2_10_118_dityo
            nd_dityo_brown "Entahlah Anee... aku capek banget... bisa nggak kamu biarkan aku sendiri?"
            
            show yuura at speaking
            show dityo at idle
            nd_you_brown "Iya... sekali lagi aku minta maaf, Dityo..."

            show dityo sad at idle
            show yuura at ease_custom(center, offscreenleft, 3.0)
            nd_narrator_brown "Dityo hanya diam, mematung tanpa berkata-kata lagi."
            

            nd_narrator_brown "Aku pun pergi meninggalkan dityo."

            scene black with dissolve

            nd_narrator_black "Bohong jika aku bilang tidak merasa gundah, tapi aku harus terus mencari jalan keluar dari tempat ini."



            stop music fadeout 1.0
            # play sound footstep against wooden floor
            
            scene inn rooftop_2 with fade
            show yuura netral at ease_custom(offscreenright, center, 1.0), zorder 1
            nd_narrator_brown "Aku melanjutkan perjalanan ku. Sepanjang lorong yang aku lewati, aku selalu melihat hal-hal janggal."
            
            nd_narrator_brown "Aku melihat sebuah foto kebakaran dari gedung ini, yang entah mengapa membuat ku merasa kesal."

            # play music bgm_scene8_awkward_yoyu_ver volume 1.0 loop
            
            play music bgm_scene1_jade_bottle
            show axia netral at custom_sprite_pos(x=0.6), silhouette with easeinright
            show yuura scared eff_tremble_w
            nd_narrator_brown "Entah apa yang terjadi tiba-tiba ada seseorang menepuk pundakku. Orang itu mirip perempuan, namun suaranya jelas laki-laki."
            
            camera:
                zoom 2.0
                xalign 0.6
                yalign 0.3
            show yuura at idle
            show axia at speaking, silhouette
            voice voice_2_10_120_axiaregis
            wd_unknown_brown "HAWOOOO ANYEEE, KAMU LAGI APAAA? IHHH SENENG BANGET DEH RASANYA KETEMU ANYEE DI SINI~"

            camera:
                zoom 1.0
                xalign 0.0
                yalign 0.0

            # show axia at idle, silhouette
            # nd_narrator_brown "Mendengar suaranya saja membuat bulu kudukku langsung berdiri, dia dengan sangat percaya diri memelukku erat."
            
                # Axiaregis section 
            
            play sound sfx_action_whoosh_scene13_16
            show axia at idle, silhouette
            show yuura at ease_custom(center, left, 0.3)
            show axia at right with ease
            # pause 0.3
            $ renpy.pause(0.3, hard=True)
            show yuura at face_flip, speak_in_mind
            nd_narrator_brown "Mendengar suaranya saja membuat bulu kudukku berdiri."
            
            #nd_you_brown "(Orang ini kayaknya Axiaregis deh, sesuai deskripsi di buku tamu.)"

            nd_you_brown "(Jika mengikuti deskripsi yang tercantum di buku tamu, orang ini harusnya Axiaregis.)"
            
            show yuura at face_flip, idle
            show axia cute eff_sparkle at speaking with dissolve
            voice voice_2_10_122_axiaregis
            wd_axiaregis_brown "Kok kamu diam ajaaah anyee??? Kamu terpaku yah sama diriku yang imut ini? Iya kan? KAAANNN???"
            
            stop music

            play sound sfx_action_whoosh_scene13_16
            show yuura scared at offscreenleft with ease
            show axia sassy
            voice voice_2_10_123_axiaregis
            wd_axiaregis_brown "KYAAAH ANYEEE"
            
            play sound sfx_action_whoosh_scene13_16
            show axia at offscreenleft with ease

            play music bgm_scene15_catastrophe
            scene transition_screen orange concentrationline02_w with fade
            show yuura scared eff_tremble_w at ease_custom(offscreenright, center, 0.5), zorder 2
            nd_narrator_brown "Mendengar itu, membuat ku jijik sekaligus kesal dengan orang ini. Aku segera mempercepat langkah kakiku untuk pergi menghindar, tapi entah bagaimana, dia mampu bergerak lebih cepat dari ku."
            
            show axia cute eff_sparkle at ease_custom(offscreenright, left, 0.5), speaking
            voice voice_2_10_124_axiaregis
            wd_axiaregis_brown "ANYEEE, KAMU TAU GA??? PASTI GA TAU KAN? SAMAAA AKU JUGA GA TAUUUU, TAPI YANG PASTI AKUU IMUTTTT"
            
            show axia sassy at right, speaking with ease
            voice voice_2_10_125_axiaregis
            wd_axiaregis_brown "ANYEE KAMU KOK DIEM AJA SIH??? PASTI TERPAKU KAN SAMA AKU? IYA KAN? KANNN? AKU IMUT KAN???"
            
            show yuura at custom_sprite_pos(x=-0.2) 
            show axia love eff_heart at center, speaking
            with ease
            voice voice_2_10_126_axiaregis
            wd_axiaregis_brown "IHH KOK KAMU MAKIN CEPET SIHHHH? AKU KAN JADI MAKIN SUKA ANYEEEEEE GEMESINN BANGET SIHHH MUAHH"
                # show yuura panik
            
            show axia at idle
            show yuura at face_flip
            # pause 0.2
            $ renpy.pause(0.2, hard=True)
            nd_you_brown "DIEM!"
            
            show yuura at custom_sprite_pos(x=0.6) with ease
            play sound sfx_body_fall
            show axia hurt none at custom_sprite_pos(x=1.3) with ease
            nd_narrator_brown "Aku mendorongnya jatuh dan dengan lebaynya Axiaregis terjatuh."
            
            scene inn ruang_tamu_2
            camera:
                zoom 2.0
                xalign 1.0
                yalign 0.25
            show yuura scared none at face_flip
            show yuura at custom_sprite_pos(x=0.6), idle
            show axia sassy eff_laugh_y at custom_sprite_pos(x=1.3)
            with fade

            show axia at speaking
            voice voice_2_10_128_axiaregis
            wd_axiaregis_brown "Kyaahhh, anyee kamu kok jahat banget sihhh sama akyuuu??"
            
            voice voice_2_10_129_axiaregis
            wd_axiaregis_brown "Kamu tega banget ihhh padahal aku udah syantik, imut, dan manish giniii. Masa dengan teganya kamu dorong akuuuu ahhh~ hidoiii."
            
            camera:
                zoom 2.0
                xalign 0.7
                yalign 0.3
            show yuura angry eff_yelling at speaking
            show axia none at idle
            nd_you_brown "DIEM ANJENG KUPUKUL-PUKULIN JUGA YA KAMU!"
            
            camera:
                zoom 1.7
                xalign 1.0
                yalign 0.25
            show axia eff_heart at speaking
            show yuura angry none at idle
            voice voice_2_10_131_axiaregis
            wd_axiaregis_brown "Kyaahhh anyeee kasarrr, tolonggg ah~ anyeeki mau mukul akyuhhh{nw}"
            show yuura scared eff_tremble_w at center with ease

            # voice voice_2_10_129_axiaregis
            # wd_axiaregis_brown "Kamuuu tega banget ihhh padahal aku udah syantik, imut dan manish giniiii. Masa dengan teganya kamu dorong akuuuu ahhh~ hidoiii"

            show yuura angry eff_yelling at speaking
            show axia none at idle
            nd_you_brown "DIEM ANJENG KU PUKUL-PUKULIN JUGA YA KAMU!"
            
            show axia eff_heart at speaking
            show yuura scared eff_tremble_w at idle
            voice voice_2_10_131_axiaregis
            wd_axiaregis_brown "Kyaahhhh anyeeee kasarrrr, tolonggg ah~ anyeeki mau mukul akyuhhhh"
            show axia at idle

            camera:
                zoom 1.0
                xalign 0.0
                yalign 0.0
            with dissolve

            # stop music

            # show yuura at left
            # show axia at right, idle
            # with ease
            # nd_narrator_brown "Semua orang menatapku, membuatku panik dengan orang yang sangat banyak, aku berusaha untuk lari, tapi sayangnya aku terkepung oleh banyak orang."

            show axia at custom_sprite_pos(x=0.9) with ease
            # pause 0.2
            $ renpy.pause(0.2, hard=True)
            show yuura at custom_sprite_pos(x=0.3) with ease
            nd_narrator_brown "Meski orang itu berteriak teriak minta tolong, tapi rasanya malah aku yang sedang dalam bahaya."

            # play music bgm_scene1_rock volume 1.0 loop

            # nd_narrator_brown "Aku yang sudah terpojok dan tidak bisa melakukan apa pun hanya bisa pasrah, sebelum akhirnya aku melihat ekor ikan hiu muncul. Dia menerobos banyak orang dengan kecepatan yang cukup tinggi."
            
            # show shark beast at ease_custom(offscreenleft, left, 0.5), face_flip
            voice voice_2_10_132_shark
            wd_unknown_brown "Aneee!!!"
            
            voice voice_2_10_133_shark
            wd_unknown_brown "Pegangan yang erat!"

            play sound sfx_action_whoosh_scene13_16
            show shark beast at ease_custom(offscreenright, offscreenleft, 0.5), silhouette
            # pause 0.2
            $ renpy.pause(0.2, hard=True)
            show yuura at ease_custom(left, offscreenleft, 0.5)
            
            nd_you_brown "Oi!!! Pelan-pelan!!"

            # nd_narrator_brown "Aku melesat dengan hiu itu pergi dari lorong itu."
            
            show axia sassy eff_angry at speaking
            voice voice_2_10_135_axiaregis_1
            wd_axiaregis_brown "Hmph! Beraninya hiu kecil ituh mengganggu rencana akuwh! Awas kamu yah!{nw}"
            
            show layer master at shake
            show axia hurt eff_pale at speaking
            voice voice_2_10_135_axiaregis_2
            extend " IHHH KECOAKKKK!!!{nw}"

            hide axia with easeoutright

            stop music fadeout 1.0
            scene black with fade

            nd_narrator_black "Dari kejauhan aku mendengar suara teriakan menjijikan itu, tapi aku sudah tidak peduli lagi. Aku sudah lelah dengan semua hal aneh di tempat ini."
            
            scene inn lorong lantai_1 with fade
            show yuura scared at ease_custom(offscreenright, left, 1.0)
            show shark beast at ease_custom(offscreenright, right, 0.5)
            # pause 1.5
            $ renpy.pause(1.5, hard=True)
            show yuura none at face_flip, left

            hide shark beast
            play sound sfx_pokemon_evolution_intro
            call evolve_sequence from _evolve_sequence
            play sound sfx_pokemon_evolve

            # pause 0.5
            # hide shark_n_sequence
            show shark netral at right
            # pause 4.0
            $ renpy.pause(4.0, hard=True)

            # show yuura none at left, idle, face_flip
            show shark netral at right, speaking

            voice voice_2_10_136_shark
            wd_shark_brown "A-Anee kamu ga papa?"
            
            show yuura scared eff_pale at face_flip, speaking
            hide shark_n_sequence
            show shark netral at right, idle
            nd_you_brown "APAAN SIH INI TEMPAT?! KENAPA COBA BANYAK BANGET KEANEHAN DI SINI??! TADI OM-OM LAH, TERUS PEREMPUAN YANG SUARANYA LAKI-LAKI LAH"
            
            nd_you_brown "SEKARANG APA LAGI? HIU YANG BISA BERUBAH WUJUD?? BISAKAH TEMPAT INI NORMAL DIKIT GITU?!"
            
            show shark at speaking
            show yuura none at face_flip, idle
            voice voice_2_10_139_shark
            wd_shark_brown "T-Tapi anee, i-inikan tempatmu sendiri."
            
            show layer master at shake
            show shark scared at idle
            show yuura at face_flip
            show yuura angry eff_angry at speaking
            nd_you_brown "DIEM!"
            
            $ renpy.run(QuickSave())
            show yuura at idle
            nd_narrator_brown "Shark terdiam."

            # stop music
            # nd_unknown_brown "..."
            
            menu:
                "Pergi":
                    $ shark_route = "Bad end"
                    play music bgm_scene1_foto_foto_kenangan volume 1.0 loop
                    
                    show yuura at speaking
                    show shark scared at idle
                    nd_you_brown "PERGI!!"
                    
                    show yuura at idle
                    show shark at speaking
                    voice voice_2_10_142_shark
                    wd_shark_brown "T-tapi anee..."
                    
                    show yuura at speaking
                    show shark at idle
                    nd_you_brown "PERGI!! AKU UDAH CAPEK DENGAN SEMUA INI!"
                    
                    # voice voice_2_10_144_shark
                    # wd_shark_brown "..."
                    
                    $ quick_menu = False

                    $ renpy.call_screen("game_over_screen", reason_text="Shark pergi meninggalkanku dan tidak pernah muncul lagi dalam kehidupanku.")
                    
                    return

                "Sebenarnya... Aku ini siapa sih... Kenapa semua orang seperti ini...":
                    $ shark_route = "Good end"
                    play music bgm_scene3_forest volume 1.0 loop
                    
                    show yuura sad eff_sweat_b at speaking
                    show shark at idle
                    nd_you_brown "Sebenarnya... Aku ini siapa sih... Kenapa semua orang seperti ini..."
                    
                    show yuura at idle
                    show shark netral at speaking
                    voice voice_2_10_146_shark
                    wd_shark_brown "A-Anee... Jangan nangis, a-aku tau i-ini sangat berat untuk anee, t-tapi a-aku yakin anee bisa kok ngelewatin semuanya."
                        # show yuura nangis
                        # play sound hiks
                    
                    show yuura at speaking
                    show shark at idle
                    nd_you_brown "*hiks*"
                    
                    show yuura at idle
                    show shark happy at speaking
                    voice voice_2_10_147_shark
                    wd_shark_brown "Sini anee ikut aku sebentar."
                    
                    scene mading with fade

                    show shark happy none at ease_custom(offscreenright, right, 0.5)
                    show yuura sad none at ease_custom(offscreenright, center, 1.0)

                    $ renpy.pause(1.5, hard=True)

                    nd_narrator_brown "Aku ditarik menuju sebuah papan besar di lantai 2."

                    show dark_overlay
                    play sound sfx_paper
                    show foto_bersama at pos(y=0.7, r=2):
                        xalign 0.5
                        yalign 5.0
                        ease 0.5 yalign 0.7
                    
                    nd_narrator_brown "Shark dengan hati-hati mengeluarkan sebuah foto dari papan besar itu."
                    
                    show yuura at face_flip
                    show yuura at idle
                    show shark at speaking
                    voice voice_2_10_148_shark
                    wd_shark_brown "Ini anee, kamu inget ini gak?"
                    
                    show yuura at idle
                    show shark at idle
                    nd_narrator_brown "Aku menggelengkan kepalaku pelan."
                    
                    show yuura at speaking
                    show shark at idle
                    nd_you_brown "A-Aku gak terlalu inget."
                        # scene black with dissolve(1.0)
                        # show yuura at center with dissolve(1.0)
                    
                    nd_you_brown "(AHHH BODOH BANGET HARUSNYA AKU PURA-PURA TAU)"

                    hide foto_bersama 
                    hide dark_overlay
                    with dissolve
                    
                    show yuura at idle
                    show shark at idle
                    nd_narrator_brown "Aku melihat sebuah foto di taman gedung ini dengan beberapa orang yang tidak aku kenali."
                    
                    show yuura at idle
                    show shark at speaking
                    voice voice_2_10_150_shark
                    wd_shark_brown "Anee... kamu tau ga...?"
                    
                    play music bgm_scene4 fadein 1.0

                    camera:
                        zoom 2.0
                        xalign 0.8
                        yalign 0.1
                    voice voice_2_10_151_shark
                    wd_shark_brown "Aku memang anak baru di sini, tapi tiap kali ada acara pasti kamu ngajak aku untuk ikut.{nw}"
                    
                    voice voice_2_10_152_shark
                    wd_shark_brown "Entah itu karaoke sampai mabuk, atau ya sekadar pesta aja.{nw}"
                    
                    show shark netral eff_heart
                    voice voice_2_10_153_shark
                    wd_shark_brown "T-Tapi bukannya gimana-gimana ya...em...cuma suaranya anee itu bagus banget...{nw}"
                    
                    voice voice_2_10_154_shark
                    wd_shark_brown "Dan anee juga imut...terus em... ahh banyak dah.{nw}"
                    
                    camera:
                        zoom 2.0
                        xalign 0.6
                        yalign 0.25

                    show shark none at idle
                    # show yuura netral at speak_in_mind
                    # nd_you_brown "..."
                    show yuura bittersweet eff_laugh_y at speaking
                    nd_you_brown "Ahahaha... Kamu lucu deh."
                    
                    camera:
                        zoom 2.0
                        xalign 0.8
                        yalign 0.1
                    show yuura none at idle
                    show shark at speaking
                    voice voice_2_10_156_shark
                    wd_shark_brown "H-Hah a-apaan sih! Diem deh lu, Yuur."
                    
                    camera:
                        zoom 2.0
                        xalign 0.6
                        yalign 0.25
                    show yuura at speaking
                    show shark at idle
                    nd_you_brown "Tch..{w} *hiks* {w}Tsundere."
                    
                    camera:
                        zoom 2.0
                        xalign 0.8
                        yalign 0.1
                    show yuura at idle
                    show shark eff_sweat_w at speaking
                    voice voice_2_10_158_shark
                    wd_shark_brown "A-Apaan sih! Udah deh, yang penting sekarang udah tenang, kan?"
                    
                    camera:
                        zoom 1.0
                        xalign 0.0
                        yalign 0.0
                    show yuura at speaking
                    show shark none at idle
                    nd_you_brown "Ya... makasih ya Shark... aku udah jauh lebih baik sekarang."
                    
                    nd_you_brown "Tapi, sepertinya aku masih butuh udara segar."
                    
                    show yuura at idle
                    show shark eff_sweat_w at speaking
                    voice voice_2_10_161_shark
                    wd_shark_brown "K-Kalo gitu boleh ga aku antar kamu?"
                    
                    show yuura at speaking
                    show shark none at idle
                    nd_you_brown "Gapapa, aku bisa sendiri, sekali lagi terima kasih."

                    show yuura at face_flip, idle with dissolve
                    
                    # pause 0.5
                    $ renpy.pause(0.5, hard=True)
                    
                    show yuura at ease_custom(center, offscreenleft, 2.0), idle
                    show shark at idle
                    nd_narrator_brown "Aku berjalan pergi meninggalkan lorong-lorong dan menuju pintu teras."

                    stop music fadeout 2.0

            jump scene_11