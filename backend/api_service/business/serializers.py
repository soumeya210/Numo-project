
from rest_framework import serializers
from .models import Creches
from .models import Children
from .models import Attendance
from .models import Activities
from .models import Dailyreports
from .models import Meals
from .models import Naps
from .models import Announcements
from .models import Authorizedpersons
from .models import Groups, Menus, Payments, Paymenttransactions, Media
class MediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Media
        fields = [
            "media_id",
            "child",
            "uploaded_by",
            "file_url",
            "media_type",
            "caption",
            "uploaded_at",
        ]
        read_only_fields = [
            "media_id",
            "uploaded_by",
            "uploaded_at",
        ]
class PaymentTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paymenttransactions
        fields = [
            "transaction_id",
            "payment",
            "amount",
            "payment_method",
            "provider",
            "transaction_reference",
            "status",
            "transaction_date",
        ]
        read_only_fields = [
            "transaction_id",
            "transaction_date",
        ]
class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payments
        fields = [
            "payment_id",
            "child",
            "amount_due",
            "amount_paid",
            "due_date",
            "payment_status",
            "payment_method",
            "paid_at",
            "created_at",
        ]
        read_only_fields = [
            "payment_id",
            "created_at",
        ]
class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menus
        fields = [
            "menu_id",
            "creche",
            "menu_date",
            "meal_type",
            "description",
            "created_by",
        ]
        read_only_fields = [
            "menu_id",
            "created_by",
        ]

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Groups
        fields = [
            "group_id",
            "creche",
            "name",
            "age_range",
            "educator_id",
        ]
        read_only_fields = ["group_id"]


class AuthorizedPersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Authorizedpersons
        fields = [
            "authorized_person_id",
            "child",
            "full_name",
            "relationship",
            "phone",
            "is_authorized",
            "created_at",
        ]
        read_only_fields = [
            "authorized_person_id",
            "created_at",
        ]


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcements
        fields = [
            "announcement_id",
            "creche",
            "admin_id",
            "title",
            "content",
            "published_at",
            "is_published",
        ]
        read_only_fields = [
            "announcement_id",
            "admin_id",
            "published_at",
        ]






class NapSerializer(serializers.ModelSerializer):
    class Meta:
        model = Naps
        fields = [
            "nap_id",
            "child",
            "recorded_by",
            "nap_date",
            "start_time",
            "end_time",
            "notes",
        ]
        read_only_fields = [
            "nap_id",
            "recorded_by",
        ]

class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meals
        fields = [
            "meal_id",
            "child",
            "recorded_by",
            "meal_date",
            "meal_type",
            "meal_time",
            "description",
            "amount_eaten",
        ]
        read_only_fields = [
            "meal_id",
            "recorded_by",
        ]


class DailyReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dailyreports
        fields = [
            "report_id",
            "child",
            "educator_id",
            "report_date",
            "observation",
            "mood",
            "created_at",
        ]
        read_only_fields = [
            "report_id",
            "educator_id",
            "created_at",
        ]


class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activities
        fields = [
            "activity_id",
            "creche",
            "child",
            "educator_id",
            "activity_date",
            "title",
            "description",
            "activity_type",
            "notes",
        ]
        read_only_fields = [
            "activity_id",
            "creche",
            "educator_id",
        ]




class CrecheSerializer(serializers.ModelSerializer):

    class Meta:
        model = Creches
        fields = [
            "creche_id",
            "name",
            "address",
            "phone",
            "email",
            "created_at"
        ]






class ChildSerializer(serializers.ModelSerializer):

    class Meta:
        model = Children
        fields = [
            "child_id",
            "creche",
            "first_name",
            "last_name",
            "birth_date",
            "gender",
            "medical_notes",
            "created_at",
            "group"
        ]

        read_only_fields = [
            "child_id",
            "creche",
            "created_at"
        ]

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = [
            "attendance_id",
            "child",
            "attendance_date",
            "status",
            "arrival_time",
            "departure_time",
            "recorded_by",
            "notes",
        ]
        read_only_fields = [
            "attendance_id",
            "recorded_by",
        ]