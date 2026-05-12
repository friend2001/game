import streamlit as st
import random

# ==========================================
# 0. 页面配置与手机端/游戏UI适配 (CSS注入)
# ==========================================
# layout="centered" 更适合手机端阅读，不会把内容拉得太宽
st.set_page_config(page_title="免疫之战：病毒重生", page_icon="🦠", layout="centered")

# 注入自定义 CSS：设置游戏背景、手机端按钮适配
# 注入自定义 CSS：设置游戏背景、修复顶部白条、手机端按钮适配
page_bg_css = """
<style>
/* 1. 设置主背景：暗红至黑色的血液/细胞沉浸式渐变背景 */
.stApp {
    background: radial-gradient(circle at center, #3a0000 0%, #0a0000 100%);
    color: #f0f0f0;
}

/* 2. 关键修复：消除页面最上方默认的白色突兀导航栏，使其完全透明 */
[data-testid="stHeader"] {
    background-color: transparent !important;
}

/* 3. 侧边栏半透明暗色背景 */
[data-testid="stSidebar"] {
    background-color: rgba(10, 0, 0, 0.8) !important;
}

/* 4. 按钮样式：游戏化、大尺寸（适合手机触摸） */
div.stButton > button {
    width: 100%;
    height: auto;
    padding: 15px 10px;
    border-radius: 12px;
    background-color: rgba(255, 50, 50, 0.15);
    color: #ffcccc;
    border: 1px solid #ff4b4b;
    font-size: 16px;
    font-weight: bold;
    box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
    white-space: normal; 
}

/* 按钮悬停/按下时的特效 */
div.stButton > button:hover, div.stButton > button:active {
    background-color: rgba(255, 50, 50, 0.5);
    border: 1px solid #ffffff;
    color: #ffffff;
    box-shadow: 0 0 15px rgba(255, 75, 75, 0.8);
    transform: scale(1.02);
}

/* 调整标题颜色 */
h1, h2, h3 {
    color: #ff6b6b !important;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
}

/* 知识点提示框颜色修改 */
div[data-testid="stInfo"] {
    background-color: rgba(50, 100, 255, 0.1);
    border-left-color: #4b7bff;
    color: #e0e0e0;
}
</style>
"""
st.markdown(page_bg_css, unsafe_allow_html=True)

# ==========================================
# 1. 初始化游戏状态
# ==========================================
if 'round' not in st.session_state:
    st.session_state.round = 1
    st.session_state.viral_load = 50
    st.session_state.host_health = 100
    st.session_state.knowledge_points = []
    st.session_state.history_log = []


def make_choice(v_change, h_change, kp, action_desc):
    st.session_state.viral_load += v_change
    st.session_state.host_health += h_change
    st.session_state.viral_load = max(0, min(100, st.session_state.viral_load))
    st.session_state.host_health = max(0, min(100, st.session_state.host_health))

    if kp and kp not in st.session_state.knowledge_points:
        st.session_state.knowledge_points.append(kp)
    st.session_state.history_log.append(f"第 {st.session_state.round} 轮：选择了【{action_desc}】")

    st.session_state.round += 1
    st.rerun()


def restart_game():
    st.session_state.clear()
    st.rerun()


# ==========================================
# 2. 侧边栏：状态监控面板
# ==========================================
with st.sidebar:
    st.title("🦠 病毒监控")
    st.progress(st.session_state.viral_load / 100, text=f"病毒繁衍度: {st.session_state.viral_load}%")
    st.progress(st.session_state.host_health / 100, text=f"宿主生命力: {st.session_state.host_health}%")

    st.markdown("---")
    st.subheader("📚 生物图鉴")
    if st.session_state.knowledge_points:
        for i, kp in enumerate(st.session_state.knowledge_points):
            st.info(f"{i + 1}. {kp}")
    else:
        st.write("暂未解锁知识点。")

    st.markdown("---")
    if st.button("🔄 重新开始游戏", use_container_width=True):
        restart_game()

# ==========================================
# 3. 游戏主界面与结局判定
# ==========================================
st.title("免疫之战：病毒重生")

if st.session_state.viral_load <= 0:
    st.error("💀 结局一：被彻底清除。你的病毒大军被免疫系统无情绞杀，宿主恢复了健康。")
    st.stop()
elif st.session_state.host_health <= 0:
    st.warning("⚠️ 结局二：同归于尽。你引发了猛烈的细胞因子风暴，宿主器官衰竭死亡，你随之消亡。")
    st.stop()
elif st.session_state.round > 10:
    st.success("🏆 真·结局：完美潜伏！你撑过了10重绞杀，在宿主体内建立了慢性感染。你赢了！")
    st.balloons()
    st.stop()

# ==========================================
# 4. 10轮关卡剧情 (手机端排版优化)
# ==========================================
r = st.session_state.round
st.subheader(f"⚔️ 第 {r} / 10 轮")

# 注意：为了在手机上完美显示，我移除了两列并排的设计，
# 改为垂直排列的 4 个选项，这样在手机上按钮足够大，不会被挤压。

