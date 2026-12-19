# GENERATED FROM 01_narrative/ink/act2/2-08-early-tick.ink sha256=3223d62fd0864f471033555f257a8e37fef68cf3f072e7e0a11744f916411bc6 — 勿手改本文件；改 ink 后运行 04_engine/tools/ink_build.mjs 重新生成

label ink_a2_08_scene_start:
    # tags: cw:01 cw:04
    "七月中旬，周六。上午九点四十。"
    "门被敲响。三下，不轻不重，中间隔得一样长。你一听就知道是谁。"
    "开门。姐姐站在门口。左手勒着一只帆布袋，袋口露出排骨的边，还带着冰柜里的凉气；右手拎着一只药店的纸袋，牛皮纸的，封口折得整整齐齐——两盒维生素。胳膊上还搭着一床折成方块儿的被单，把太阳晒透了的味道。"
    "「今天太阳好，姐把被单给你换一换。」她说，没等你让，已经侧着身子换了拖鞋进来。"
    "「苗苗呢？」"
    "「送去学画了。赵磊接送。」姐姐把帆布袋搁在桌上，纸袋摆在旁边，「排骨你中午炖上，别又拖到晚上。」"
    "「嗯。」"
    "「早饭吃了没有？」"
    "「吃了。」"
    "桌角那只碗还没来得及收，碗底剩一点粥皮。姐姐看了一眼，没说什么，脸上是放心的样子。"
    "她走到窗边，伸手把窗帘往两边一拉：「这屋里，大白天也拉着窗帘。」她把窗子也推开半扇，热风涌进来，带着楼下晾衣绳上洗衣粉的味道。"
    "「被套多久没洗了？这天，潮。」她回身走到床边，扯住被套的拉链，往下一拉，把旧被套往下抽。抬眼的工夫，她的目光掠过了床头那面墙。"
    jump ink_a2_08_saw_table

label ink_a2_08_saw_table:
    # tags: cw:01 cw:04
    "那张表贴在那里。四小段透明胶，彩笔画的格子，红一横，蓝一竖，她的字一行一行端端正正。"
    if inkv_flag_faked_ticks:
        jump ink_a2_08_v_fake_intro
    else:
        jump ink_a2_08_v_blank_intro

label ink_a2_08_v_fake_intro:
    # tags: cw:01 cw:04
    "这一周的格子里，有的打了勾，有的还空着。再往右，下周三、周四、周五那三列——勾已经打好了。铅笔画的，一个一个，打得很直。"
    "姐姐凑近了些，眯了眯眼。她的脸上先是浮起一点笑，回过头来："
    "「你什么时候改的规矩，还能提前过的？」"
    "话说出口，她自己先乐了一下。然后那点笑停在半路上。她的手指还点在纸上，没有收回来。"
    jump ink_a2_08_choice_fake

label ink_a2_08_v_blank_intro:
    # tags: cw:01 cw:04
    "这一周的格子里，有的打了勾，有的还空着。再往右，下周三、周四、周五那三列，全空着。格子里干干净净，连个点都没有。"
    "姐姐的目光从左到右，一格一格挪过去。她伸出手指，在那几列空格子上点了一点：一，二，三。"
    "「这三天……怎么都空着？」她的声音轻下来，像怕惊着什么，「怎么了？」"
    jump ink_a2_08_choice_blank

label ink_a2_08_choice_fake:
    # tags: cw:01 cw:04
    if not (inkv_exposure_A >= 2 or inkv_maintenance <= 2):
        "（你想说：姐，那些勾是我提前打的。这句话在嘴边停了一下，没有出来。）"
    menu:
        "「姐，那些勾是我提前打的。我其实……有些天没按上面来。」" if inkv_exposure_A >= 2 or inkv_maintenance <= 2:
            $ inkv_exposure_A = inkv_exposure_A + 1
            if inkv_exposure_A > 3:
                $ inkv_exposure_A = 3
            jump ink_a2_08_c_honest
        "「最近状态好，提前记上，省得忘。」":
            $ inkv_maintenance = inkv_maintenance + 1
            if inkv_maintenance > 5:
                $ inkv_maintenance = 5
            jump ink_a2_08_c_cover
        "沉默。" if inkv_maintenance >= 4:
            $ inkv_maintenance = inkv_maintenance + 1
            if inkv_maintenance > 5:
                $ inkv_maintenance = 5
            jump ink_a2_08_c_silent

