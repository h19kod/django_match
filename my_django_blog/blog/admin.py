from django.contrib import admin
from .models import Match


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('opponent', 'result', 'match_date', 'competition')
    list_filter = ('competition', 'match_date')
    search_fields = ('opponent', 'competition')
    date_hierarchy = 'match_date'
    ordering = ('-match_date',)
    list_per_page = 20