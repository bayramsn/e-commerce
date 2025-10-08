from __future__ import annotations

from django.http import HttpResponse
from django.urls import reverse


def home(request) -> HttpResponse:
    admin_url = reverse('admin:index')
    content = f"""<!DOCTYPE html>
<html lang=\"tr\">
<head>
    <meta charset=\"utf-8\" />
    <title>Aurora Backend · Çalışıyor</title>
    <style>
        :root {{
            color-scheme: dark;
        }}
        body {{
            margin: 0;
            min-height: 100vh;
            display: grid;
            place-items: center;
            font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: radial-gradient(circle at 20% 20%, rgba(34, 197, 94, 0.18), transparent 55%),
                        radial-gradient(circle at 80% 0%, rgba(16, 185, 129, 0.22), transparent 60%),
                        #020817;
            color: #ecfdf5;
        }}
        main {{
            max-width: 520px;
            padding: 3rem;
            border-radius: 24px;
            background: rgba(15, 23, 42, 0.72);
            border: 1px solid rgba(148, 163, 184, 0.18);
            backdrop-filter: blur(18px);
            box-shadow: 0 40px 80px -40px rgba(6, 95, 70, 0.4);
        }}
        h1 {{
            font-size: 1.8rem;
            margin-bottom: 1rem;
        }}
        p {{
            margin: 0 0 1.25rem;
            line-height: 1.6;
            color: rgba(226, 255, 238, 0.85);
        }}
        a {{
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.65rem 1.4rem;
            border-radius: 999px;
            text-decoration: none;
            font-weight: 600;
            background: linear-gradient(135deg, #22c55e, #34d399);
            color: #022c22;
            box-shadow: 0 20px 50px -30px rgba(16, 185, 129, 0.8);
        }}
        a.secondary {{
            background: transparent;
            color: rgba(226, 255, 238, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.3);
            box-shadow: none;
        }}
        ul {{
            padding-left: 1.2rem;
            margin: 1rem 0 0;
            color: rgba(226, 255, 238, 0.72);
        }}
    </style>
</head>
<body>
    <main>
        <h1>Aurora Django API hazır ✨</h1>
        <p>Bu sunucu, Nuxt tabanlı vitrinin veri ihtiyaçlarını karşılarken yönetim paneline de ev sahipliği yapar.</p>
        <div style=\"display:flex; gap:0.75rem; flex-wrap:wrap;\">
            <a href=\"{admin_url}\">Admin Paneline Git</a>
            <a class=\"secondary\" href=\"/api/\">API köküne bak</a>
        </div>
        <ul>
            <li>JSON API uçları <strong>/api/</strong> altında.</li>
            <li>Nuxt geliştirici sunucusu: <strong>http://localhost:3001</strong></li>
            <li>JWT ile korunan uçlara erişmeden önce giriş yapmayı unutma.</li>
        </ul>
    </main>
</body>
</html>
"""
    return HttpResponse(content)
