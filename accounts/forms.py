from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

class RegisterForm(UserCreationForm):
    username = forms.CharField(
        label=_("نام کاربری"),
        max_length=150,
        error_messages={
            'required': _("وارد کردن نام کاربری الزامی است."),
            'unique': _("این نام کاربری قبلاً استفاده شده است."),
        }
    )
    email = forms.EmailField(
        required=True,
        label=_("ایمیل"),
        error_messages={
            'required': _("وارد کردن ایمیل الزامی است."),
            'invalid': _("ایمیل وارد شده معتبر نیست."),
        }
    )

    password1 = forms.CharField(
        label=_("رمز عبور"),
        strip=False,
        widget=forms.PasswordInput,
        help_text=_(
            "رمز عبور باید حداقل ۸ کاراکتر باشد، شامل حروف و اعداد و نباید فقط عدد باشد."
        ),
    )

    password2 = forms.CharField(
        label=_("تکرار رمز عبور"),
        strip=False,
        widget=forms.PasswordInput,
        help_text=_("رمز عبور را دوباره وارد کنید."),
    )

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_password1(self):
        password = self.cleaned_data.get("password1")

        # حداقل طول
        if len(password) < 8:
            raise ValidationError(_("رمز عبور باید حداقل ۸ کاراکتر باشد."))

        # فقط عدد نباشد
        if password.isdigit():
            raise ValidationError(_("رمز عبور نمی‌تواند تنها شامل اعداد باشد."))

        # می‌توانید قوانین بیشتری اضافه کنید
        # مثل بررسی رمزهای معمول یا شبیه نام کاربری

        return password

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user