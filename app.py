import streamlit as st
import pandas as pd
from datetime import datetime

# --- 設定網頁基本資訊與視覺風格 ---
st.set_page_config(
    page_title="名古屋圓夢之旅 💎",
    page_icon="✈️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 自訂 CSS：淺藍(Serenity) 與 淺粉(Rose Quartz) 基調，文青風圓角
st.markdown("""
    <style>
    /* 整體背景與字體 */
    .stApp {
        background-color: #fdfbf7; /* 米白文青底色 */
        font-family: 'Helvetica', 'Microsoft JhengHei', sans-serif;
    }
    
    /*標題顏色：SVT 藍 */
    h1, h2, h3 {
        color: #92A8D1; 
    }
    
    /* 強調文字：SVT 粉 */
    .highlight {
        color: #F7CAC9;
        font-weight: bold;
    }

    /* 任務卡片樣式 */
    .stExpander {
        background-color: white;
        border-radius: 15px;
        border: 1px solid #eee;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.05);
    }
    
    /* 進度條顏色 */
    .stProgress > div > div > div > div {
        background-image: linear-gradient(to right, #92A8D1, #F7CAC9);
    }
    </style>
""", unsafe_allow_html=True)

# --- 資料區：依照 PDF 行程建檔 ---
# [cite_start]這裡我幫你把 PDF 的重點都整理進來了 [cite: 3, 5, 7, 9]
itinerary_data = {
    "Day 0-1: 啟程與大阪 (11/25-26)": [
        {"time": "21:40", "title": "🚀 補習班下課 & 出發", "desc": "從補習班離開，回家拿行李。心情：興奮緊張！", "note": "檢查護照、錢包、網卡帶了沒？"},
        {"time": "22:40", "title": "🚆 抵達桃機一航廈", "desc": "環狀線轉機捷，抵達機場。", "note": "櫃台 Check-in，托運行李。"},
        {"time": "02:30", "title": "✈️ 飛往日本！", "desc": "紅眼班機，在飛機上補眠。", "note": "這是一場硬仗，能睡就睡。"},
        {"time": "09:00", "title": "🐙 大阪道頓堀 & 心齋橋", "desc": "搭南海急行到難波。跑跑人看板打卡！早餐去吃 KOMEDA。", "note": "車票1：南海急行。備註：隨興吃鐵板燒。"},
        {"time": "16:00", "title": "🔥 搭 HINOTORI 往名古屋", "desc": "火之鳥號！舒適前往名古屋。", "note": "車票2：HINOTORI。記得預約 Pick-up。"},
        {"time": "19:00", "title": "🗼 久屋大通 & 榮町", "desc": "看 Mirai Tower 和 Oasis 21 點燈 (水的宇宙船)。", "note": "晚餐：馬餐一代。甜點：Herbs 水果蛋糕 (必吃！)。"},
    ],
    "Day 2: 克拉大戰名古屋 (11/27)": [
        {"time": "10:00", "title": "💎 名古屋榮三越 (SVT Pop-up)", "desc": "DIY 鑰匙圈，換周邊！", "note": "記得消費滿 5000 日圓。"},
        {"time": "11:30", "title": "🐷 午餐：矢場豬排", "desc": "名古屋必吃味噌豬排，補充體力。", "note": "吃飽才有力氣應援！"},
        {"time": "13:30", "title": "🏟️ 前往名古屋巨蛋 (Nagoya Dome)", "desc": "搭車移動，心跳加速。", "note": "跟著人潮走就對了。"},
        {"time": "15:00", "title": "🎁 領 Pick-up & 粽卡", "desc": "場外晃晃，領取預購商品和粉絲會員禮。", "note": "注意排隊動線。"},
        {"time": "18:00", "title": "🎤 SEVENTEEN 演唱會 START", "desc": "盡情尖叫吧！揮舞你的克拉棒！", "note": "記得背應援口號。"},
        {"time": "22:30", "title": "🍜 散場 & 宵夜 Time", "desc": "散場人多注意安全。吃壽司或拉麵回血。", "note": "回飯店休息，看著戰利品傻笑。"},
    ],
    "Day 3: 古蹟與歸途 (11/28)": [
        {"time": "09:00", "title": "🛅 名古屋站寄行李 & 退房", "desc": "把重物都丟車站，輕裝上陣。", "note": "9:00 準時退房。"},
        {"time": "09:50", "title": "🍁 名古屋城 & 名城公園", "desc": "看古蹟，順便賞楓葉 (如果有紅的話)。", "note": "拍照好地點。"},
        {"time": "12:00", "title": "⛩️ 熱田神宮", "desc": "日本三大神宮之一，去拿御守保平安。", "note": "伴手禮：龜屋芳廣 蹦蹦小饅頭。"},
        {"time": "14:19", "title": "🚅 新幹線往新大阪", "desc": "搭子彈列車回大阪轉車。", "note": "車票4：新幹線。"},
        {"time": "15:58", "title": "✈️ 抵達關西機場", "desc": "車票5：前往機場。最後爆買伴手禮。", "note": "18:55 飛機回台灣。不想回去啦！😭"},
    ]
}

# --- 側邊欄：天氣與穿搭建議 (模擬資料) ---
st.sidebar.header("🌤️ 旅遊小幫手")
st.sidebar.markdown("### 📍 名古屋 (Nagoya)")
st.sidebar.info("目前氣溫：12°C - 18°C")
st.sidebar.markdown("""
**🧥 穿搭建議：**
* 早晚溫差大，建議**洋蔥式穿搭**。
* **Day 2 演唱會**：裡面穿應援 T-shirt，外面穿好穿脫的厚外套 (場內會很熱！)。
* **Day 3 戶外**：名古屋城風大，圍巾帶著。
""")
st.sidebar.markdown("---")
st.sidebar.markdown("### 🎶 現在播放")
st.sidebar.text("🎵 SEVENTEEN - Ima -Even if the world ends tomorrow-")
st.sidebar.caption("讓這首歌陪你漫步名古屋！")

# --- 主頁面 ---
st.title("💎 名古屋圓夢之旅")
st.markdown("*這是你的第一次出國，也是去見 SEVENTEEN 的旅程！*")

# 顯示圖片 (這裡用 Unsplash 的示意圖，你可以換成自己的連結)
st.image("https://images.unsplash.com/photo-1542051841857-5f90071e7989?q=80&w=2070&auto=format&fit=crop", caption="Ready for take off!", use_column_width=True)

# 建立 Tabs 分頁
tab1, tab2, tab3 = st.tabs(["Day 1 (11/26)", "Day 2 (11/27) 💎", "Day 3 (11/28)"])

def render_day(day_key):
    items = itinerary_data[day_key]
    
    # 進度條計算
    completed_count = 0
    total_count = len(items)
    
    # 為了能夠計算進度，我們先產生 checkbox，但要排版好看
    # 這裡使用 Session State 來記住勾選狀態
    
    st.markdown(f"### 📅 {day_key.split(':')[0]}")
    
    for i, item in enumerate(items):
        # 每個行程用一個 Expander (可展開的卡片)
        # 標題顯示時間和項目
        with st.expander(f"⏰ {item['time']} - {item['title']}", expanded=False):
            st.markdown(f"**內容：** {item['desc']}")
            if item['note']:
                st.info(f"💡 **Note:** {item['note']}")
            
            # 任務完成按鈕
            key = f"{day_key}_{i}"
            if st.checkbox("✅ 完成此行程", key=key):
                st.success("太棒了！前往下一站！🎉")

# 分別渲染每一天
with tab1:
    render_day("Day 0-1: 啟程與大阪 (11/25-26)")
    st.markdown("---")
    st.caption("Day 1 重點：紅眼班機很累，保持興奮感！HINOTORI 很帥記得拍照。")

with tab2:
    render_day("Day 2: 克拉大戰名古屋 (11/27)")
    st.image("https://images.unsplash.com/photo-1459749411177-0473ef7161a9?q=80&w=2070&auto=format&fit=crop", caption="Concert Day Vibe!", use_column_width=True)
    st.markdown("---")
    st.caption("Day 2 重點：演唱會是體力活，水要喝夠，應援要大聲！")

with tab3:
    render_day("Day 3: 古蹟與歸途 (11/28)")
    st.markdown("---")
    st.caption("Day 3 重點：回程新幹線與飛機時間千萬不能遲到！")

# --- 底部 ---
st.markdown("---")
st.markdown("Designed for **Carat** | Have a safe flight! ✈️")