if r == 1:
    st.markdown("**第一道防线：物理与化学的交锋**\n\n你随着一阵喷嚏飞沫，降落在宿主的鼻腔黏膜上。这里布满了纤毛，还有黏稠的液体。你必须立刻行动！")
    if st.button("正面硬抗黏液中的溶菌酶"):
        make_choice(-15, 0, "【第一道防线】黏膜分泌物（如溶菌酶）能破坏病原体。", "正面硬抗")
    if st.button("随波逐流，滑入消化道"):
        make_choice(-20, 0, "【胃酸杀菌】胃酸属于第一道防线的化学屏障，能杀灭绝大多数病原体。", "滑入消化道")
    if st.button("利用刺突蛋白紧紧吸附在纤毛细胞上"):
        make_choice(10, 0, "【细胞识别】病毒糖蛋白需与宿主细胞表面的特异性受体结合。", "吸附纤毛")
    if st.button("休眠等待黏膜破损出血"):
        make_choice(-5, -5, "【病原体入侵】伤口破坏了第一道防线，使病原体直接进入内环境。", "等待破损")

elif r == 2:
    st.markdown("**细胞门禁：受体之谜**\n\n你成功留在了细胞表面。面对巨大的细胞膜，你需要把遗传物质送进去。")
    if st.button("与受体结合，诱导细胞‘吞噬’自己（胞吞）"):
        make_choice(15, 0, "【胞吞作用】病毒被包裹成囊泡进入细胞，消耗能量。", "诱导胞吞")
    if st.button("直接将病毒包膜与细胞膜融合"):
        make_choice(20, -5, "【膜融合】包膜病毒可直接与宿主细胞膜融合释放核衣壳。", "包膜融合")
    if st.button("用酶强行在细胞膜上打个洞"):
        make_choice(-10, -10, "【膜完整性】强行破坏细胞膜不仅耗费资源，还会引发强烈炎症。", "强行打洞")
    if st.button("把RNA像打针一样注入，蛋白质外壳留在外面"):
        make_choice(10, 0, "【感染机制】类似噬菌体侵染细菌的机制，仅注入核酸。", "注射核酸")

elif r == 3:
    st.markdown("**喧宾夺主：劫持核糖体**\n\n进入细胞质后，你脱去了外壳。必须利用宿主的资源进行繁衍。")
    if st.button("立刻寻找核糖体，翻译病毒蛋白"):
        make_choice(25, -10, "【病毒增殖】利用宿主核糖体、原料和ATP合成自身蛋白质。", "劫持核糖体")
    if st.button("将RNA逆转录成DNA，躲进细胞核"):
        make_choice(5, 0, "【逆转录】某些病毒能合成DNA并整合到宿主染色体中潜伏。", "逆转录潜伏")
    if st.button("疯狂消耗宿主ATP进行无限复制"):
        make_choice(30, -25, "【能量消耗】大量复制会耗尽宿主细胞能量，导致细胞代谢衰竭。", "疯狂耗能")
    if st.button("切断宿主自身的mRNA翻译路径"):
        make_choice(15, -15, "【翻译干扰】降解宿主mRNA，确保核糖体只为病毒服务。", "切断翻译")

elif r == 4:
    st.markdown("**警报拉响：干扰素的威胁**\n\n你的疯狂复制让宿主细胞察觉到了异常，它分泌了“干扰素”警告周围细胞！")
    if st.button("释放抑制蛋白，阻断干扰素信号"):
        make_choice(15, 0, "【免疫逃逸】分泌特殊蛋白阻断干扰素信号，妨碍抗病毒状态建立。", "阻断干扰素")
    if st.button("不管它，强行裂解细胞释放子代病毒"):
        make_choice(20, -10, "【病毒释放】子代组装完成后，裂解细胞感染邻近组织。", "强行释放")
    if st.button("暂时停止复制，装死潜伏"):
        make_choice(-10, 5, "【潜伏期】在干扰素压力下降低复制速率，进入无症状期。", "装死潜伏")
    if st.button("吸收周围细胞的营养物质壮大自己"):
        make_choice(0, -20, "【细胞毒性】改变微环境影响周围正常组织。", "掠夺营养")

elif r == 5:
    st.markdown("**巨噬降临：第二道防线**\n\n细胞大量死亡引发了炎症。巨噬细胞像怪兽一样游走过来，试图吞噬你！")
    if st.button("被吞噬进去后，直接破坏它的溶酶体！"):
        make_choice(20, -10, "【逃避吞噬】阻止溶酶体与吞噬体融合，在巨噬细胞内繁殖。", "破坏溶酶体")
    if st.button("改变表面抗原，让它认不出我"):
        make_choice(10, 0, "【抗原变异】通过基因突变改变抗原决定簇，逃避识别。", "抗原变异")
    if st.button("利用宿主细胞残骸伪装自己包膜"):
        make_choice(5, 0, "【免疫遮蔽】裹挟宿主细胞膜作为包膜，伪装自己。", "残骸伪装")
    if st.button("和巨噬细胞正面硬刚！"):
        make_choice(-20, -10, "【第二道防线】巨噬细胞具极强吞噬消化能力，正面刚容易被分解。", "正面硬刚")

