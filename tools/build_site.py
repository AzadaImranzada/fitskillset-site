"""Builds the static pages for fitskillset.com into the folder given as argv[1]."""
import os, sys

out = sys.argv[1]
UPDATED = '19 December 2026'
CONTACT = 'support@fitskillset.com'

CSS = """
:root{--bg:#f4f2ec;--card:#fffdf8;--ink:#14241a;--mute:#5c6b61;--line:#e4e0d4;--lime:#b8f27a;--deep:#0d1a12;--link:#2f6b3a}
@media (prefers-color-scheme:dark){:root{--bg:#0d1a12;--card:#14241a;--ink:#eef3ec;--mute:#a3b3a8;--line:#24382b;--link:#b8f27a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif}
a{color:var(--link)}
header{background:var(--deep);color:#eef3ec;padding:18px 20px}
header .in{max-width:760px;margin:0 auto;display:flex;align-items:center;gap:12px}
header img{height:36px;width:auto}
header b{font-size:20px;letter-spacing:.2px}
header b span{color:var(--lime)}
nav{max-width:760px;margin:0 auto;padding:12px 20px;display:flex;gap:18px;flex-wrap:wrap;font-size:15px}
main{max-width:760px;margin:0 auto;padding:8px 20px 48px}
h1{font-size:30px;line-height:1.2;margin:18px 0 6px}
h2{font-size:20px;margin:28px 0 6px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px;margin:16px 0}
.mute{color:var(--mute)}
ul{padding-left:20px}
li{margin:4px 0}
footer{max-width:760px;margin:0 auto;padding:20px;border-top:1px solid var(--line);font-size:14px;color:var(--mute)}
"""

def page(path, title, body):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="/icon-192.png">
<style>{CSS}</style>
</head>
<body>
<header><div class="in"><img src="/logo.png" alt=""><b>Skill<span>Set</span></b></div></header>
<nav><a href="/">Home</a><a href="/privacy/">Privacy policy</a><a href="/delete-account/">Delete your account</a><a href="mailto:{CONTACT}">Contact</a></nav>
<main>
{body}
</main>
<footer>SkillSet by Azada Imranzada, Baku, Azerbaijan. Contact: <a href="mailto:{CONTACT}">{CONTACT}</a></footer>
</body>
</html>
"""
    full = os.path.join(out, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)

page('index.html', 'SkillSet: workouts, food and progress in one app', f"""
<h1>Your body. Your progress. Your SkillSet.</h1>
<p class="mute">A free app for iPhone and Android to log workouts, track food and calories, and follow your progress.</p>
<div class="card">
<ul>
<li>Log sets, reps and weights by tapping or by voice, with a rest timer.</li>
<li>Track calories and protein from a food database, a barcode or your own recipes.</li>
<li>Follow your weight, body measurements and strength over time.</li>
<li>Use it as a guest with everything on your phone, or create an account to back up your data.</li>
</ul>
</div>
<p class="mute">App Store and Google Play links will appear here when SkillSet is published.</p>
<p class="mute small">SkillSet gives general fitness and nutrition information. It is not medical advice.</p>
""")

page('privacy/index.html', 'SkillSet privacy policy', f"""
<h1>Privacy policy</h1>
<p class="mute">Last updated: {UPDATED}</p>

<p>This policy explains what the SkillSet app stores about you, where, and what you can do about it.</p>

<h2>Who is responsible</h2>
<p>SkillSet is made by Azada Imranzada, Baku, Azerbaijan. Questions about your data: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>

<h2>Using SkillSet without an account</h2>
<p>As a guest, everything you enter stays on your phone. Nothing is sent to our server.</p>

<h2>What we store when you create an account</h2>
<ul>
<li><b>Your email address</b>, to sign you in and to send password reset codes.</li>
<li><b>Your password</b>, stored only in scrambled (hashed) form. We can't read it.</li>
<li><b>Your SkillSet data</b>, backed up so you can use it on another phone: workouts and exercises, food and drink you log, your own foods and recipes, body weight and measurements, water, goals, and the profile details you enter (such as your first name if you give one, sex, age, height, body fat estimate and activity level), plus your app settings.</li>
</ul>
<p>Some of this is health data. We store it only because you choose to create an account, and you can delete it at any time (see below).</p>

<h2>What we don't do</h2>
<ul>
<li>No ads, no tracking and no analytics tools.</li>
<li>We don't sell your data or share it for marketing.</li>
<li>We don't look at your data, except if you ask us for help with a problem.</li>
</ul>

<h2>Where it is stored</h2>
<p>Account data is stored on servers of SmarterASP.net in the Netherlands (European Union). Password reset emails are sent through their mail service from noreply@fitskillset.com. A full copy of the database is made every night, encrypted, and kept for 30 days in case something goes wrong.</p>

<h2>Other services the app uses</h2>
<ul>
<li><b>Open Food Facts</b>: when you scan a barcode, the barcode number is sent to Open Food Facts to look up the product. Nothing else about you is sent.</li>
<li><b>jsDelivr</b>: some app features (such as the barcode scanner) load code from this content network, which sees your device's internet address like any website.</li>
<li><b>Voice input</b>: speech is turned into text by your phone's own speech service (Apple or Google), under their privacy terms. SkillSet only receives the text.</li>
<li><b>Apple Health / Health Connect</b>: only if you turn it on. SkillSet then writes your weight, height, workout calories and food calories there, and reads weight you log elsewhere. Weight read this way becomes part of your SkillSet data.</li>
</ul>

<h2>How long we keep it</h2>
<p>We keep your account data until you delete your account. After deletion it is removed from the live database straight away and from the nightly backups within 30 days.</p>

<h2>Your rights</h2>
<p>You can see and export your data in the app (Me, then Backup, then Export backup), correct it in the app, and delete it at any time. You can also email us to ask for a copy, a correction or deletion. If you live in the EU or UK, you can also complain to your data protection authority.</p>

<h2>Security</h2>
<p>All traffic between the app and our server is encrypted (HTTPS). Passwords are hashed, and repeated sign-in attempts are slowed down to stop guessing.</p>

<h2>Children</h2>
<p>SkillSet is not meant for anyone under 16. If you are under 16, please don't create an account.</p>

<h2>Changes</h2>
<p>If this policy changes, the new version is published on this page with a new date.</p>
""")

page('delete-account/index.html', 'Delete your SkillSet account', f"""
<h1>Delete your SkillSet account</h1>
<div class="card">
<h2 style="margin-top:0">In the app (fastest)</h2>
<ol>
<li>Open SkillSet and go to <b>Me</b>.</li>
<li>Under <b>Account</b>, tap <b>Delete account</b> and confirm.</li>
</ol>
<p>Your account and everything stored online are deleted straight away. The data on your phone stays until you delete the app.</p>
</div>
<div class="card">
<h2 style="margin-top:0">By email</h2>
<p>If you can't open the app, email <a href="mailto:{CONTACT}?subject=Delete%20my%20SkillSet%20account">{CONTACT}</a> from the email address of your account and ask us to delete it. We'll do it within 7 days and confirm by email.</p>
</div>
<h2>What is deleted</h2>
<p>Your email address, password, and all SkillSet data stored online (workouts, food, body measurements, settings). Nightly backup copies are removed within 30 days. Nothing is kept after that.</p>
""")
print('ok')
