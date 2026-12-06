from django.contrib import admin

from planner.models import ActivityPlan


# Register your models here.

@admin.register(ActivityPlan)
class ActivityPlanAdmin(admin.ModelAdmin):
    list_display=('title','owner','date','visibility','created_at')
    list_filter=('visibility','date')
    search_fields=('title','owner__username')
    readonly_fields=('created_at',)
    filter_horizontal = ('activities', 'shared_with','saved_by')
    ordering = ('-created_at',)
    