# GENERATED FROM 01_narrative/ink/sample-scene.ink sha256=3ef6496ef340e14538d69ee4038d2e427c115514782d5fdcaa620d943262afd0 — 勿手改本文件；改 ink 后运行 04_engine/tools/ink_build.mjs 重新生成

label ink_sample_scene_scene_start:
    # tags: cw:01 cw:04
    "九点四十。"
    "水池里泡着一只碗，水面浮着一层薄薄的油花。你坐在地上，背靠着床沿，膝盖前摊着一摞从馆里带回来的旧书。标签机在图书馆，你只能先用铅笔在书脊上写好索书号，明天再贴。"
    "下午六点回来的时候你想过，就坐五分钟。后来天黑了，楼道里的声控灯亮了又灭。你没有开大灯，只开了床头那盏夹子灯，光刚好够照亮最上面那本书的书脊：《安澜县志（一九八五）》。"
    "手机在床沿上震了一下。"
    "屏幕亮起来：姐姐。"
    "你看着那两个字。它亮了四秒，灭了。你的手在裤子上擦了一下，才拿起来。响到第四声的时候，你接了。"
    "「喂，姐。」"
    "「在干嘛呢？」背景里有抽油烟机的声音，还有苗苗背拼音的声音，b、p、m、f，念得磕磕绊绊。"
    "你想说：我在给书贴标签。"
    "你其实想说：我从六点坐到现在，一本也没贴完。"
    menu:
        "「在贴标签。馆里带回来几本旧的，明天要上架。」":
            $ inkv_maintenance = inkv_maintenance - 1
            jump ink_sample_scene_q1_truth
        "「没干嘛，看电视呢。」":
            $ inkv_maintenance = inkv_maintenance + 1
            jump ink_sample_scene_q1_act
        "「嗯……没干嘛。」":
            jump ink_sample_scene_q1_swallow

label ink_sample_scene_q1_truth:
    "「哟，还带活儿回来干呢。」她笑了一声，抽油烟机的声音小了些，「行啊，那你贴你的。姐就不打扰你了——」"
    "你听见她把手机夹在肩膀和耳朵之间，拧了一下水龙头。"
    "「贴完早点睡啊。」"
    jump ink_sample_scene_q2_start

label ink_sample_scene_q1_act:
    "「看的什么？」"
    "你愣了一下。夹子灯下，那本县志摊在你膝盖上，翻在「水文」那一页。铅字印着历年最高水位和最低水位，一行一行，像谁用尺子比着写上去的。"
    "「……纪录片。」你说。"
    "她「哦」了一声，没有追问。你不知道她信没信。"
    jump ink_sample_scene_q2_start

label ink_sample_scene_q1_swallow:
    "（你想说：姐，我今天一直坐在地上。从六点半到现在，灯都没开。）"
    "这句话在嘴里转了一圈，像一块含化不了的糖。"
    "你听见自己说：「嗯……没干嘛。」"
    "「没干嘛是在干嘛？」她那边把火关小了，「声音怎么闷闷的。」"
    "「刚睡醒。」你说。这个谎比刚才那个顺口。"
    $ inkv_maintenance = inkv_maintenance + 1
    jump ink_sample_scene_q2_start

label ink_sample_scene_q2_start:
    "「晚饭吃了吗？」"
    "「吃了。」这句接得很快。"
    "「吃的什么？」"
    "你低头看了一眼水池。碗壁上还挂着一圈酱色的汤渍，是中午那碗挂面的。你忘了泡水，汤已经干在上面了。"
    menu:
        "「中午的面。碗还没洗。」":
            $ inkv_maintenance = inkv_maintenance - 1
            $ inkv_exposure_sister = inkv_exposure_sister + 1
            jump ink_sample_scene_q2_truth
        "「楼下的炒粉。」":
            $ inkv_maintenance = inkv_maintenance + 1
            jump ink_sample_scene_q2_lie
        "「吃了就行呗，还查户口啊。」":
            jump ink_sample_scene_q2_joke

