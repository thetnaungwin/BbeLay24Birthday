import webbrowser
import os

# --- CUSTOMIZATION ---
HER_NAME = "My Beautiful Bbe lay"
# Put your photo filename here (ensure it's in the same folder as this script)
PHOTO_FILENAME = "bbe.jpg" 

LOVE_LETTER = [
    "I know I messed up, and I'm truly sorry.",
    "You mean more to me than any code or project ever could.",
    "I wanted to build something just for you to show how much I care.",
    "Happy Birthday to the girl who holds my heart.",
    "I'm ready to listen and make it up to you.",
    "I love you endlessly. ❤️"
]

# --- HTML/CSS STRUCTURE ---
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>For You ❤️</title>
    <style>
        body {{
            background: linear-gradient(135deg, #1a1a1a 0%, #2d0a31 100%);
            color: white;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            overflow-x: hidden;
        }}
        .card {{
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(15px);
            padding: 40px;
            border-radius: 30px;
            border: 1px solid rgba(255, 105, 180, 0.3);
            text-align: center;
            max-width: 500px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.5);
            z-index: 10;
        }}
        .profile-pic {{
            width: 150px;
            height: 150px;
            border-radius: 50%;
            border: 4px solid #ff69b4;
            object-fit: cover;
            margin-bottom: 20px;
            box-shadow: 0 0 20px rgba(255, 105, 180, 0.5);
        }}
        h1 {{
            color: #ff69b4;
            font-size: 2.5rem;
            margin-bottom: 10px;
            text-shadow: 0 0 10px rgba(255, 105, 180, 0.5);
        }}
        .message-line {{
            font-size: 1.2rem;
            line-height: 1.6;
            margin: 10px 0;
            opacity: 0;
            transform: translateY(20px);
            animation: fadeIn 1.5s forwards;
        }}
        .btn-peace {{
            background: #ff69b4;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 25px;
            cursor: pointer;
            margin-top: 25px;
            font-weight: bold;
            transition: 0.3s;
        }}
        .btn-peace:hover {{ background: #ff1493; transform: scale(1.05); }}
        
        @keyframes fadeIn {{
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .heart {{
            position: fixed;
            color: rgba(255, 105, 180, 0.4);
            z-index: 1;
            animation: float 5s infinite linear;
        }}
        @keyframes float {{
            0% {{ transform: translateY(110vh); }}
            100% {{ transform: translateY(-10vh); }}
        }}
    </style>
</head>
<body>
    <div class="card">
        <img src="{PHOTO_FILENAME}" alt="Us" class="profile-pic" onerror="this.src='https://via.placeholder.com/150?text=I+Love+You'">
        <h1>Happy Birthday, {HER_NAME}</h1>
        {"".join([f'<div class="message-line" style="animation-delay: {i*2}s">{text}</div>' for i, text in enumerate(LOVE_LETTER)])}
        
        <button class="btn-peace" onclick="alert('Treaty Accepted! 🕊️ I love you!')">Accept My Peace Treaty</button>
    </div>

    <script>
        function createHeart() {{
            const heart = document.createElement('div');
            heart.innerHTML = '❤️';
            heart.className = 'heart';
            heart.style.left = Math.random() * 100 + 'vw';
            heart.style.fontSize = (Math.random() * 20 + 10) + 'px';
            heart.style.animationDuration = (Math.random() * 3 + 3) + 's';
            document.body.appendChild(heart);
            setTimeout(() => heart.remove(), 5000);
        }}
        setInterval(createHeart, 200);
    </script>
</body>
</html>
"""

# Save and Open
file_name = "birthday_surprise.html"
with open(file_name, "w") as f:
    f.write(html_content)

full_path = "file://" + os.path.realpath(file_name)
webbrowser.open_new_tab(full_path)

print("Opening the special window now. Make sure your photo is in the folder!")