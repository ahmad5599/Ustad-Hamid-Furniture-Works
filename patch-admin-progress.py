import sys

p = sys.argv[1] if len(sys.argv) > 1 else 'public/admin.html'
h = open(p, encoding='utf8').read()
if 'const bar =' in h or 'const bar=' in h:
    sys.exit('Already patched.')

E = []
def R(a, b):
    global h
    if h.count(a) != 1:
        E.append(a[:70])
        return
    h = h.replace(a, b)

# 1. Progress bar CSS
R(
    '</style>',
    "#pb{position:fixed;top:0;left:0;width:100%;height:4px;z-index:9999;overflow:hidden;background:rgba(201,149,58,.25);display:none}"
    "#pb.on{display:block}"
    "#pb:after{content:'';position:absolute;top:0;left:-40%;width:40%;height:100%;background:#C9953A;animation:pbm 1s ease-in-out infinite}"
    "@keyframes pbm{to{left:100%}}\n    </style>"
)

# 2. bar() helper
R(
    'window.user = undefined;',
    "window.user = undefined; const bar = on => { let b = document.getElementById('pb'); if (!b) { b = document.createElement('div'); b.id = 'pb'; document.body.appendChild(b); } b.classList.toggle('on', !!on); };"
)

# 3. Initial loading bar on first render
R(
    'render();\n    </script>',
    'render();\n        if (FBON) bar(1);\n    </script>'
)

# 4. Login button id + disabled/"Signing in…" state + network error message
R(
    '<button class="btn" style="width:100%" onclick="fbLogin(',
    '<button id="lb" class="btn" style="width:100%" onclick="fbLogin('
)
R(
    "window.lerr = ''; try { await signInWithEmailAndPassword(auth, e, p);",
    "window.lerr = ''; const lb = document.getElementById('lb'); if (lb) { lb.disabled = true; lb.textContent = 'Signing in…'; } bar(1); try { await signInWithEmailAndPassword(auth, e, p);"
)
R(
    "window.lerr = 'Wrong email or password.'; render()",
    "window.lerr = x.code == 'auth/network-request-failed' ? 'No internet connection.' : 'Wrong email or password.'; bar(0); render()"
)

# 5. Auth state change bar toggle
R(
    'window.user = u; rs();',
    'window.user = u; rs(); bar(1);'
)
R(
    "if (!u) { localStorage.removeItem('uhfw'); render(); return }",
    "if (!u) { localStorage.removeItem('uhfw'); bar(0); render(); return }"
)

# 6. Cloud save bar toggle
R(
    'busy++; chain = chain.then(run)',
    'busy++; bar(1); chain = chain.then(run)'
)
R(
    '.finally(() => busy--)',
    '.finally(() => { busy--; if (!busy) bar(0); })'
)

if E:
    sys.exit('Nothing changed. Could not find:\n' + '\n'.join(E))

open(p, 'w', encoding='utf8').write(h)
print('Patched', p)