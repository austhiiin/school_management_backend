from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims to the JWT payload itself
        token['username'] = user.username
        token['is_admin'] = user.is_admin
        token['is_teacher'] = user.is_teacher
        token['is_student'] = user.is_student

        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        # Also include role flags in the response body (not just inside the token)
        # so React can read them immediately without decoding the JWT.
        data['username'] = self.user.username
        data['is_admin'] = self.user.is_admin
        data['is_teacher'] = self.user.is_teacher
        data['is_student'] = self.user.is_student

        return data