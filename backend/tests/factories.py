import factory
from factory.django import DjangoModelFactory

from apps.candidates.models import Candidate
from apps.jobs.models import Job
from apps.users.models import User


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Sequence(lambda n: f"user{n}@lti.com")
    full_name = factory.Faker("name")
    role = "recruiter"
    password = factory.PostGenerationMethodCall("set_password", "testpass123")


class JobFactory(DjangoModelFactory):
    class Meta:
        model = Job

    title = factory.Faker("job")
    department = factory.Faker("bs")
    status = "open"


class CandidateFactory(DjangoModelFactory):
    class Meta:
        model = Candidate

    full_name = factory.Faker("name")
    email = factory.Sequence(lambda n: f"candidate{n}@example.com")
    phone = factory.Faker("phone_number")
    status = "applied"
    job = factory.SubFactory(JobFactory)
    created_by = factory.SubFactory(UserFactory)
