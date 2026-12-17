from django.urls import path
from .views import AssignmentListView, AcceptDonationView, UpdateAssignmentView
urlpatterns = [
    path("", AssignmentListView.as_view()),
    path("accept/<int:donation_id>/", AcceptDonationView.as_view()),
    path("<int:assignment_id>/status/", UpdateAssignmentView.as_view()),
]
