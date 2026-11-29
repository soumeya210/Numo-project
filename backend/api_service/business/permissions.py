
from rest_framework.permissions import BasePermission


def get_user_role(request):
    if not request.user.is_authenticated:
        return None

    return request.user.get("role")


class CanManageAuthorizedPersons(BasePermission):
    def has_permission(self, request, view):
        role = get_user_role(request)

        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return role in ["admin", "educator", "parent", "system_admin"]

        return role in ["admin", "parent", "system_admin"]


class IsAdminEducatorOrParentReadOnly(BasePermission):
    def has_permission(self, request, view):
        role = get_user_role(request)

        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return role in ["admin", "educator", "parent", "system_admin"]

        return role in ["admin", "educator"]


class IsAdminOrEducator(BasePermission):
    def has_permission(self, request, view):
        return get_user_role(request) in [
            "admin",
            "educator",
            "system_admin"
        ]


class IsAdminOrEducatorOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        role = get_user_role(request)

        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return role in ["admin", "educator", "parent", "system_admin"]

        return role in ["admin", "educator"]


class IsAdminOrSystemAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        role = get_user_role(request)

        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return role in ["admin", "system_admin", "parent", "educator"]

        return role in ["admin", "system_admin"]


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return get_user_role(request) == "admin"


class IsEducator(BasePermission):
    def has_permission(self, request, view):
        return get_user_role(request) == "educator"


class IsParent(BasePermission):
    def has_permission(self, request, view):
        return get_user_role(request) == "parent"


class IsSystemAdmin(BasePermission):
    def has_permission(self, request, view):
        return get_user_role(request) == "system_admin"


class CanAccessPayments(BasePermission):
    def has_permission(self, request, view):
        role = get_user_role(request)

        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return role in ["admin", "system_admin", "parent"]

        return role in ["admin", "system_admin"]
