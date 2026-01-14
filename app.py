import streamlit as st
import streamlit.components.v1 as components

# ตั้งค่าหน้าเว็บ
st.set_page_config(
    page_title="ส่งกำลังใจให้เธอ",
    page_icon="❤️",
    layout="wide"
)

# ซ่อนเมนูของ Streamlit เพื่อความสวยงาม
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# โค้ด HTML/CSS/JS สำหรับ Effect ระเบิดหัวใจ
html_code = """
<!DOCTYPE html>
<html lang="th">
<head>
    <style>
        body { margin: 0; padding: 0; display: flex; justify-content: center; align-items: center; height: 100vh; background-color: #fce4ec; font-family: 'Sarabun', sans-serif; overflow: hidden; }
        .container { text-align: center; position: relative; width: 100%; }
        .gift-box { font-size: 100px; cursor: pointer; transition: transform 0.2s; user-select: none; filter: drop-shadow(0 10px 10px rgba(0,0,0,0.1)); display: inline-block; }
        .gift-box:active { transform: scale(0.9); }
        .gift-box.shake { animation: shake 0.5s; }
        .message { margin-top: 20px; font-size: 40px; font-weight: bold; color: #d81b60; opacity: 0; transform: translateY(20px); transition: all 0.5s ease; width: 100%; }
        .message.show { opacity: 1; transform: translateY(0); }
        .heart { position: absolute; top: 50%; left: 50%; font-size: 25px; pointer-events: none; transform: translate(-50%, -50%); z-index: 999; }
        
        @keyframes shake {
            0% { transform: rotate(0deg); }
            25% { transform: rotate(10deg); }
            50% { transform: rotate(-10deg); }
            75% { transform: rotate(5deg); }
            100% { transform: rotate(0deg); }
        }
        @keyframes floatUp {
            0% { transform: translate(-50%, -50%) scale(1); opacity: 1; }
            100% { transform: translate(var(--tx), var(--ty)) scale(0); opacity: 0; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="gift-box" id="box" onclick="explodeHearts()">🎁</div>
        <div class="message" id="text">คุณเก้าเป็นสก๊อย! ✌️❤️</div>
    </div>

    <script>
        function explodeHearts() {
            const box = document.getElementById('box');
            const text = document.getElementById('text');
            const container = document.querySelector('.container');

            box.classList.add('shake');
            text.classList.add('show');

            for (let i = 0; i < 60; i++) {
                createHeart(container);
            }
            setTimeout(() => { box.classList.remove('shake'); }, 500);
        }

        function createHeart(container) {
            const heart = document.createElement('div');
            heart.classList.add('heart');
            const hearts = ['❤️', '🧡', '💛', '💗', '💖', '💘'];
            heart.innerText = hearts[Math.floor(Math.random() * hearts.length)];
            
            const angle = Math.random() * 360;
            const distance = 100 + Math.random() * 300;
            const tx = Math.cos(angle * Math.PI / 180) * distance + 'px';
            const ty = Math.sin(angle * Math.PI / 180) * distance + 'px';
            
            heart.style.setProperty('--tx', tx);
            heart.style.setProperty('--ty', ty);
            
            const duration = 1 + Math.random() * 2;
            heart.style.animation = `floatUp ${duration}s ease-out forwards`;

            container.appendChild(heart);
            setTimeout(() => { heart.remove(); }, duration * 1000);
        }
    </script>
</body>
</html>
"""

# แสดงผล HTML เต็มหน้าจอ (ปรับความสูงได้ตามต้องการ)
components.html(html_code, height=800, scrolling=False)
