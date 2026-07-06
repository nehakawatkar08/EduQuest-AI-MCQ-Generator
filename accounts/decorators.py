from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect


def role_required(required_role):

    def decorator(view_func):

        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            if request.user.role != required_role:
                messages.error(
                    request,
                    f"Access Denied! {required_role.title()} privileges required."
                )
                return redirect("access_denied")

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator