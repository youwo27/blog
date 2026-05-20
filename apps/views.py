import random
import string
import io
from datetime import timedelta

from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model
from django.core.mail import send_mail
from django.core.files.base import ContentFile
from django.conf import settings
from django.utils import timezone
from PIL import Image, ImageDraw, ImageFont

from .models import EmailVerificationCode, CaptchaCode
from .serializers import (
    UserRegisterSerializer, UserSerializer, UserProfileSerializer,
    EmailCodeSerializer, EmailRegisterSerializer
)

User = get_user_model()


def generate_verification_code(length=6):
    return ''.join(random.choices(string.digits, k=length))


def generate_captcha_code(length=4):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))


def generate_captcha_image(code):
    width, height = 120, 40
    font_size = 28

    image = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    x_start = 10
    for i, char in enumerate(code):
        x = x_start + i * 25
        y = random.randint(5, 10)
        draw.text((x, y), char, font=font, fill=(random.randint(0, 100), random.randint(0, 100), random.randint(0, 100)))

    for _ in range(30):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        draw.line([(x1, y1), (x2, y2)], fill=(random.randint(180, 240), random.randint(180, 240), random.randint(180, 240)), width=1)

    for _ in range(10):
        x = random.randint(0, width)
        y = random.randint(0, height)
        draw.arc([x, y, x + 4, y + 4], 0, 90, fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)), width=1)

    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)

    return buffer


class CaptchaView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        CaptchaCode.objects.filter(is_used=False).update(is_used=True)

        code = generate_captcha_code(4)
        image_buffer = generate_captcha_image(code)

        captcha = CaptchaCode.objects.create(code=code)

        image_data = image_buffer.read()
        captcha.image.save(f'captcha_{captcha.id}.png', ContentFile(image_data), save=True)

        return Response({
            'captcha_id': captcha.id,
            'image_url': captcha.image.url
        }, status=status.HTTP_200_OK)


class SendEmailCodeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        captcha_code = request.data.get('captcha_code', '').lower()
        captcha_id = request.data.get('captcha_id')

        if not captcha_id or not captcha_code:
            return Response({
                'error': '请先完成图形验证'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            captcha = CaptchaCode.objects.get(id=captcha_id, is_used=False)
            if not captcha.is_valid():
                return Response({
                    'error': '图形验证码已过期，请重新获取'
                }, status=status.HTTP_400_BAD_REQUEST)
            if captcha.code.lower() != captcha_code:
                return Response({
                    'error': '图形验证码错误'
                }, status=status.HTTP_400_BAD_REQUEST)
        except CaptchaCode.DoesNotExist:
            return Response({
                'error': '图形验证码无效'
            }, status=status.HTTP_400_BAD_REQUEST)

        serializer = EmailCodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code_type = request.data.get('type', 'register')

        EmailVerificationCode.objects.filter(email=email, type=code_type).update(is_used=True)

        code = generate_verification_code(settings.EMAIL_CODE_LENGTH)
        expires_at = timezone.now() + timedelta(minutes=settings.EMAIL_CODE_EXPIRE_MINUTES)

        EmailVerificationCode.objects.create(
            email=email,
            code=code,
            type=code_type,
            expires_at=expires_at
        )

        subject = 'Social Blog 邮箱验证码'
        message = f'您的验证码是：{code}，有效期 {settings.EMAIL_CODE_EXPIRE_MINUTES} 分钟。'

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            captcha.is_used = True
            captcha.save()
            return Response({
                'message': '验证码已发送到您的邮箱'
            }, status=status.HTTP_200_OK)
        except Exception as e:
            print(f"Email send error: {e}")
            return Response({
                'code': code,
                'message': '验证码已生成（开发模式，请查看终端输出）'
            }, status=status.HTTP_200_OK)


class EmailRegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        captcha_code = request.data.get('captcha_code', '').lower()
        captcha_id = request.data.get('captcha_id')

        if not captcha_id or not captcha_code:
            return Response({
                'error': '请先完成图形验证'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            captcha = CaptchaCode.objects.get(id=captcha_id, is_used=False)
            if not captcha.is_valid():
                return Response({
                    'error': '图形验证码已过期，请重新获取'
                }, status=status.HTTP_400_BAD_REQUEST)
            if captcha.code.lower() != captcha_code:
                return Response({
                    'error': '图形验证码错误'
                }, status=status.HTTP_400_BAD_REQUEST)
        except CaptchaCode.DoesNotExist:
            return Response({
                'error': '图形验证码无效'
            }, status=status.HTTP_400_BAD_REQUEST)

        serializer = EmailRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        verification = EmailVerificationCode.objects.filter(
            email=email,
            code=code,
            type='register',
            is_used=False
        ).first()

        if not verification or not verification.is_valid():
            return Response({
                'error': '邮箱验证码无效或已过期'
            }, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({
                'error': '该邮箱已被注册'
            }, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({
                'error': '该用户名已被使用'
            }, status=status.HTTP_400_BAD_REQUEST)

        verification.is_used = True
        verification.save()
        captcha.is_used = True
        captcha.save()

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        refresh = RefreshToken.for_user(user)

        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({
                'error': '用户名和密码不能为空'
            }, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)

        if user:
            refresh = RefreshToken.for_user(user)
            user.update_last_active()

            return Response({
                'user': UserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        else:
            return Response({
                'error': '用户名或密码错误'
            }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()

            return Response({
                'message': '退出登录成功'
            }, status=status.HTTP_200_OK)
        except Exception:
            return Response({
                'message': '退出登录成功'
            }, status=status.HTTP_200_OK)


class UserProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = UserProfileSerializer

    def get_object(self):
        return self.request.user

    def retrieve(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(user)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class UserDetailView(generics.RetrieveAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer
    queryset = User.objects.all()
    lookup_field = 'pk'
