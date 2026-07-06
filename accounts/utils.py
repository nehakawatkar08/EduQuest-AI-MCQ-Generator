from django.utils import timezone


def reset_upload_count(profile):

    today = timezone.localdate()

    if profile.last_reset_date != today:

        profile.uploads_used_today = 0
        profile.last_reset_date = today

        profile.save()