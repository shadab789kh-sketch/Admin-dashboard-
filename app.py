from flask import Flask, render_template_string

app = Flask(__name__)

html_content = '''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NAWAB KIING - VIP Hacker Panel</title>

<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;900&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    min-height: 100vh;
    font-family: 'Poppins', sans-serif;
    color: #fff;
    background:
        linear-gradient(135deg, rgba(2,5,20,.94), rgba(10,10,35,.90)),
        url("https://images.unsplash.com/photo-1519608487953-e999c86e7455?auto=format&fit=crop&w=1470&q=80");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.login-box {
    width: 90%;
    max-width: 380px;
    margin: 100px auto;
    padding: 30px;
    text-align: center;
    border: 1px solid #00d9ff;
    border-radius: 18px;
    background: rgba(3, 8, 25, .94);
    box-shadow: 0 0 25px #00d9ff66;
}

.login-box h1 {
    font-family: 'Orbitron', sans-serif;
    color: #00d9ff;
    margin-bottom: 22px;
    font-size: 25px;
}

.login-box input {
    width: 100%;
    padding: 13px;
    margin: 9px 0;
    border: 1px solid #00d9ff;
    border-radius: 8px;
    background: #080e24;
    color: white;
    outline: none;
}

.login-box button {
    width: 100%;
    padding: 13px;
    margin-top: 12px;
    border: none;
    border-radius: 8px;
    color: white;
    font-weight: bold;
    cursor: pointer;
    background: linear-gradient(90deg,#004cff,#00d9ff);
}

.container {
    display: none;
    width: 94%;
    max-width: 1100px;
    margin: 35px auto;
    padding-bottom: 30px;
}

.panel-title {
    text-align: center;
    font-family: 'Orbitron', sans-serif;
    font-size: 28px;
    color: #00d9ff;
    text-shadow: 0 0 15px #00d9ff;
    margin-bottom: 30px;
}

.section-title {
    font-family: 'Orbitron', sans-serif;
    color: #ff3159;
    text-align: center;
    margin: 28px 0 18px;
    font-size: 20px;
    text-shadow: 0 0 10px #ff1744;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 20px;
}

.box {
    padding: 23px;
    border: 1px solid #00d9ff;
    border-radius: 15px;
    text-align: center;
    background: rgba(4, 12, 35, .93);
    box-shadow: 0 0 15px #00d9ff33;
    transition: .3s;
}

.box:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 25px #00d9ff88;
}

.box h2 {
    font-family: 'Orbitron', sans-serif;
    font-size: 17px;
    color: #00d9ff;
    margin-bottom: 12px;
}

.box p {
    font-size: 13px;
    color: #cbd5e1;
    margin-bottom: 17px;
}

.btn {
    display: inline-block;
    width: 100%;
    padding: 11px 14px;
    border-radius: 8px;
    text-decoration: none;
    color: white;
    font-weight: 700;
    font-size: 13px;
    background: linear-gradient(90deg,#004cff,#00bfff);
    transition: .3s;
}

.btn:hover {
    filter: brightness(1.2);
    transform: scale(1.02);
}

/* SERVER 01 - BLUE / CYAN */
.server-01 {
    background: linear-gradient(135deg,#031a38,#06102b);
    border: 1px solid #00d9ff;
    box-shadow: 0 0 18px #00d9ff55, inset 0 0 20px #0077ff22;
}
.server-01 h2 {
    color: #00d9ff;
    text-shadow: 0 0 12px #00d9ff;
}
.server-01 .btn {
    background: linear-gradient(90deg,#004cff,#00d9ff);
}

/* SERVER 02 - RED */
.server-02 {
    background: linear-gradient(135deg,#350512,#16040d);
    border: 1px solid #ff1744;
    box-shadow: 0 0 18px #ff174455, inset 0 0 20px #ff174422;
}
.server-02 h2 {
    color: #ff3159;
    text-shadow: 0 0 12px #ff1744;
}
.server-02 .btn {
    background: linear-gradient(90deg,#a00025,#ff1744);
}

/* SERVER 03 - PURPLE */
.server-03 {
    background: linear-gradient(135deg,#260744,#100523);
    border: 1px solid #bd68ff;
    box-shadow: 0 0 18px #a000ff55, inset 0 0 20px #a000ff22;
}
.server-03 h2 {
    color: #cb8cff;
    text-shadow: 0 0 12px #a000ff;
}
.server-03 .btn {
    background: linear-gradient(90deg,#6900bd,#bd42ff);
}

/* SERVER 04 - GREEN */
.server-04 {
    background: linear-gradient(135deg,#032d20,#031810);
    border: 1px solid #00ffaa;
    box-shadow: 0 0 18px #00ffaa55, inset 0 0 20px #00ffaa22;
}
.server-04 h2 {
    color: #00ffaa;
    text-shadow: 0 0 12px #00ffaa;
}
.server-04 .btn {
    background: linear-gradient(90deg,#007c50,#00cc88);
}

/* OTHER BUTTON STYLES */
.group .btn {
    background: linear-gradient(90deg,#6a00ff,#bd42ff);
}
.facebook .btn {
    background: linear-gradient(90deg,#005bea,#00c6fb);
}
.telegram .btn {
    background: linear-gradient(90deg,#0088cc,#00c6ff);
}
.instagram .btn {
    background: linear-gradient(90deg,#833ab4,#fd1d1d,#fcb045);
}

footer {
    text-align: center;
    padding: 25px 10px;
    color: #9ca3af;
    font-size: 12px;
}

@media(max-width:600px) {
    .panel-title {
        font-size: 21px;
    }
    .container {
        width: 92%;
    }
}
</style>
</head>

<body>

<!-- LOGIN -->
<div class="login-box" id="loginBox">
    <h1>NAWAB KIING</h1>
    <input type="text" id="username" placeholder="Enter Username">
    <input type="password" id="password" placeholder="Enter Password">
    <button onclick="login()">LOGIN</button>
    <p id="error" style="color:#ff3159;margin-top:12px;"></p>
</div>

<!-- MAIN PANEL -->
<div class="container" id="mainPanel">

    <h1 class="panel-title">★ NAWAB KIING VIP PANEL ★</h1>

    <!-- CONVO SERVERS -->
    <h2 class="section-title">✦ FACEBOOK CONVO SERVERS ✦</h2>

    <div class="cards">

        <div class="box server-01">
            <h2>FB SERVER 01</h2>
            <p>Blue Neon Convo Server</p>
            <a class="btn" href="https://g5weghrgyu.apps.bot-hosting.cloud/" target="_blank" rel="noopener">OPEN FB DC SERVER 01</a>
        </div>

        <div class="box server-02">
            <h2>FB SERVER 02</h2>
            <p>Red Fire Convo Server</p>
            <a class="btn" href="https://09y1gl4crt.apps.bot-hosting.cloud/" target="_blank" rel="noopener">OPEN FB DC SERVER 02</a>
        </div>

        <div class="box server-03">
            <h2>FB SERVER 03</h2>
            <p>Purple Neon Convo Server</p>
            <a class="btn" href="https://hvow6qd3z8.apps.bot-hosting.cloud/" target="_blank" rel="noopener">OPEN FB SERVER 03 </a>
        </div>

        <div class="box server-04">
            <h2>FB SERVER 04</h2>
            <p>Green Matrix Convo Server</p>
            <a class="btn" href="https://jbmd0r7pho.apps.bot-hosting.cloud" target="_blank" rel="noopener">OPEN FB SERVER 04 </a>
        </div>

    </div>

    <!-- OTHER SERVICES -->
    <h2 class="section-title">✦ OTHER SERVICES ✦</h2>

    <div class="cards">

        <div class="box group">
            <h2>GROUP UID</h2>
            <p>Open Group UID Tool</p>
            <a class="btn" href="https://group-uid.vercel.app/" target="_blank" rel="noopener">OPEN GROUP UID</a>
        </div>

        <div class="box facebook">
            <h2>FACEBOOK TOKEN</h2>
            <p>Facebook Token Checker</p>
            <a class="btn" href="https://token-checker77.onrender.com/" target="_blank" rel="noopener">OPEN TOKEN CHECKER</a>
        </div>

        <div class="box telegram">
            <h2>FACEBOOK 2FA</h2>
            <p>Visit Facebook</p>
            <a class="btn" href="https://twof-token-app.onrender.com/" target="_blank" rel="noopener">OPEN 2FA TOKEN CONVERSION</a>
        </div>

        <div class="box instagram">
            <h2>INSTAGRAM</h2>
            <p>Visit Instagram</p>
            <a class="btn" href="https://www.instagram.com/" target="_blank" rel="noopener">COMING SOON</a>
        </div>

    </div>

    <footer>
        © 2026 NAWAB KIING | VIP PANEL
    </footer>

</div>

<script>
function login() {
    const user = document.getElementById("username").value;
    const pass = document.getElementById("password").value;

    if (user === "admin" && pass === "1234") {
        document.getElementById("loginBox").style.display = "none";
        document.getElementById("mainPanel").style.display = "block";
    } else {
        document.getElementById("error").innerText = "Wrong Username or Password!";
    }
}
</script>

</body>
</html>
'''
@app.route('/')
def home():
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
