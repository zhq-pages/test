# -*- coding: utf-8 -*-
import json, html

IMG = json.load(open("images.json"))

def imgs(cid, n):
    return [IMG[f"{cid}_{i}"] for i in range(1, n + 1)]

CHARS = [
 dict(id="hanli", name="韩立", en="HAN LI", alias="二愣子 / 韩跑跑 / 韩老魔 / 韩天尊",
  title="主角 · 黄枫谷修士 → 落云宗长老", camp="天南", realm="炼气 → 筑基 → 结丹 → 元婴",
  voice="钱文青", first="七玄门 · 墨大夫收徒", n=3,
  keys=["谨慎", "隐忍", "果决", "长情"],
  paras=["天南越国镜州青牛镇五里沟人，小名二愣子，木水火土四灵根缺金，是修仙界最不起眼的「伪灵根」。十岁被三叔送进七玄门，拜墨大夫学医，也从那本《长春功》开始，踏上了这条路。",
         "他不逞英雄、不好面子，凡事先算退路；因为跑得快、活得久，被道友戏称「韩跑跑」。可真遇事从不含糊：灭金光上人、斩陆师兄、血色试炼里搏命夺丹，从黄枫谷走到乱星海，再走回天南。",
         "一只不起眼的小瓶、一柄青竹蜂云剑，是他最深的底牌。谨慎多疑是墨大夫留给他的「遗产」，也是他活到最后的理由。"],
  rel=[("南宫婉","道侣"),("墨居仁","授业之师 / 夺舍之敌"),("厉飞雨","挚友"),("张铁","师弟")]),
 dict(id="nangongwan", name="南宫婉", en="NANGONG WAN", alias="婉儿",
  title="掩月宗结丹长老 · 天南第一美人", camp="天南", realm="结丹 → 元婴 → 太乙境",
  voice="李诗萌", first="血色禁地试炼", n=3,
  keys=["清冷", "骄傲", "执着", "深情"],
  paras=["掩月宗的天之骄女，修《素女轮回功》，每逢轮回期法力会跌回炼气期。血色禁地中，她以低阶修为混入试炼，与筑基初期的韩立相遇，一场阴差阳错，情根深种。",
         "她比韩立更早站上高处，也更早被宗门规矩捆住。师姐逼婚、边界大战被封魂咒，几番生死之后，才等来那个从乱星海归来的元婴修士。",
         "「天南第一美人」是旁人的说法，她自己在意的只有两件事：道心，和那个人。"],
  rel=[("韩立","道侣"),("墨彩环","前世之说")]),
 dict(id="mojuren", name="墨居仁", en="MO JU REN", alias="墨大夫 / 墨老",
  title="惊蛟会创始人 · 七玄门神医", camp="七玄门", realm="凡人（借余子童之力）",
  voice="杨默", first="七玄门 · 收韩立为徒", n=3,
  keys=["老谋深算", "狠辣", "执念", "悲剧"],
  paras=["岚州三霸之一，一手「魔银手」打出来的惊蛟会。因觊觎长生暗算修仙者余子童，反被其元神入体、种下血箭阴魂咒——三十七岁的人，看着像七十岁。",
         "他化名「墨大夫」隐居七玄门，凭医术被奉为神医，收韩立、张铁为徒，传《长春功》。张铁无灵根，被炼成傀儡「曲魂」；韩立有灵根，被他视作夺舍的炉鼎。",
         "夺舍之夜，他短暂恢复了中年本貌，也输掉了一切。留下的那本笔记，成了韩立修仙路上的第一本教科书。"],
  rel=[("韩立","徒弟 / 夺舍目标"),("张铁","徒弟 / 傀儡素材"),("余子童","共生"),("墨彩环","女儿")]),
 dict(id="zhangtie", name="张铁", en="ZHANG TIE", alias="曲魂",
  title="七玄门弟子 · 韩立师弟", camp="七玄门", realm="凡人（修《象甲功》）",
  voice="—", first="七玄门 · 同拜墨大夫门下", n=3,
  keys=["憨直", "忠厚", "遗憾"],
  paras=["与韩立同期拜入墨大夫门下，练的是不靠灵根的《象甲功》，一身横练筋骨，性子却最憨。",
         "因为没有灵根，他被墨大夫炼成了没有魂魄的傀儡「曲魂」。此后这具躯壳替韩立挡刀、护过墨府，也在凡间娶妻生子，替他活过一段寻常人的日子。",
         "「曲魂」二字，取的是魂不得全。韩立留着它，像留着一个没能好好告别的兄弟。"],
  rel=[("韩立","师兄 / 主人"),("墨居仁","师父 / 炼魂者")], order=[2,1,3]),
 dict(id="lifeiyu", name="厉飞雨", en="LI FEI YU", alias="厉虎",
  title="七玄门七绝堂弟子", camp="七玄门", realm="凡人武者",
  voice="杨天翔", first="七玄门 · 入门考核", n=2,
  keys=["好胜", "义气", "拼命"],
  paras=["与韩立同年上山，入门考核没过，只能做记名弟子。为了证明自己，他偷服抽髓丸搏命，半年后一鸣惊人。",
         "风雷刀法、七绝堂、江湖「厉虎」的名号，都是他自己一刀一刀砍出来的。韩立在外行走常冒用他的名字，「杀人放火厉飞雨，万人敬仰韩天尊」的梗由此而来。",
         "一个凡俗武者，和一位修仙者，做了最像朋友的朋友。"],
  rel=[("韩立","挚友")]),
 dict(id="chenqiaoqian", name="陈巧倩", en="CHEN QIAO QIAN", alias="陈师姐",
  title="黄枫谷修士 · 陈家中人", camp="天南", realm="炼气 → 筑基",
  voice="—", first="黄枫谷 · 坊市归途", n=3,
  keys=["清冷", "隐忍", "意难平"],
  paras=["黄枫谷女修，初登场时与陆师兄结为道侣，却因筑基丹之争被暗下杀手，幸为韩立所救。",
         "血色试炼之后，她像是换了一个人：话少了，眼神冷了，对男修敬而远之。菊山一别，此生再未相见。",
         "在韩立漫长的修仙路上，她只是很短的一段；可在许多人心里，她是那个「如果」。"],
  rel=[("韩立","救命恩人 / 故人")]),
 dict(id="dongxuaner", name="董萱儿", en="DONG XUAN ER", alias="萱儿",
  title="黄枫谷女修 → 合欢宗", camp="天南", realm="炼气 → 筑基",
  voice="徐佳琦", first="黄枫谷 · 燕家堡之行", n=2,
  keys=["娇蛮", "媚体", "任性"],
  paras=["红拂与合欢宗云露老魔的私生女，天生媚体，修《驻颜炼春决》，生得昳丽，性子也骄纵。",
         "她喜欢逗弄男修，也真心把韩立当过可以托付的人。燕家堡一行同生共死，终究还是各走各路。",
         "后来她入了合欢宗，成了另一副模样。少年时那点真心，散在风里。"],
  rel=[("红拂","母亲"),("韩立","同行者")]),
 dict(id="mocaihuan", name="墨彩环", en="MO CAI HUAN", alias="彩环",
  title="墨居仁之女 · 凡人", camp="七玄门", realm="凡人",
  voice="—", first="嘉元城 · 墨府", n=2,
  keys=["温柔", "清醒", "意难平"],
  paras=["墨府三小姐，生来没有灵根，注定一生为凡人。嘉元城初见，她把这个话不多、会看病的年轻人记在了心里。",
         "墨府被五色门灭门后，她流落江湖，在燕家堡与韩立重逢。她想跟他走，他答不上来——修仙者和凡人，本就是两条路。",
         "有传说她的转世，成了后来的南宫婉。这一世的遗憾，被写进了下一世。"],
  rel=[("墨居仁","父亲"),("韩立","心上人")]),
 dict(id="ziling", name="紫灵", en="ZI LING", alias="紫灵仙子",
  title="乱星海女修 · 妙音门", camp="乱星海", realm="结丹 → 元婴",
  voice="曾荣", first="乱星海 · 妙音门", n=3,
  keys=["神秘", "聪慧", "独立"],
  paras=["紫衣、面纱、紫眸，乱星海最让人记不住脸、却忘不掉的身影。她与韩立在乱星海相识，几次交易，几次并肩。",
         "她不是谁的附庸，做事有自己的算盘和底线。韩立结丹之后再遇，她已是妙音门中说得上话的人物。",
         "「紫灵」两个字，在乱星海既是名号，也是护身符。"],
  rel=[("韩立","红颜知己")], order=[2,1,3]),
 dict(id="yuanyao", name="元瑶", en="YUAN YAO", alias="—",
  title="乱星海女修", camp="乱星海", realm="结丹",
  voice="—", first="乱星海篇", n=2,
  keys=["明艳", "爽利", "重情"],
  paras=["黑金战袍、蓝眸高髻，是乱星海篇里辨识度极高的一位女修。",
         "她行事爽利，不爱绕弯子，与韩立的交集里带着几分江湖气。乱星海风浪太大，能活着再见的人，都算故人。"],
  rel=[("韩立","故人")]),
 dict(id="yinyue", name="银月", en="YIN YUE", alias="玲珑 / 狼首玉如意器灵",
  title="银月狼族圣女 · 青竹蜂云剑器灵", camp="乱星海", realm="器灵 → 大乘",
  voice="青泯邑", first="虚天殿 · 虚天鼎", n=3,
  keys=["灵动", "忠诚", "千年孤寂"],
  paras=["银月狼族圣女，因天奎狼王算计，精魂一分为二；又被魔界始祖元刹分魂夺舍，精魂炼成狼首玉如意的器灵，封在虚天鼎中。",
         "韩立探虚天殿得鼎，她才重见天日。人形是银发兽耳的少女，狐形通体银白。她认韩立为主，成了青竹蜂云剑的器灵，也成了他身边待得最久的「人」。",
         "从人界到灵界，她一路修到大乘。对韩立而言，她既是剑，也是伴。"],
  rel=[("韩立","主人 / 同行者")]),
 dict(id="hanyunzhi", name="菡云芝", en="HAN YUN ZHI", alias="—",
  title="灵兽山 → 御灵宗弟子", camp="天南", realm="炼气 → 筑基",
  voice="—", first="太南小会", n=3,
  keys=["清纯", "灵秀", "旧识"],
  paras=["太南小会上，她一身黄衫、双丸子头，把金竺笔卖给韩立，只因觉得他像自己的哥哥。",
         "后来她拜入灵兽山，参加血色试炼，随宗门转投御灵宗。再见面时，已是另一番修为与心境。",
         "一个在韩立记忆里始终干净的少女。"],
  rel=[("韩立","旧识")]),
 dict(id="lihuayuan", name="李化元", en="LI HUA YUAN", alias="李师叔",
  title="黄枫谷结丹修士 · 韩立记名师父", camp="天南", realm="结丹",
  voice="—", first="黄枫谷 · 收韩立为记名弟子", n=3,
  keys=["护短", "豁达", "悲壮"],
  paras=["黄枫谷结丹修士，收韩立为记名弟子，给了他在谷中立足的一点庇护。平日有点「双标」，护起自己人来却从不含糊。",
         "魔道入侵，黄枫谷溃败。他为救红拂，以结丹之躯硬撼元婴，燃尽寿元打出青元剑诀最后一式。",
         "「我辈修士，何惜一战。」这句话，是他留给天南的最后一句。"],
  rel=[("韩立","记名弟子"),("红拂","生死相托")]),
 dict(id="hongfu", name="红拂", en="HONG FU", alias="红拂师伯",
  title="黄枫谷第一结丹女修", camp="天南", realm="结丹",
  voice="—", first="黄枫谷 · 燕家堡之变", n=3,
  keys=["飒爽", "果决", "雷法"],
  paras=["黄枫谷结丹女修，修雷法，一柄五雷鞭使得又狠又稳，是谷中战力最高的女修之一。",
         "魔道入侵时她殿后突围，与李化元在乱军之中相互奔赴。她与云露老魔育有一女董萱儿，这段旧事是她最不愿提的软肋。",
         "红衣、雷光、长鞭，是天南战场上最亮的一道。"],
  rel=[("董萱儿","女儿"),("李化元","生死相托")]),
 dict(id="xuangu", name="玄骨上人", en="XUAN GU", alias="萧诧",
  title="玄阴岛主 · 乱星海魔道巨擘", camp="魔道", realm="元婴（后修鬼道）",
  voice="胡良伟", first="古修士遗迹 · 虚天殿", n=3,
  keys=["枭雄", "睚眦", "落魄"],
  paras=["乱星海元婴魔修，创玄阴岛，修《玄阴诀》。一生最错的事，是收了极阴、极炫两个徒弟——被二人暗算，封印在古修士遗迹里。",
         "为了报仇，他舍弃轮回堕入鬼道，改修《玄魂炼妖大法》。韩立一行探遗迹时中了他的套，他借机夺走曲魂肉身脱困。",
         "虚天殿里他与韩立联手对付极阴，转头又翻脸。一代魔祖，生不逢时。"],
  rel=[("极阴祖师","叛徒弟子"),("韩立","临时盟友 / 对手")]),
 dict(id="jiyin", name="极阴祖师", en="JI YIN", alias="极阴老祖",
  title="极阴岛岛主 · 乱星海魔修", camp="魔道", realm="元婴",
  voice="—", first="虚天殿", n=2,
  keys=["阴狠", "贪婪", "威压"],
  paras=["玄骨上人的徒弟，暗算其师、夺其基业，在海底闭关百年炼成天都尸火，成了乱星海最不好惹的老祖之一。",
         "虚天殿一行，他强收韩立为徒、逼其驱使血玉蜘蛛拉鼎；鼎没到手，反倒结下死仇。多年后韩立潜入碧灵岛将他制服，元婴被蛮胡子吞噬。",
         "「元婴之下皆为蝼蚁」——这句话他在乱星海说了很多年。"],
  rel=[("玄骨上人","师父 / 仇人"),("韩立","名义师尊 / 死敌")]),
 dict(id="jinguang", name="金光上人", en="JIN GUANG", alias="—",
  title="秦岭秦家子弟 · 炼气修士", camp="七玄门", realm="炼气期",
  voice="—", first="七玄门 · 野狼帮之战", n=2,
  keys=["张扬", "惜命", "暴发户"],
  paras=["出身没落的修仙家族秦家，一身锦袍金饰，活脱脱一副暴发户做派。修为不过炼气期，排场却比谁都大。",
         "野狼帮攻打七玄门，他持符宝与飞剑助阵，在凡人面前摆足了神仙架子。",
         "遇上刚学会火弹术的韩立，一身宝物连同那枚升仙令，全成了韩立的启动资金。"],
  rel=[("韩立","送宝人 / 被杀者")]),
 dict(id="wangchan", name="王蝉", en="WANG CHAN", alias="鬼灵门少主",
  title="鬼灵门少主 · 魔道", camp="魔道", realm="结丹后期",
  voice="—", first="燕家堡夺宝大会", n=3,
  keys=["阴狠", "傲慢", "天之骄子"],
  paras=["鬼灵门少主，天生暗灵根，修《血云诀》《血灵大法》，法体神三修，是魔道年轻一辈里最扎眼的人物。",
         "燕家堡夺宝大会上，他与燕家老祖合谋布下血阵，血祭七派弟子，也从此和韩立结下死仇。",
         "他娶了燕如嫣，拿了一手好牌，最后却打得稀烂。"],
  rel=[("韩立","宿敌"),("燕如嫣","道侣")]),
]

