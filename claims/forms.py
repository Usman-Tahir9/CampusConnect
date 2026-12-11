
from django import forms
from .models import Claim


class ClaimForm(forms.ModelForm):

    class Meta:
        model = Claim
        fields = ["explanation"]

        widgets = {
            "explanation": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": (
                    "Explain why you believe this item belongs to you. "
                    "Include details that can help verify your claim."
                ),
                "rows": 6,
            }),
        }

    def clean_explanation(self):
        explanation = self.cleaned_data["explanation"].strip()

        if len(explanation) < 20:
            raise forms.ValidationError(
                "Please provide at least 20 characters explaining your claim."
            )

        return explanation