label ink_a2_08_choice_blank:
    # tags: cw:01 cw:04
    if not (inkv_exposure_A >= 2 or inkv_maintenance <= 2):
        "（你想说：姐，不是忘了。这几天我没做到。这句话在嘴边停了一下，没有出来。）"
    menu:
        "「姐，不是忘了。这几天……我没做到。」" if inkv_exposure_A >= 2 or inkv_maintenance <= 2:
            $ inkv_exposure_A = inkv_exposure_A + 1
            if inkv_exposure_A > 3:
                $ inkv_exposure_A = 3
            jump ink_a2_08_c_honest
        "「忘了。这几天馆里事多，回头补上。」":
            $ inkv_maintenance = inkv_maintenance + 1
            if inkv_maintenance > 5:
                $ inkv_maintenance = 5
            jump ink_a2_08_c_cover
        "沉默。" if inkv_maintenance >= 4:
            $ inkv_maintenance = inkv_maintenance + 1
            if inkv_maintenance > 5:
                $ inkv_maintenance = 5
            jump ink_a2_08_c_silent

label ink_a2_08_c_honest:
    # tags: cw:01 cw:04
    if inkv_exposure_A >= 3 and inkv_maintenance <= 2:
        if inkv_accuracy_A < 2:
            $ inkv_accuracy_A = 2
        jump ink_a2_08_c_honest_2
    else:
        if inkv_exposure_A >= 2:
            if inkv_accuracy_A < 1:
                $ inkv_accuracy_A = 1
            jump ink_a2_08_c_honest_1
        else:
            jump ink_a2_08_c_honest_0

label ink_a2_08_c_honest_2:
    # tags: cw:01 cw:04
    if inkv_flag_faked_ticks:
        "你没有看她的脸，盯着被套上那朵洗得发淡的花。「那些勾，是我提前打的。」你听见自己的声音，「一开始只有一格。后来就……打顺手了。」"
    else:
        "你没有看她的脸，盯着被套上那朵洗得发淡的花。「不是忘了。」你听见自己的声音，「是这几天我根本没做到。一格都没做到。」"
    "你说完了。"
    "姐姐没有说话。"
    "很久。久到你以为她要发火，或者要掉眼泪，或者要像每一次那样说「没事，明天补上」。她什么都没有说。她慢慢地、在床沿上坐下来，两只手放在膝盖上。手背上勒着一道浅浅的印子，是拎帆布袋拎出来的。"
    "然后她开口了。声音很低，有点哑。"
    "「小禾。」"
    "「嗯。」"
    "「你打那些勾的时候，」她顿了一下。眼睛红了，没有掉下来，「是不是想着，只要姐看了高兴，就能消停一点。」"
    "你的鼻子一下子酸了。"
    "她没有看你的反应，低着头，看着自己的手：「你不是懒。你是怕姐。」"
    "停了停。"
    "「……姐先坐一会儿。你先别说话。」"
    "她就那样坐着，坐了很久。窗外蝉声一阵一阵地涌上来。她的肩膀慢慢塌下去一点，又直起来。新被套的拉链头垂在她手边，亮亮的，一动不动。"
    jump ink_a2_08_h_tail

label ink_a2_08_c_honest_1:
    # tags: cw:01 cw:04
    if inkv_flag_faked_ticks:
        "你没有看她的脸，盯着被套上那朵洗得发淡的花。「那些勾，是我提前打的。」你听见自己的声音，「一开始只有一格。后来就……打顺手了。」"
    else:
        "你没有看她的脸，盯着被套上那朵洗得发淡的花。「不是忘了。」你听见自己的声音，「是这几天我根本没做到。一格都没做到。」"
    "姐姐没有马上说话。"
    "她在床沿上坐下来。脸上没有很大的变化，只是眼圈一点一点红了。她张了张嘴，又闭上。屋里那口钟走了好几格。"
    "「你怎么……」她的声音有点哑，「你怎么不早跟姐说。」"
    "她说这句话的时候不像是问你，像是问她自己。"
    "「姐又不是不讲理。」"
    "她抬起头看你，眼圈红着，硬挤出一点笑来，比哭还难看：「那你跟姐说，姐不怪你。真的。」"
    "她说这话是真心的。你知道她是真心的。"
    "可是「你怎么不早说」那一句里，还是有一点，是说给她自己听的。"
    "「……嗯。」你说。"
    "她点了点头，像是终于得了一个可以往下走的台阶。她站起来，从桌上抽了张纸巾，在眼角按了按，背对着你站了一会儿。"
    "「被套先换上吧。」她说，「中午回去我给你炖汤。」"
    jump ink_a2_08_h_tail

label ink_a2_08_c_honest_0:
    # tags: cw:01 cw:04
    if inkv_flag_faked_ticks:
        "「那些勾是提前打的。」说完，你就知道坏了。"
    else:
        "「不是忘了。是没做到。」说完，你就知道坏了。"
    "姐姐的脸一下子白了。"
    "「你糊弄姐？」声音一下子高了上去。她自己也被吓了一跳，压低了些：「姐天天惦记你这张表，一格一格地问，你就这么糊弄姐？」"
    "她的手在半空中停了一下，落回身边。"
    "「你让姐怎么想。你让姐以后还怎么放心。」"
    "她转过身去，背对着你。肩膀一起一伏的。"
    "（她不是在骂你。她是怕。）"
    "（可那句话落在你身上，还是重的。）"
    jump ink_a2_08_h_tail

