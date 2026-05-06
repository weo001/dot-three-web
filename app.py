import streamlit as st

# 1. 網頁基本設定 (改用 wide 寬版面)
st.set_page_config(
    page_title="點三科技工作室 | 數位自動化專家", 
    page_icon="⚡", 
    layout="wide"
)

# --- 你的 LINE 官方帳號連結 ---
LINE_URL = "https://lin.ee/nB1xpuO" 

# 2. 注入全面重構的 CSS 
st.markdown("""
<style>
    /* 隱藏預設元件與多餘的頂部空白 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 0rem !important;
        max-width: 1200px !important; 
    }

    /* 全局背景與字體 */
    .stApp {
        background-color: #FFFFFF !important;
        font-family: 'PingFang TC', 'Microsoft JhengHei', sans-serif;
    }

    /* --- Hero Section (主視覺區塊) 樣式 --- */
    .hero-section {
        text-align: center;
        padding: 80px 20px 60px 20px;
        background: linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%);
        border-radius: 0 0 40px 40px;
        margin-bottom: 50px;
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        color: #0F172A;
        margin-bottom: 20px;
        letter-spacing: 1px;
    }
    .hero-subtitle {
        font-size: 1.25rem;
        color: #64748B;
        margin-bottom: 40px;
        line-height: 1.8;
        max-width: 600px;
        margin-left: auto;
        margin-right: auto;
    }
    
    /* 大按鈕樣式 */
    .cta-button {
        display: inline-block;
        background-color: #00B900;
        color: #FFFFFF !important;
        font-size: 1.2rem;
        font-weight: bold;
        padding: 16px 48px;
        border-radius: 50px;
        text-decoration: none;
        box-shadow: 0 10px 25px rgba(0, 185, 0, 0.2);
        transition: all 0.3s ease;
    }
    .cta-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 35px rgba(0, 185, 0, 0.3);
        background-color: #00A000;
    }

    /* --- 服務卡片網格 (Grid) 樣式 --- */
    .section-title {
        text-align: center;
        font-size: 2rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 40px;
    }
    .services-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
        gap: 30px;
        padding: 0 20px 60px 20px;
    }
    .service-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 24px;
        padding: 40px 30px;
        transition: all 0.4s ease;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
    }
    .service-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
        border-color: #CBD5E1;
    }
    .card-icon {
        font-size: 2.5rem;
        margin-bottom: 20px;
    }
    .card-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 15px;
    }
    .card-desc {
        color: #64748B;
        font-size: 1rem;
        line-height: 1.7;
        margin-bottom: 20px;
    }
    .card-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }
    .tag {
        background-color: #F1F5F9;
        color: #475569;
        font-size: 0.85rem;
        padding: 6px 12px;
        border-radius: 8px;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# 3. 主視覺區塊 (Hero Section)
st.markdown(f"""
<div class="hero-section">
    <div class="hero-title">點三科技工作室</div>
    <div class="hero-subtitle">
        我們不只提供程式碼，我們提供的是<b>「時間」</b>。<br>
        專注於流程自動化、數據採集與數位助理開發，為您省下 90% 的重複性工作。
    </div>
    <a href="{LINE_URL}" target="_blank" class="cta-button">💬 免費諮詢與評估報價</a>
</div>
""", unsafe_allow_html=True)

# 4. 服務項目區塊 (卡片網格) - 這裡已經將多餘空行完全移除，防止 Markdown 誤判！
st.markdown('<div class="section-title">我們的核心服務</div>', unsafe_allow_html=True)

st.markdown("""
<div class="services-grid">
    <div class="service-card">
        <div class="card-icon">📊</div>
        <div class="card-title">Excel 巨集與自動化</div>
        <div class="card-desc">拒絕將寶貴時間浪費在枯燥的複製貼上。我們為您量身打造「一鍵完成」的專屬流程，將 3 小時的工作縮短至 3 秒鐘。</div>
        <div class="card-tags">
            <span class="tag">VBA 巨集</span><span class="tag">跨表比對</span><span class="tag">報表彙整</span>
        </div>
    </div>
    <div class="service-card">
        <div class="card-icon">🖼️</div>
        <div class="card-title">專業影像處理</div>
        <div class="card-desc">視覺決定第一印象。提供精準的電商去背、人像精修與無縫合成，並支援大批量的圖片規格與浮水印統一自動處理。</div>
        <div class="card-tags">
            <span class="tag">批量去背</span><span class="tag">商攝合成</span><span class="tag">機器視覺</span>
        </div>
    </div>
    <div class="service-card">
        <div class="card-icon">🕷️</div>
        <div class="card-title">網路數據採集</div>
        <div class="card-desc">用數據驅動決策。自動定時抓取指定網站的公開數據、競品價格或目標名單，並自動清洗整理成乾淨明瞭的表格。</div>
        <div class="card-tags">
            <span class="tag">網頁爬蟲</span><span class="tag">競品監控</span><span class="tag">資料匯出</span>
        </div>
    </div>
    <div class="service-card">
        <div class="card-icon">🤖</div>
        <div class="card-title">專屬數位助理</div>
        <div class="card-desc">打造您專屬的 24 小時數位員工。無論是市場盤勢監控警報，還是 Threads 等社群平台的定時自動發文系統。</div>
        <div class="card-tags">
            <span class="tag">LINE 推播</span><span class="tag">社群發文</span><span class="tag">RPA 模擬</span>
        </div>
    </div>
    <div class="service-card">
        <div class="card-icon">💻</div>
        <div class="card-title">商務網頁製作</div>
        <div class="card-desc">不僅是網頁，更是您的 24 小時業務員。提供美感與功能兼具的響應式網頁製作，從品牌展示到數據後台完美實現。</div>
        <div class="card-tags">
            <span class="tag">RWD 設計</span><span class="tag">資料庫串接</span><span class="tag">一頁式網站</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 5. 底部呼籲與版權宣告
st.markdown(f"""
<div style="text-align: center; padding: 40px 20px; background-color: #F8FAFC; border-radius: 24px; margin: 0 20px 40px 20px;">
    <h3 style="color: #0F172A; margin-bottom: 20px;">準備好提升工作效率了嗎？</h3>
    <a href="{LINE_URL}" target="_blank" class="cta-button" style="padding: 12px 32px; font-size: 1.1rem;">立即加入 LINE 討論</a>
</div>
<div style="text-align: center; padding-bottom: 40px;">
    <p style="color: #94A3B8; font-size: 14px;">© 2026 點三科技工作室 Dot Three Technology Studio. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)