from django.contrib import admin

from discussions.models import Message
from planner.models import ActivityPlan


# Register your models here.

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('author','activity', 'plan','created_at')
    list_filter = ('created_at',)
    search_fields = ('author__username','plan__title','activity__name','text')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)