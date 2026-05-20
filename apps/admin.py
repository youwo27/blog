from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'avatar', 'gender', 'is_vip', 'is_staff', 'is_active', 'created_at']
    list_filter = ['is_vip', 'is_staff', 'is_active', 'gender', 'created_at']
    search_fields = ['username', 'email', 'bio']
    ordering = ['-created_at']

    fieldsets = BaseUserAdmin.fieldsets + (
        ('个人信息', {'fields': ('avatar', 'bio', 'signature', 'gender', 'birthday', 'location', 'website')}),
        ('社交统计', {'fields': ('follower_count', 'following_count', 'post_count', 'credit')}),
        ('会员状态', {'fields': ('is_vip', 'last_active')}),
    )

    readonly_fields = ['created_at', 'updated_at', 'last_active']
