from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'available', 'photo']
        labels = {
            'name': 'Nombre',
            'description': 'Descripción',
            'price': 'Precio',
            'available': 'Disponible',
            'photo': 'Foto'
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'price': forms.NumberInput(attrs={'step': '0.01'})
        }

def save(self):
    Product.objects.create(
        name=self.cleaned_data["name"],
        description=self.cleaned_data["description"],
        price=self.cleaned_data["price"],
        available=self.cleaned_data["available"],
        photo=self.cleaned_data.get["photo"],
    )
    
