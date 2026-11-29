from rest_framework import generics, viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from django.utils.dateparse import parse_date

from .task_publisher import send_absence_task

from .models import (
    Creches,
    Children,
    Childguardians,
    Attendance,
    Activities,
    Dailyreports,
    Meals,
    Naps,
    Announcements,
    Authorizedpersons,
    Groups,
    Menus,
    Payments,
    Paymenttransactions,
    Media,
)

from .serializers import (
    CrecheSerializer,
    ChildSerializer,
    AttendanceSerializer,
    ActivitySerializer,
    DailyReportSerializer,
    MealSerializer,
    NapSerializer,
    AnnouncementSerializer,
    AuthorizedPersonSerializer,
    GroupSerializer,
    MenuSerializer,
    PaymentSerializer,
    PaymentTransactionSerializer,
    MediaSerializer,
)

from .permissions import (
    IsAdminOrSystemAdminOrReadOnly,
    IsAdminOrEducatorOrReadOnly,
    IsAdminEducatorOrParentReadOnly,
    IsAdminOrEducator,
    CanManageAuthorizedPersons,
    CanAccessPayments,
)
class MediaViewSet(viewsets.ModelViewSet):
    serializer_class = MediaSerializer
    permission_classes = [IsAdminEducatorOrParentReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Media.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Media.objects.filter(child_id__in=child_ids)

        if role in ["admin", "educator"]:
            return Media.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Media.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot upload media for another creche."
            )

        serializer.save(uploaded_by=user.get("user_id"))

class PaymentTransactionViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentTransactionSerializer
    permission_classes = [CanAccessPayments]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Paymenttransactions.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Paymenttransactions.objects.filter(
                payment__child_id__in=child_ids
            )

        if role in ["admin", "educator"]:
            return Paymenttransactions.objects.filter(
                payment__child__creche_id=user.get("creche_id")
            )

        return Paymenttransactions.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        payment = serializer.validated_data["payment"]

        if (
            user.get("role") != "system_admin"
            and payment.child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot create a transaction for another creche."
            )

        serializer.save()
class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [CanAccessPayments]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Payments.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Payments.objects.filter(
                child_id__in=child_ids
            )

        if role in ["admin", "educator"]:
            return Payments.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Payments.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot create a payment for another creche."
            )

        serializer.save()


