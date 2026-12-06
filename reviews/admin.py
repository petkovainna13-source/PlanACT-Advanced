from django.contrib import admin

from reviews.models import Review


# Register your models here.

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('activity','author', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('activity__name', 'author__username', 'comment')
    readonly_fields = ('created_at','updated_at')
    ordering = ('-created_at',)
