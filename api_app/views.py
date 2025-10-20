from django.shortcuts import render
import requests

def news_page(request):
    """ดึงข่าวและแสดงหน้าเว็บ"""
    url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=a992a59493b5426796114be4839b2d9b"
    response = requests.get(url)
    data = response.json()

    articles = data.get('articles', [])
    return render(request, 'news.html', {'articles': articles})
