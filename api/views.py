from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView

from activities.models import Activity
from api.serializers import MessageSerializer
from discussions.models import Message
from planner.models import ActivityPlan


# Create your views here.


class ActivityMessageAPIView(ListAPIView):
    serializer_class = MessageSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        activity_id=self.kwargs['activity_id']
        activity = get_object_or_404(Activity, id=activity_id)
        return Message.objects.filter(activity=activity).select_related('author')

class ActivityPlanMessageAPIView(ListAPIView):
    serializer_class = MessageSerializer
    permission_classes =(AllowAny,)

    def get_queryset(self):
        plan_id=self.kwargs['plan_id']
        if not self.request.user.is_authenticated:
            queryset=ActivityPlan.objects.filter(visibility=ActivityPlan.VISIBILITY.PUBLIC)
        else:
            queryset=ActivityPlan.objects.filter(Q(visibility=ActivityPlan.VISIBILITY.PUBLIC) |
                                                 Q(owner=self.request.user) |
                                                 (Q(shared_with=self.request.user) &
                                                  Q(visibility=ActivityPlan.VISIBILITY.SHARED)
                                                  )
                                                 ).distinct()
        plan=get_object_or_404(queryset,pk=plan_id)
        return Message.objects.filter(plan=plan).select_related('author')