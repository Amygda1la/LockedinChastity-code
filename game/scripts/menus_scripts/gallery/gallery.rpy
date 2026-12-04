default gallery_page = 0
default character_index = 0


define characters = ["All", "Kim", "Diane", "Jamie", "Yelena", "Others"]
define kim_gallery = [2,3,4,6,7,10,12,16,17,20,25,27,28,31,32,33,34,35,36,37,38,39,46,47,48,51,57,60,64,67,68,69,70,73,74,76,77,78,79,81,82,83,84,85,87,94,98,100,101,109,110,111,116,118,119,120,121,125,128,130,134,135,136,144,145,146,149,164,165,167,168,169,170,171,177,178,179,180,181,182,183]
define diane_gallery = [9,13,18,19,23,24,29,30,41,42,44,45,52,53,54,58,62,63,66,68,69,71,88,89,91,92,99,104,105,106,111,114,116,118,119,126,132,134,135,136,148,150,151,170,172,173,174,176,177]
define jamie_gallery = [5,8,14,15,21,22,26,40,43,50,55,59,61,65,70,73,75,86,90,94,95,96,107,108,112,113,115,117,120,124,127,131,133,137,138,140,142,147,149,152,153,156,157,158,159,160,161,162,163,166,167,168,169,172,179,180,181,182,183,184,185,186]
define yelena_gallery = [56,86,97,102,103,122,123,128,129,139,149,175,187,188]
define others_gallery = [1,11,72,80,93,140,141,143,154,155]




screen gallery_B():
    tag menu
    $character_properties = get_list_of_character_properties(character_index, False)
    $ scenes_list = character_properties[0]
    $ start = gallery_page * maxperpage
    $ end = min(start + maxperpage, len(scenes_list))
    $ max_pages = (len(scenes_list)+8) // 9
    use game_menu(_("{size=-20}Gallery{/size}"), scroll="viewport"):
     style_prefix "about"
    use page_list_bar(gallery_page, max_pages, menu_name = "gallery_page")
    use menu_manager("gallery_page",gallery_manager_switch,scenes_list)
    # use return_menu_button()
    #grid for images
    grid maxnumx maxnumy:
        at gallery_open
        pos (gx1, gy1)
        yfill True
        xspacing 100
        yspacing - 160
        for scene_index, scene_number in enumerate(scenes_list[start:end]):
            $i = scene_number - 1
            $hover_image = character_properties[1]
            # $is_locked = gallery_items[i].image_number not in persistent.unlocked_gallery_scenes
            $is_seen = renpy.seen_image(gallery_items[i].images[0])
            if is_seen:
             $gallery_idle = gallery_items[i].thumbnail_image
            else:
             $gallery_idle = At(gallery_items[i].thumbnail_image, locked_blur)
            imagebutton:
             idle gallery_idle
             hover_foreground  At(hover_image, hover_blur)
             xalign 0.5
             yalign 0.5
             # action ( Show("unlock_confirmation", None, gallery_items[i].image_number,menu_name = "gallery_page") if is_locked else Show("gallery_closeup", dissolve, gallery_items[i].images))
             action (Show("gallery_closeup", dissolve, gallery_items[i].images) if is_seen else Show("unlock_confirmation", None, gallery_items[i].image_number,menu_name = "gallery_page"))
             hovered Show("thumbnail_info", None, gallery_items[i].name, gallery_items[i].image_number, scene_index)
             unhovered Hide("thumbnail_info")
             at imageThumb


    frame:
     xalign 0.5
     yalign 0.98
     textbutton "⇄":
      action ToggleVariable("gallery_manager_switch")


    frame:
     xalign 0.99
     ysize 85
     padding (9, 0)
     text "[get_number_of_unlocked_scenes(scenes_list,'gallery_page')]/[len(scenes_list)] unlocked":
        size 35
        color "#ffffff"
        xalign 0.5
        yalign 0.5


    frame:
     yalign 0.98
     xalign 0.6
     background Frame(character_properties[1], 10, 10)
     textbutton "{color=[character_properties[2]]}[characters[character_index]]{/color}":
      background "#000000"
      action [CycleVariable("character_index", [0,1,2,3,4,5]), SetVariable("gallery_page", 0)]
