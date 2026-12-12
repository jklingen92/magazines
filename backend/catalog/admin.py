from django.contrib import admin

from .models import Magazine, Publisher


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('name', 'adapter', 'max_pause_days')
    search_fields = ('name',)


@admin.register(Magazine)
class MagazineAdmin(admin.ModelAdmin):
    list_display = ('title', 'publisher', 'issues_per_year')
    list_filter = ('publisher',)
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}
