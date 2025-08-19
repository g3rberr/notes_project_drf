# Определяет URL маршруты для приложения Notes,
# связывает с главным URLS
from django.urls import path

from notes.views import NoteListCreateView, NoteDetailView

app_name = 'notes'


urlpatterns = [
    path('notes/', NoteListCreateView.as_view(), name='note-list-create'),
    path('notes/<int:id>/', NoteDetailView.as_view(), name='note-detail'),
]