for i, c in enumerate(CHARS, 1):
    c["no"] = f"{i:02d}"
    c["img_list"] = imgs(c["id"], c["n"])
    if c.get("order"):
        c["img_list"] = [c["img_list"][i - 1] for i in c["order"]]

# ---------- cards ----------
cards = []
for c in CHARS:
    cards.append(f'''      <article class="card" data-id="{c['id']}" data-cat="{c['camp']}">
        <div class="card-media">
          <img src="{c['img_list'][0]}" alt="{c['name']}定妆图" loading="lazy">
          <span class="card-no">{c['no']}</span>
          <span class="card-camp">{c['camp']}</span>
          <span class="card-hint">查看图鉴</span>
        </div>
        <div class="card-body">
          <h3 class="card-name"><span>{c['name']}</span></h3>
          <p class="card-title"><span>{c['title']}</span></p>
          <p class="card-alias"><span>{c['alias']}</span></p>
        </div>
      </article>''')
CARDS = "\n".join(cards)

# ---------- panels ----------
panels = []
for idx, c in enumerate(CHARS):
    thumbs = "\n".join(
        f'''            <button class="thumb{' active' if i == 0 else ''}" type="button" aria-label="查看{c['name']}第{i+1}张图"><img src="{u}" alt="{c['name']}剧照{i+1}"></button>'''
        for i, u in enumerate(c["img_list"]))
    chips = "".join(f'<li><span>{k}</span></li>' for k in c["keys"])
    paras = "\n".join(f'          <p class="para">{p}</p>' for p in c["paras"])
    rels = "".join(
        f'<li><span class="rel-name">{n}</span><span class="rel-type">{t}</span></li>' for n, t in c["rel"])
    prev_id = CHARS[(idx - 1) % len(CHARS)]["id"]
    next_id = CHARS[(idx + 1) % len(CHARS)]["id"]
    panels.append(f'''      <article class="panel" id="panel-{c['id']}" data-id="{c['id']}" data-prev="{prev_id}" data-next="{next_id}">
        <div class="panel-inner">
          <div class="gallery">
            <div class="main-shot"><img src="{c['img_list'][0]}" alt="{c['name']}主视觉"></div>
            <div class="thumbs">
{thumbs}
            </div>
            <p class="shot-note"><span>动画剧照 / 立绘 · 共 {c['n']} 张</span></p>
          </div>
          <div class="info">
            <div class="info-head">
              <span class="info-no">{c['no']}</span>
              <h2 class="info-name"><span>{c['name']}</span></h2>
              <span class="info-en">{c['en']}</span>
            </div>
            <p class="info-title"><span>{c['title']}</span></p>
            <ul class="chips">{chips}</ul>
{paras}
            <dl class="facts">
              <div><dt><span>阵营</span></dt><dd><span>{c['camp']}</span></dd></div>
              <div><dt><span>境界</span></dt><dd><span>{c['realm']}</span></dd></div>
              <div><dt><span>配音</span></dt><dd><span>{c['voice']}</span></dd></div>
              <div><dt><span>初登场</span></dt><dd><span>{c['first']}</span></dd></div>
            </dl>
            <div class="rel">
              <h4><span>人物关系</span></h4>
              <ul>{rels}</ul>
            </div>
            <div class="panel-nav">
              <button type="button" class="ghost" data-go="prev"><span>← 上一位</span></button>
              <button type="button" class="ghost" data-go="next"><span>下一位 →</span></button>
            </div>
          </div>
        </div>
      </article>''')
PANELS = "\n".join(panels)

ORDER = json.dumps([c["id"] for c in CHARS], ensure_ascii=False)
NAMES = json.dumps({c["id"]: c["name"] for c in CHARS}, ensure_ascii=False)
SEARCH = json.dumps({c["id"]: (c["name"] + " " + c["alias"] + " " + c["title"] + " " + " ".join(c["keys"])) for c in CHARS}, ensure_ascii=False)

tpl = open("template.html", encoding="utf-8").read()
out = (tpl.replace("__CARDS__", CARDS)
          .replace("__PANELS__", PANELS)
          .replace("__ORDER__", ORDER)
          .replace("__NAMES__", NAMES)
          .replace("__SEARCH__", SEARCH))
open("index.html", "w", encoding="utf-8").write(out)
print("built", len(out), "chars,", len(CHARS), "characters")