class MenuViewSet(viewsets.ModelViewSet):
    serializer_class = MenuSerializer
    permission_classes = [IsAdminOrSystemAdminOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Menus.objects.all()

        if role in ["admin", "educator", "parent"]:
            return Menus.objects.filter(
                creche_id=user.get("creche_id")
            )

        return Menus.objects.none()

    def perform_create(self, serializer):
        user = self.request.user

        if user.get("role") == "system_admin":
            serializer.save(created_by=user.get("user_id"))
        else:
            serializer.save(
                created_by=user.get("user_id"),
                creche_id=user.get("creche_id"),
            )

class GroupViewSet(viewsets.ModelViewSet):
    serializer_class = GroupSerializer
    permission_classes = [IsAdminOrSystemAdminOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Groups.objects.all()

        if role in ["admin", "educator"]:
            return Groups.objects.filter(
                creche_id=user.get("creche_id")
            )

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            group_ids = Children.objects.filter(
                child_id__in=child_ids
            ).values_list("group_id", flat=True)

            return Groups.objects.filter(group_id__in=group_ids)

        return Groups.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        creche = serializer.validated_data["creche"]

        if (
            user.get("role") != "system_admin"
            and creche.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot create a group in another creche."
            )

        serializer.save()



class AuthorizedPersonViewSet(viewsets.ModelViewSet):
    serializer_class = AuthorizedPersonSerializer
    permission_classes = [CanManageAuthorizedPersons]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Authorizedpersons.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Authorizedpersons.objects.filter(
                child_id__in=child_ids
            )

        if role in ["admin", "educator"]:
            return Authorizedpersons.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Authorizedpersons.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if user.get("role") == "parent":
            is_guardian = Childguardians.objects.filter(
                child_id=child.child_id,
                parent_id=user.get("user_id")
            ).exists()

            if not is_guardian:
                raise PermissionDenied(
                    "You can only manage authorized persons for your own children."
                )

        elif user.get("role") != "system_admin":
            if child.creche_id != user.get("creche_id"):
                raise PermissionDenied(
                    "You cannot manage children from another creche."
                )

        serializer.save()





class AnnouncementViewSet(viewsets.ModelViewSet):
    serializer_class = AnnouncementSerializer
    permission_classes = [IsAdminOrSystemAdminOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Announcements.objects.all()

        if role in ["admin", "educator", "parent"]:
            queryset = Announcements.objects.filter(
                creche_id=user.get("creche_id")
            )

            # Parents and educators only see published announcements.
            if role in ["parent", "educator"]:
                queryset = queryset.filter(is_published=True)

            return queryset

        return Announcements.objects.none()

    def perform_create(self, serializer):
        user = self.request.user

        if user.get("role") == "system_admin":
            serializer.save(admin_id=user.get("user_id"))
        else:
            serializer.save(
                admin_id=user.get("user_id"),
                creche_id=user.get("creche_id"),
            )






class NapViewSet(viewsets.ModelViewSet):
    serializer_class = NapSerializer
    permission_classes = [IsAdminEducatorOrParentReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Naps.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Naps.objects.filter(child_id__in=child_ids)

        if role in ["admin", "educator"]:
            return Naps.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Naps.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot record a nap for another creche."
            )

        serializer.save(recorded_by=user.get("user_id"))






class MealViewSet(viewsets.ModelViewSet):
    serializer_class = MealSerializer
    permission_classes = [IsAdminEducatorOrParentReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Meals.objects.all()

        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Meals.objects.filter(child_id__in=child_ids)

        if role in ["admin", "educator"]:
            return Meals.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Meals.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot record a meal for another creche."
            )

        serializer.save(recorded_by=user.get("user_id"))

class DailyReportViewSet(viewsets.ModelViewSet):

    serializer_class = DailyReportSerializer
    permission_classes = [IsAdminEducatorOrParentReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        # System admin sees all reports
        if role == "system_admin":
            return Dailyreports.objects.all()

        # Parents see reports of their own children
        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Dailyreports.objects.filter(
                child_id__in=child_ids
            )

        # Admin and educator see reports in their creche
        if role in ["admin", "educator"]:
            return Dailyreports.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Dailyreports.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot create a report for another creche."
            )

        serializer.save(
            educator_id=user.get("user_id")
        )

class ActivityViewSet(viewsets.ModelViewSet):

    serializer_class = ActivitySerializer
    permission_classes = [IsAdminOrEducator]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        if role == "system_admin":
            return Activities.objects.all()

        if role in ["admin", "educator"]:
            return Activities.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Activities.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot add an activity for another creche."
            )

        serializer.save(
            educator_id=user.get("user_id")
        )





class AttendanceViewSet(viewsets.ModelViewSet):

    serializer_class = AttendanceSerializer
    permission_classes = [IsAdminOrEducatorOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        role = user.get("role")

        # System admin can see all attendance
        if role == "system_admin":
            return Attendance.objects.all()

        # Parent can see attendance of their own children
        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Attendance.objects.filter(
                child_id__in=child_ids
            )

        # Admin and educator can see attendance in their creche
        if role in ["admin", "educator"]:
            return Attendance.objects.filter(
                child__creche_id=user.get("creche_id")
            )

        return Attendance.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        child = serializer.validated_data["child"]

        # Prevent recording attendance for another creche
        if (
            user.get("role") != "system_admin"
            and child.creche_id != user.get("creche_id")
        ):
            raise PermissionDenied(
                "You cannot record attendance for another creche."
            )

        serializer.save(recorded_by=user.get("user_id"))




class CrecheListView(generics.ListAPIView):

    serializer_class = CrecheSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user
        role = user.get("role")

        # System admin can see all creches
        if role == "system_admin":
            return Creches.objects.all()

        # Admin and educator can see their own creche
        if role in ["admin", "educator"]:
            return Creches.objects.filter(
                creche_id=user.get("creche_id")
            )

        # Parent can see the creche of their own children
        if role == "parent":

            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            creche_ids = Children.objects.filter(
                child_id__in=child_ids
            ).values_list("creche_id", flat=True)

            return Creches.objects.filter(
                creche_id__in=creche_ids
            ).distinct()

        # Unknown roles cannot see any creche
        return Creches.objects.none()


class ChildViewSet(viewsets.ModelViewSet):

    serializer_class = ChildSerializer
    permission_classes = [IsAdminOrSystemAdminOrReadOnly]

    def get_queryset(self):

        user = self.request.user
        role = user.get("role")

        # System administrator can see all children
        if role == "system_admin":
            return Children.objects.all()

        # Parents can only see their own children
        if role == "parent":
            child_ids = Childguardians.objects.filter(
                parent_id=user.get("user_id")
            ).values_list("child_id", flat=True)

            return Children.objects.filter(
                child_id__in=child_ids
            )

        # Admin and educators can see their own creche
        if role in ["admin", "educator"]:
            return Children.objects.filter(
                creche_id=user.get("creche_id")
            )

        # Unknown roles cannot access children
        return Children.objects.none()

    def perform_create(self, serializer):

        user = self.request.user

        if user.get("role") == "system_admin":
            serializer.save()
        else:
            serializer.save(
                creche_id=user.get("creche_id")
            )

    def perform_update(self, serializer):

        user = self.request.user

        if user.get("role") == "system_admin":
            serializer.save()
        else:
            serializer.save(
                creche_id=user.get("creche_id")
            )


class AbsenceRequestView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        role = user.get("role")

        child_id = request.data.get("child_id")
        absence_date = request.data.get("absence_date")
        parent_email = request.data.get("parent_email")

        if not child_id or not absence_date or not parent_email:
            raise ValidationError(
                "child_id, absence_date and parent_email are required."
            )

        parsed_date = parse_date(str(absence_date))

        if parsed_date is None:
            raise ValidationError(
                "absence_date must use YYYY-MM-DD format."
            )

        try:
            child = Children.objects.get(child_id=child_id)
        except Children.DoesNotExist:
            raise ValidationError("Child not found.")

        if role == "parent":
            is_guardian = Childguardians.objects.filter(
                child_id=child_id,
                parent_id=user.get("user_id")
            ).exists()

            if not is_guardian:
                raise PermissionDenied(
                    "You can only request absence for your own child."
                )

            parent_email = user.get("email")

        elif role in ["admin", "educator"]:
            if child.creche_id != user.get("creche_id"):
                raise PermissionDenied(
                    "You cannot request absence for another creche."
                )

        elif role != "system_admin":
            raise PermissionDenied("You are not allowed to do this.")

        task_id = send_absence_task(
            child_id=child.child_id,
            absence_date=parsed_date.isoformat(),
            parent_email=parent_email
        )

        return Response(
            {
                "message": "Absence request sent for background processing.",
                "task_id": task_id,
                "child_id": child.child_id,
                "absence_date": parsed_date.isoformat(),
                "status": "queued"
            },
            status=status.HTTP_202_ACCEPTED
        )