label ink_a2_08_h_tail:
    # tags: cw:01 cw:04
    "那天上午，被套还是换了。"
    if inkv_accuracy_A >= 2:
        "姐姐换得很慢。扯下旧的，把新的抖开，铺平，四个角一个一个掖好。她没再提表的事。换完，她站在床边，看着那张表看了一会儿，手抬起来，碰了碰纸角，又放下了。"
    else:
        "姐姐换得很快，也很整齐。扯下旧的，把新的抖开，铺平，四个角掖得比你还正。她没再提表的事。"
    jump ink_a2_08_tail

label ink_a2_08_c_cover:
    # tags: cw:01 cw:04
    if inkv_flag_faked_ticks:
        "姐姐看着你。你听见自己笑了一声：「最近状态好，提前记上，省得忘。」"
        "这句话你说得太顺了。顺得连你自己都差点信了。"
    else:
        "姐姐看着你。你听见自己说：「忘了。这几天馆里事多，回头补上。」"
        "你说得很顺。顺得你自己都差点信了。"
    "姐姐没有立刻说话。她的目光在你脸上停了一会儿，又回到那张表上。"
    "「……哦。」她说。"
    if inkv_flag_faked_ticks:
        "「还能提前打的。」她笑了一下，笑得有点勉强，「你这孩子，打个勾还打出花样来了。」"
    else:
        "「忙。」她慢慢把这个字重复了一遍，「行。忙也别耽误了吃饭。」"
    "她转身去扯被套，扯了一下没扯开，又扯了一下。拉链缠住了。她低着头拆了半天，才把那床旧被套扯下来。"
    "她没有再问。可你看得出来，那个问号还在她心里转。她是想信的——她一直都是想信的。"
    "换好被单，她从包里掏出手机，低头按了一会儿，抬起头来：「以后每天晚上，把打好的表拍一张发给姐。」"
    "「……」"
    "「就一张照片。省得姐老惦记。」"
    "她说的时候语气还是平的，可你听得出来，那是画在原来那张表外面的一格新格子。"
    "「嗯。」你听见自己说。"
    jump ink_a2_08_tail

label ink_a2_08_c_silent:
    # tags: cw:01 cw:04
    "你什么都没有说。"
    "你站在那儿，嘴闭着。不是不想说，是那些话在喉咙口堵成了一团，找不到一个头。"
    if inkv_flag_faked_ticks:
        "姐姐等了一会儿。她脸上的笑慢慢收了回去，目光在你脸上停着，等你的下文。"
    else:
        "姐姐等了一会儿。她看着你，等你开口说点什么。"
    "你没有开口。"
    "屋子里只剩下楼下的蝉。她的目光从你脸上移开，落到那张表上，又落到被单上。"
    "「行吧。」最后是她先说的，声音轻了下来，像是替你把话接完了，「你能记着就好。」"
    if not inkv_flag_faked_ticks:
        "「……记着补上就行。」"
    "她把被单抖开，铺平，一个角一个角地掖。动作很稳，一点也看不出什么来。"
    "可屋里的空气像被人从窗户抽走了一层。她不再问了。你也不再说。"
    jump ink_a2_08_tail

label ink_a2_08_tail:
    # tags: cw:01 cw:04
    "快十一点的时候，姐姐走了。"
    if inkv_flag_faked_ticks:
        "那张表还贴在床头的墙上。下周三、四、五那三列的勾，还在那儿，一个都没有擦。"
    else:
        "那张表还贴在床头的墙上。后面三列空着，铅笔搁在表下面的小桌上。"
    "她在门口换鞋。弯腰把拖鞋摆正，摆了两遍。"
    "「排骨记得炖。」"
    "「嗯。」"
    "「维生素一天一粒，别空着肚子吃。」"
    "「嗯。」"
    if inkv_maintenance >= 4:
        "你靠在门框上。她说一句，你应一句。你想，这样就好了——她说一句，你应一句，就不用再多说什么了。"
    "门关上了。楼道里的脚步声一级一级往下走，越来越远。"
    "你回到屋里，站在床边。新换的被单有太阳的味道，铺得很平，一点褶子都没有。"
    "你伸出手，摸了摸那张表的边。"
    jump ink_a2_08_scene_end

label ink_a2_08_scene_end:
    jump ink_a2_08_end

label ink_a2_08_end:
    return

label ink_a2_08_entry:
    jump ink_a2_08_scene_start
