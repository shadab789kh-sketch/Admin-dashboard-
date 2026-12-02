from flask import Flask, render_template_string

app = Flask(__name__)

html_content = '''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NAWAB KIING - Hacker Panel</title>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">

<style>
*{
 margin:0;
 padding:0;
 box-sizing:border-box;
 font-family:'Poppins',sans-serif;
}

body{
 min-height:100vh;
 color:white;
 background:
 linear-gradient(rgba(0,0,0,.78),rgba(10,0,8,.88)),
 url('https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1470&q=80')
 center/cover fixed;
 overflow-x:hidden;
}

.login-box{
 min-height:100vh;
 display:flex;
 flex-direction:column;
 align-items:center;
 justify-content:center;
 padding:20px;
 background:rgba(0,0,0,.35);
}

.login-box h2{
 font-family:'Orbitron',sans-serif;
 font-size:clamp(22px,5vw,42px);
 color:#ff1744;
 text-align:center;
 margin-bottom:25px;
 text-shadow:0 0 15px red,0 0 30px #ff003c;
}

.login-box input{
 width:min(500px,90vw);
 padding:15px;
 margin:10px 0;
 background:#080008;
 color:white;
 border:2px solid #ff1744;
 border-radius:12px;
 text-align:center;
 font-size:16px;
 outline:none;
 box-shadow:0 0 12px #ff174455;
}

.login-btn{
 padding:14px 55px;
 margin-top:20px;
 background:linear-gradient(90deg,#900020,#ff1744);
 color:white;
 border:1px solid #ff617d;
 border-radius:50px;
 font-family:'Orbitron',sans-serif;
 font-weight:900;
 cursor:pointer;
 box-shadow:0 0 20px #ff1744;
}

.container{
 display:none;
 min-height:100vh;
 padding:25px 15px;
 background:rgba(0,0,0,.45);
}

.panel-title{
 text-align:center;
 font-family:'Orbitron',sans-serif;
 color:#ff1744;
 font-size:clamp(20px,4vw,38px);
 margin-bottom:25px;
 text-shadow:0 0 15px red;
}

.cards{
 display:grid;
 grid-template-columns:repeat(2,minmax(0,1fr));
 gap:18px;
 max-width:1200px;
 margin:auto;
}

.box{
 background:linear-gradient(135deg,#100008ee,#080008ee);
 padding:25px 15px;
 border:1px solid #ff1744;
 border-radius:16px;
 text-align:center;
 box-shadow:0 0 12px #ff174455,inset 0 0 15px #ff174422;
 transition:.3s;
}

.box:hover{
 transform:translateY(-4px);
 box-shadow:0 0 25px #ff1744;
}

.box h2{
 font-family:'Orbitron',sans-serif;
 font-size:clamp(15px,2.2vw,23px);
 color:#fff;
 margin-bottom:10px;
 text-shadow:0 0 8px red;
}

.box p{
 font-size:13px;
 color:#ccc;
 margin-bottom:18px;
 line-height:1.6;
}

.btn{
 display:inline-block;
 padding:12px 22px;
 border-radius:50px;
 text-decoration:none;
 color:white;
 font-size:13px;
 font-weight:700;
 border:1px solid #ffffff55;
 transition:.3s;
}

.btn:hover{
 transform:scale(1.05);
 filter:brightness(1.2);
}

.token-btn{
 background:linear-gradient(90deg,#8500bb,#ff008c);
 box-shadow:0 0 12px #ff00aa66;
}

.group-btn{
 background:linear-gradient(90deg,#3600aa,#a100ff);
 box-shadow:0 0 12px #a100ff66;
}

.facebook-btn{
 background:linear-gradient(90deg,#0045bb,#0088ff);
 box-shadow:0 0 12px #0088ff66;
}

.telegram-btn{
 background:linear-gradient(90deg,#006b9e,#00c8ff);
 box-shadow:0 0 12px #00c8ff66;
}

.instagram-btn{
 background:linear-gradient(45deg,#ff8a00,#e60073,#8a00ff);
 box-shadow:0 0 12px #ff008866;
}

.footer{
 text-align:center;
 color:#ff1744;
 font-family:'Orbitron',sans-serif;
 letter-spacing:3px;
 margin:30px 0 10px;
 text-shadow:0 0 12px red;
}

@media(max-width:700px){
 .cards{
  grid-template-columns:1fr;
 }
}
</style>
</head>

<body>

<div class="login-box" id="loginBox">
 <h2>NAWAB KIING PANEL</h2>

 <input type="text" id="username"
 placeholder="Type Username...">

 <input type="password" id="password"
 placeholder="Type Password...">

 <button class="login-btn" onclick="login()">
 ⚔ LOGIN ⚔
 </button>
</div>

<div class="container" id="mainContent">

 <h1 class="panel-title">
 ☠ NAWAB KIING • HACKER ZONE ☠
 </h1>

 <div class="cards">

  <div class="box">
   <h2>FB CONVO SERVER</h2>
   <p>Offline FB inbox/group messaging via token.</p>
   <a class="btn token-btn"
   href="https://09y1gl4crt.apps.bot-hosting.cloud"
   target="_blank">FB OFFLINE SERVER</a>
  </div>

  <div class="box">
   <h2>FB CONVO SERVER</h2>
   <p>Offline FB inbox/group messaging via token.</p>
   <a class="btn token-btn"
   href="https://jbmd0r7pho.apps.bot-hosting.cloud"
   target="_blank">FB OFFLINE SERVER</a>
  </div>

  <div class="box">
   <h2>GROUP UID FINDER</h2>
   <p>Facebook uid / Group uid finder.</p>
   <a class="btn group-btn"
   href="https://group-uid.vercel.app/"
   target="_blank">GROUP UID FINDER</a>
  </div>

  <div class="box">
   <h2>FACEBOOK TOKEN CHECKER</h2>
   <p>Facebook token/Facebook token checker offline loader.</p>
   <a class="btn facebook-btn"
   href="https://token-checker-2-3uox.onrender.com/"
   target="_blank">FACEBOOK TOKEN CHECKER</a>
  </div>

  <div class="box">
   <h2>TELEGRAM OFFLINE SERVER</h2>
   <p>Telegram group/inbox server.</p>
   <a class="btn telegram-btn"
   href="https://t.me/"
   target="_blank">OPEN TELEGRAM</a>
  </div>

  <div class="box">
   <h2>UPCOMING LOADER</h2>
   <p>Coming soon on 25 July.</p>
   <a class="btn instagram-btn"
   href="https://www.instagram.com/"
   target="_blank">INSTAGRAM LAUNCH</a>
  </div>

 </div>

 <div class="footer">
 HACK • ENJOY • STAY LEGEND
 </div>

</div>

<script>
function login(){
 const user=document.getElementById('username').value;
 const pass=document.getElementById('password').value;

 if(user==="admin" && pass==="1234"){
  document.getElementById('loginBox').style.display='none';
  document.getElementById('mainContent').style.display='block';
 }else{
  alert('Wrong Username or Password!');
 }
}

document.addEventListener('keydown',function(e){
 if(e.key==='Enter'){
  login();
 }
});
</script>

</body>
</html>
'''
@app.route('/')
def home():
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
