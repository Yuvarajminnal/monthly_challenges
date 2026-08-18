from django.http import HttpResponse, Http404
from django.urls import reverse

# Create your views here.

monthly_challenges = {
    'january': 'Eat no meat for the entire month!',
    'february': 'Walk for at least 20 minutes every day!',
    'march': 'Learn Django for at least 20 minutes every day!',
    'april': 'Meditate every day!',
    'may': 'Drink 2 liters of water every day!',
    'june': 'Read a book for at least 20 minutes every day!',
    'july': 'Run for at least 20 minutes every day!',
    'august': 'Write a blog post every day!',
    'september': 'Go to bed before 11 pm!',
    'october': 'No sugar for the entire month!',
    'november': 'Do 20 push-ups every day!',
    'december': 'Practice gratitude every day!',
}


def index(request):
    list_items = ''.join(
        f'<li><a href="{reverse("monthly_challenge", args=[month])}">{month.title()}</a></li>'
        for month in monthly_challenges
    )
    return HttpResponse(f'<ul>{list_items}</ul>')


def monthly_challenges_view(request, month):
    try:
        challenge_text = monthly_challenges[month]
    except KeyError:
        raise Http404(f'No challenge for month "{month}".')
    return HttpResponse(challenge_text)
