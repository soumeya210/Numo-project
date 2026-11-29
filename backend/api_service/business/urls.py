
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CrecheListView,
    AbsenceRequestView,
    ChildViewSet,
    AttendanceViewSet,
    ActivityViewSet,
    DailyReportViewSet,
    MealViewSet,
    NapViewSet,
    AnnouncementViewSet,
    AuthorizedPersonViewSet,
    GroupViewSet,
    MenuViewSet,
    PaymentViewSet,
    PaymentTransactionViewSet,
    MediaViewSet,
)

router = DefaultRouter()

router.register("children", ChildViewSet, basename="children")
router.register("attendance", AttendanceViewSet, basename="attendance")
router.register("activities", ActivityViewSet, basename="activities")
router.register("daily-reports", DailyReportViewSet, basename="daily-reports")
router.register("meals", MealViewSet, basename="meals")
router.register("naps", NapViewSet, basename="naps")
router.register("announcements", AnnouncementViewSet, basename="announcements")
router.register("authorized-persons", AuthorizedPersonViewSet, basename="authorized-persons")
router.register("groups", GroupViewSet, basename="groups")
router.register("menus", MenuViewSet, basename="menus")
router.register("payments", PaymentViewSet, basename="payments")
router.register("payment-transactions", PaymentTransactionViewSet, basename="payment-transactions")
router.register("media", MediaViewSet, basename="media")

urlpatterns = [
    path("creches/", CrecheListView.as_view(), name="creche-list"),
    path(
        "absence-requests/",
        AbsenceRequestView.as_view(),
        name="absence-request"
    ),
    path("", include(router.urls)),
]
