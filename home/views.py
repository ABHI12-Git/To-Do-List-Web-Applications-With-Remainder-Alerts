from django.http import HttpResponse
from django.urls import reverse

def index(request):
    html = f"""
    <html>
    <head>
        <title>To-Do App</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 50px;
                background-color: #f9fafb;
                color: #111827;
            }}
            h1 {{
                font-size: 2.5rem;
                margin-bottom: 20px;
            }}
            a {{
                display: inline-block;
                margin: 10px;
                padding: 10px 20px;
                background: #2563eb;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                transition: background 0.3s;
            }}
            a:hover {{
                background: #1d4ed8;
            }}
        </style>
    </head>
    <body>
        <h1>Welcome to Your To-Do App</h1>
        <p>Quick Links for Backend:</p>
        <a href="{reverse('admin:index')}">Admin</a>
        <a href="/api/docs/">API Docs</a>
        <a href="/api/schema/">Swagger Schema</a>
    </body>
    </html>
    """
    return HttpResponse(html)
