from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    GENDER_CHOICES = [
        ('male', '男'),
        ('female', '女'),
        ('other', '保密'),
    ]

    avatar = models.ImageField(upload_to='avatars/%Y/%m/', default='avatars/default.png', verbose_name='头像')
    bio = models.TextField(max_length=500, blank=True, verbose_name='个人简介')
    signature = models.CharField(max_length=200, blank=True, verbose_name='个性签名')
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default='other', verbose_name='性别')
    birthday = models.DateField(null=True, blank=True, verbose_name='生日')
    location = models.CharField(max_length=100, blank=True, verbose_name='位置')
    website = models.URLField(max_length=200, blank=True, verbose_name='网站')

    phone = models.CharField(max_length=20, blank=True, verbose_name='手机号')

    follower_count = models.PositiveIntegerField(default=0, verbose_name='粉丝数')
    following_count = models.PositiveIntegerField(default=0, verbose_name='关注数')
    post_count = models.PositiveIntegerField(default=0, verbose_name='发帖数')
    credit = models.PositiveIntegerField(default=0, verbose_name='积分')

    is_vip = models.BooleanField(default=False, verbose_name='VIP会员')
    last_active = models.DateTimeField(default=timezone.now, verbose_name='最后活跃时间')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.username

    def update_last_active(self):
        self.last_active = timezone.now()
        self.save(update_fields=['last_active'])


class EmailVerificationCode(models.Model):
    TYPE_CHOICES = [
        ('register', '注册'),
        ('login', '登录'),
        ('reset_password', '重置密码'),
    ]

    email = models.EmailField(verbose_name='邮箱')
    code = models.CharField(max_length=6, verbose_name='验证码')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='register', verbose_name='类型')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    expires_at = models.DateTimeField(verbose_name='过期时间')
    is_used = models.BooleanField(default=False, verbose_name='是否已使用')

    class Meta:
        verbose_name = '邮箱验证码'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.email} - {self.code}"

    def is_valid(self):
        return not self.is_used and self.expires_at > timezone.now()


class CaptchaCode(models.Model):
    code = models.CharField(max_length=6, verbose_name='验证码')
    image = models.ImageField(upload_to='captchas/', verbose_name='验证码图片')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    is_used = models.BooleanField(default=False, verbose_name='是否已使用')

    class Meta:
        verbose_name = '图形验证码'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.code

    def is_valid(self):
        return not self.is_used and self.created_at > timezone.now() - timezone.timedelta(minutes=5)
