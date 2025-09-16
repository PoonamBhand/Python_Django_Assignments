from django.contrib import admin
from .models import Profile, Task, Habit


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "age", "daily_goal")


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "priority", "status", "due_date", "created_at")
    list_filter = ("priority", "status")
    search_fields = ("title", "description")


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ("title", "frequency", "target", "streak", "last_completed")
    list_filter = ("frequency",)
    search_fields = ("title",)
