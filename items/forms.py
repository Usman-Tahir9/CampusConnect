
from django import forms
from django.core.files.uploadedfile import UploadedFile
from PIL import Image, UnidentifiedImageError

from .models import Item


class ItemReportForm(forms.ModelForm):

    MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB

    ALLOWED_IMAGE_FORMATS = {
        "JPEG",
        "PNG",
        "WEBP",
    }

    class Meta:
        model = Item

        fields = [
            "name",
            "report_type",
            "category",
            "image",
            "location",
            "description",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter item name",
            }),

            "report_type": forms.Select(attrs={
                "class": "form-select",
            }),

            "category": forms.Select(attrs={
                "class": "form-select",
            }),

            "image": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": "image/jpeg,image/png,image/webp",
            }),

            "location": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Where was it lost or found?",
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Describe the item, including identifying details.",
                "rows": 5,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                "Item name must contain at least 2 characters."
            )

        return name

    def clean_location(self):
        location = self.cleaned_data["location"].strip()

        if not location:
            raise forms.ValidationError(
                "Please enter the item location."
            )

        return location

    def clean_image(self):
        image = self.cleaned_data.get("image")

        # No new image uploaded, or existing image retained
        if not isinstance(image, UploadedFile):
            return image

        # Check file size
        if image.size > self.MAX_IMAGE_SIZE:
            raise forms.ValidationError(
                "Image size cannot exceed 5 MB."
            )

        try:
            # Verify the actual image content
            with Image.open(image) as img:

                if img.format not in self.ALLOWED_IMAGE_FORMATS:
                    raise forms.ValidationError(
                        "Only JPEG, PNG and WEBP images are allowed."
                    )

                if img.width > 6000 or img.height > 6000:
                    raise forms.ValidationError(
                        "Image dimensions cannot exceed 6000 x 6000 pixels."
                    )

                img.verify()

        except UnidentifiedImageError:
            raise forms.ValidationError(
                "The uploaded file is not a valid image."
            )

        except (OSError, Image.DecompressionBombError):
            raise forms.ValidationError(
                "The uploaded image is invalid or cannot be processed."
            )

        finally:
            image.seek(0)

        return image
