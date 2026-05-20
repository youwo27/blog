from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'avatar', 'bio', 'signature', 
                  'gender', 'birthday', 'location', 'website', 
                  'follower_count', 'following_count', 'post_count', 'credit',
                  'is_vip', 'last_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'follower_count', 'following_count', 
                           'post_count', 'credit', 'is_vip', 'last_active',
                           'created_at', 'updated_at']


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': '两次密码不一致'})
        return attrs

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'avatar', 'bio', 'signature',
                  'gender', 'birthday', 'location', 'website',
                  'follower_count', 'following_count', 'post_count', 'credit',
                  'is_vip', 'last_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'username', 'follower_count', 'following_count',
                           'post_count', 'credit', 'is_vip', 'last_active',
                           'created_at', 'updated_at']


class EmailCodeSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True, label='邮箱')


class EmailRegisterSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True, label='邮箱')
    code = serializers.CharField(max_length=6, required=True, label='验证码')
    username = serializers.CharField(max_length=150, required=True, label='用户名')
    password = serializers.CharField(max_length=128, write_only=True, required=True, label='密码')
    password2 = serializers.CharField(max_length=128, write_only=True, required=True, label='确认密码')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': '两次密码不一致'})
        return attrs
