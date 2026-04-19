import streamlit as st

# 設定頁面資訊
st.set_page_config(page_title="時空迷宮：決策者試煉", page_icon="🗺️")

# 初始化遊戲狀態
if 'page' not in st.session_state:
    st.session_state.page = 1
if 'hp' not in st.session_state:
    st.session_state.hp = 100
if 'inventory' not in st.session_state:
    st.session_state.inventory = None

# --- 第一頁：遊戲大廳 ---
if st.session_state.page == 1:
    st.title("🗺️ 時空迷宮：決策者試煉")
    st.image("https://img.icons8.com/clouds/200/underwater-portal.png") # 示意圖
    st.markdown("### 「探險家，你的氧氣瓶正在漏氣！」")
    st.warning("只有『正確的決策』能帶你走出去。準備好接受考驗了嗎？")
    if st.button("開始冒險"):
        st.session_state.page = 2
        st.rerun()

# --- 第二頁：SWOT 掃描門 ---
elif st.session_state.page == 2:
    st.title("🚪 SWOT 掃描門")
    st.info("請將情況與正確的 SWOT 屬性配對：")
    
    q1 = st.selectbox("[我有最強的噴射鞋] 屬於？", ["請選擇", "S (優勢)", "W (劣勢)", "O (機會)", "T (威脅)"])
    q2 = st.selectbox("[氧氣瓶只剩 30%] 屬於？", ["請選擇", "S (優勢)", "W (劣勢)", "O (機會)", "T (威脅)"])
    q3 = st.selectbox("[右方牆上有補給站] 屬於？", ["請選擇", "S (優勢)", "W (劣勢)", "O (機會)", "T (威脅)"])
    q4 = st.selectbox("[後方有巨型章魚靠近] 屬於？", ["請選擇", "S (優勢)", "W (劣勢)", "O (機會)", "T (威脅)"])

    if st.button("檢測指紋並開啟大門"):
        if q1 == "S (優勢)" and q2 == "W (劣勢)" and q3 == "O (機會)" and q4 == "T (威脅)":
            st.success("全部正確！大門緩緩開啟...")
            if st.button("進入下一關"):
                st.session_state.page = 3
                st.rerun()
        else:
            st.error("警告：分析錯誤！門噴出了紅色煙霧，氧氣流失！")
            st.session_state.hp -= 20

# --- 第三頁：命運的叉路口 ---
elif st.session_state.page == 3:
    st.title("🧙 命運的叉路口")
    st.markdown("老人說：「孩子，你只能帶走一樣東西離開這間房間。」")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("💰 選擇【黃金寶箱】"):
            st.session_state.inventory = "金幣"
            st.session_state.hp -= 80 # 浪費時間
            st.session_state.page = 4
            st.rerun()
    with col2:
        if st.button("📜 選擇【逃生指南】"):
            st.session_state.inventory = "地圖"
            st.session_state.hp -= 10 # 快速逃生
            st.session_state.page = 4
            st.rerun()

# --- 第四頁：決策分析 ---
elif st.session_state.page == 4:
    st.title("⚖️ 決策分析時間")
    if st.session_state.inventory == "金幣":
        st.error(f"你選擇了金幣，你的【機會成本】就是：『安全的逃生時間』！")
        st.write("章魚的觸手已經碰到你的腳踝了...")
    else:
        st.success(f"你選擇了地圖，你的【機會成本】就是：『那一箱金幣』！")
        st.write("你看著金幣遠去，但腳步非常輕快。")
    
    if st.button("衝向出口！"):
        st.session_state.page = 5
        st.rerun()

# --- 第五頁：最終結局 ---
elif st.session_state.page == 5:
    st.title("🌊 最終結局")
    if st.session_state.inventory == "金幣":
        st.subheader("獲得稱號：富有但驚險的探險家")
        st.progress(st.session_state.hp / 100)
        st.write(f"剩餘氧氣：{st.session_state.hp}%。你雖然發財了，但差點沒命！")
    else:
        st.subheader("獲得稱號：冷靜的生存大師")
        st.progress(st.session_state.hp / 100)
        st.write(f"剩餘氧氣：{st.session_state.hp}%。你安全地回到了海面。")
    
    st.markdown("---")
    st.info("💡 教學重點：人生沒有完美的決定，每個選擇背後都有機會成本。重點是：你是否認清了 SWOT 並願意承擔你的選擇？")
    if st.button("重新挑戰"):
        st.session_state.clear()
        st.rerun()