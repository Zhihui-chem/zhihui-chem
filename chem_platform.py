import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.stats import linregress
import matplotlib.font_manager as fm
import os
import pandas as pd

# ==================================================
# 全局 matplotlib 字体设置
# ==================================================
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(page_title="智绘化学·无机化学实验数字化平台", page_icon="🧪", layout="wide")

st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
<style>
    .stApp { background-color: #f0f2f6; }
    [data-testid="stSidebar"] { background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); padding-top: 20px; }
    [data-testid="stSidebar"] .stSelectbox label { color: white !important; font-weight: bold; }
    .main-card { background-color: white; border-radius: 20px; padding: 25px; box-shadow: 0 8px 20px rgba(0,0,0,0.1); margin-bottom: 25px; }
    .exp-header { display: flex; align-items: center; gap: 18px; border-left: 6px solid #3498db; padding-left: 20px; background-color: #f8f9fa; border-radius: 15px; padding: 12px 20px; margin-bottom: 20px; }
    .exp-header i { font-size: 50px; color: #3498db; }
    .stButton>button { background-color: #3498db; color: white; border-radius: 10px; transition: 0.2s; font-weight: bold; }
    .stButton>button:hover { background-color: #2980b9; transform: scale(1.02); }
    .sidebar-footer { position: fixed; bottom: 10px; left: 20px; color: #bdc3c7; font-size: 12px; width: 80%; }
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style="text-align: center; padding: 20px 0; border-bottom: 1px solid #34495e; margin-bottom: 25px;">
    <i class="fas fa-flask" style="font-size: 55px; color: #f1c40f;"></i>
    <i class="fas fa-chalkboard-user" style="font-size: 55px; color: #e67e22;"></i>
    <div style="color: white; font-size: 22px; font-weight: bold;">智绘化学</div>
    <div style="color: #bdc3c7; font-size: 13px;">逐滴滴定动画 | 智能互推计算</div>
</div>
""", unsafe_allow_html=True)

exp_list = [
    "1. 强酸强碱滴定 (逐滴动画)",
    "2. 莫尔法测氯 (逐滴沉淀动画)",
    "3. 高锰酸钾法测亚铁 (逐滴滴定动画)",
    "4. 配合物稳定常数测定 (分光光度法)",
    "5. 弱酸电离常数测定 (醋酸pH法)",
    "6. 溶度积测定 (AgCl电位法)",
    "7. 化学反应速率与活化能 (碘钟反应)",
    "8. 缓冲溶液pH模拟 (Henderson-Hasselbalch)",
    "9. 金属离子分离 (沉淀pH控制)",
    "10. 分光光度法测铁 (邻菲罗啉标准曲线法)"
]
choice = st.sidebar.selectbox("选择实验", exp_list)

st.sidebar.markdown("""
<div class="sidebar-footer">
    <hr style="background-color:#34495e;">
    数据来源：吉林大学《无机化学实验》《分析化学实验》第四版<br>
    点击「开始滴定」观看逐滴动画
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-card">
    <h1 style="text-align: center;">🧪 智绘化学 · 无机化学实验数字化平台</h1>
    <p style="text-align: center;">基于Python+Streamlit | 一滴滴加入 | 颜色/沉淀实时变化 | 互推计算</p>
</div>
""", unsafe_allow_html=True)

def to_float(s):
    try:
        return float(s.strip()) if s and s.strip() else None
    except:
        return None

def show_card(title, icon):
    st.markdown(f"""
    <div class="exp-header">
        <i class="{icon}"></i>
        <div><h2 style="margin:0;">{title}</h2></div>
    </div>
    """, unsafe_allow_html=True)

def expander_section(title, content):
    with st.expander(title):
        st.markdown(content, unsafe_allow_html=True)

# ==================================================
# 实验1：强酸强碱滴定（逐滴动画）
# ==================================================
def exp1():
    show_card("强酸强碱滴定 ", "fas fa-vial")
    with st.expander("📖 实验原理"):
        st.markdown("**反应**：H⁺ + OH⁻ → H₂O，计量点 pH=7.0。")
        st.markdown("**指示剂**：酚酞（碱滴酸，无色→淡红）。")
        st.latex(r"c_{\text{HCl}} V_{\text{HCl}} = c_{\text{NaOH}} V_{\text{NaOH}}")
    with st.expander("📋 实验步骤"):
        st.markdown("""
        1. 配制 0.1 mol/L HCl 和 NaOH 溶液。  
        2. NaOH 滴定 HCl（酚酞）：移取 20.00 mL HCl，加 2 滴酚酞，用 NaOH 滴定至淡红色 30 s 不褪，记录体积。  
        3. 各平行 3 次，计算浓度比。
        """)
    col1, col2 = st.columns(2)
    with col1:
        C_NaOH = st.number_input("NaOH 浓度 (mol/L)", value=0.1000, step=0.01, format="%.4f", key="e1_Ca")
        V_Na = st.text_input("NaOH 体积 (mL)", placeholder="留空自动计算", key="e1_Va")
    with col2:
        C_HCl = st.text_input("HCl 浓度 (mol/L)", placeholder="留空自动计算", key="e1_Cb")
        V_HCl = st.number_input("HCl 体积 (mL)", value=20.00, step=1.0, format="%.2f", key="e1_Vb")
    V_Na = to_float(V_Na); C_HCl = to_float(C_HCl)
    known = [C_NaOH, V_Na, C_HCl, V_HCl]
    if sum(x is not None for x in known) == 3:
        if C_NaOH is None: C_NaOH = C_HCl * V_HCl / V_Na; st.success(f"✅ NaOH浓度 = {C_NaOH:.4f} mol/L")
        elif V_Na is None: V_Na = C_HCl * V_HCl / C_NaOH; st.success(f"✅ NaOH体积 = {V_Na:.2f} mL")
        elif C_HCl is None: C_HCl = C_NaOH * V_Na / V_HCl; st.success(f"✅ HCl浓度 = {C_HCl:.4f} mol/L")
        else: V_Na = C_HCl * V_HCl / C_NaOH; st.success(f"✅ NaOH体积 = {V_Na:.2f} mL")
    else:
        st.info("请恰好输入三个参数，留空一个自动计算。")
        return

    if st.button("📈 绘制滴定曲线", key="e1_plot"):
        default_max = float(min(max(V_Na*1.5, 40), 60.0))
        V_max = st.slider("滴定最大体积 (mL)", 0.0, 100.0, default_max, step=1.0, key="e1_max")
        V = np.linspace(0, V_max, 500)
        pH = []
        for v in V:
            if v < V_Na - 1e-6:
                H = (C_HCl*V_HCl - C_NaOH*v) / (V_HCl + v)
                if H <= 0: H = 1e-12
                pH.append(-np.log10(H))
            elif abs(v - V_Na) < 1e-6:
                pH.append(7.0)
            else:
                OH = (C_NaOH*v - C_HCl*V_HCl) / (V_HCl + v)
                if OH <= 0: OH = 1e-12
                pH.append(14 + np.log10(OH))
        fig, ax = plt.subplots()
        ax.plot(V, pH, 'b-', lw=2.5)
        ax.axvline(x=V_Na, color='r', ls='--', label=f"等当点 {V_Na:.2f} mL")
        ax.set_xlabel("NaOH体积 (mL)"); ax.set_ylabel("pH")
        ax.set_title("强酸强碱滴定曲线")
        ax.legend(); ax.grid()
        st.pyplot(fig)

    st.markdown("---")
    st.subheader("🥤 逐滴滴定动画")
    st.markdown("点击「开始滴定」按钮，观看连续滴液动画，溶液颜色实时变化。")

    eq_vol = V_Na
    max_vol = eq_vol * 1.2

    def get_ph_color(vol):
        if vol < eq_vol - 1e-6:
            H = (C_HCl*V_HCl - C_NaOH*vol) / (V_HCl + vol)
            if H <= 0: H = 1e-12
            pH = -np.log10(H)
        elif abs(vol - eq_vol) < 1e-6:
            pH = 7.0
        else:
            OH = (C_NaOH*vol - C_HCl*V_HCl) / (V_HCl + vol)
            if OH <= 0: OH = 1e-12
            pH = 14 + np.log10(OH)
        if pH < 8.2: color = "#FFFFFF"
        elif pH < 9.0:
            r = (pH - 8.2)/0.8
            color = f"rgb(255,{int(200-100*r)},{int(210-110*r)})"
        elif pH < 10.0:
            r = (pH - 9.0)/1.0
            color = f"rgb(255,{int(100*(1-r))},{int(110*(1-r))})"
        else:
            color = "#FF1493"
        return pH, color

    init_vol = 0.0
    init_pH, init_color = get_ph_color(init_vol)

    html = f"""
    <div id="titration-container" style="display: flex; justify-content: center; gap: 60px; font-family: Arial; align-items: flex-end;">
        <div style="text-align: center;">
            <canvas id="buretteCanvas" width="120" height="300" style="border:1px solid #ccc; background:#f9f9f9;"></canvas>
            <div>滴定管 (NaOH)</div>
        </div>
        <div style="text-align: center;">
            <canvas id="flaskCanvas" width="180" height="240" style="border:1px solid #ccc; background:#f9f9f9;"></canvas>
            <div>锥形瓶</div>
            <div id="pH_value">当前 pH: {init_pH:.2f}</div>
        </div>
    </div>
    <div style="text-align: center; margin-top: 10px;">
        <button id="startBtn" style="background-color:#3498db; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">💧 开始滴定</button>
        <button id="resetBtn" style="background-color:#e67e22; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">⟳ 重置</button>
    </div>
    <div style="text-align: center; margin-top: 8px;">
        当前加入体积: <span id="vol_display">{init_vol:.1f}</span> mL &nbsp;|&nbsp;等当点: {eq_vol:.2f} mL
    </div>
    <script>
        var eqVol = {eq_vol};
        var maxVol = {max_vol};
        var HClVol = {V_HCl};
        var HClConc = {C_HCl};
        var NaOHConc = {C_NaOH};
        var currentVol = 0;
        var animationId = null;
        var isTitrating = false;
        
        var buretteCanvas = document.getElementById('buretteCanvas');
        var buretteCtx = buretteCanvas.getContext('2d');
        buretteCanvas.width = 120; buretteCanvas.height = 300;
        var flaskCanvas = document.getElementById('flaskCanvas');
        var flaskCtx = flaskCanvas.getContext('2d');
        flaskCanvas.width = 180; flaskCanvas.height = 240;
        
        function drawBurette(vol) {{
            buretteCtx.clearRect(0,0,120,300);
            var x=30, y=20, w=40, h=240;
            buretteCtx.fillStyle="#e0e0e0";
            buretteCtx.fillRect(x,y,w,h);
            buretteCtx.strokeRect(x,y,w,h);
            var ratio = 1 - Math.min(1, vol / maxVol);
            var lh = h * ratio;
            buretteCtx.fillStyle="#1E88E5";
            buretteCtx.fillRect(x, y+h-lh, w, lh);
            for(var i=10;i<=h-10;i+=10){{
                buretteCtx.beginPath(); buretteCtx.moveTo(x+25,y+i); buretteCtx.lineTo(x+35,y+i); buretteCtx.stroke();
            }}
            for(var i=20;i<=h-20;i+=30){{
                var v = ((h-i)/h * maxVol).toFixed(0);
                buretteCtx.fillText(v, x+5, y+i+3);
            }}
            buretteCtx.beginPath(); buretteCtx.arc(x+w/2, y+h+10, 8, 0, 2*Math.PI); buretteCtx.fillStyle="#888"; buretteCtx.fill();
            buretteCtx.beginPath(); buretteCtx.moveTo(x+w/2-5, y+h+18); buretteCtx.lineTo(x+w/2+5, y+h+18); buretteCtx.lineTo(x+w/2, y+h+35); buretteCtx.fill();
            buretteCtx.fillStyle="#000"; buretteCtx.fillText("NaOH", x+5, y-5);
        }}
        
        function calcPH(vol) {{
            if(vol < eqVol - 1e-6) {{
                var H = (HClConc*HClVol - NaOHConc*vol) / (HClVol + vol);
                if(H <= 0) H = 1e-12;
                return -Math.log10(H);
            }} else if(Math.abs(vol - eqVol) < 1e-6) {{
                return 7.0;
            }} else {{
                var OH = (NaOHConc*vol - HClConc*HClVol) / (HClVol + vol);
                if(OH <= 0) OH = 1e-12;
                return 14 + Math.log10(OH);
            }}
        }}
        
        function getColor(pH) {{
            if(pH < 8.2) return "#FFFFFF";
            else if(pH < 9.0) {{
                var r = (pH - 8.2)/0.8;
                return "rgb(255," + Math.floor(200-100*r) + "," + Math.floor(210-110*r) + ")";
            }} else if(pH < 10.0) {{
                var r = (pH - 9.0)/1.0;
                return "rgb(255," + Math.floor(100*(1-r)) + "," + Math.floor(110*(1-r)) + ")";
            }} else {{
                return "#FF1493";
            }}
        }}
        
        // 锥形瓶绘制（底部齐平，溶液梯形）
        function drawFlask(color, fillRatio) {{
            flaskCtx.clearRect(0,0,180,240);
            flaskCtx.beginPath();
            flaskCtx.moveTo(70, 25);
            flaskCtx.lineTo(110, 25);
            flaskCtx.lineTo(110, 65);
            flaskCtx.lineTo(165, 195);
            flaskCtx.quadraticCurveTo(90, 215, 15, 195);
            flaskCtx.lineTo(70, 65);
            flaskCtx.closePath();
            flaskCtx.fillStyle = "#ffffff";
            flaskCtx.fill();
            flaskCtx.strokeStyle = "#333";
            flaskCtx.stroke();
            
            const minY = 100, maxY = 210;  // 垂直范围：底部Y=210，顶部Y=100
            const solH = (maxY - minY) * Math.min(1, fillRatio);
            if (solH > 0) {{
                const topY = maxY - solH;
                const leftX = 70 + (15 - 70) * (topY - 65) / (195 - 65);
                const rightX = 110 + (165 - 110) * (topY - 65) / (195 - 65);
                flaskCtx.beginPath();
                flaskCtx.moveTo(leftX, topY);
                flaskCtx.lineTo(rightX, topY);
                flaskCtx.lineTo(165,195);
                flaskCtx.quadraticCurveTo(90, 215, 15, 195);
                flaskCtx.fillStyle = color;
                flaskCtx.fill();
                flaskCtx.beginPath();
                flaskCtx.moveTo(leftX, topY);
                flaskCtx.lineTo(rightX, topY);
                flaskCtx.strokeStyle = "#aaa";
                flaskCtx.setLineDash([5,5]);
                flaskCtx.stroke();
                flaskCtx.setLineDash([]);
            }}
            flaskCtx.beginPath();
            flaskCtx.ellipse(90, 25, 20, 6, 0, 0, 2*Math.PI);
            flaskCtx.fillStyle = "#ddd";
            flaskCtx.fill();
            flaskCtx.stroke();
        }}
        
        function updateDisplay(vol) {{
            var pH = calcPH(vol);
            var color = getColor(pH);
            var fillRatio = Math.min(1, vol / eqVol);
            drawBurette(vol);
            drawFlask(color, fillRatio);
            document.getElementById('vol_display').innerText = vol.toFixed(1);
            document.getElementById('pH_value').innerHTML = "当前 pH: " + pH.toFixed(2);
        }}
        
        function startTitration() {{
            if(isTitrating) return;
            isTitrating = true;
            function step() {{
                if(currentVol >= maxVol) {{
                    isTitrating = false;
                    clearInterval(animationId);
                    animationId = null;
                    return;
                }}
                currentVol = Math.min(currentVol + 0.05, maxVol);
                updateDisplay(currentVol);
            }}
            animationId = setInterval(step, 50);
        }}
        
        function resetTitration() {{
            if(animationId) {{
                clearInterval(animationId);
                animationId = null;
            }}
            isTitrating = false;
            currentVol = 0;
            updateDisplay(currentVol);
        }}
        document.getElementById('startBtn').onclick = startTitration;
        document.getElementById('resetBtn').onclick = resetTitration;
        updateDisplay(currentVol);
    </script>
    """
    st.components.v1.html(html, height=520)

# ==================================================
# 实验2：莫尔法测氯（逐滴沉淀动画）
# ==================================================
def exp2():
    show_card("莫尔法测氯 ", "fas fa-weight-hanging")
    with st.expander("📖 实验原理"):
        st.markdown("pH 6.5~10.5，K₂CrO₄ 指示剂，AgNO₃ 滴定 Cl⁻。\nAg⁺ + Cl⁻ → AgCl↓ (白色)\n终点：2Ag⁺ + CrO₄²⁻ → Ag₂CrO₄↓ (砖红)")
    with st.expander("📋 实验步骤"):
        st.markdown("1. 标定 AgNO₃：用基准 NaCl。2. 水样测定：取 100.00 mL 水样，加 2 mL K₂CrO₄，滴定至砖红色，记录体积。3. 计算 Cl⁻ 含量。")
    col1, col2 = st.columns(2)
    with col1:
        V_Cl = st.number_input("氯离子样品体积 (mL)", value=25.00, step=1.0, key="e2_V_Cl")
        C_AgNO3 = st.number_input("AgNO₃ 标准液浓度 (mol/L)", value=0.0500, step=0.01, key="e2_C_Ag")
    with col2:
        V_Ag = st.text_input("AgNO₃ 滴定体积 (mL)", placeholder="留空自动计算", key="e2_V_Ag")
        C_Cl = st.text_input("氯离子浓度 (mol/L)", placeholder="留空自动计算", key="e2_C_Cl")
    V_Ag = to_float(V_Ag); C_Cl = to_float(C_Cl)
    known = [V_Cl, C_AgNO3, V_Ag, C_Cl]
    if sum(x is not None for x in known) == 3:
        if V_Ag is None: V_Ag = C_Cl * V_Cl / C_AgNO3; st.success(f"✅ AgNO₃ 滴定体积 = {V_Ag:.2f} mL")
        else: C_Cl = C_AgNO3 * V_Ag / V_Cl; st.success(f"✅ 氯离子浓度 = {C_Cl:.4f} mol/L")
    else:
        st.info("请恰好输入三个参数，留空一个自动计算。")
        return

    if st.button("📈 绘制沉淀滴定曲线", key="e2_plot"):
        Ksp = 1.8e-10; V_max = max(V_Ag*1.5, 60.0)
        V_plot = np.linspace(0, V_max, 500); pCl = []
        for v in V_plot:
            if v < V_Ag - 1e-6: Cl = (C_Cl*V_Cl - C_AgNO3*v)/(V_Cl+v)
            elif abs(v-V_Ag)<1e-6: Cl = np.sqrt(Ksp)
            else: Ag = (C_AgNO3*v - C_Cl*V_Cl)/(V_Cl+v); Cl = Ksp/Ag
            pCl.append(-np.log10(max(Cl,1e-12)))
        fig, ax = plt.subplots()
        ax.plot(V_plot, pCl, 'g-', lw=2.5)
        ax.axvline(x=V_Ag, color='r', ls='--', label=f"等当点 {V_Ag:.2f} mL")
        ax.set_xlabel("AgNO₃ 体积 (mL)"); ax.set_ylabel("pCl")
        ax.set_title("莫尔法沉淀滴定曲线")
        ax.legend(); ax.grid()
        st.pyplot(fig)

    st.markdown("---")
    st.subheader("🧪 沉淀动画")
    st.markdown("点击「开始滴定」，观察白色沉淀逐渐生成，终点突变为砖红色。")
    eq_vol = V_Ag
    max_vol = eq_vol * 1.2

    html = f"""
    <div style="display: flex; justify-content: center; gap: 60px; font-family: Arial; align-items: flex-end;">
        <div style="text-align: center;"><canvas id="burette2" width="120" height="300" style="border:1px solid #ccc;"></canvas><div>滴定管 AgNO₃</div></div>
        <div style="text-align: center;"><canvas id="flask2" width="180" height="240" style="border:1px solid #ccc;"></canvas><div>锥形瓶</div></div>
    </div>
    <div style="text-align: center; margin-top: 10px;">
        <button id="startBtn2" style="background-color:#3498db; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">💧 开始滴定</button>
        <button id="resetBtn2" style="background-color:#e67e22; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">⟳ 重置</button>
    </div>
    <div style="text-align: center; margin-top: 8px;">
        当前加入体积: <span id="vol_display2">0.0</span> mL &nbsp;|&nbsp;等当点: {eq_vol:.2f} mL
    </div>
    <script>
        var eqVol2 = {eq_vol}, maxVol2 = {max_vol};
        var currentVol2 = 0, animId2 = null, isTitrating2 = false;
        var bc2 = document.getElementById('burette2'), ctx2 = bc2.getContext('2d');
        bc2.width=120; bc2.height=300;
        var fc2 = document.getElementById('flask2'), fctx2 = fc2.getContext('2d');
        fc2.width=180; fc2.height=240;
        function drawBurette2(vol) {{
            ctx2.clearRect(0,0,120,300);
            var x=30,y=20,w=40,h=240;
            ctx2.fillStyle="#e0e0e0"; ctx2.fillRect(x,y,w,h); ctx2.strokeRect(x,y,w,h);
            var ratio = 1 - Math.min(1, vol/maxVol2);
            ctx2.fillStyle="#1E88E5"; ctx2.fillRect(x, y+h-(h*ratio), w, h*ratio);
            for(var i=10;i<=h-10;i+=10){{ ctx2.beginPath(); ctx2.moveTo(x+25,y+i); ctx2.lineTo(x+35,y+i); ctx2.stroke(); }}
            for(var i=20;i<=h-20;i+=30){{ var v = ((h-i)/h*maxVol2).toFixed(0); ctx2.fillText(v, x+5, y+i+3); }}
            ctx2.beginPath(); ctx2.arc(x+w/2, y+h+10,8,0,2*Math.PI); ctx2.fillStyle="#888"; ctx2.fill();
            ctx2.beginPath(); ctx2.moveTo(x+w/2-5, y+h+18); ctx2.lineTo(x+w/2+5, y+h+18); ctx2.lineTo(x+w/2, y+h+35); ctx2.fill();
            ctx2.fillStyle="#000"; ctx2.fillText("AgNO₃", x+5, y-5);
        }}
        function drawFlask2(color, fillRatio) {{
            fctx2.clearRect(0,0,180,240);
            fctx2.beginPath(); fctx2.moveTo(70,25); fctx2.lineTo(110,25); fctx2.lineTo(110,65);
            fctx2.lineTo(165,195); fctx2.quadraticCurveTo(90,215,15,195); fctx2.lineTo(70,65);
            fctx2.closePath(); fctx2.fillStyle="#ffffff"; fctx2.fill(); fctx2.stroke();
            const minY=100, maxY=210;
            const solH = (maxY-minY)*Math.min(1, fillRatio);
            if(solH>0){{
                const topY = maxY - solH;
                const leftX = 70 + (15-70)*(topY-65)/(195-65);
                const rightX = 110 + (165-110)*(topY-65)/(195-65);
                fctx2.beginPath(); fctx2.moveTo(leftX, topY); fctx2.lineTo(rightX, topY);
                fctx2.lineTo(165, 195); fctx2.quadraticCurveTo(90, 215, 15, 195);
                fctx2.fillStyle = color; fctx2.fill();
                fctx2.beginPath(); fctx2.moveTo(leftX, topY); fctx2.lineTo(rightX, topY);
                fctx2.strokeStyle="#aaa"; fctx2.setLineDash([5,5]); fctx2.stroke(); fctx2.setLineDash([]);
            }}
            fctx2.beginPath(); fctx2.ellipse(90,25,20,6,0,0,2*Math.PI); fctx2.fillStyle="#ddd"; fctx2.fill(); fctx2.stroke();
        }}
        function updateDisplay2(vol) {{
            var fillRatio = Math.min(1, vol/eqVol2);
            var color = (vol < eqVol2-1e-6) ? "#E0E0E0" : "#B22222";
            drawBurette2(vol); drawFlask2(color, fillRatio);
            document.getElementById('vol_display2').innerText = vol.toFixed(1);
        }}
        function startTitration2() {{
            if(isTitrating2) return;
            isTitrating2 = true;
            function step() {{
                if(currentVol2 >= maxVol2) {{ isTitrating2=false; clearInterval(animId2); animId2=null; return; }}
                currentVol2 = Math.min(currentVol2+0.05, maxVol2);
                updateDisplay2(currentVol2);
            }}
            animId2 = setInterval(step, 50);
        }}
        function resetTitration2() {{
            if(animId2) {{ clearInterval(animId2); animId2=null; }}
            isTitrating2 = false; currentVol2 = 0; updateDisplay2(0);
        }}
        document.getElementById('startBtn2').onclick = startTitration2;
        document.getElementById('resetBtn2').onclick = resetTitration2;
        updateDisplay2(0);
    </script>
    """
    st.components.v1.html(html, height=480)

# ==================================================
# 实验3：高锰酸钾法测亚铁（逐滴紫色动画）
# ==================================================
def exp3():
    show_card("高锰酸钾法测亚铁 ", "fas fa-chart-line")
    with st.expander("📖 实验原理"):
        st.markdown("强酸性：MnO₄⁻ + 5Fe²⁺ + 8H⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O\nKMnO₄ 自身指示剂，终点淡红色。")
    with st.expander("📋 实验步骤"):
        st.markdown("1. KMnO₄ 标定：用 Na₂C₂O₄。2. 亚铁盐测定：滴定至淡红色。3. 计算铁含量。")
    col1, col2 = st.columns(2)
    with col1:
        V_Fe = st.number_input("亚铁样品体积 (mL)", value=25.00, step=1.0, key="e3_V_Fe")
        C_KMnO4 = st.number_input("KMnO₄ 浓度 (mol/L)", value=0.0200, step=0.01, key="e3_C_KMnO4")
    with col2:
        V_KMnO4 = st.text_input("KMnO₄ 滴定体积 (mL)", placeholder="留空自动计算", key="e3_V_KMnO4")
        C_Fe = st.text_input("亚铁浓度 (mol/L)", placeholder="留空自动计算", key="e3_C_Fe")
    V_KMnO4 = to_float(V_KMnO4); C_Fe = to_float(C_Fe)
    known = [V_Fe, C_KMnO4, V_KMnO4, C_Fe]
    if sum(x is not None for x in known) == 3:
        if V_KMnO4 is None: V_KMnO4 = (C_Fe * V_Fe) / (5 * C_KMnO4); st.success(f"✅ KMnO₄ 滴定体积 = {V_KMnO4:.2f} mL")
        else: C_Fe = (5 * C_KMnO4 * V_KMnO4) / V_Fe; st.success(f"✅ 亚铁浓度 = {C_Fe:.4f} mol/L")
    else:
        st.info("请恰好输入三个参数，留空一个自动计算。")
        return

    if st.button("📈 绘制电位滴定曲线", key="e3_plot"):
        E0_Fe=0.771; E0_Mn=1.51; V_eq = V_KMnO4; V_max = max(V_eq*1.2, 50.0)
        V_plot = np.linspace(0, V_max, 500); E=[]
        for v in V_plot:
            if v<V_eq-1e-6: ratio = (5*C_KMnO4*v)/(C_Fe*V_Fe - 5*C_KMnO4*v); E.append(E0_Fe + 0.05916*np.log10(max(ratio,1e-10)))
            elif abs(v-V_eq)<1e-6: E.append((5*E0_Fe+E0_Mn)/6)
            else: excess = (C_KMnO4*v - C_Fe*V_Fe/5)/(V_Fe+v); E.append(E0_Mn + (0.05916/5)*np.log10(max(excess,1e-10)))
        fig, ax = plt.subplots()
        ax.plot(V_plot, E, 'm-', lw=2.5); ax.axvline(x=V_eq, color='r', ls='--', label=f"等当点 {V_eq:.2f} mL")
        ax.set_xlabel("KMnO₄ 体积 (mL)"); ax.set_ylabel("电极电势 (V)")
        ax.set_title("高锰酸钾滴定亚铁电位曲线"); ax.legend(); ax.grid()
        st.pyplot(fig)

    st.markdown("---")
    st.subheader("🧪 滴定动画")
    st.markdown("点击「开始滴定」，观察紫色逐渐加深，终点后稳定淡紫色。")
    eq_vol = V_KMnO4
    max_vol = eq_vol * 1.2

    html = f"""
    <div style="display: flex; justify-content: center; gap: 60px; font-family: Arial; align-items: flex-end;">
        <div style="text-align: center;"><canvas id="burette3" width="120" height="300" style="border:1px solid #ccc;"></canvas><div>滴定管 KMnO₄</div></div>
        <div style="text-align: center;"><canvas id="flask3" width="180" height="240" style="border:1px solid #ccc;"></canvas><div>锥形瓶</div></div>
    </div>
    <div style="text-align: center; margin-top: 10px;">
        <button id="startBtn3" style="background-color:#3498db; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">💧 开始滴定</button>
        <button id="resetBtn3" style="background-color:#e67e22; color:white; border:none; padding:8px 20px; border-radius:8px; cursor:pointer;">⟳ 重置</button>
    </div>
    <div style="text-align: center; margin-top: 8px;">
        当前加入体积: <span id="vol_display3">0.0</span> mL &nbsp;|&nbsp;等当点: {eq_vol:.2f} mL
    </div>
    <script>
        var eqVol3 = {eq_vol}, maxVol3 = {max_vol};
        var currentVol3 = 0, animId3 = null, isTitrating3 = false;
        var bc3 = document.getElementById('burette3'), ctx3 = bc3.getContext('2d');
        bc3.width=120; bc3.height=300;
        var fc3 = document.getElementById('flask3'), fctx3 = fc3.getContext('2d');
        fc3.width=180; fc3.height=240;
        function drawBurette3(vol) {{
            ctx3.clearRect(0,0,120,300);
            var x=30,y=20,w=40,h=240;
            ctx3.fillStyle="#e0e0e0"; ctx3.fillRect(x,y,w,h); ctx3.strokeRect(x,y,w,h);
            var ratio = 1 - Math.min(1, vol/maxVol3);
            ctx3.fillStyle="#1E88E5"; ctx3.fillRect(x, y+h-(h*ratio), w, h*ratio);
            for(var i=10;i<=h-10;i+=10){{ ctx3.beginPath(); ctx3.moveTo(x+25,y+i); ctx3.lineTo(x+35,y+i); ctx3.stroke(); }}
            for(var i=20;i<=h-20;i+=30){{ var v = ((h-i)/h*maxVol3).toFixed(0); ctx3.fillText(v, x+5, y+i+3); }}
            ctx3.beginPath(); ctx3.arc(x+w/2, y+h+10,8,0,2*Math.PI); ctx3.fillStyle="#888"; ctx3.fill();
            ctx3.beginPath(); ctx3.moveTo(x+w/2-5, y+h+18); ctx3.lineTo(x+w/2+5, y+h+18); ctx3.lineTo(x+w/2, y+h+35); ctx3.fill();
            ctx3.fillStyle="#000"; ctx3.fillText("KMnO₄", x+5, y-5);
        }}
        function drawFlask3(color, fillRatio) {{
            fctx3.clearRect(0,0,180,240);
            fctx3.beginPath(); fctx3.moveTo(70,25); fctx3.lineTo(110,25); fctx3.lineTo(110,65);
            fctx3.lineTo(165,195); fctx3.quadraticCurveTo(90,215,15,195); fctx3.lineTo(70,65);
            fctx3.closePath(); fctx3.fillStyle="#ffffff"; fctx3.fill(); fctx3.stroke();
            const minY=100, maxY=210;
            const solH = (maxY-minY)*Math.min(1, fillRatio);
            if(solH>0){{
                const topY = maxY - solH;
                const leftX = 70 + (15-70)*(topY-65)/(195-65);
                const rightX = 110 + (165-110)*(topY-65)/(195-65);
                fctx3.beginPath(); fctx3.moveTo(leftX, topY); fctx3.lineTo(rightX, topY);
                fctx3.lineTo(165, 195); fctx3.quadraticCurveTo(90, 215, 15, 195);
                fctx3.fillStyle = color; fctx3.fill();
                fctx3.beginPath(); fctx3.moveTo(leftX, topY); fctx3.lineTo(rightX, topY);
                fctx3.strokeStyle="#aaa"; fctx3.setLineDash([5,5]); fctx3.stroke(); fctx3.setLineDash([]);
            }}
            fctx3.beginPath(); fctx3.ellipse(90,25,20,6,0,0,2*Math.PI); fctx3.fillStyle="#ddd"; fctx3.fill(); fctx3.stroke();
        }}
        function updateDisplay3(vol) {{
            var fillRatio = Math.min(1, vol/eqVol3);
            var intensity = (vol < eqVol3-1e-6) ? 0.1+0.5*Math.pow(vol/eqVol3,2) : (vol>eqVol3 ? Math.min(0.6+0.3*(vol-eqVol3)/eqVol3,1.0) : 0.6);
            var r = Math.floor(180+75*intensity), g = Math.floor(40*(1-intensity)), b = Math.floor(180+75*intensity);
            var color = `rgb(${{r}},${{g}},${{b}})`;
            drawBurette3(vol); drawFlask3(color, fillRatio);
            document.getElementById('vol_display3').innerText = vol.toFixed(1);
        }}
        function startTitration3() {{
            if(isTitrating3) return;
            isTitrating3 = true;
            function step() {{
                if(currentVol3 >= maxVol3) {{ isTitrating3=false; clearInterval(animId3); animId3=null; return; }}
                currentVol3 = Math.min(currentVol3+0.05, maxVol3);
                updateDisplay3(currentVol3);
            }}
            animId3 = setInterval(step, 50);
        }}
        function resetTitration3() {{
            if(animId3) {{ clearInterval(animId3); animId3=null; }}
            isTitrating3 = false; currentVol3 = 0; updateDisplay3(0);
        }}
        document.getElementById('startBtn3').onclick = startTitration3;
        document.getElementById('resetBtn3').onclick = resetTitration3;
        updateDisplay3(0);
    </script>
    """
    st.components.v1.html(html, height=480)

# ==================================================
# 实验4-10（保留原有功能）
# ==================================================
def exp4():
    show_card("配合物稳定常数测定 (分光光度法)", "fas fa-chart-simple")
    expander_section("📖 实验原理", "固定 Fe²⁺ 浓度，改变配体浓度，测吸光度 A，拟合稳定常数 K。")
    cL_str = st.text_area("配体浓度 (mol/L)，逗号分隔", value="0.0005,0.0010,0.0020,0.0040,0.0080,0.0160", key="e4_cL")
    A_str = st.text_area("吸光度 A，逗号分隔", value="0.136,0.262,0.478,0.812,1.178,1.420", key="e4_A")
    if st.button("拟合计算"):
        try:
            cL = np.array([float(x) for x in cL_str.split(',')])
            A = np.array([float(x) for x in A_str.split(',')])
            def model(c, Amax, K): return Amax * K * c / (1 + K * c)
            popt, _ = curve_fit(model, cL, A, p0=[1.5,600])
            Amax_fit, K_fit = popt
            st.success(f"✅ 稳定常数 K = {K_fit:.0f} L/mol，Amax={Amax_fit:.3f}")
            c_fit = np.linspace(0, max(cL)*1.2, 200); A_fit = model(c_fit, Amax_fit, K_fit)
            fig, ax = plt.subplots()
            ax.scatter(cL, A, color='red', label='实验点')
            ax.plot(c_fit, A_fit, 'b-', label=f'拟合曲线 K={K_fit:.0f}')
            ax.set_xlabel("配体浓度 (mol/L)"); ax.set_ylabel("吸光度")
            ax.legend(); ax.grid()
            st.pyplot(fig)
        except Exception as e: st.error(f"拟合失败: {e}")

def exp5():
    show_card("弱酸电离常数测定 (醋酸pH法)", "fas fa-chart-line")
    expander_section("📖 实验原理", "HAc ⇌ H⁺ + Ac⁻，Ka = [H⁺]²/(c₀-[H⁺])")
    c0 = st.number_input("HAc 初始浓度 (mol/L)", value=0.1000, step=0.01, key="e5_c0")
    pH = st.number_input("实测 pH", value=2.88, step=0.01, key="e5_pH")
    if pH:
        H = 10**(-pH); alpha = H / c0; Ka = H**2/(c0 - H)
        st.success(f"α = {alpha:.4f}, Ka = {Ka:.2e}, pKa = {-np.log10(Ka):.2f}")
        if st.button("绘制 α-c 理论曲线"):
            c_range = np.linspace(0.005,0.2,100); alpha_curve = np.sqrt(Ka / c_range)
            fig, ax = plt.subplots()
            ax.plot(c_range, alpha_curve, 'b-', label='理论曲线 α = √(Ka/c)')
            ax.scatter(c0, alpha, color='red', label='实验点')
            ax.set_xlabel("HAc浓度 (mol/L)"); ax.set_ylabel("解离度 α")
            ax.legend(); ax.grid()
            st.pyplot(fig)

def exp6():
    show_card("溶度积测定 (AgCl电位法)", "fas fa-bolt")
    expander_section("📖 实验原理", "AgCl(s) ⇌ Ag⁺ + Cl⁻，Ksp = [Ag⁺][Cl⁻]")
    col1, col2 = st.columns(2)
    with col1:
        E_meas = st.number_input("电池电动势 E (V)", value=0.350, step=0.001, format="%.3f", key="e6_E")
        phi_SCE = st.number_input("饱和甘汞电极电位 (V)", value=0.2412, step=0.001, key="e6_SCE")
    with col2:
        phi0_Ag = st.number_input("φ⁰(Ag⁺/Ag) (V)", value=0.7996, step=0.001, key="e6_phi0")
        Cl_conc = st.number_input("饱和溶液中 [Cl⁻] 近似 (mol/L)", value=0.05, step=0.01, key="e6_Cl")
    if st.button("计算 Ksp"):
        phi_Ag = phi_SCE - E_meas; log_Ag = (phi_Ag - phi0_Ag) / 0.05916; Ag_conc = 10**log_Ag; Ksp = Ag_conc * Cl_conc
        st.success(f"[Ag⁺] = {Ag_conc:.3e} mol/L, Ksp = {Ksp:.3e}")
        fig, ax = plt.subplots()
        ax.bar(["计算值", "理论值(1.8e-10)"], [Ksp, 1.8e-10], color=['#3498db','#e67e22'])
        ax.set_ylabel("Ksp"); ax.set_title("氯化银溶度积对比"); ax.grid(axis='y')
        st.pyplot(fig)

def exp7():
    show_card("化学反应速率与活化能 (碘钟反应)", "fas fa-chart-line")
    expander_section("📖 实验原理", "Arrhenius公式，由两点求活化能")
    col1, col2 = st.columns(2)
    with col1:
        T1 = st.number_input("温度 T1 (℃)", value=20.0, key="e7_T1")
        k1 = st.number_input("速率常数 k1", value=0.0108, format="%.6f", key="e7_k1")
    with col2:
        T2 = st.number_input("温度 T2 (℃)", value=30.0, key="e7_T2")
        k2 = st.number_input("速率常数 k2", value=0.0219, format="%.6f", key="e7_k2")
    if T1 != T2:
        T1K = T1+273.15; T2K = T2+273.15; Ea = (np.log(k2/k1)*8.314)/(1/T1K - 1/T2K)/1000
        st.success(f"✅ 活化能 Ea = {Ea:.2f} kJ/mol")
    if st.button("绘制阿伦尼乌斯图"):
        T_data = np.array([10,20,30,40,50]); k_data = np.array([0.0052,0.0108,0.0219,0.0426,0.0813])
        T_K = T_data+273.15; invT = 1/T_K; lnk = np.log(k_data)
        slope, intercept, r, _, _ = linregress(invT, lnk); Ea_fit = -slope*8.314/1000
        fig, ax = plt.subplots()
        ax.scatter(invT, lnk, color='red', label="教材数据")
        ax.plot(invT, slope*invT+intercept, 'b-', label=f"拟合 Ea={Ea_fit:.2f} kJ/mol")
        if T1 != T2:
            ax.scatter([1/T1K,1/T2K], [np.log(k1),np.log(k2)], color='green', s=100, label="您输入的点")
        ax.set_xlabel("1/T (K⁻¹)"); ax.set_ylabel("ln k"); ax.set_title("阿伦尼乌斯图")
        ax.legend(); ax.grid()
        st.pyplot(fig)

def exp8():
    show_card("缓冲溶液pH模拟 (Henderson-Hasselbalch)", "fas fa-chart-line")
    expander_section("📖 实验原理", "pH = pKa + log([A⁻]/[HA])")
    pKa = st.number_input("pKa (如 HAc 4.76)", value=4.76, step=0.05, key="e8_pKa")
    ratio = st.slider("[A⁻]/[HA] 摩尔比", 0.1, 10.0, 1.0, step=0.1, key="e8_ratio")
    pH = pKa + np.log10(ratio); st.success(f"pH = {pH:.2f}")
    if st.button("绘制 pH-比例曲线"):
        r = np.linspace(0.1,10,200); pH_curve = pKa + np.log10(r)
        fig, ax = plt.subplots()
        ax.plot(r, pH_curve, 'b-')
        ax.axhline(y=pKa, color='r', ls='--', label=f"pKa={pKa}")
        ax.axvline(x=1, color='g', ls=':', alpha=0.7); ax.scatter(ratio, pH, color='red', s=80)
        ax.set_xlabel("[A⁻]/[HA]"); ax.set_ylabel("pH"); ax.set_title("缓冲溶液 pH 曲线")
        ax.legend(); ax.grid()
        st.pyplot(fig)

def exp9():
    show_card("金属离子分离 (沉淀pH控制与鉴定)", "fas fa-filter")
    expander_section("📖 原理与步骤", "Fe³⁺ pH≈3沉淀，Cu²⁺ pH≈5沉淀")
    if st.button("绘制沉淀 pH 范围图"):
        ions = ['Fe³⁺', 'Al³⁺', 'Cu²⁺', 'Zn²⁺', 'Mg²⁺']; pH_start = [2.0,3.5,5.0,6.5,9.5]; pH_end = [3.2,5.0,6.5,8.0,11.0]
        fig, ax = plt.subplots(figsize=(8,5))
        for i, ion in enumerate(ions): ax.plot([pH_start[i], pH_end[i]], [i,i], 'o-', lw=3, label=ion)
        ax.set_yticks(range(len(ions))); ax.set_yticklabels(ions)
        ax.set_xlabel("pH"); ax.set_title("金属氢氧化物沉淀 pH 范围 (0.01 M)")
        ax.legend(bbox_to_anchor=(1.05,1)); ax.grid(axis='x')
        st.pyplot(fig)
    st.info("通过调节 pH 可使不同金属离子分步沉淀，实现分离。")

def exp10():
    show_card("分光光度法测铁 (邻菲罗啉标准曲线法)", "fas fa-chart-simple")
    expander_section("📖 实验原理", "朗伯-比尔定律 A = ε b c")
    conc_std = np.array([0,2,4,6,8,10]); abs_std = np.array([0.000,0.119,0.241,0.362,0.482,0.602])
    slope, intercept, r, _, _ = linregress(conc_std, abs_std)
    st.write(f"**标准曲线**：A = {slope:.4f} × C + {intercept:.4f}，R²={r**2:.4f}")
    A_unk = st.number_input("未知样品吸光度", value=0.385, step=0.01, key="e10_A")
    if A_unk: C_unk = (A_unk - intercept) / slope; st.success(f"未知样品铁含量 = {C_unk:.2f} μg/50mL")
    if st.button("绘制标准曲线"):
        fig, ax = plt.subplots()
        ax.scatter(conc_std, abs_std, color='red', label="标准点")
        ax.plot(conc_std, slope*conc_std+intercept, 'b-', label="拟合线")
        if A_unk: ax.scatter(C_unk, A_unk, color='green', s=100, label="未知样")
        ax.set_xlabel("铁量 (μg/50mL)"); ax.set_ylabel("吸光度 A")
        ax.set_title("邻菲罗啉测铁标准曲线"); ax.legend(); ax.grid()
        st.pyplot(fig)

# ==================================================
# 主路由
# ==================================================
if choice == "1. 强酸强碱滴定 (逐滴动画)":
    exp1()
elif choice == "2. 莫尔法测氯 (逐滴沉淀动画)":
    exp2()
elif choice == "3. 高锰酸钾法测亚铁 (逐滴紫色动画)":
    exp3()
elif choice == "4. 配合物稳定常数测定 (分光光度法)":
    exp4()
elif choice == "5. 弱酸电离常数测定 (醋酸pH法)":
    exp5()
elif choice == "6. 溶度积测定 (AgCl电位法)":
    exp6()
elif choice == "7. 化学反应速率与活化能 (碘钟反应)":
    exp7()
elif choice == "8. 缓冲溶液pH模拟 (Henderson-Hasselbalch)":
    exp8()
elif choice == "9. 金属离子分离 (沉淀pH控制与鉴定)":
    exp9()
elif choice == "10. 分光光度法测铁 (邻菲罗啉标准曲线法)":
    exp10()