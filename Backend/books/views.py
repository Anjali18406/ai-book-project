from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .scraper import scrape_books

# 📚 Get all books
@api_view(['GET'])
def get_books(request):
    books = Book.objects.all().values()
    return Response(books)


# 🤖 RAG-based Ask Question
@api_view(['POST'])
def ask_question(request):
    question = request.data.get("question", "").lower()

    books = Book.objects.all()

    results = []

    # 🔍 Search logic
    for book in books:
        if (
            question in book.title.lower()
            or question in book.author.lower()
        ):
            results.append(book)

    # ✅ If match found
    if results:
        answer = "📚 Found these books:\n"
        for b in results:
            answer += f"- {b.title} by {b.author} ⭐{b.rating}\n"

        return Response({"answer": answer})

    # ❌ If no match
    return Response({
        "answer": "No matching books found. Try using book name or author."
    })

@api_view(['GET'])
def run_scraper(request):
    result = scrape_books()
    return Response({"message": result})    