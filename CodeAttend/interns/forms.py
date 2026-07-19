from django import forms

from accounts.models import User
from .models import InternProfile

from phonenumber_field.formfields import PhoneNumberField

from .services.registration import RegistrationService


class InternRegistrationForm(forms.Form):

    first_name = forms.CharField(
        max_length=100
    )

    last_name = forms.CharField(
        max_length=100
    )

    email = forms.EmailField()

    phone_number = PhoneNumberField(
        region="UG"
    )

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    student_number = forms.CharField(
        max_length=50
    )

    university = forms.CharField(
        max_length=150
    )

    course = forms.CharField(
        max_length=150
    )


    def clean_email(self):
        email = self.cleaned_data["email"]

        email = email.lower().strip()

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email


    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"]

        if User.objects.filter(phone_number=phone).exists():
            raise forms.ValidationError(
                "This phone number is already registered."
            )

        return phone


    def clean_student_number(self):
        student_number = self.cleaned_data["student_number"]

        student_number = student_number.upper().strip()

        if InternProfile.objects.filter(
            student_number=student_number
        ).exists():
            raise forms.ValidationError(
                "This student number is already registered."
            )

        return student_number


    def clean_first_name(self):
        first_name = self.cleaned_data["first_name"]

        return first_name.strip().title()


    def clean_last_name(self):
        last_name = self.cleaned_data["last_name"]

        return last_name.strip().title()


    def clean_university(self):
        university = self.cleaned_data["university"]

        return university.strip().title()


    def clean_course(self):
        course = self.cleaned_data["course"]

        return course.strip().title()


    def clean_password(self):
        password = self.cleaned_data["password"]

        if len(password) < 8:
            raise forms.ValidationError(
                "Password must contain at least 8 characters."
            )

        return password

from django import forms


class InternRejectionForm(forms.Form):

    reason = forms.CharField(
        label="Rejection Reason",
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "placeholder": "Explain why this intern was rejected..."
            }
        ),
    )