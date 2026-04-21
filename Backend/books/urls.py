from django.urls import path
from .views import get_books, ask_question , run_scraper

urlpatterns = [
    path('books/', get_books),
    path('ask/', ask_question),
   path('scrape/',run_scraper),
]