label ink_sample_scene_q2_truth:
    "那边停了一下。"
    "「怎么又吃面。冰箱里还有没有鸡蛋？……行吧，碗拿水泡上，明天好洗。别拖到后天。」"
    "她叹了口气，声音软下来：「你是不是今天又不太行？」"
    "你握着手机，没说话。过了两秒，你「嗯」了一声。"
    "「那你早点睡。别想太多。睡一觉明天就好了。」"
    "（这句话是对的。它没有说错任何地方。可你把手机换了一只手，觉得它没有落在你最想说的地方。）"
    jump ink_sample_scene_q3_start

label ink_sample_scene_q2_lie:
    "「哪家炒粉？是不是巷口那家？」她立刻接上，「那家油大。你让她少放点辣。上次妈吃了都上火。」"
    "「嗯，知道了。」"
    "「知道了知道了，你就会说知道了。」"
    "你听着她在那头数落，忽然觉得自己真的刚吃完一份炒粉，甚至有点饱。"
    jump ink_sample_scene_q3_start

label ink_sample_scene_q2_joke:
    "她在那头笑了一声。"
    "「谁查你户口。姐不是惦记你嘛。」"
    "「惦记我吃没吃饭？」"
    "「对啊。民以食为天。」她顿了顿，「你可别糊弄我。」"
    "「没糊弄。」你说。"
    jump ink_sample_scene_q3_start

label ink_sample_scene_q3_start:
    "「对了，」她像是想起什么，语气轻快了一点，「周六来家里吃饭吧。我买排骨。苗苗昨天还念叨小姨，说幼儿园发了新贴纸，要给你留一张。」"
    "「……」"
    "「还有个事。」抽油烟机停了，她那边一下子安静下来，「姐给你弄了个东西。你来了就知道了。」"
    "你握着手机，手心有点潮。"
    menu:
        "「姐，这周我想自己待着。」" if inkv_maintenance < 4:
            $ inkv_exposure_sister = inkv_exposure_sister + 1
            jump ink_sample_scene_q3_decline
        "「好。」":
            $ inkv_maintenance = inkv_maintenance + 1
            jump ink_sample_scene_q3_yes
        "（想问她：你又弄了什么。）「……嗯。看情况吧。」":
            jump ink_sample_scene_q3_maybe

label ink_sample_scene_q3_decline:
    "电话那头安静了好几秒。"
    if inkv_exposure_sister >= 2:
        "「那行吧。」她说，声音没有你想象里的失望，「你不想来就不来。不是非得来。」"
        "没有劝。没有叹长气。她只是把抽油烟机重新打开了，说：「周六姐给你留半锅，你想吃了自己过来热。」"
        "（你把手机从左手换到右手。忽然有点想哭，又说不清是为什么。）"
        $ inkv_accuracy_sister = inkv_accuracy_sister + 1
    else:
        "「……那行吧。」她的声音沉了一点，「你不想来就不来。东西姐先给你留着。」"
        "你听见她在那边把什么东西轻轻放在台面上。你几乎能看见她抿着嘴的样子。"
    "「嗯。」"
    jump ink_sample_scene_scene_end

label ink_sample_scene_q3_yes:
    "「那就这么定了！」她的声音一下子亮起来，「周六上午别睡过头啊，早点来，帮姐择菜。」"
    "「知道了。」"
    "「还有啊——」她还要再说什么，那边苗苗喊了一声「妈妈！」，她匆匆忙忙地应了一声，「行了行了，姐先挂了啊。记得早点睡。」"
    "电话挂得比平时快。你看着屏幕，知道她已经在心里列好周六的菜单了。"
    jump ink_sample_scene_scene_end

label ink_sample_scene_q3_maybe:
    "「看情况吧。」她学了一遍你的话，「行，姐等你回话。」"
    "「嗯。」"
    "「你可别忘了啊。」"
    "「忘不了。」"
    "她这才挂了。最后那三个字留在你耳朵里，像一颗没咽下去的药片。"
    jump ink_sample_scene_scene_end

label ink_sample_scene_scene_end:
    "挂了电话。"
    "屏幕暗下去。屋子重新变得很暗，只剩夹子灯照着那本县志。"
    "你在原地又坐了一会儿。楼道里的声控灯亮了，又灭了。"
    jump ink_sample_scene_end

label ink_sample_scene_end:
    return

label ink_sample_scene_entry:
    jump ink_sample_scene_scene_start