elif r == 6:
    st.markdown("**呈递危机：特异性免疫觉醒**\n\n巨噬细胞把你的“抗原”贴在表面，呈递给了辅助性T细胞！")
    if st.button("直接攻击并感染辅助性T细胞！"):
        make_choice(25, -20, "【免疫缺陷】如HIV专攻辅助性T细胞，使免疫功能丧失。", "感染T细胞")
    if st.button("下调宿主细胞表面的MHC分子"):
        make_choice(15, 0, "【MHC分子】下调MHC表达是病毒逃避细胞免疫的常用手段。", "下调MHC")
    if st.button("疯狂变异抗原，让呈递信息失效"):
        make_choice(10, -5, "【抗原漂移】经常发生抗原微变，使原有免疫识别失效。", "变异抗原")
    if st.button("释放大量无用“诱饵”抗原"):
        make_choice(0, -10, "【免疫耗竭】游离抗原消耗特异性受体，延缓免疫系统定位。", "释放诱饵")

elif r == 7:
    st.markdown("**导弹来袭：体液免疫的围剿**\n\n浆细胞分泌的数以百万计的Y型“抗体”像追踪导弹一样扑来！")
    if st.button("抱团聚集，避免被逐个击破"):
        make_choice(-15, 0, "【抗原抗体结合】结合形成沉淀反而更容易被集体吞噬消化。", "抱团取暖")
    if st.button("躲入细胞深处，绝不进入内环境"):
        make_choice(15, 0, "【体液免疫局限】抗体无法进入细胞内部，对付胞内寄生需靠细胞免疫。", "躲入胞内")
    if st.button("分泌蛋白酶，直接切断抗体"):
        make_choice(10, 0, "【抗体降解】某些病毒能分泌蛋白酶破坏抗体结构。", "降解抗体")
    if st.button("附着在红细胞上搭便车逃跑"):
        make_choice(-10, -5, "【免疫粘附】红细胞能粘附抗原抗体复合物送至肝脏清除。", "红细胞搭便车")

elif r == 8:
    st.markdown("**近身肉搏：细胞毒性T细胞**\n\n效应T细胞（细胞毒性T细胞）出动了！它们紧贴感染细胞，准备释放穿孔素。")
    if st.button("强行阻断宿主细胞的凋亡程序"):
        make_choice(15, -15, "【细胞凋亡】阻断编程性死亡能让病毒续命，但增加癌变风险。", "阻断凋亡")
    if st.button("在细胞裂解瞬间，随碎片冲出"):
        make_choice(-10, -10, "【细胞免疫】靶细胞裂解后，病毒暴露在体液中仍会被抗体消灭。", "随碎片冲出")
    if st.button("导致细胞膜融合，在细胞内部直接转移"):
        make_choice(20, -10, "【细胞融合】相邻细胞融合转移，完美避开体液中的抗体。", "细胞融合")
    if st.button("反向释放致死物质，反杀T细胞"):
        make_choice(10, -20, "【免疫反击】诱导攻击它的免疫细胞凋亡。", "反杀T细胞")

elif r == 9:
    st.markdown("**终极战场：细胞因子风暴与高热**\n\n体温飙升至40度！免疫系统为了消灭你开始无差别攻击器官！")
    if st.button("继续刺激释放炎症因子，扩大破坏"):
        make_choice(0, -30, "【细胞因子风暴】过度反应导致多器官衰竭，极度致命。", "刺激风暴")
    if st.button("合成热休克蛋白保护自己"):
        make_choice(10, 0, "【发热机制】发热能提高免疫活性，高温也会损害病原体。", "合成热休克蛋白")
    if st.button("放弃进攻，转入休眠避其锋芒"):
        make_choice(-10, 15, "【隐性感染】与免疫系统达成妥协，症状减轻，未被清除。", "休眠避让")
    if st.button("突破血脑屏障，入侵大脑！"):
        make_choice(15, -40, "【血脑屏障】一旦突破此处，将引发致命脑炎，打击毁灭性。", "入侵大脑")

elif r == 10:
    st.markdown("**第十轮：记忆与传承（大结局前夕）**\n\n宿主产生了记忆细胞。未来你若再来，会被瞬间秒杀。最后一步，你打算？")
    if st.button("将基因彻底整合进DNA，化为潜伏体"):
        make_choice(10, 0, "【原病毒】DNA整合至宿主基因组，随分裂复制，长期潜伏。", "终极潜伏")
    if st.button("引发猛烈咳嗽，飞沫传播给新宿主"):
        make_choice(5, -10, "【病原体传播】虽伤害当前宿主，但在种群层面实现了延续。", "咳出体外")
    if st.button("进行彻底基因重组，变异成全新毒株"):
        make_choice(15, 0, "【二次免疫反应】大变异后，原有的免疫记忆细胞将无法起效。", "全新毒株")
    if st.button("耗尽宿主最后力量，进行自毁式冲锋！"):
        make_choice(20, -30, "【急性爆发】被彻底清除前，进行最后一次破坏。", "背水一战")