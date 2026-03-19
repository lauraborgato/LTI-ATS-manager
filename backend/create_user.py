from apps.users.models import User
User.objects.create_superuser(email='admin@lti.com', password='admin123', full_name='Admin User')
print('Done: admin@lti.com / admin123')
