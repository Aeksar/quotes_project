import random
from django.shortcuts import render, get_object_or_404, redirect
from .models import Quote

def random_quote(request):
    quotes = Quote.objects.all()
    if not quotes.exists():
        return render(request, "quotes/random_quote.html", {"quote": None})

    weighted_quotes = []
    for q in quotes:
        weighted_quotes.extend([q.id] * q.weight)
    random_id = random.choice(weighted_quotes)
    quote = Quote.objects.get(pk=random_id)

    quote.views += 1
    quote.save(update_fields=["views"])

    return render(request, "quotes/random_quote.html", {"quote": quote})


def vote_quote(request, pk, action):
    quote = get_object_or_404(Quote, pk=pk)
    if action == "like":
        quote.likes += 1
    elif action == "dislike":
        quote.dislikes += 1
    quote.save(update_fields=["likes", "dislikes"])
    return redirect("random_quote")


def top_quotes(request):
    quotes = Quote.objects.order_by("-likes")[:10]
    return render(request, "quotes/top_quotes.html", {"quotes": quotes})
