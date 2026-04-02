import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# 1. 系統設定 (遵循 10-3.APP介面 憲法)
# ==========================================
st.set_page_config(
    page_title="2026 炊事組專屬任務系統",
    page_icon="🍳",
    layout="centered"
)

# ==========================================
# 2. 大地色系 UI 視覺 (遵循用戶偏好與 10-3 規範)
# ==========================================
st.markdown("""
    <style>
    .stApp {
        background-color: #F5F5DC; /* 大地米色 */
        color: #4B3621 !important; /* 深咖啡字 */
    }
    .task-card {
        background-color: #E9DCC9;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #8B4513;
        margin-bottom: 10px;
    }
    .status-tag {
        background-color: #6B8E23; /* 橄欖綠 */
        color: white;
        padding: 2px 8px;
        border-radius: 5px;
        font-size: 12px;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 3. 炊事核心邏輯 (遵循 10-1 & 10-2 商業 ROI)
# ==========================================
st.title("🍳 炊事組：二天一夜執行指南")
st.write("系統版本：Code-CRF v9.0 | 核心任務：食材保鮮與準時供膳")

# --- 行程數據結構 ---
itinerary = {
    "Day 1: 啟動與首日供膳": [
        {"時間": "08:00 - 09:30", "任務": "食材清點與上車", "說明": "核對冷鏈食材數量，確保行動冰箱電力充足。"},
        {"時間": "10:00 - 11:30", "任務": "抵達現場與營地建設", "說明": "炊事帳搭建，水源接引及瓦斯安全檢測。"},
        {"時間": "11:30 - 13:00", "任務": "午餐製作：部落風味麵食", "說明": "快速供膳，優先提供高熱量食物給架帳組。"},
        {"時間": "14:00 - 16:00", "任務": "晚宴備料工作", "說明": "處理海鮮與肉類，執行「海~我們的冰箱」主題食材整理。"},
        {"時間": "17:30 - 19:30", "任務": "營火晚宴烹飪", "說明": "主餐供膳，監控火侯。"},
        {"時間": "20:00 - 21:00", "任務": "廚餘處理與環境還原", "說明": "落實無痕山林，食材密封防範野生動物。"}
    ],
    "Day 2: 晨間供膳與撤場": [
        {"時間": "06:00 - 07:30", "任務": "活力早餐製作", "說明": "提供溫熱飲品與高碳水早餐。"},
        {"時間": "09:00 - 10:30", "任務": "剩餘食材盤點", "說明": "評估午餐用量，若有過剩則進行降解處理或分配。"},
        {"時間": "11:00 - 12:30", "任務": "拔營午餐：清冰箱料理", "說明": "以輕便、好清理的餐點為主。"},
        {"時間": "13:30 - 15:00", "任務": "裝備清潔與歸位", "說明": "鍋碗瓢盆徹底乾燥，防止生鏽與異味。"},
        {"時間": "15:00 - 結束", "任務": "返程與成果回報", "說明": "紀錄食材消耗量，作為下次採購參照。"}
    ]
}

# ==========================================
# 4. 交互介面渲染 (遵循 Tier 1 轉換邏輯)
# ==========================================
tabs = st.tabs(["📅 第一天行程", "📅 第二天行程", "📦 資產監控"])

for i, (day, tasks) in enumerate(itinerary.items()):
    with tabs[i]:
        st.subheader(day)
        for t in tasks:
            st.markdown(f"""
            <div class="task-card">
                <span class="status-tag">{t['時間']}</span>
                <div style="font-weight:bold; font-size:18px; margin-top:5px;">{t['任務']}</div>
                <div style="font-size:14px; color:#5D4037;">💡 指引：{t['說明']}</div>
            </div>
            """, unsafe_allow_html=True)

with tabs[2]:
    st.subheader("🛠️ 資源與安全校準 (Tier 1 核心)")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="瓦斯殘量預估", value="85%", delta="-15%")
        st.checkbox("水源安全性確認")
    with col2:
        st.metric(label="冷鏈溫度", value="4°C", delta="穩定")
        st.checkbox("廢棄物分類區就緒")

# ==========================================
# 5. 資源整合憲法 (遵循 10-4)
# ==========================================
st.divider()
with st.expander("🛡️ 炊事安全與備援協議 (Meta-Rules)"):
    st.warning("1. 遍歷性原則：若遇水源污染風險，強制執行 Hard Stop，改用儲備飲用水。")
    st.info("2. 紅皇后監測：持續更新食材新鮮度，優先處理易腐敗品。")
